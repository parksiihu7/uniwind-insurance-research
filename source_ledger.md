# Source and claim ledger

Every material claim in `report.md`, `timeline.md`, and the X post maps to an entry below. Access date for every entry is **2026-12-10**. Categories: **primary artifact**, **registry/on-chain fact**, **platform fact**, **project claim**, **third-party claim**, **inference**, **exclusion**.

## C01 — Machine.fun project page exists with this name and creation time
- **Claim:** The public project "UniWind Insurance" exists at Machine.fun ref `rcd2eNOoXPl`, described as "UniWind Insurance protects the robots that power modern life.", created `2026-12-03T00:00:08.023Z`, visibility public, locked false.
- **Category:** Primary artifact
- **Source:** UniWind Insurance project page / public project API
- **Publisher:** Machine.fun
- **URL:** https://machine.fun/project/rcd2eNOoXPl · https://api.machine.fun/v1/projects/rcd2eNOoXPl
- **Publication date:** n/a (live page); artifact creation timestamp `2026-12-03T00:00:08.023Z`
- **Access date:** 2026-12-10
- **Artifact/quote:** `{"ref":"rcd2eNOoXPl","name":"UniWind Insurance","description":"UniWind Insurance protects the robots that power modern life.","visibility":"public","locked":false,"createdAt":"2026-12-03T00:00:08.023Z"}`
- **Confidence:** High — server-rendered page and API agree.

## C02 — Project is in pre-launch state with no trades
- **Claim:** The page displays the status badge "Prelaunch" and the chart area displays "No trades yet".
- **Category:** Primary artifact
- **Source:** UniWind Insurance project page
- **Publisher:** Machine.fun
- **URL:** https://machine.fun/project/rcd2eNOoXPl
- **Publication date:** n/a (state observed 2026-12-10)
- **Access date:** 2026-12-10
- **Artifact/quote:** `<span ...>Prelaunch</span>`; `<span ...>No trades yet</span>`
- **Confidence:** High.

## C03 — Public owner member and displayed founder wallet
- **Claim:** The page data lists one member with handle `mark_steinberg`, role `owner`, joined `2026-12-03T00:00:08.023Z`, display name null; the founder record shows the same handle and wallet `7WWWZfbpvVMEYa1aZy36cocbaw29YuW5Up4g4W1BmSoe`.
- **Category:** Primary artifact
- **Source:** UniWind Insurance project page (embedded page data)
- **Publisher:** Machine.fun
- **URL:** https://machine.fun/project/rcd2eNOoXPl
- **Publication date:** n/a; member joined `2026-12-03T00:00:08.023Z`
- **Access date:** 2026-12-10
- **Artifact/quote:** `members:[{account:"5b17fe3b-55d9-4caa-bcd6-9d1b58b42e1b",handle:"mark_steinberg",display:null,...,role:"owner",joinedAt:"2026-12-03T00:00:08.023Z"}],...,founder:{name:null,...,handle:"mark_steinberg",wallet:"7WWWZfbpvVMEYa1aZy36cocbaw29YuW5Up4g4W1BmSoe",...}`
- **Confidence:** High for what the page displays; the handle is not a verified real name.

## C04 — Token, market, machine, simulation and links are all absent
- **Claim:** The project's page data sets `machine:false`, `simulation:false`, `bridged:false`, `token:null`, `market:null`, and its `links` object is empty.
- **Category:** Primary artifact
- **Source:** UniWind Insurance project page (embedded page data)
- **Publisher:** Machine.fun
- **URL:** https://machine.fun/project/rcd2eNOoXPl
- **Publication date:** n/a (observed 2026-12-10)
- **Access date:** 2026-12-10
- **Artifact/quote:** `machine:false,simulation:false,bridged:false,token:null,market:null`; `links:{}`
- **Confidence:** High.

