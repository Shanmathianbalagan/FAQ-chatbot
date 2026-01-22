import pytest

from app.nlp import preprocess_text, FAQRetrieval


def test_preprocess_text_basic():
    assert preprocess_text("Hello, WORLD!!!") == "hello world"


def test_faq_retrieval_basic():
    questions = ["How do I apply for the undergraduate program?", "Is on-campus hostel available?"]
    retriever = FAQRetrieval(questions)
    matches = retriever.query("How can I apply for the undergraduate program?", top_k=1)
    idx, score = matches[0]
    assert idx == 0
    assert score > 0.0
