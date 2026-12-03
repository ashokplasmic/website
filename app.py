from pathlib import Path
import re
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Cinematic AI Studio", version="0.1.0")
app.mount("/static", StaticFiles(directory=str(ROOT / "static")), name="static")

class StoryRequest(BaseModel):
    story: str = Field(min_length=1, max_length=12000)
    language: str = "English"
    visual_style: str = "Realistic cinematic"

def split_scenes(story: str):
    paragraphs = [p.strip() for p in re.split(r"\\n\\s*\\n", story.strip()) if p.strip()]
    if len(paragraphs) > 1:
        return paragraphs[:20]
    sentences = [s.strip() for s in re.split(r"(?<=[.!?。！？])\\s+", story.strip()) if s.strip()]
    return [" ".join(sentences[i:i+2]) for i in range(0, len(sentences), 2)][:20] or [story.strip()]

@app.get("/", response_class=HTMLResponse)
async def home():
    return (ROOT / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/api/health")
async def health():
    return {"status": "ok", "app": "Cinematic AI Studio"}

@app.post("/api/storyboard")
async def storyboard(req: StoryRequest):
    shots = ["Wide establishing shot", "Medium character shot", "Close-up emotional shot", "Slow tracking shot", "Over-the-shoulder shot"]
    scenes = []
    for i, narration in enumerate(split_scenes(req.story), 1):
        scenes.append({
            "number": i,
            "narration": narration,
            "camera": shots[(i-1) % len(shots)],
            "visual_prompt": f"{req.visual_style}, cinematic film still, realistic details, natural lighting, coherent environment, expressive composition. Story moment: {narration}"
        })
    return {"language": req.language, "visual_style": req.visual_style, "scene_count": len(scenes), "scenes": scenes}