## C05 — Project readme describes an operating-sounding insurance product
- **Claim:** The readme says "UniWind Robot Insurance covers robot owners and operators, from household units to commercial fleets", describes hazard-based pricing and usage tracking, and lists target customers.
- **Category:** Project claim
- **Source:** Project readme
- **Publisher:** Machine.fun project page / UniWind
- **URL:** https://api.machine.fun/v1/projects/rcd2eNOoXPl
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `UniWind Robot Insurance covers robot owners and operators, from household units to commercial fleets. ... Hazard-based pricing ... Usage tracking ... Goal: Give robot owners clear, affordable protection.`
- **Confidence:** High that this is the readme text; low as evidence that a product exists.

## C06 — Domain registration date
- **Claim:** `uniwindinsurance.com` was created `2026-12-03T17:03:30Z`, registrar IONOS SE, expiry `2027-12-03`.
- **Category:** Registry fact
- **Source:** Verisign registry WHOIS for .com (queried over port 43), corroborated by public lookup
- **Publisher:** Verisign / IONOS SE
- **URL:** https://lookup.icann.org/en/lookup?q=uniwindinsurance.com
- **Publication date:** 2026-12-03 (registration)
- **Access date:** 2026-12-10
- **Artifact/quote:** `Creation Date: 2026-12-03T17:03:30Z` · `Registrar: IONOS SE` · `Registry Expiry Date: 2027-12-03T17:03:30Z` (full response saved at `evidence/whois_uniwindinsurance.txt`)
- **Confidence:** High.

## C07 — Website is live and states the product thesis
- **Claim:** `uniwindinsurance.com` publishes "UniWind Insurance is built to protect the robots that power modern life." and "Hazard-based robot insurance, designed around how often a robot works in hazardous zones."
- **Category:** Primary artifact
- **Source:** UniWind Insurance home page
- **Publisher:** uniwindinsurance.com (operator unnamed on site)
- **URL:** https://uniwindinsurance.com/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `UniWind Insurance is built to protect the robots that power modern life.` / `Hazard-based robot insurance, designed around how often a robot works in hazardous zones.`
- **Confidence:** High that the page says this; the operator is not identified.

## C08 — Demo is simulated, not live telemetry
- **Claim:** The demo replays "a real Unitree G1 walking route" on a "simulated site plan", labels output "SIMULATED · EXAMPLE DATA", and says rates adjust at renewal, not minute to minute.
- **Category:** Primary artifact
- **Source:** Live demo page
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/demo/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `A real Unitree G1 walking route, replayed on a simulated site plan.` · `SIMULATED · EXAMPLE DATA` · `Rates adjust at renewal, not minute to minute.`
- **Confidence:** High.

## C09 — Planned coverage: physical damage and third-party liability
- **Claim:** The site lists "Physical Damage" and "Third-Party Liability" under "What we plan to cover first."
- **Category:** Project claim
- **Source:** Home page, coverage section
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/#coverage
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `What we plan to cover first.` table rows `Physical Damage` — `Accidental damage, fire, or theft of the robot itself.` and `Third-Party Liability` — `If your robot injures someone or damages their property.`
- **Confidence:** High as a statement of intent; no coverage exists.

## C10 — Other coverage lines are explicitly not offered
- **Claim:** Product Liability, Cyber & Remote Takeover, Software/Autonomy Error, Downtime, and Recall Expense are listed under "Coverage we're exploring (not offered)."
- **Category:** Project claim
- **Source:** Home page
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/#coverage
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Coverage we're exploring (not offered)`
- **Confidence:** High.

## C11 — Claims and carrier partner are future plans
- **Claim:** The site says claims are "planned" with robotics specialists "once a licensed carrier partner is in place"; no partner is named and claims cannot be filed.
- **Category:** Project claim
- **Source:** Home page; docs
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/docs.md
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Planned: claims handled by robotics specialists. That's our aim once a licensed carrier partner is in place.` / `Claims cannot be filed today.`
- **Confidence:** High that this is the project's position.

