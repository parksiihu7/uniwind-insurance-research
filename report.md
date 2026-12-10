# UniWind Insurance on Machine.fun: Shipped Product, Roadmap, and Evidence Gaps

**Research date:** 10 December 2026 (all sources accessed 2026-12-10, UTC unless stated)
**Subject:** "UniWind Insurance", Machine.fun project reference `rcd2eNOoXPl`

## Bottom line

UniWind Insurance is a public pre-launch project on Machine.fun, the Solana launchpad for physical-machine projects [C01][C31][C35]. As of 10 December 2026 it has shipped a project page, a website, a simulated hazard-pricing demo, an estimate and waitlist interface, and documentation for a planned product and token [C01][C07][C08][C19]. It has not shipped insurance: the project says it is not licensed, has no carrier partner, offers no coverage, and cannot accept claims [C11][C18][C22]. It has also not created a token: the Machine.fun page reads "Prelaunch" and "No trades yet", the project data has `token:null`, and the tokenomics page states no token exists and no trading has taken place [C02][C04][C14]. Machine.fun is the venue, not the insurer or a verified endorser [C32][C33].

## 1. Identity resolution: which "Uniwind" this is

The subject is a robot-insurance concept whose public Machine.fun page was created on 3 December 2026 at 00:00:08 UTC [C01]. The page lists one owner member with the handle `mark_steinberg`; no display name is set [C03]. Its data flags are `machine:false`, `simulation:false`, `bridged:false`, `token:null`, `market:null`, and its `links` object is empty [C04]. The founder-record wallet held 0 SOL with no transaction history [C03][C36].

The website `uniwindinsurance.com` presents the same concept and links directly to this project page [C07][C25]. Its copy closely matches the project readme — the same robot owners and operators, the same hazard-pricing mechanics, and the same target list of warehouses, logistics companies, hospitals, manufacturers, and households [C05][C07]. The domain was registered on 3 December 2026 at 17:03:30 UTC, the same day as the page [C06]. That strongly suggests one venture, though the project page links back to nothing [C04].

The X account `@Uni__Wind` (display name "UniWind") posts about the project and repeatedly links the website and project page [C23][C25][C26]. Its association is not officially confirmed: the website's terms say "Only links listed on this site are official" and that official social accounts will be listed at launch, while the site lists no X or Telegram link [C21][C42][C45]. The account is project-associated but unverified.

Several similarly named things are unrelated and must not be merged:

- **Uniwind / Uniwind Pro**, the React Native Tailwind CSS library from `uni-stack` (created 29 July 2025), documented at `docs.uniwind.dev` [C37][C38]. Its maintainer's posts concern styling releases, and the task's `uni-stack/uniwind` and Expo skills references concern this library [C39].
- **UniWiND** (German research network) and a Handshake name "uniwind" are also unrelated [C40][C41].

The project itself draws the line in a 7 December post linking `machine.fun/project/rcd2eNOoXPl` with the words "The only uniwind" [C25].

## 2. What Machine.fun is, and how UniWind relates

Machine.fun is a Solana launchpad for physical machines and their infrastructure [C34][C35]. The platform defines a "Pre-launch project (public)" as discoverable with no token launched [C31]. Machine.fun says it does not review, vet, approve, rank, or curate tokens, projects, or creators, and that tokens are created by users rather than the platform [C32]. Launch economics are platform-set: a 1.5% trading fee, 75% of supply on the bonding curve, and 25% migrating to a Raydium pool at graduation [C34].

UniWind sits in exactly that pre-launch state [C02][C04][C31]. Its tokenomics page says the token would launch on Machine.fun and links to the project page as its home [C14][C25]. Nothing shows Machine.fun building the product, holding risk, or endorsing it; its badges establish control and existence, not delivery [C33]. The relationship is a distribution venue and intended token market.

## 3. What has actually shipped

Observable public artifacts:

1. **Machine.fun project page** (`rcd2eNOoXPl`), public since 3 December 2026, with a readme describing the concept [C01][C05].
2. **Website** at `uniwindinsurance.com`, with product, coverage, FAQ, docs, roadmap, tokenomics, and terms [C06][C07].
3. **A hazard-pricing demo** replaying "a real Unitree G1 walking route" on a simulated site plan, labelled "SIMULATED · EXAMPLE DATA" [C08]. It is a visualisation, not live telemetry pricing; the site says rates adjust at renewal [C08].
4. **An example-estimate form and waitlist form** in the demo page markup [C08][C19]. The waitlist was not submitted, so its backend is untested.
5. **Documentation set** — docs, roadmap, tokenomics, FAQ, and draft terms [C07][C19][C20][C22][C45].
6. **An X account** posting from at least 4 December 2026 [C23][C24].

