"""Score extracted profiles against gold, per field."""

from __future__ import annotations

from dataclasses import dataclass

from leadresearch.data import CORPUS
from leadresearch.extract import extract_profile
from leadresearch.model import FIELDS


@dataclass(frozen=True)
class FieldMiss:
    company: str
    field: str
    gold: object
    predicted: object


@dataclass(frozen=True)
class EvalReport:
    total: int
    correct: int
    misses: tuple[FieldMiss, ...]

    @property
    def field_accuracy(self) -> float:
        return self.correct / self.total if self.total else 0.0


def run_eval() -> EvalReport:
    total = correct = 0
    misses: list[FieldMiss] = []
    for fx in CORPUS:
        pred = extract_profile(fx.page)
        for field in FIELDS:
            total += 1
            g = getattr(fx.gold, field)
            p = getattr(pred, field)
            if g == p:
                correct += 1
            else:
                misses.append(FieldMiss(fx.gold.name or "?", field, g, p))
    return EvalReport(total, correct, tuple(misses))