## C12 — Trading closed, contract address not published
- **Claim:** Site footer/state says "Trading not open yet" and "Contract address: coming at launch."
- **Category:** Primary artifact
- **Source:** Site-wide token block
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/tokenomics/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Trading not open yet` · `Contract address: coming at launch`
- **Confidence:** High.

## C13 — Rating model is illustrative with no loss history
- **Claim:** The docs state all rates are illustrative and "have no loss history behind them", to be recalibrated once real claims data exists; unverified telemetry is priced at the highest hazard rate.
- **Category:** Project claim
- **Source:** Docs
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/docs.md
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `All rates are illustrative and have no loss history behind them. The model will be recalibrated once real claims data is available.` / `Robots without shared telemetry, or with significant gaps in their logs, are priced at the highest hazard rate for their class.`
- **Confidence:** High.

## C14 — Tokenomics page: no token created, no trading, last updated 7 Dec 2026
- **Claim:** The tokenomics page was last updated 7 December 2026 and states: "Prelaunch. No token has been created and no trading has taken place."
- **Category:** Project claim
- **Source:** Tokenomics page content
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/tokenomics.md
- **Publication date:** 2026-12-07
- **Access date:** 2026-12-10
- **Artifact/quote:** `**Last updated:** 7 December 2026` / `**Status:** Prelaunch. No token has been created and no trading has taken place.`
- **Confidence:** High; corroborated by the Machine.fun page's `token:null` (C04).

## C15 — Planned supply and split
- **Claim:** Total supply is stated as up to 1,000,000,000, with 75% on the bonding curve and 25% to the Raydium pool at graduation.
- **Category:** Project claim
- **Source:** Tokenomics page
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/tokenomics.md
- **Publication date:** 2026-12-07
- **Access date:** 2026-12-10
- **Artifact/quote:** `Total supply: up to 1,000,000,000 (final figure set at token creation). 75% on the bonding curve, 25% to the Raydium pool at graduation.`
- **Confidence:** High as a stated plan; final figure is not fixed.

## C16 — Disclosed initial buy and no private sale
- **Claim:** The project commits to one team buy of 2,000 USDC on the curve (roughly 45% of supply at then-current prices), and to no presale, private round, whitelist, bundles, or companion wallets.
- **Category:** Project claim
- **Source:** Tokenomics page
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/tokenomics.md
- **Publication date:** 2026-12-07
- **Access date:** 2026-12-10
- **Artifact/quote:** `One Team buy of 2,000 USDC on the bonding curve before graduation, from the public deployer wallet. At current prices that is roughly 45% of supply` / `No presale, no private round, no whitelist, no bundles, and no companion wallets.`
- **Confidence:** High as a stated commitment; unexecuted and unenforceable beyond platform rules.

## C17 — Launch commitments on lock-up and creator fees
- **Claim:** The project says the team position goes on a public Ignition sell schedule and/or a third-party locker with a long cliff, and that creator-fee spending will be published from a public wallet; the page distinguishes platform-enforced items from UniWind pledges.
- **Category:** Project claim
- **Source:** Tokenomics page
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/tokenomics.md
- **Publication date:** 2026-12-07
- **Access date:** 2026-12-10
- **Artifact/quote:** `The whole team position goes on a public Ignition sell schedule, and/or a linked third-party locker with a long cliff.` / `Claimed creator fees go to one public, Solscan-visible wallet ... with a public spending log` / `(platform-enforced)` vs `(UniWind pledge)`
- **Confidence:** High as stated commitments; no lock or wallet exists yet.

## C18 — Token is explicitly not insurance
- **Claim:** The project states the token is not insurance, gives no right to coverage or claims payouts, and carries no promise of returns; creator fees never fund premiums or claims.
- **Category:** Project claim
- **Source:** Tokenomics page; docs
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/tokenomics.md
- **Publication date:** 2026-12-07
- **Access date:** 2026-12-10
- **Artifact/quote:** `The UniWind token is not insurance. It does not entitle holders to coverage, claims payouts, or any return.` / `They will never fund premiums, a claims reserve, or claim payouts.`
- **Confidence:** High that this is the project's stated position.

## C19 — Roadmap Phase 0 is current and lists artifacts
- **Claim:** "Phase 0: Prelaunch (now)" lists the Machine.fun project page, hazard pricing demo, example estimates, and waitlist.
- **Category:** Project claim
- **Source:** Roadmap page content
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/roadmap.md
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `**Phase 0: Prelaunch (now).** machine.fun project page, hazard pricing demo, example estimates, waitlist.`
- **Confidence:** High; each listed artifact is reachable.

## C20 — Roadmap Phases 1–4 and after-launch proposals
- **Claim:** The roadmap lists Phase 1 MVP, Phase 2 partner search, Phase 3 pilot with warehouse/logistics fleets, Phase 4 coverage subject to licensing, plus proposed after-launch steps; a footnote calls it "a plan, not a commitment."
- **Category:** Project claim
- **Source:** Roadmap page content
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/roadmap.md
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `**Phase 2: Partner search.** Look for a licensed carrier or MGA partner ...` / `**Phase 4: Coverage.** Physical Damage and Third-Party Liability, subject to licensing.` / `Footnote: The roadmap is a plan, not a commitment. Phases depend on partners and regulation.`
- **Confidence:** High as a plan; timing and delivery unverified.

## C21 — FAQ: no coverage today; official links to be posted at launch
- **Claim:** The FAQ says coverage cannot be bought today, the token does not insure a robot, tracking is opt-in, and "Official X and Telegram links will be posted on this site at launch."
- **Category:** Project claim
- **Source:** FAQ page content
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/faq.md
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Can I buy coverage today? No. UniWind is not a licensed insurance product yet` / `Where do I follow updates? ... Official X and Telegram links will be posted on this site at launch.`
- **Confidence:** High.

