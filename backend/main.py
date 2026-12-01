"""FastAPI backend serving Akshith Srinivas's multi-page portfolio and REST API."""

from __future__ import annotations

import os
import secrets
from contextlib import asynccontextmanager
from copy import deepcopy
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException, Query, status
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend import database
from backend.portfolio_data import (
    ABOUT_DATA,
    CREDENTIALS_DATA,
    EDUCATION_DATA,
    EXPERIENCE_DATA,
    LEADERSHIP_DATA,
    PROFILE,
    PROJECTS_DATA,
    get_enriched_skill_groups,
)
from backend.schemas import (
    ContactCreate,
    ContactOut,
    GuestbookCreate,
    GuestbookOut,
    LikeOut,
    PageViewIn,
    PageViewOut,
)

ROOT_DIR = Path(__file__).resolve().parent.parent
CSS_DIR = ROOT_DIR / "css"
JS_DIR = ROOT_DIR / "js"
RESUME_DIR = ROOT_DIR / "resume"
RESUME_PDF = RESUME_DIR / "Akshith_Srinivas_Resume.pdf"
PROFILE_PHOTO = RESUME_DIR / "Akshith Srinivas Photo.jpg"

PAGE_FILES = {
    "": "index.html",
    "index.html": "index.html",
    "about": "about.html",
    "about.html": "about.html",
    "experience": "experience.html",
    "experience.html": "experience.html",
    "projects": "projects.html",
    "projects.html": "projects.html",
    "skills": "skills.html",
    "skills.html": "skills.html",
    "education": "education.html",
    "education.html": "education.html",
    "leadership": "leadership.html",
    "leadership.html": "leadership.html",
    "contact": "contact.html",
    "contact.html": "contact.html",
}


@asynccontextmanager
async def lifespan(_app: FastAPI):
    database.init_db()
    yield


app = FastAPI(
    title="Akshith Srinivas — Portfolio API",
    description="FastAPI + SQLite backend powering Akshith Srinivas's multi-page portfolio website.",
    version="1.0.0",
    lifespan=lifespan,
)

app.mount("/css", StaticFiles(directory=str(CSS_DIR)), name="css")
app.mount("/js", StaticFiles(directory=str(JS_DIR)), name="js")
app.mount("/resume", StaticFiles(directory=str(RESUME_DIR)), name="resume")


def _serve_page(filename: str) -> FileResponse:
    target = ROOT_DIR / filename
    if not target.is_file():
        raise HTTPException(status_code=404, detail="Page not found")
    return FileResponse(path=str(target), media_type="text/html")


@app.get("/", include_in_schema=False)
def read_root() -> FileResponse:
    return _serve_page("index.html")


@app.get("/api/health")
def health_check() -> dict[str, object]:
    return {"status": "ok", "database": "sqlite", "stats": database.get_site_stats()}


@app.get("/api/profile")
def get_profile() -> dict[str, object]:
    data = deepcopy(PROFILE)
    data["stats"] = database.get_site_stats()
    return data


@app.get("/api/profile/photo")
def get_profile_photo() -> FileResponse:
    if not PROFILE_PHOTO.is_file():
        raise HTTPException(status_code=404, detail="Profile photo not found")
    return FileResponse(path=str(PROFILE_PHOTO), media_type="image/jpeg")


@app.get("/api/about")
def get_about() -> dict[str, object]:
    return deepcopy(ABOUT_DATA)


@app.get("/api/experience")
def get_experience() -> dict[str, object]:
    return {"items": deepcopy(EXPERIENCE_DATA)}


@app.get("/api/projects")
def get_projects(
    category: str = Query(default="all"),
    q: str = Query(default=""),
) -> dict[str, object]:
    likes_map = database.get_project_likes()
    cat = category.strip().lower()
    needle = q.strip().lower()

    filtered = []
    for proj in PROJECTS_DATA:
        if cat and cat != "all" and cat not in proj["categories"]:
            continue
        if needle:
            haystack = " ".join(
                [
                    proj["title"],
                    proj["summary"],
                    proj["status"],
                    " ".join(proj["tech"]),
                    " ".join(proj["highlights"]),
                ]
            ).lower()
            if needle not in haystack:
                continue
        entry = deepcopy(proj)
        entry["likes"] = likes_map.get(proj["slug"], 0)
        filtered.append(entry)

    return {"items": filtered, "total": len(PROJECTS_DATA)}


