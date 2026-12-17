# PDF RAG Assistant

Upload a PDF, ask questions about it, and see which pages each answer came from.

**Live demo:** https://rag-pdf-assistant-2huoypucxzvhag6obwdqgr.streamlit.app/

> Please don't upload personal or confidential documents. The app may take a moment to wake up if it hasn't been used recently.

![Screenshot of the app answering a question with its sources](images/app_screenshot.png)

## Tech stack

Python, Streamlit, pdfplumber, Sentence Transformers, FAISS, Gemini API

## How it works

1. `pdfplumber` extracts the text page by page.
2. The text is split into chunks of up to about 500 characters that overlap slightly.
3. `all-MiniLM-L6-v2` turns each chunk into an embedding, stored in a FAISS index.
4. The question is embedded and the 3 closest chunks are retrieved.
5. Gemini answers using only those chunks.

## Setup

    pip install -r requirements.txt

Copy `.env.example` to `.env` and add your Gemini API key.

## Run

    streamlit run app/app.py

## Limitations

- Scanned (image-only) PDFs are not supported.
- One PDF at a time.
- Each question is answered on its own; earlier chat messages are not sent to the model.
- Only 3 chunks are retrieved, so whole-document summaries are weak.