## C22 — Terms are a draft; explicit no-coverage and not-licensed language
- **Claim:** The terms page is marked "Draft. These terms are pending legal review and are not final", and states "UniWind is not a licensed insurance product yet. Not an offer of coverage."
- **Category:** Primary artifact
- **Source:** Terms page content
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/terms.md
- **Publication date:** n/a (draft)
- **Access date:** 2026-12-10
- **Artifact/quote:** `**Draft.** These terms are pending legal review and are not final.` / `UniWind is not a licensed insurance product yet. Not an offer of coverage.`
- **Confidence:** High.

## C23 — X account exists and its earliest observed post
- **Claim:** The X account `@Uni__Wind` has display name "UniWind" (X oEmbed `author_name`), and its earliest post found in search is dated 2026-12-04T00:20:22Z ("Who's going to cover that?").
- **Category:** Primary artifact
- **Source:** X post and X oEmbed endpoint
- **Publisher:** X / @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2128645552040743378 · https://publish.twitter.com/oembed?url=https://x.com/Uni__Wind/status/2129977032314327492
- **Publication date:** 2026-12-04T00:20:22Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `{"author_name":"UniWind","author_url":"https://x.com/Uni__Wind"}`; post text `Who’s going to cover that?`
- **Confidence:** High for the post and display name; account creation date is not observable, so earlier posts may exist.

## C24 — Post announcing a Machine.fun launch
- **Claim:** On 2026-12-05T22:58:28Z the account posted "We will be launching on @machinedotfun."
- **Category:** Project claim
- **Source:** X post
- **Publisher:** @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2129349715468632111
- **Publication date:** 2026-12-05T22:58:28Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `We will be launching on @machinedotfun.`
- **Confidence:** High that the post exists; no date or terms.

## C25 — Identity disambiguation post
- **Claim:** On 2026-12-07T16:31:12Z the account posted the project link with the line "The only uniwind".
- **Category:** Project claim
- **Source:** X post
- **Publisher:** @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2129977032314327492
- **Publication date:** 2026-12-07T16:31:12Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `https://machine.fun/project/rcd2eNOoXPl` / `The only uniwind`
- **Confidence:** High that the post exists; the account's official status is separate (see C45).

