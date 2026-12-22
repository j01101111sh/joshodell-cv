"""Typed data models for the site's profile content."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Person:
    """Contact and headline details for the site owner."""

    name: str
    title: str
    summary: str
    location: str
    linkedin: str
    github: str
    email: str = ""


@dataclass(frozen=True, slots=True)
class Experience:
    """A single job entry on the resume."""

    company: str
    role: str
    start: str
    end: str
    bullets: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Education:
    """A single education entry on the resume."""

    school: str
    degree: str
    year: str


@dataclass(frozen=True, slots=True)
class SkillGroup:
    """A labelled group of skills."""

    group: str
    items: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Project:
    """A portfolio project entry."""

    slug: str
    title: str
    summary: str


@dataclass(frozen=True, slots=True)
class Profile:
    """Everything the templates need to render the site."""

    person: Person
    experience: tuple[Experience, ...]
    education: tuple[Education, ...]
    skills: tuple[SkillGroup, ...]
    projects: tuple[Project, ...]


def load_profile(path: Path) -> Profile:
    """Load and validate a profile from a TOML file."""
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    return Profile(
        person=Person(
            **{
                f: str(raw["person"][f])
                for f in Person.__dataclass_fields__
                if f in raw["person"]
            }
        ),
        experience=tuple(
            Experience(
                company=str(e["company"]),
                role=str(e["role"]),
                start=str(e["start"]),
                end=str(e["end"]),
                bullets=tuple(str(b) for b in e["bullets"]),
            )
            for e in raw.get("experience", [])
        ),
        education=tuple(
            Education(
                school=str(e["school"]), degree=str(e["degree"]), year=str(e["year"])
            )
            for e in raw.get("education", [])
        ),
        skills=tuple(
            SkillGroup(group=str(s["group"]), items=tuple(str(i) for i in s["items"]))
            for s in raw.get("skills", [])
        ),
        projects=tuple(
            Project(
                slug=str(p["slug"]), title=str(p["title"]), summary=str(p["summary"])
            )
            for p in raw.get("projects", [])
        ),
    )
