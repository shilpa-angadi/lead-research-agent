# Changelog

2026-12-12 | initial build | keyless company-profile extractor over bundled about-page fixtures: regex for name/industry/hq/founded/employees/ceo, returns None (abstains) when a field is absent. 5 fixtures x 6 fields: field accuracy 0.967 (29/30); 1 documented miss (HQ phrased as "offices in"). Gate floor 0.90. CI: lint / test (3.12+3.13) / eval / attribution / secrets.
