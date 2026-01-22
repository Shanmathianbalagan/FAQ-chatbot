import re
from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def preprocess_text(text: str) -> str:
    """Lowercase, remove punctuation, and normalize whitespace."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


class FAQRetrieval:
    """Encapsulates TF-IDF vectorizer and FAQ matching logic."""

    def __init__(self, faq_questions: List[str]):
        self.faq_questions_raw = faq_questions
        self.faq_questions = [preprocess_text(q) for q in faq_questions]
        self.vectorizer = TfidfVectorizer()
        self.faq_matrix = self.vectorizer.fit_transform(self.faq_questions)

    def query(self, user_question: str, top_k: int = 1) -> List[Tuple[int, float]]:
        """Return top_k (index, score) tuples sorted by score desc.

        Scores are cosine similarity between the query and each FAQ question.
        """
        processed = preprocess_text(user_question)
        q_vec = self.vectorizer.transform([processed])
        scores = cosine_similarity(q_vec, self.faq_matrix)[0]
        indexed = list(enumerate(scores))
        indexed.sort(key=lambda x: x[1], reverse=True)
        return indexed[:top_k]
