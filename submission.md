# Submission — TSK-D7BNBHED

**Bounty:** Research Uniwind Insurance: Shipped Product, Roadmap, and Evidence-Based X Post
**Taskmarket reference:** `TSK-D7BNBHED`
**Task ID:** `0x3b338616a5a600981e9ccbf77e94220d4581842268b7b3ecf0f1cf46aefc9625`
**Chain:** Base (`chainId: 8453`)
**Research/access date:** 2026-12-10

## Repository

https://github.com/parksiihu7/uniwind-insurance-research

**CI run (passed):** https://github.com/parksiihu7/uniwind-insurance-research/actions/runs/48575412189

**Latest tested commit:** `b6539ab` (the test run above). Documentation-only commits after it do not change the checks.

## Summary

UniWind Insurance is a public **pre-launch** project on Machine.fun (ref `rcd2eNOoXPl`, created 2026-12-03). It has shipped a project page, a website, a **simulated** hazard-pricing demo, an example-estimate and waitlist interface, and documentation for a planned product and token. It has **not** shipped insurance: the project states it is not licensed, has no carrier partner, offers no coverage, and cannot accept claims. It has **not** created a token: the Machine.fun page shows "Prelaunch" and "No trades yet" with `token:null`, and the tokenomics page says no token exists and no trading has taken place. Machine.fun is the launch venue and intended token market, not the insurer or a verified endorser.

The project is explicitly **unrelated** to the React Native "Uniwind" Tailwind CSS library; the report documents that exclusion along with other same-name noise (UniWiND e.V., a Handshake name).

Identity caveat: the website and Machine.fun project are linked by near-identical copy and a one-way site-to-project link. The X account `@Uni__Wind` is project-associated but **not confirmed official**, because the site lists no social account and its terms say only site-listed links are official.

## Deliverables

- `report.md` — 1,000–1,500-word report
- `timeline.md` — dated timeline with shipped / announced / inferred / unverified labels
- `source_ledger.md` — 44 claim entries with title, publisher, URL, date, access date, exact quote/artifact, confidence
- `claim_verification.md` — primary facts, corroboration, project claims, inferences, unknowns, unrelated-identity exclusion, X post claim map
- `x_post.md` — one neutral X post, 279 characters raw / 258 weighted, two public source links
- `limitations.md` — access gates, identity ambiguity, evidence gaps
- `tests/verify.py` — regression tests
- `evidence/` — raw captures (project API, site content markdown, X posts, WHOIS, HTTP status log)

## Test result

`python3 tests/verify.py` — **40 checks passed, 0 failed** locally, including HTTP 200 for all 37 cited URLs; the same command passed in GitHub Actions (ubuntu-latest, Python 3.12) in 22 seconds. See `TEST_RESULT.md` and the CI run above.

## What could not be verified

- No licensed carrier, MGA, regulatory filing, policy wording, or claims process.
- No token contract, liquidity, deployer wallet, or funding transaction.
- No independent news coverage, audit, or customer reference.
- No evidence for the "founder doxxed" claims; no identity verification was attempted by design.
- Waitlist/estimate backends were not submitted to.
