import streamlit as st
from transformers import pipeline
import fitz
import pytesseract
from pdf2image import convert_from_bytes
from PIL import Image
from deep_translator import GoogleTranslator

# -------- CONFIG --------
import shutil

if shutil.which("tesseract"):
    pytesseract.pytesseract.tesseract_cmd = shutil.which("tesseract")

st.set_page_config(page_title="Summarize & Translate", layout="wide")

# -------- LOAD MODEL (only once) --------
@st.cache_resource
def load_model():
    return pipeline("summarization", model="facebook/bart-large-cnn")

summarizer = load_model()

# -------- FUNCTIONS --------
def summarize_text(text):
    text = text.strip()

    if len(text.split()) < 80:
        return text

    text = text[:3000]

    result = summarizer(
        text,
        max_length=120,
        min_length=30,
        do_sample=False
    )

    return result[0]['summary_text']


def translate_text(text, lang):
    lang_map = {
        "Hindi": "hi",
        "Marathi": "mr",
        "Gujarati": "gu",
        "Tamil": "ta",
        "Telugu": "te",
        "Kannada": "kn"
    }

    return GoogleTranslator(source="auto", target=lang_map[lang]).translate(text)


def read_pdf(file):
    text = ""
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    for page in pdf:
        text += page.get_text()
    return text


def read_scanned_pdf(file):
    pages = convert_from_bytes(file.read(), dpi=300)
    page_texts = []

    for page in pages:
        text = pytesseract.image_to_string(page, lang="eng+hin")
        page_texts.append(text)

    return page_texts

# -------- UI --------
st.title("📄 AI Document Summarizer & Translator")

mode = st.radio("Choose Input Type:", ["Text", "PDF"])

language = st.selectbox(
    "Select Language",
    ["Hindi", "Marathi", "Gujarati", "Tamil", "Telugu", "Kannada"]
)

text_input = ""
uploaded_file = None

if mode == "Text":
    text_input = st.text_area("Enter your text here", height=200)

else:
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

# -------- PROCESS BUTTON --------
if st.button("Process"):

    if mode == "Text" and not text_input.strip():
        st.warning("Please enter text")
        st.stop()

    if mode == "PDF" and uploaded_file is None:
        st.warning("Please upload a file")
        st.stop()

    with st.spinner("Processing..."):

        # -------- GET TEXT --------
        if mode == "Text":
            pages = [text_input]

        else:
            try:
                text = read_pdf(uploaded_file)

                if len(text.strip()) < 50:
                    raise Exception("Scanned")

                pages = [text]

            except:
                uploaded_file.seek(0)
                pages = read_scanned_pdf(uploaded_file)

        page_results = []

        # -------- PAGE PROCESS --------
        for page in pages:
            if len(page.strip()) < 5:
                continue

            s = summarize_text(page)
            t = translate_text(s, language)

            page_results.append((s, t))

        # -------- FINAL SUMMARY --------
        combined = " ".join([p[0] for p in page_results])

        final_summary = summarize_text(combined)
        final_translation = translate_text(final_summary, language)

    # -------- OUTPUT --------
    st.subheader("Final Summary")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### English")
        st.write(final_summary)

    with col2:
        st.markdown("### Translated")
        st.write(final_translation)

    # -------- PAGE DETAILS --------
    st.subheader("Page-wise Explanation")

    for i, (eng, trans) in enumerate(page_results):
        with st.expander(f"Page {i+1}"):
            c1, c2 = st.columns(2)

            with c1:
                st.markdown("**English**")
                st.write(eng)

            with c2:
                st.markdown("**Translated**")
                st.write(trans)