# Style-Guided Chapter Generator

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