## C26 — Site redesign and live demo announced
- **Claim:** On 2026-12-08T03:25:35Z the account announced a redesigned site with a live hazard demo and no coverage offered.
- **Category:** Project claim
- **Source:** X post
- **Publisher:** @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2130141715876999211
- **Publication date:** 2026-12-08T03:25:35Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `Our new look is live ... the live hazard demo shows a robot's projected premium shift as it moves through hazard zones ... Prelaunch on https://machine.fun no coverage offered yet.`
- **Confidence:** High that the post exists; demo itself verified at C08.

## C27 — Planned real-world tests via Sextus Sensus RaaS
- **Claim:** On 2026-12-08T13:51:11Z the account said it would "leverage @Sextus_Sensus RaaS to run real live tests out side of the sim."
- **Category:** Project claim
- **Source:** X post
- **Publisher:** @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2130299153259331972
- **Publication date:** 2026-12-08T13:51:11Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `Going to leverage @Sextus_Sensus RaaS to run real live tests out side of the sim!`
- **Confidence:** High that the post exists; no test evidence published.

## C28 — Launch timing statement
- **Claim:** On 2026-12-09T17:03:03Z the account said it was "hopefully aiming for next week" and "not rushing the launch."
- **Category:** Project claim
- **Source:** X post
- **Publisher:** @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2130709825398984907
- **Publication date:** 2026-12-09T17:03:03Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `We’re hopefully aiming for next week not rushing the launch until then we keep building.`
- **Confidence:** High that the post exists; explicitly uncertain.

## C29 — Doxxing claims without evidence
- **Claim:** On 2026-12-09 the account posted that it had contacted Machine.fun in Telegram about a doxxing process, that "One of the founders is doxxed!", and that the other would dox himself later that day; no name, document, or verifiable link was included.
- **Category:** Unverified
- **Source:** X posts
- **Publisher:** @Uni__Wind
- **URL:** https://x.com/Uni__Wind/status/2130715739208266225 · https://x.com/Uni__Wind/status/2130721276226351124 · https://x.com/Uni__Wind/status/2130723950099653118
- **Publication date:** 2026-12-09T17:26–17:59Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `We just reached out to machine fun in telegram doxing process will come soon!` / `One of the founders is doxxed!` / `One founder doxxed the other one will doxx him self later today!`
- **Confidence:** Low — claims only; no identity evidence, and the account's official status is unconfirmed.

## C30 — Third-party post about the project
- **Claim:** On 2026-12-09T20:20:36Z an account `@Moddtcclure` posted that "my buddy at @uniwindinsurance" is building robot insurance and that Machine.fun requires founders to be doxxed, transparent, and shipping.
- **Category:** Third-party claim
- **Source:** X post
- **Publisher:** @Moddtcclure
- **URL:** https://x.com/Moddtcclure/status/2130759538584527018
- **Publication date:** 2026-12-09T20:20:36Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `Excited to see what my buddy at @uniwindinsurance is building. ... You have to be doxxed, you have to keep shipping updates, and you have to be fully transparent.`
- **Confidence:** Low — one person's statement; tags a different handle; no primary support for the doxxing requirement.

## C31 — Machine.fun's definition of a public pre-launch project
- **Claim:** Machine.fun defines "Pre-launch project (public)" as public and discoverable but with no token launched.
- **Category:** Platform fact
- **Source:** Machine.fun docs, Projects
- **Publisher:** Machine.fun
- **URL:** https://docs.machine.fun/projects/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Pre-launch project (public) — Public and discoverable on Explore, but no token has been launched`
- **Confidence:** High.

## C32 — Machine.fun does not vet projects or tokens
- **Claim:** Machine.fun's Terms state that the service is permissionless and does not review, vet, approve, rank, or curate tokens, projects, or creators; tokens are created by users.
- **Category:** Platform fact
- **Source:** Terms of Use
- **Publisher:** Machine.fun
- **URL:** https://machine.fun/terms
- **Publication date:** 2026-09-30 (last updated, version 1.0)
- **Access date:** 2026-12-10
- **Artifact/quote:** `We do not review, vet, approve, rank or curate tokens, projects or creators, and no display of a token on the Services is an endorsement of it.` / `TOKENS ARE CREATED BY USERS, NOT BY US`
- **Confidence:** High.

