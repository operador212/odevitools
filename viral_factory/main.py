from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(
    title="VIRAL FACTORY API",
    version="0.1.0",
    description="Animal-content discovery and production workspace. Demo data is clearly labelled.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to the production app origin before public launch.
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

LANGUAGES = ("en", "pt", "ja", "es")

# These examples are illustrative demo records, not live trend measurements.
DEMO_TRENDS = [
    {
        "id": "demo-dog-001",
        "title": "Golden retriever discovers bubbles",
        "animal": "Dogs",
        "platform": "YouTube Shorts",
        "region": "Global",
        "views": 184000,
        "growth": 218,
        "age_hours": 9,
        "format": "Funny reaction",
        "why": "Clear visual hook in the first seconds; simple, universally understood payoff.",
        "source_url": "https://www.youtube.com/shorts/",
        "is_demo": True,
    },
    {
        "id": "demo-cat-002",
        "title": "Cat interrupts a work meeting",
        "animal": "Cats",
        "platform": "Instagram Reels",
        "region": "Japan",
        "views": 92000,
        "growth": 164,
        "age_hours": 14,
        "format": "Relatable comedy",
        "why": "A familiar situation with an unexpected animal interruption.",
        "source_url": "https://www.instagram.com/reels/",
        "is_demo": True,
    },
    {
        "id": "demo-wildlife-003",
        "title": "Rescued otter learns to play",
        "animal": "Wildlife",
        "platform": "TikTok",
        "region": "Brazil",
        "views": 76000,
        "growth": 143,
        "age_hours": 21,
        "format": "Heartwarming story",
        "why": "Emotional progression and a strong shareable ending.",
        "source_url": "https://www.tiktok.com/",
        "is_demo": True,
    },
]

jobs = []


class IdeaRequest(BaseModel):
    trend_id: str
    language: Literal["en", "pt", "ja", "es"] = "pt"


class QueueRequest(BaseModel):
    title: str = Field(min_length=3, max_length=140)
    language: Literal["en", "pt", "ja", "es"]
    platform: Literal["youtube", "instagram", "tiktok"]
    source_rights_confirmed: bool = False


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "service": "viral-factory",
        "version": app.version,
        "languages": LANGUAGES,
        "mode": "mvp-demo",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/api/dashboard")
def dashboard():
    return {
        "trends_found": len(DEMO_TRENDS),
        "ideas_created": len(jobs),
        "scheduled_posts": sum(1 for job in jobs if job["status"] == "scheduled"),
        "connected_channels": 0,
        "data_mode": "demo",
        "notice": "Demo metrics only. Live platform data and publishing are not connected yet.",
    }


@app.get("/api/trends")
def trends(animal: str | None = None, period: Literal["24h", "5d", "10d"] = "5d"):
    rows = DEMO_TRENDS
    if animal:
        rows = [item for item in rows if animal.lower() in item["animal"].lower()]
    return {
        "period": period,
        "items": rows,
        "is_demo": True,
        "notice": "Illustrative sample records, not a live ranking or verified trend feed.",
    }


@app.get("/api/connections")
def connections():
    return {
        "youtube": {"connected": False, "publishing": "requires OAuth and channel authorization"},
        "instagram": {"connected": False, "publishing": "requires an eligible professional account and Meta authorization"},
        "tiktok": {"connected": False, "publishing": "requires approved TikTok app permissions and creator authorization"},
    }


@app.post("/api/ideas")
def create_idea(request: IdeaRequest):
    trend = next((item for item in DEMO_TRENDS if item["id"] == request.trend_id), None)
    if not trend:
        raise HTTPException(status_code=404, detail="Trend not found")
    copy = {
        "pt": {
            "hook": "Você não vai acreditar no que aconteceu!",
            "concept": f"Crie uma história original inspirada no formato: {trend['format']}.",
            "caption": "Um momento animal que merece ser visto até ao fim. 🐾",
        },
        "en": {
            "hook": "You won't believe what happens next!",
            "concept": f"Create an original story inspired by this format: {trend['format']}.",
            "caption": "A little animal moment worth watching to the end. 🐾",
        },
        "ja": {
            "hook": "この後どうなるか、信じられますか？",
            "concept": f"この形式を参考に、オリジナルのストーリーを作成：{trend['format']}",
            "caption": "最後まで見たくなる、動物たちのかわいい瞬間。🐾",
        },
        "es": {
            "hook": "¡No vas a creer lo que pasa después!",
            "concept": f"Crea una historia original inspirada en este formato: {trend['format']}.",
            "caption": "Un momento animal que merece verse hasta el final. 🐾",
        },
    }[request.language]
    idea = {
        "id": str(uuid4()),
        "trend_id": trend["id"],
        "language": request.language,
        **copy,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "idea",
        "originality_note": "Use footage you own, commissioned footage, or media with a licence covering your intended use.",
    }
    jobs.append(idea)
    return idea


@app.post("/api/queue")
def queue_post(request: QueueRequest):
    if not request.source_rights_confirmed:
        raise HTTPException(
            status_code=422,
            detail="Confirm that you own the footage or have a licence covering editing and publication.",
        )
    # Publishing is deliberately gated until platform OAuth and app permissions are configured.
    job = {
        "id": str(uuid4()),
        "title": request.title,
        "language": request.language,
        "platform": request.platform,
        "status": "blocked_missing_connection",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "message": "Connect and authorize this platform before automatic publishing can be enabled.",
    }
    jobs.append(job)
    return job


@app.get("/api/jobs")
def list_jobs():
    return {"items": jobs[-50:]}


@app.get("/")
def index():
    return FileResponse("static/index.html")


app.mount("/static", StaticFiles(directory="static"), name="static")
