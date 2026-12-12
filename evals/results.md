# Results — company-profile extraction on about-page fixtures

**Extractor:** `leadresearch.extract.extract_profile` (regex, keyless). **Data:** 5 bundled about-page
fixtures (`leadresearch.data.CORPUS`), varied phrasing. **Scored** per field across 6 fields × 5
companies = 30 fields. Deterministic.

| metric | value |
|--------|-------|
| field accuracy | 0.967 (29/30) |

## The one miss, and the abstention

- **miss:** DataForge's HQ "with offices in Tokyo" is not matched by the HQ rule ("headquartered/based
  in") and returns None.
- **abstention tested:** GreenLeaf Foods states no employee count or CEO; the extractor returns None for
  both instead of inventing them.

## How to read this

Fixtures, not the live web: 0.967 field accuracy measures the extraction logic, not robustness to
arbitrary real pages. Regex, not understanding — unusual phrasing is missed by design, and the
extractor abstains rather than guess.

## Gate

`leadresearch eval --check` requires field accuracy >= 0.90 (below the measured 0.967). Current: PASS.
