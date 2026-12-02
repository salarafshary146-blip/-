import os
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

API_KEY = os.getenv("AGNES_API_KEY")
BASE = os.getenv("AGNES_BASE_URL", "https://apihub.agnes-ai.com")
MODEL = os.getenv("AGNES_VIDEO_MODEL", "agnes-video-2.5-flash")

app = FastAPI(title="Kartoon Saz AI Proxy")

class VideoRequest(BaseModel):
    prompt: str = Field(min_length=5, max_length=3000)
    seconds: int = Field(default=5, ge=4, le=12)
    aspect_ratio: str = "16:9"
    style: str = ""
    character: str = ""

def headers():
    if not API_KEY:
        raise HTTPException(503, "کلید AGNES_API_KEY روی سرور تنظیم نشده است.")
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

@app.post("/api/video")
async def create_video(body: VideoRequest):
    payload = {
        "model": MODEL,
        "prompt": f"{body.prompt}. Style: {body.style}. Character: {body.character}.",
        "mode": "text",
        "seconds": str(body.seconds),
        "size": "720P",
        "aspect_ratio": body.aspect_ratio
    }
    async with httpx.AsyncClient(timeout=90) as client:
        try:
            r = await client.post(f"{BASE}/v1/videos", headers=headers(), json=payload)
        except httpx.HTTPError as e:
            raise HTTPException(502, f"اتصال به سرویس ویدیو ناموفق بود: {e}")
    if r.status_code >= 400:
        raise HTTPException(r.status_code, r.text[:1200])
    return r.json()

@app.get("/api/video/{video_id}")
async def get_video(video_id: str):
    params = {"video_id": video_id, "model_name": MODEL}
    async with httpx.AsyncClient(timeout=45) as client:
        try:
            r = await client.get(f"{BASE}/agnesapi", headers=headers(), params=params)
        except httpx.HTTPError as e:
            raise HTTPException(502, f"اتصال برای بررسی وضعیت ناموفق بود: {e}")
    if r.status_code >= 400:
        raise HTTPException(r.status_code, r.text[:1200])
    return r.json()

# Serve the website from the same origin as the API, avoiding browser CORS issues.
app.mount("/", StaticFiles(directory=".", html=True), name="site")
