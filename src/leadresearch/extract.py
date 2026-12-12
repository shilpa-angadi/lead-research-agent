"""Pull profile fields from an about-page's text. No model, no network — regex.

Returns None for any field it cannot find, rather than guessing. The input is a
bundled fixture; a real agent would fetch the page first (that needs network and
is out of scope here).
"""

from __future__ import annotations

import re

from leadresearch.model import Profile

_NAME = re.compile(r"^([A-Z][A-Za-z0-9&.\-]+(?:\s[A-Z][A-Za-z0-9&.\-]+)*?)\s+is\s+an?\b")
_INDUSTRY = re.compile(r"\bis an?\s+([a-z][\w\- ]*?)\s+(?:company|startup|platform|firm)\b", re.I)
_HQ = re.compile(r"\b(?:headquartered|based)\s+in\s+([A-Z][\w\-]+(?:\s[A-Z][\w\-]+)*)", re.I)
_FOUNDED = re.compile(r"\b(?:founded in|established in|since)\s+(\d{4})\b", re.I)
_EMPLOYEES = re.compile(r"\bteam of\s+([\d,]+)\b|\b([\d,]+)\s+employees\b", re.I)
_CEO = re.compile(r"\b(?:CEO|chief executive(?: officer)?|led by)\s+([A-Z][a-z]+\s+[A-Z][a-z]+)\b")


def _int(raw: str) -> int:
    return int(raw.replace(",", ""))


def extract_profile(text: str) -> Profile:
    name = _NAME.search(text)
    industry = _INDUSTRY.search(text)
    hq = _HQ.search(text)
    founded = _FOUNDED.search(text)
    emp = _EMPLOYEES.search(text)
    ceo = _CEO.search(text)
    return Profile(
        name=name.group(1) if name else None,
        industry=industry.group(1).lower() if industry else None,
        hq=hq.group(1) if hq else None,
        founded=int(founded.group(1)) if founded else None,
        employees=_int(emp.group(1) or emp.group(2)) if emp else None,
        ceo=ceo.group(1) if ceo else None,
    )
