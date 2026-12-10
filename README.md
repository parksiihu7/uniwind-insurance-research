# UniWind Insurance research package

Independent, source-backed research on **UniWind Insurance**, a pre-launch robot-insurance project listed on **Machine.fun** (project ref `rcd2eNOoXPl`).

Prepared for Taskmarket bounty **TSK-D7BNBHED**. Research and access date: **2026-12-10**.

## What this package establishes

- UniWind Insurance is a public pre-launch project on Machine.fun, created 3 December 2026.
- It has shipped a project page, a website, a **simulated** hazard-pricing demo, an example-estimate and waitlist interface, and documentation for a planned product and token.
- It has **not** shipped insurance (not licensed, no carrier partner, no coverage, no claims) and has **not** created a token (no contract, no trades).
- Machine.fun is the launch venue and intended token market, not the insurer or a verified endorser.
- The project is **unrelated** to the React Native "Uniwind" Tailwind CSS library; related same-name noise is documented and excluded.

## Files

| File | Contents |
|---|---|
| `report.md` | 1,000–1,500-word research report |
| `timeline.md` | Dated shipped/announced/inferred/unverified timeline |
| `source_ledger.md` | Claim-by-claim source ledger with quotes, URLs, dates, confidence |
| `claim_verification.md` | Primary facts, corroboration, project claims, inferences, unknowns, exclusion note, X post mapping |
| `x_post.md` | One standalone neutral X post (≤280 characters, no placeholders) |
| `limitations.md` | Access limits, identity ambiguity, missing evidence |
| `submission.md` | Submission bundle summary for Taskmarket |
| `tests/verify.py` | Regression checks required by the brief |
| `evidence/` | Raw captures: project API JSON, site content, X posts, WHOIS, HTTP status log |

## Run the checks

```bash
python3 tests/verify.py
```

Checks include: required files, report word count, claim-to-ledger mapping, timeline date/status labels, unrelated-identity exclusion, X character count and URL containment, unsupported-claim scan, access dates, and HTTP 200 for every cited URL.

Offline debugging (skips HTTP only):

```bash
python3 tests/verify.py --offline
```

## Sources

All sources are public. Key starting points:

- Machine.fun project: https://machine.fun/project/rcd2eNOoXPl
- Project website: https://uniwindinsurance.com/
- Machine.fun docs: https://docs.machine.fun/projects/ · https://docs.machine.fun/launching/
- Unrelated library: https://github.com/uni-stack/uniwind

No account, wallet, trade, or publication action was taken. No personal information was sought.
