# Test result

Command: `python3 tests/verify.py`

Local run: **2026-12-10** (Asia/Seoul)

```
PASS 40
FAIL 0
ALL CHECKS PASSED
```

Checks executed:

- required files present and non-empty (9)
- report word count within 1,000–1,500
- 44-entry source ledger parses, with claim, category, source, publisher, URL, publication date, access date, artifact/quote, confidence
- every `[C##]` reference in report, timeline, and claim verification resolves to a ledger entry
- every ledger entry is referenced
- timeline rows carry `YYYY-MM-DD` (or roadmap) labels and one of shipped / announced / inferred / unverified
- unrelated React Native Uniwind library explicitly excluded; no identity merge
- X post ≤280 raw characters and ≤280 weighted characters
- every X post URL appears in the ledger
- no placeholders or investment-hype language in the X post or report
- not-licensed qualifier present
- no unsupported “confirmed partnership” claim; no personal-identification language
- access date 2026-12-10 on every ledger entry
- submission names the repository and the test
- **37 distinct cited URLs return HTTP 200**

GitHub Actions runs the same command on every push (`.github/workflows/verify.yml`).

First CI run (2026-12-10): **passed** — https://github.com/parksiihu7/uniwind-insurance-research/actions/runs/48574890682 — job `verify` completed in 22s on ubuntu-latest with Python 3.12.

Latest CI run (commit `b6539ab`, 2026-12-10): **passed** — https://github.com/parksiihu7/uniwind-insurance-research/actions/runs/48575412189 — job `verify` completed successfully. The preceding commit `215897b` also passed at https://github.com/parksiihu7/uniwind-insurance-research/actions/runs/48575274854.
