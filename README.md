# lead-research-agent

[![CI](https://github.com/shilpa-angadi/lead-research-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/shilpa-angadi/lead-research-agent/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A **keyless** extractor that reads a company's about-page and pulls a structured **profile** — name,
industry, HQ, founded year, employee count, and CEO. No model, no API — regex over the page text —
measured by **per-field accuracy** on labelled fixtures, with the misses written down.

## Demo

<img src="assets/demo.svg" alt="lead-research-agent demo" width="720">

```console
$ uv run leadresearch profile --company 0
      name: Acme Robotics
  industry: robotics
        hq: Boston
   founded: 2012
 employees: 340
       ceo: Dana Reeves
```

A company profile extracted from an about-page fixture; absent fields return None, never a guess.


## What it pulls

`name` · `industry` · `hq` · `founded` (year) · `employees` (count) · `ceo`

Every field it cannot find is returned as **None**, not guessed. The input here is a bundled fixture; a
real lead-research agent would fetch the page first — that needs network and is deliberately out of
scope.

## Results

Bundled about-page fixtures, measured with `uv run leadresearch eval`:

| metric | value |
|--------|-------|
| **field accuracy** | **0.967** (29/30) |

The single miss is honest and documented: **DataForge's HQ is written as "with offices in Tokyo"**,
not "headquartered/based in", so the HQ rule doesn't catch it and returns None. One fixture
(**GreenLeaf Foods**) has no employee count or CEO — and the extractor correctly returns None for both
rather than inventing them, so the eval tests precision of abstention as well as extraction.

## Run it

```bash
uv sync
uv run leadresearch profile --company 0   # extract the profile for one fixture
uv run leadresearch eval --check          # the CI gate (field-accuracy floor 0.90)
```

## Scope and honesty

- **Fixtures, not the live web.** No fetching or scraping — the accuracy measures the *extraction*, not
  robustness to arbitrary real pages (which vary wildly and would need network + a model).
- **Regex, not understanding.** Unusual phrasing ("offices in" for HQ) is missed by design; the
  extractor abstains rather than guess.
- **Six fields only.** Funding, revenue, and contact details are not extracted.
