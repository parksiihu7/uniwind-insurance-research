# Claim verification

This note separates what is directly observable from what the project asserts, what was inferred, and what remains unknown. Ledger IDs refer to `source_ledger.md`.

## A. Primary-source facts (observable artifacts)

| ID | Fact | Evidence |
|---|---|---|
| P1 | A public Machine.fun project named "UniWind Insurance" exists at ref `rcd2eNOoXPl`, created 2026-12-03T00:00:08Z | [C01] |
| P2 | The project is in "Prelaunch" state with "No trades yet" | [C02] |
| P3 | Project data has `token:null`, `market:null`, `machine:false`, `simulation:false`, `bridged:false`, and empty `links` | [C04] |
| P4 | One owner member is listed: handle `mark_steinberg`, display name null, joined 2026-12-03 | [C03] |
| P5 | The displayed founder wallet held 0 SOL and had no signatures | [C36] |
| P6 | `uniwindinsurance.com` was registered on 2026-12-03T17:03:30Z | [C06] |
| P7 | The website is live with the same product thesis and links to the Machine.fun project | [C07][C25] |
| P8 | The demo is explicitly simulated ("SIMULATED · EXAMPLE DATA") and replays a route on a simulated site plan | [C08] |
| P9 | The site shows "Trading not open yet" and "Contract address: coming at launch" | [C12] |
| P10 | The tokenomics page is dated 7 December 2026 and says no token has been created and no trading has taken place | [C14] |
| P11 | The site's own terms are a draft and state UniWind is not a licensed insurance product | [C22] |
| P12 | The site's terms say only links listed on the site are official, and none is listed | [C45] |
| P13 | The site config sets `x:null`, `telegram:null`, `ca:null`, `tradingOpen:false` | [C42] |
| P14 | An X account `@Uni__Wind` exists with display name "UniWind"; the earliest post found is 2026-12-04T00:20:22Z | [C23] |
| P15 | All cited primary URLs returned HTTP 200 on 2026-12-10 | [C44] |

## B. Independently corroborated

- **No token / no trading** is supported by two independent surfaces: the Machine.fun project state (`token:null`, "Prelaunch", "No trades yet") and the project's own tokenomics page ("No token has been created and no trading has taken place") [C02][C04][C14].
- **Domain and website** are linked by the registry creation record, the live site, and the site's content files [C06][C07][C44].
- **Project site ↔ Machine.fun project** is corroborated by the site's direct link, the project's own tokenomics link back to the project page, and near-identical readme/home copy [C05][C07][C14][C25]. The link is one-directional on the Machine.fun side (empty `links`) [C04].
- **Demo is simulated** is corroborated by the demo page label and the site's terms ("The hazard demo uses simulated data") [C08][C22].

## C. Project claims (attributed, not independently verified)

- Hazard-based pricing is the intended mechanism, with opted-in telemetry and conservative pricing for unverified logs [C05][C13].
- Physical Damage and Third-Party Liability are planned first; other lines are "exploring (not offered)" [C09][C10].
- Claims would be handled by robotics specialists once a licensed carrier or MGA is in place; none is named [C11].
- Roadmap phases and after-launch steps are plans, explicitly "not a commitment" [C19][C20].
- Token plans: up to 1,000,000,000 supply; 75/25 curve/pool split; one 2,000 USDC team buy (~45%); no presale/whitelist/bundles; Ignition/locker and creator-fee transparency commitments [C14][C15][C16][C17].
- The token is not insurance and confers no coverage, claims, or returns [C18].
- Launch is "hopefully aiming for next week" as of 9 December, with no date [C24][C28].
- Real-world tests are planned via Sextus Sensus RaaS [C27].
- Founder doxxing is claimed but no evidence is published [C29].

## D. Inferences

- **The website belongs to the Machine.fun project.** Basis: the site links the exact project, the tokenomics page uses it as the project page, the copy matches the project readme closely, and both appeared on 2026-12-03 [C01][C05][C06][C07][C14][C25]. This is an inference, not a platform-verified link; the project page links nowhere [C04].
- **`@Uni__Wind` is project-associated but not proven official.** Basis: the account repeatedly posts the site and project links and uses the same name [C23][C25][C26]. Counter-evidence: the site lists no X link and says only site-listed links are official [C45]; the site config has `x:null` [C42]; a third party tags a different handle, `@uniwindinsurance` [C30]. The safest label is "inferred, unverified."
- **"Machine.fun relationship" means launch venue, not insurer.** Basis: the project sits in the platform's public pre-launch state; Machine.fun says it does not vet or endorse projects and that tokens are user-created [C31][C32][C33]. Nothing shows Machine.fun underwriting or building the product.
- **The displayed founder wallet is not shown to be the future deployer.** Basis: the tokenomics page says the deployer wallet will be named before launch, while the page currently displays a different, empty wallet [C03][C14][C36].

## E. Unverified, contradicted, or unsupported

| Claim | Status | Why |
|---|---|---|
| "UniWind Robot Insurance covers robot owners and operators" (readme present tense) | **Contradicted as an operating product** | The site and terms say it is not licensed, offers no coverage, and cannot accept claims [C05][C11][C22] |
| One founder is "doxxed" and the other would dox himself | **Unverified** | No name, document, or verifiable link in the accessible posts; the account's official status is itself unconfirmed [C29][C45] |
| Machine.fun requires founders to be doxxed | **Unverified third-party claim** | One third-party post says so; the platform docs describe optional identity verification, not a doxxing requirement [C30][C33] |
| Real live robot tests have begun | **Unverified** | Only an intention to use RaaS was posted; no test data or deployment evidence [C27] |
| Token launch "next week" | **Unverified / not a date** | Attributed as "hopefully", no contract, ticker, or deployer wallet [C28] |
| Any token, funding, partnership, or insurance capacity exists | **Unsupported** | `token:null`, no trades, no partner named, no contract address [C04][C11][C12][C14] |
| Waitlist or estimate backend works | **Untested** | Forms exist in markup; no submission was made [C08] |

## F. Unrelated "Uniwind" projects — exclusion note

The following are **not** the subject and were excluded from all facts, dates, and claims:

1. **Uniwind / Uniwind Pro** — a Tailwind CSS bindings library for React Native by `uni-stack`, created 2025-07-29, documented at `docs.uniwind.dev`, maintained by Jacek Pudysz / Codemask [C37][C38]. The task's references to `uni-stack/uniwind` discussions and the Expo skills issue concern this library, not insurance. Its maintainer's posts are about styling releases [C39].
2. **UniWiND e.V.** — a German network for doctoral candidates and postdocs [C40].
3. **Handshake name "uniwind"** — a blockchain name record, unrelated [C41].

The subject project itself asserts the distinction: a 7 December post linking its Machine.fun page says "The only uniwind" [C25]. No facts from the React Native library — its stars, downloads, releases, or team — were used as evidence about the insurance project.

## G. X post claim map

The post in `x_post.md` makes only the following claims, each mapped to ledger entries:

| Post clause | Ledger |
|---|---|
| "UniWind Insurance is prelaunch on Machine.fun" | [C01][C02][C31] |
| "a site" | [C06][C07] |
| "a simulated hazard demo" | [C08] |
| "a waitlist" | [C08][C19] |
| "No coverage" | [C11][C22] |
| "no token" | [C04][C14] |
| "no trades" | [C02][C14] |
| "Machine.fun is the venue, not the insurer" | [C32][C33][C35] |
| "Not the React Native Uniwind library" | [C25][C37][C38] |
| Both URLs | [C07][C01] |

The post contains no placeholders, no price prediction, no investment recommendation, no forward-looking date, and no allegation.
