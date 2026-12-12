"""Command line: extract a profile from a fixture, or run the eval."""

from __future__ import annotations

import sys

import typer

from leadresearch.data import CORPUS
from leadresearch.evaluate import run_eval
from leadresearch.extract import extract_profile
from leadresearch.gate import check_gate
from leadresearch.model import FIELDS

app = typer.Typer(add_completion=False, help="Extract a company profile from an about page.")


@app.callback()
def main() -> None:
    """Keyless company-profile extractor over bundled fixtures."""


@app.command()
def profile(company: int = 0) -> None:
    """Extract and print the profile for one bundled fixture (--company index)."""
    fx = CORPUS[company]
    p = extract_profile(fx.page)
    for field in FIELDS:
        typer.echo(f"{field:>10}: {getattr(p, field)}")


@app.command()
def eval(check: bool = False) -> None:
    """Score field extraction against gold across the fixtures."""
    report = run_eval()
    gate = check_gate(report)
    typer.echo(gate.reason)
    if check:
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'}")
        if not gate.passed:
            sys.exit(1)


if __name__ == "__main__":
    app()
