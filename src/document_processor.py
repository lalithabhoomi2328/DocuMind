from pypdf import PdfReader


def extract_text(uploaded_file):
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    elif file_name.endswith(".txt"):
        return uploaded_file.read().decode(
            "utf-8",
            errors="ignore"
        )

    else:
        raise ValueError("Unsupported file format.")
