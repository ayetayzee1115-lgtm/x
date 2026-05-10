# Style-Guided Chapter Generator

This is a FastAPI web app (server + browser UI). If you just double-click files after download, it will **not** open like a desktop app—you must run the server first.

## Quick start (local Python)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python run.py
```

Then open: http://127.0.0.1:8000

## Quick start (Docker)

```bash
docker build -t style-chapter-app .
docker run --rm -p 8000:8000 style-chapter-app
```

Then open: http://127.0.0.1:8000

## Why it may not have opened when you downloaded it

- Opening `index.html` directly won't work, because the UI depends on a running FastAPI backend.
- Dependencies (`fastapi`, `uvicorn`, etc.) must be installed first.
- You need to visit the local URL in a browser after starting the server.

## Safety notes

- This implementation is designed for inspired drafting, not impersonation.
- It avoids claiming output is indistinguishable from any specific author.
This app lets a user upload writing samples (text files) and paste text to build a **style profile** (tone, sentence length, pacing, and vocabulary cues). It then generates draft chapter text guided by that profile.

## Safety notes

- This implementation is intentionally designed for **inspired drafting**, not impersonation.
- It adds originality constraints and avoids claiming outputs are indistinguishable from any specific author.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: http://127.0.0.1:8000
