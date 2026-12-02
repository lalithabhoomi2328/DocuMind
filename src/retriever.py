from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def find_relevant_answer(document_text, question):
    paragraphs = [
        paragraph.strip()
        for paragraph in document_text.split("\n")
        if paragraph.strip()
    ]

    if not paragraphs:
        return "No readable information found in the document."

    if len(paragraphs) == 1:
        paragraphs = [
            sentence.strip()
            for sentence in document_text.split(".")
            if sentence.strip()
        ]

    if not paragraphs:
        return "No relevant information found."

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:
        vectors = vectorizer.fit_transform(
            paragraphs + [question]
        )

        similarities = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        ).flatten()

        best_index = similarities.argmax()

        if similarities[best_index] == 0:
            return "No relevant information found for your question."

        return paragraphs[best_index]

    except ValueError:
        return "Unable to find relevant information in this document."