## C33 — Verification badges mean control, not delivery
- **Claim:** Machine.fun offers identity verification but states that verification establishes control and existence, not competence, good intentions, or delivery.
- **Category:** Platform fact
- **Source:** Machine.fun docs, Verification
- **Publisher:** Machine.fun
- **URL:** https://docs.machine.fun/verification/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Verification establishes control and existence. It does not establish competence, good intentions or that a project will deliver.` / `Some situations call for verified identity, which runs through a dedicated provider`
- **Confidence:** High.

## C34 — Machine.fun launch mechanics and fees
- **Claim:** Machine.fun launches tokens on Solana/Raydium LaunchLab with a 1.5% trading fee, 75% of supply on the bonding curve, and 25% migrating to a Raydium pool at graduation.
- **Category:** Platform fact
- **Source:** Machine.fun docs, Launching a token
- **Publisher:** Machine.fun
- **URL:** https://docs.machine.fun/launching/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Launching creates a token on Solana and a Raydium market tied to your project.` / `75% of the total token supply is allocated to the bonding curve.` / `At graduation, the remaining 25% of the token supply and the curve’s 100 SOL worth of quote assets are added to the Raydium liquidity pool.` / `Every trade pays a total fee of 1.5%.`
- **Confidence:** High.

## C35 — Machine.fun is a launchpad for physical machines
- **Claim:** Machine.fun describes itself as a launchpad for physical machines and the infrastructure around them.
- **Category:** Platform fact
- **Source:** Machine.fun FAQ / About
- **Publisher:** Machine.fun
- **URL:** https://docs.machine.fun/faq/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Machine.fun is a launchpad for physical machines and the infrastructure around them.`
- **Confidence:** High.

## C36 — Displayed founder wallet is empty
- **Claim:** The publicly displayed founder wallet `7WWWZfbpvVMEYa1aZy36cocbaw29YuW5Up4g4W1BmSoe` held 0 SOL and had no signatures at access time, per Solana mainnet RPC.
- **Category:** On-chain fact
- **Source:** Solana mainnet RPC `getBalance` and `getSignaturesForAddress`; public explorer page
- **Publisher:** Solana / solana.fm
- **URL:** https://solana.fm/address/7WWWZfbpvVMEYa1aZy36cocbaw29YuW5Up4g4W1BmSoe
- **Publication date:** n/a (observed 2026-12-10)
- **Access date:** 2026-12-10
- **Artifact/quote:** `{"jsonrpc":"2.0","result":{"context":{...},"value":0},"id":1}` and `{"jsonrpc":"2.0","result":[],"id":1}`
- **Confidence:** High for the RPC response; the address is a display item and not confirmed as the future deployer (see C14).

## C37 — Unrelated React Native library repository
- **Claim:** `uni-stack/uniwind` is a Tailwind CSS bindings library for React Native, created 2025-07-29, MIT licensed, with its own docs at `docs.uniwind.dev`; it is not an insurance project.
- **Category:** Exclusion
- **Source:** GitHub repository
- **Publisher:** uni-stack
- **URL:** https://github.com/uni-stack/uniwind
- **Publication date:** 2025-07-29 (repository created)
- **Access date:** 2026-12-10
- **Artifact/quote:** `From the creators of Unistyles: The fastest Tailwind bindings for React Native` / `Created: 2025-07-29T08:10:42Z`
- **Confidence:** High.

## C38 — Unrelated library documentation
- **Claim:** The Uniwind library documentation describes "the fastest Tailwind CSS library for React Native", with no insurance, robot, or Machine.fun content.
- **Category:** Exclusion
- **Source:** Uniwind docs
- **Publisher:** Codemask / Uniwind
- **URL:** https://docs.uniwind.dev/
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `Uniwind is the fastest Tailwind CSS library for React Native: 2x faster than NativeWind, full Tailwind v4 support`
- **Confidence:** High.

