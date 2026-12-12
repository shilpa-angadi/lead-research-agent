"""Eval numbers are stable and the gate enforces a floor."""

from __future__ import annotations

from leadresearch.evaluate import EvalReport, run_eval
from leadresearch.gate import check_gate


def test_field_accuracy() -> None:
    r = run_eval()
    assert r.total == 30
    assert r.correct == 29
    assert [(m.company, m.field) for m in r.misses] == [("DataForge", "hq")]


def test_gate_passes_on_measured() -> None:
    assert check_gate(run_eval()).passed


def test_gate_fails_below_floor() -> None:
    assert not check_gate(EvalReport(total=30, correct=20, misses=())).passed
