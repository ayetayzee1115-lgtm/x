from __future__ import annotations

import re
from pathlib import Path
from statistics import mean
from typing import Iterable

from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Style-Guided Chapter Generator")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]


def tokens(text: str) -> list[str]:
    return re.findall(r"[A-Za-z']+", text.lower())


def style_profile(corpus: str) -> dict:
    sents = split_sentences(corpus)
    words = tokens(corpus)
    avg_sentence_len = mean([len(tokens(s)) for s in sents]) if sents else 0
    unique_ratio = (len(set(words)) / len(words)) if words else 0
    frequent = sorted(set(words), key=lambda w: words.count(w), reverse=True)[:20]

    return {
        "sentence_count": len(sents),
        "word_count": len(words),
        "avg_sentence_len": round(avg_sentence_len, 2),
        "lexical_diversity": round(unique_ratio, 3),
        "frequent_words": frequent,
    }


def generate_draft(prompt: str, profile: dict) -> str:
    # Lightweight rule-based generator (no model dependency).
    target_len = max(8, int(profile["avg_sentence_len"] or 12))
    guide_words: Iterable[str] = profile.get("frequent_words", [])[:8]
    seed = " ".join(guide_words) if guide_words else "memory shadow breath night"

    paragraphs = []
    for i in range(3):
        sentence = (
            f"{prompt.strip().capitalize()} — chapter beat {i + 1} unfolds with "
            f"{seed}. "
            f"The scene keeps roughly {target_len} words per line in spirit, "
            "favoring rhythm over mimicry."
        )
        paragraphs.append(sentence)

    return "\n\n".join(paragraphs)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "result": None})


@app.post("/generate", response_class=HTMLResponse)
async def generate(
    request: Request,
    writing_text: str = Form(default=""),
    chapter_prompt: str = Form(default="A turning point"),
    files: list[UploadFile] = File(default=[]),
):
    corpus_parts = [writing_text]

    for file in files:
        if not file.filename:
            continue
        data = await file.read()
        text = data.decode("utf-8", errors="ignore")
        (UPLOAD_DIR / file.filename).write_text(text, encoding="utf-8")
        corpus_parts.append(text)

    corpus = "\n".join([p for p in corpus_parts if p.strip()])

    if not corpus.strip():
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "result": "Please provide pasted text or upload at least one .txt file.",
                "profile": None,
                "draft": None,
            },
        )

    profile = style_profile(corpus)
    draft = generate_draft(chapter_prompt, profile)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "result": "Style profile built. Draft chapter generated.",
            "profile": profile,
            "draft": draft,
        },
    )