## C39 — Maintainer posts concern the styling library
- **Claim:** The library maintainer's posts concern Uniwind Pro styling releases, not robot insurance.
- **Category:** Exclusion
- **Source:** X post
- **Publisher:** @jpudysz
- **URL:** https://x.com/jpudysz/status/2129913783006974409
- **Publication date:** 2026-12-07T12:19:52Z
- **Access date:** 2026-12-10
- **Artifact/quote:** `Uniwind Pro 1.10.2 is out! ... Free demo now on Expo 58 / RN 0.88`
- **Confidence:** High.

## C40 — German UniWiND network is unrelated
- **Claim:** `uniwind.org` is the German network for doctoral candidates and postdocs (UniWiND e.V.), unrelated to robot insurance.
- **Category:** Exclusion
- **Source:** UniWiND about page
- **Publisher:** UniWiND e.V.
- **URL:** https://www.uniwind.org/about-us
- **Publication date:** n/a
- **Access date:** 2026-12-10
- **Artifact/quote:** `UniWiND e.V. is committed to improving conditions and support services for doctoral candidates and postdocs`
- **Confidence:** High.

## C41 — Handshake name "uniwind" is unrelated
- **Claim:** A Handshake blockchain name `uniwind` exists in an address's name history, unrelated to the insurance project.
- **Category:** Exclusion
- **Source:** Shakeshift Handshake explorer
- **Publisher:** Shakeshift
- **URL:** https://shakeshift.com/address/hs1q0xvcx9quay7ksssaxcl3cgjzu23kp4jn92kahn
- **Publication date:** n/a (transactions 2023-04)
- **Access date:** 2026-12-10
- **Artifact/quote:** `FINALIZE uniwind 0.00 HNS` / `REVEAL uniwind 0.00 HNS`
- **Confidence:** High that the name exists; irrelevant to the subject.

## C42 — Site config confirms no social links and closed trading
- **Claim:** The site's runtime configuration sets `x:null`, `telegram:null`, `ca:null`, and `tradingOpen:false`.
- **Category:** Primary artifact
- **Source:** Site shell JavaScript
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/shell.js
- **Publication date:** n/a (live file)
- **Access date:** 2026-12-10
- **Artifact/quote:** `x:null, telegram:null, ca:null, tradingOpen:false, disclaimer:C.DISCLAIMER`
- **Confidence:** High.

## C44 — Cited primary URLs returned HTTP 200
- **Claim:** Every primary page cited in this ledger returned HTTP 200 on 2026-12-10 when fetched with a browser user agent (Machine.fun project page and API, website pages, content markdown, docs, GitHub repo, X posts).
- **Category:** Primary artifact (verification record)
- **Source:** HTTP status log produced during research
- **Publisher:** n/a (researcher artifact)
- **URL:** https://uniwindinsurance.com/
- **Publication date:** 2026-12-10
- **Access date:** 2026-12-10
- **Artifact/quote:** `200 https://machine.fun/project/rcd2eNOoXPl` / `200 https://uniwindinsurance.com/tokenomics/` / `200 https://docs.machine.fun/launching/` (full log at `evidence/http_status.txt`)
- **Confidence:** High.

## C45 — The site itself says only its listed links are official
- **Claim:** The site's terms state that only links listed on the site are official and that official social accounts and the contract address will be listed at launch; the site currently lists no social account.
- **Category:** Primary artifact
- **Source:** Terms page content
- **Publisher:** uniwindinsurance.com
- **URL:** https://uniwindinsurance.com/content/terms.md
- **Publication date:** n/a (draft)
- **Access date:** 2026-12-10
- **Artifact/quote:** `**Official links.** Only links listed on this site are official. Official social accounts and the contract address will be listed here at launch.`
- **Confidence:** High that the site says this; this is why the X account is labelled inferred rather than official.
