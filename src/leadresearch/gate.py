"""The eval gate. Floor below the measured field accuracy; regex extraction misses
unusual phrasing (an HQ written as 'offices in'), so the gate does not demand 1.0."""

from __future__ import annotations

from dataclasses import dataclass

from leadresearch.evaluate import EvalReport

MIN_FIELD_ACCURACY = 0.90


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, min_field_accuracy: float = MIN_FIELD_ACCURACY) -> GateResult:
    passed = report.field_accuracy >= min_field_accuracy
    miss = "; ".join(f"{m.company}.{m.field}(gold={m.gold!r})" for m in report.misses)
    reason = f"field accuracy {report.field_accuracy:.3f} ({report.correct}/{report.total})" + (
        f"; misses: {miss}" if miss else ""
    )
    return GateResult(passed=passed, reason=reason)
