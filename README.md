# Cinematic AI Studio

A mobile-friendly, open-source starter for planning realistic cinematic story videos.

## Current features
- Responsive cinematic dashboard
- English, Tamil and Kongu Tamil story input
- Basic paragraph/sentence scene breakdown
- Cinematic visual prompt generation
- Suggested camera shot per scene
- FastAPI backend and browser frontend
- GitHub Codespaces configuration

## Current limitations
This version creates a storyboard and text prompts only. It does not yet generate AI images, animated video, voiceovers or MP4 exports. These will be added in later modules. No paid AI API is required for this starter.

## Run in GitHub Codespaces (phone-friendly)
1. Upload this project to a GitHub repository.
2. Open the repository, tap **Code**, then **Codespaces**.
3. Tap **Create codespace on main**.
4. Wait for the browser editor to load.
5. Open **Terminal > New Terminal**.
6. Run `pip install -r requirements.txt` if dependencies were not installed automatically.
7. Run `uvicorn app:app --host 0.0.0.0 --port 8000`.
8. Open the **Ports** tab and tap the open-in-browser icon beside port 8000.

## Run locally
Requires Python 3.10+.
- Create environment: `python -m venv .venv`
- Windows activate: `.venv\\Scripts\\activate`
- macOS/Linux activate: `source .venv/bin/activate`
- Install: `pip install -r requirements.txt`
- Start: `uvicorn app:app --reload`
- Visit: `http://127.0.0.1:8000`

## API
- `GET /` website
- `GET /api/health` health check
- `POST /api/storyboard` generate a storyboard

Example JSON:
`{"story":"A traveller reaches a misty village.","language":"English","visual_style":"Realistic cinematic"}`

## Project structure
- `.devcontainer/devcontainer.json` — Codespaces setup
- `static/` — website interface
- `app.py` — FastAPI backend
- `requirements.txt` — Python dependencies

## Secrets
Never upload API keys, passwords or private tokens to GitHub. Use Codespaces secrets or environment variables for future integrations.
