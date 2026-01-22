from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, List
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from app.data_loader import load_faq
from app.nlp import FAQRetrieval


class QueryRequest(BaseModel):
    question: str
    top_k: Optional[int] = 1
    threshold: Optional[float] = 0.5


class ResultItem(BaseModel):
    question: Optional[str]
    answer: str
    score: float


class QueryResponse(BaseModel):
    # convenience: top result (kept for backward compatibility)
    answer: Optional[str]
    score: Optional[float]
    # full ranked results
    results: Optional[List[ResultItem]] = []
    found: bool


app = FastAPI(title="FAQ Chatbot (TF-IDF)")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Resolve project root and static paths for reliable file serving
PROJECT_ROOT = Path(__file__).resolve().parents[1]
FAQ_PATH = PROJECT_ROOT / "faq.json"
STATIC_DIR = PROJECT_ROOT / "static"

# Mount static directory so the frontend can be served from the API
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Serve index.html at the root for convenience
@app.get("/")
async def root():
    index_file = STATIC_DIR / "index.html"
    return FileResponse(str(index_file))

# Load FAQ dataset and build TF-IDF index at startup
faq_data = load_faq(str(FAQ_PATH))
faq_questions = [item["question"] for item in faq_data]
faq_answers = [item["answer"] for item in faq_data]
retriever = FAQRetrieval(faq_questions)


@app.get("/health")
async def health():
    return {"status": "ok", "faqs_loaded": len(faq_questions)}


@app.get("/faqs")
async def get_faqs():
    """Return the list of available FAQ questions.

    The frontend uses this endpoint to display clickable questions.
    """
    return {"questions": faq_questions}


@app.post("/ask", response_model=QueryResponse)
async def ask(request: QueryRequest):
    if not request.question or not request.question.strip():
        raise HTTPException(status_code=400, detail="Question must be a non-empty string")

    top_k = max(1, int(request.top_k or 1))
    threshold = float(request.threshold or 0.5)

    matches = retriever.query(request.question, top_k=top_k)
    best_idx, best_score = matches[0]

    if best_score < threshold:
        # Strict fallback required by project specification
        return QueryResponse(
            answer="Sorry, I couldn’t find a relevant answer. Please contact the college office.",
            score=float(best_score),
            results=[],
            found=False,
        )

    # Build ranked results
    ranked = []
    for idx, score in matches:
        ranked.append(ResultItem(question=faq_questions[idx], answer=faq_answers[idx], score=float(score)))

    # Return convenience top answer plus full results
    top = ranked[0]
    return QueryResponse(answer=top.answer, score=top.score, results=ranked, found=True)
