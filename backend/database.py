"""SQLite persistence layer for portfolio analytics, likes, contact messages, and guestbook notes."""

from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = ROOT_DIR / "data" / "portfolio.db"


def get_db_path() -> Path:
    env_path = os.environ.get("PORTFOLIO_DB_PATH")
    if env_path:
        return Path(env_path)
    return DEFAULT_DB_PATH


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=10.0)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    """Create tables if they do not already exist."""
    now = _utc_now_iso()
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS page_views (
                page TEXT PRIMARY KEY,
                views INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS project_reactions (
                project_slug TEXT PRIMARY KEY,
                likes INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS guestbook_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                author TEXT NOT NULL,
                role_or_org TEXT NOT NULL,
                note TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS resume_stats (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                views INTEGER NOT NULL DEFAULT 0,
                downloads INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL
            );
            """
        )
        conn.execute(
            """
            INSERT OR IGNORE INTO resume_stats (id, views, downloads, updated_at)
            VALUES (1, 0, 0, ?)
            """,
            (now,),
        )


def record_page_view(page: str) -> dict[str, Any]:
    clean_page = page.strip().lower()[:40] or "home"
    now = _utc_now_iso()
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO page_views (page, views, updated_at)
            VALUES (?, 1, ?)
            ON CONFLICT(page) DO UPDATE SET
                views = views + 1,
                updated_at = excluded.updated_at
            """,
            (clean_page, now),
        )
        row = conn.execute("SELECT views FROM page_views WHERE page = ?", (clean_page,)).fetchone()
        total_row = conn.execute("SELECT COALESCE(SUM(views), 0) AS total FROM page_views").fetchone()
    return {
        "page": clean_page,
        "views": int(row["views"]) if row else 1,
        "total_views": int(total_row["total"]) if total_row else 1,
    }


def get_project_likes() -> dict[str, int]:
    with get_connection() as conn:
        rows = conn.execute("SELECT project_slug, likes FROM project_reactions").fetchall()
    return {str(r["project_slug"]): int(r["likes"]) for r in rows}


def increment_project_like(slug: str) -> int:
    now = _utc_now_iso()
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO project_reactions (project_slug, likes, updated_at)
            VALUES (?, 1, ?)
            ON CONFLICT(project_slug) DO UPDATE SET
                likes = likes + 1,
                updated_at = excluded.updated_at
            """,
            (slug, now),
        )
        row = conn.execute("SELECT likes FROM project_reactions WHERE project_slug = ?", (slug,)).fetchone()
    return int(row["likes"]) if row else 1


def create_contact_message(name: str, email: str, subject: str, message: str) -> dict[str, Any]:
    now = _utc_now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO contact_messages (name, email, subject, message, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, email, subject, message, now),
        )
        msg_id = int(cur.lastrowid)
    return {
        "id": msg_id,
        "name": name,
        "email": email,
        "subject": subject,
        "message": message,
        "created_at": now,
    }


def list_contact_messages(limit: int = 25) -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, name, email, subject, message, created_at
            FROM contact_messages
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


def create_guestbook_note(author: str, role_or_org: str, note: str) -> dict[str, Any]:
    now = _utc_now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO guestbook_notes (author, role_or_org, note, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (author, role_or_org, note, now),
        )
        note_id = int(cur.lastrowid)
    return {
        "id": note_id,
        "author": author,
        "role_or_org": role_or_org,
        "note": note,
        "created_at": now,
    }


def list_guestbook_notes(limit: int = 30) -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, author, role_or_org, note, created_at
            FROM guestbook_notes
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


def record_resume_event(event_type: str) -> dict[str, int]:
    now = _utc_now_iso()
    column = "downloads" if event_type == "download" else "views"
    with get_connection() as conn:
        conn.execute(
            f"""
            UPDATE resume_stats
            SET {column} = {column} + 1,
                updated_at = ?
            WHERE id = 1
            """,
            (now,),
        )
        row = conn.execute("SELECT views, downloads FROM resume_stats WHERE id = 1").fetchone()
    return {
        "views": int(row["views"]) if row else 0,
        "downloads": int(row["downloads"]) if row else 0,
    }


def get_resume_stats() -> dict[str, int]:
    with get_connection() as conn:
        row = conn.execute("SELECT views, downloads FROM resume_stats WHERE id = 1").fetchone()
    return {
        "views": int(row["views"]) if row else 0,
        "downloads": int(row["downloads"]) if row else 0,
    }


def get_site_stats() -> dict[str, Any]:
    with get_connection() as conn:
        views_row = conn.execute("SELECT COALESCE(SUM(views), 0) AS total FROM page_views").fetchone()
        likes_row = conn.execute("SELECT COALESCE(SUM(likes), 0) AS total FROM project_reactions").fetchone()
        notes_row = conn.execute("SELECT COUNT(*) AS total FROM guestbook_notes").fetchone()
        messages_row = conn.execute("SELECT COUNT(*) AS total FROM contact_messages").fetchone()
        resume_row = conn.execute("SELECT views, downloads FROM resume_stats WHERE id = 1").fetchone()
    return {
        "total_page_views": int(views_row["total"]) if views_row else 0,
        "total_project_likes": int(likes_row["total"]) if likes_row else 0,
        "guestbook_count": int(notes_row["total"]) if notes_row else 0,
        "messages_count": int(messages_row["total"]) if messages_row else 0,
        "resume_views": int(resume_row["views"]) if resume_row else 0,
        "resume_downloads": int(resume_row["downloads"]) if resume_row else 0,
    }
