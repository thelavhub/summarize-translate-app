# AI-Based Summarize and Translate System

## Overview

The AI-Based Summarize and Translate System is a web-based application designed to simplify the understanding of lengthy text and PDF documents. It uses Natural Language Processing (NLP) and Machine Translation to generate concise English summaries and translate them into user-selected Indian languages.

The primary objective is to make information more accessible to people who may not be comfortable reading English, particularly when dealing with government policies, official notices, forms, and other important documents.

Instead of translating the entire document, the system follows a **Summarize-Then-Translate** approach, where the important information is first extracted and summarized in English before being translated into the selected language.

## Features

- **Text Summarization:** Accepts user-entered text and generates concise English summaries.
- **PDF Processing:** Supports uploading and processing PDF documents.
- **Scanned PDF Support:** Uses Optical Character Recognition (OCR) to extract text from scanned documents.
- **Page-wise Summarization:** Generates individual summaries for each page of an uploaded PDF.
- **Final Document Summary:** Combines page-wise summaries into one overall summary.
- **Multilingual Translation:** Translates English summaries into selected Indian languages.
- **Simple User Interface:** Provides an easy-to-use interface built with Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Hugging Face Transformers | NLP model integration |
| BART (facebook/bart-large-cnn) | English text summarization |
| NLLB (facebook/nllb-200-distilled-600M) | Multilingual translation |
| PyMuPDF | Text extraction from PDFs |
| Tesseract OCR | Text extraction from scanned PDFs |
| pdf2image | Conversion of PDF pages into images |
| Pillow | Image processing |
| PyTorch | Deep learning framework |

## System Workflow

1. The user enters text or uploads a PDF document.
2. For text input, the content is directly processed.
3. For digital PDFs, text is extracted using PyMuPDF.
4. For scanned PDFs, OCR using Tesseract extracts the text from page images.
5. The extracted content is divided into individual pages when processing PDFs.
6. The BART model generates an English summary for each page.
7. The NLLB translation model translates the summaries into the user's selected Indian language.
8. Page-wise summaries and translations are displayed.
9. A final combined English summary and its translated version are generated.

## Supported Languages

The application currently supports translation into:

- Hindi
- Marathi
- Gujarati
- Tamil
- Telugu
- Kannada

## Project Structure

```text
Summarize-Translate/
│
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

### 3. Activate the Environment

For Windows:

```bash
env\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install External OCR Dependencies

The application requires:

- Tesseract OCR
- Poppler

Install both separately and configure their executable paths in your system environment variables.

### 6. Run the Application

```bash
streamlit run streamlit_app.py
```

The application will open in your default browser.

## Application Use Cases

- Understanding government policies and official notifications.
- Simplifying lengthy government forms and instructions.
- Making administrative documents accessible to regional language speakers.
- Understanding scanned documents without manually typing their contents.
- Quickly extracting important information from lengthy PDF files.

## Future Scope

- Support for additional Indian and regional languages.
- Improved OCR support for multilingual scanned documents.
- Better preservation of tables, form fields, and document structure.
- Downloadable summaries and translated documents.
- Improved handling of lengthy documents through chunk-based summarization.
- Integration with speech-to-text and text-to-speech for improved accessibility.

## Note

The generated summaries and translations are intended to assist users in understanding documents. Important legal, financial, and government-related information should always be verified against the original document.
