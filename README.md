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