@app.get("/api/projects/{slug}")
def get_project_by_slug(slug: str) -> dict[str, object]:
    likes_map = database.get_project_likes()
    for proj in PROJECTS_DATA:
        if proj["slug"] == slug:
            entry = deepcopy(proj)
            entry["likes"] = likes_map.get(slug, 0)
            return entry
    raise HTTPException(status_code=404, detail="Project not found")


@app.post("/api/projects/{slug}/like", response_model=LikeOut)
def like_project(slug: str) -> LikeOut:
    valid_slugs = {p["slug"] for p in PROJECTS_DATA}
    if slug not in valid_slugs:
        raise HTTPException(status_code=404, detail="Project not found")
    likes = database.increment_project_like(slug)
    return LikeOut(slug=slug, likes=likes)


@app.get("/api/skills")
def get_skills(q: str = Query(default="")) -> dict[str, object]:
    groups = get_enriched_skill_groups(q)
    return {"groups": groups, "query": q}


@app.get("/api/education")
def get_education() -> dict[str, object]:
    return {
        "education": deepcopy(EDUCATION_DATA),
        "credentials": deepcopy(CREDENTIALS_DATA),
        "resume_stats": database.get_resume_stats(),
    }


@app.get("/api/leadership")
def get_leadership() -> dict[str, object]:
    return {
        "leadership": deepcopy(LEADERSHIP_DATA),
        "coding_profiles": [
            p for p in PROFILE["profiles"] if p["platform"] != "LinkedIn"
        ],
    }


@app.get("/api/guestbook", response_model=list[GuestbookOut])
def get_guestbook() -> list[dict[str, object]]:
    return database.list_guestbook_notes()


@app.post("/api/guestbook", response_model=GuestbookOut, status_code=status.HTTP_201_CREATED)
def post_guestbook(payload: GuestbookCreate) -> dict[str, object]:
    return database.create_guestbook_note(
        author=payload.author,
        role_or_org=payload.role_or_org,
        note=payload.note,
    )


@app.post("/api/contact", response_model=ContactOut, status_code=status.HTTP_201_CREATED)
def post_contact(payload: ContactCreate) -> dict[str, object]:
    return database.create_contact_message(
        name=payload.name,
        email=payload.email,
        subject=payload.subject,
        message=payload.message,
    )


@app.get("/api/contact/messages", response_model=list[ContactOut])
def get_contact_messages(x_admin_token: str = Header(default="")) -> list[dict[str, object]]:
    expected = os.environ.get("ADMIN_TOKEN", "")
    if not expected or not secrets.compare_digest(x_admin_token, expected):
        raise HTTPException(status_code=401, detail="Admin token required to read stored messages.")
    return database.list_contact_messages()


@app.post("/api/analytics/view", response_model=PageViewOut)
def track_page_view(payload: PageViewIn) -> dict[str, object]:
    return database.record_page_view(payload.page)


@app.get("/api/resume/view")
def view_resume_pdf() -> FileResponse:
    if not RESUME_PDF.is_file():
        raise HTTPException(status_code=404, detail="Resume PDF not found")
    database.record_resume_event("view")
    return FileResponse(path=str(RESUME_PDF), media_type="application/pdf")


@app.get("/api/resume/download")
def download_resume_pdf() -> FileResponse:
    if not RESUME_PDF.is_file():
        raise HTTPException(status_code=404, detail="Resume PDF not found")
    database.record_resume_event("download")
    return FileResponse(
        path=str(RESUME_PDF),
        media_type="application/pdf",
        filename="Akshith_Srinivas_Resume.pdf",
    )


@app.get("/{page_path:path}", include_in_schema=False)
def serve_named_page(page_path: str) -> FileResponse:
    clean = page_path.strip("/")
    filename = PAGE_FILES.get(clean)
    if not filename:
        raise HTTPException(status_code=404, detail="Page not found")
    return _serve_page(filename)
