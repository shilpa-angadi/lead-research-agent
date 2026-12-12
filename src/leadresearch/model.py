"""The structured company profile and its fields."""

from __future__ import annotations

from dataclasses import dataclass

FIELDS = ("name", "industry", "hq", "founded", "employees", "ceo")


@dataclass(frozen=True)
class Profile:
    name: str | None = None
    industry: str | None = None
    hq: str | None = None
    founded: int | None = None
    employees: int | None = None
    ceo: str | None = None
