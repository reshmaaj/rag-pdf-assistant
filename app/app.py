import sys
import tempfile
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from rag.pipeline import process_pdf, retrieve_context
from rag.llm import generate_answer

st.set_page_config(page_title="PDF RAG Assistant", layout="wide")

st.title("PDF RAG Assistant")
st.write("Upload a PDF and ask questions about its content.")
st.caption("Demo app: please don't upload personal or confidential documents.")


def show_sources(sources):
    with st.expander("Sources"):
        for source in sources:
            st.markdown(f"**Page {source['page']}**")
            st.text(source["text"])


uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if not uploaded_file:
    st.stop()

# a new file means the old index and chat no longer apply
if st.session_state.get("file_id") != uploaded_file.file_id:
    st.session_state.file_id = uploaded_file.file_id
    st.session_state.chunks = None
    st.session_state.index = None
    st.session_state.messages = []

if st.button("Process PDF"):
    try:
        with st.spinner("Processing PDF..."):
            # save to a temporary folder that is deleted afterwards
            with tempfile.TemporaryDirectory() as folder:
                pdf_path = Path(folder) / "upload.pdf"
                pdf_path.write_bytes(uploaded_file.getvalue())
                chunks, index = process_pdf(pdf_path)

        st.session_state.chunks = chunks
        st.session_state.index = index
        st.success("PDF processed successfully!")

    except Exception as e:
        st.error(f"PDF processing failed: {e}")

if st.session_state.chunks:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["text"])
            if "sources" in message:
                show_sources(message["sources"])

    question = st.chat_input("Ask a question about your PDF")

    if question:
        with st.chat_message("user"):
            st.write(question)

        try:
            with st.spinner("Generating answer..."):
                sources = retrieve_context(
                    question,
                    st.session_state.chunks,
                    st.session_state.index
                )
                answer = generate_answer(question, sources)

            with st.chat_message("assistant"):
                st.write(answer)
                show_sources(sources)

            st.session_state.messages.append({"role": "user", "text": question})
            st.session_state.messages.append(
                {"role": "assistant", "text": answer, "sources": sources}
            )

        except Exception as e:
            st.error(f"Answer generation failed: {e}")
