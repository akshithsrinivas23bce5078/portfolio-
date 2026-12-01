"""Pydantic request and response schemas for the portfolio API."""

from __future__ import annotations

import re
from pydantic import BaseModel, Field, field_validator

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class PageViewIn(BaseModel):
    page: str = Field(min_length=1, max_length=40)


class PageViewOut(BaseModel):
    page: str
    views: int
    total_views: int


class LikeOut(BaseModel):
    slug: str
    likes: int


class ContactCreate(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: str = Field(min_length=5, max_length=120)
    subject: str = Field(min_length=2, max_length=140)
    message: str = Field(min_length=5, max_length=2000)

    @field_validator("name", "subject", "message")
    @classmethod
    def strip_required(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be blank.")
        return cleaned

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        cleaned = value.strip()
        if not EMAIL_PATTERN.match(cleaned):
            raise ValueError("Please enter a valid email address.")
        return cleaned


class ContactOut(BaseModel):
    id: int
    name: str
    email: str
    subject: str
    message: str
    created_at: str


class GuestbookCreate(BaseModel):
    author: str = Field(min_length=2, max_length=80)
    role_or_org: str = Field(default="Visitor", max_length=100)
    note: str = Field(min_length=4, max_length=500)

    @field_validator("author", "note")
    @classmethod
    def strip_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field cannot be blank.")
        return cleaned

    @field_validator("role_or_org")
    @classmethod
    def clean_role(cls, value: str) -> str:
        cleaned = value.strip()
        return cleaned or "Visitor"


class GuestbookOut(BaseModel):
    id: int
    author: str
    role_or_org: str
    note: str
    created_at: str