What has not shipped is the insurance. The site says UniWind is "not a licensed insurance product yet", that no coverage is offered, and that every rate and estimate is illustrative with no loss history [C11][C13][C22]. Physical Damage and Third-Party Liability are what it "plans to cover first"; product liability, cyber, software/autonomy error, downtime, and recall expense are "exploring (not offered)" [C09][C10]. Claims are "planned" once a licensed carrier partner is in place and cannot be filed today [C11]. The Machine.fun readme, by contrast, uses the present tense — "UniWind Robot Insurance covers robot owners and operators" — which reads as an existing product but contradicts the site's disclaimers [C05][C22]. Treat the readme as a claim.

## 4. What is announced or planned

**Token.** The tokenomics page, last updated 7 December 2026, says no token has been created and no trading has taken place [C14]. It describes up to 1,000,000,000 tokens, 75% on the curve and 25% to the Raydium pool at graduation [C15]. It commits to no presale, private round, whitelist, bundles, or companion wallets, and to one disclosed team buy of 2,000 USDC on the curve — roughly 45% of supply at then-current prices [C16]. It also promises a public Ignition sell schedule and/or third-party locker for the team position and a published creator-fee wallet with a spending log [C17]. These are commitments, not facts; the page distinguishes "platform-enforced" items from "UniWind pledge" items [C17].

**Launch timing.** A 5 December post said "We will be launching on @machinedotfun" [C24]. On 9 December the account said it was "hopefully aiming for next week" and "not rushing the launch" [C28]. No date, ticker, contract address, or deployer wallet is published; the site says the contract address is "coming at launch" [C12][C14].

**Roadmap.** Phase 0 (prelaunch: project page, hazard demo, estimates, waitlist) is current, followed by Phase 1 (MVP), Phase 2 (search for a licensed carrier or MGA, or evaluate an on-chain mutual model), Phase 3 (pilot with warehouse and logistics fleets), and Phase 4 (Physical Damage and Third-Party Liability, subject to licensing) [C19][C20]. A footnote says the roadmap "is a plan, not a commitment" [C20].

**Operational tests.** An 8 December post said the team would "leverage @Sextus_Sensus RaaS to run real live tests out side of the sim" [C27]. No results or evidence of a live deployment has been published.

## 5. What cannot be verified

- **Licensing and capacity.** No carrier, MGA, reinsurer, regulatory filing, policy wording, or claims process is named; the project says they do not exist yet [C11][C22].
- **Team identity.** The public page exposes one owner handle and no real name [C03]. The associated X account claimed on 9 December that one founder was "doxxed" and the other would follow, but published no name, document, or verifiable link [C29]. A third-party post repeats that Machine.fun requires founders to be doxxed, but that is one person's claim and is not supported by the platform documentation reviewed [C30][C33]. No identity verification was attempted here, by design.
- **Official channel status.** The website does not list the X account, and its terms say only links on the site are official [C21][C45]. A third party also tags a different handle, `@uniwindinsurance`, for which no posts were found [C30]. The account's official status is plausible but unproven.
- **Token, contract, and funding.** No token contract, liquidity, deployer wallet, or funding transaction exists to inspect [C04][C12][C14]. The displayed founder wallet is empty and unused; the tokenomics page says the deployer wallet will be named before launch, so the two should not be conflated [C03][C14][C36].
- **Independent corroboration.** No news coverage, audit, third-party review, or customer reference was found. The only third-party commentary located was one X post from an adjacent robotics operator [C30].
- **Waitlist and estimate behaviour.** The forms exist, but no submission was made, so their backends and data handling remain unverified [C08].

## 6. How to read the current state

In short: a well-presented pre-launch concept with real public artifacts, but no insurance product and no token. Status-changing milestones are a published token contract and deployer wallet, token trading, a named licensed carrier or MGA, and a pilot with real telemetry. None had occurred as of 10 December 2026 [C02][C04][C11][C12][C14]. Nothing here is investment advice.

## 7. Method and confidence

Findings come from the Machine.fun project page and API, the project website and content files, registry WHOIS, public X search, and Solana RPC [C01][C06][C23][C36][C44]. The unrelated-library comparison uses its public repository and documentation [C37][C38]. Confidence is high for artifact existence and state, medium for the website-to-project link (strong copy match, one-way link), and low for the X account's official status and forward-looking claims [C04][C07][C25][C45]. See `limitations.md`.
