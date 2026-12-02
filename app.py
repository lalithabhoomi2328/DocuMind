import streamlit as st
from src.document_processor import extract_text
from src.retriever import find_relevant_answer

st.set_page_config(
    page_title="DocuMind",
    page_icon="📄",
    layout="wide"
)

st.title("📄 DocuMind")
st.subheader("AI-Based Intelligent Document Assistant")

st.write(
    "Upload a PDF or TXT document and ask questions "
    "to find relevant information."
)

uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "txt"]
)

if uploaded_file is not None:
    try:
        document_text = extract_text(uploaded_file)

        if document_text.strip():
            st.success("Document uploaded successfully!")

            question = st.text_input(
                "Ask a question about your document"
            )

            if st.button("Find Answer"):
                if question.strip():
                    answer = find_relevant_answer(
                        document_text,
                        question
                    )

                    st.subheader("Relevant Answer")
                    st.write(answer)
                else:
                    st.warning("Please enter a question.")
        else:
            st.warning("No readable text found in this document.")

    except Exception as error:
        st.error(f"Error processing document: {error}")
