## 1. Overview
UniWind is a prelaunch project on machine.fun developing hazard-based insurance for robots, from household units to commercial fleets. Our premise is simple: a robot's premium should reflect how much of its working time it spends in hazardous areas.

## 2. The problem
Robots now work in homes, warehouses, and hospitals, and their owners need protection, starting with physical damage and liability. Most robots cannot tell when they have entered a hazardous area. They reach into shelves of breakable goods, handle hazardous drugs, or work against window glass without registering the risk. The result is damaged equipment, downtime, and liability claims, and these are difficult to price without data on where a robot actually operates.

## 3. How hazard-based pricing works
- **Measured exposure.** With the owner's consent, operational data shows how often a robot enters higher-risk zones.
- **Price reflects risk.** Robots that regularly work in hazardous areas carry higher premiums. Robots kept in controlled spaces carry lower ones.
- **Adjusted at renewal.** If hazard exposure rises, rates may increase at renewal. Logged use of geofencing or onboard hazard sensors can reduce them. Moving a robot to a higher-hazard site class is the one change that reprices it immediately.
- **Unverified data is priced conservatively.** Robots without shared telemetry, or with significant gaps in their logs, are priced at the highest hazard rate for their class. Discounts require signed, tamper-evident logs.

## 4. Rating model
UniWind's rating model is shown here with illustrative rates.

**Physical damage premium** = base rate × hazard factor × operating hours × autonomy factor × locomotion factor.
- The hazard factor is weighted by each robot's share of hours in each hazard zone.
- Autonomy is priced by the share of hours in each mode, from teleoperated to fully autonomous.
- Movement type and impact energy, derived from mass and top speed, replace separate weight and speed inputs.
- Certifications, incident history, and logged geofence or sensor use are also considered.

**Liability premium** is based on the selected limit, the operating environment, time spent around people, autonomy, impact energy, and incident history.

All rates are illustrative and have no loss history behind them. The model will be recalibrated once real claims data is available.

## 5. Planned coverage
- **Physical Damage.** Accidental damage, fire, or theft of the robot itself.
- **Third-Party Liability.** Injury to people or damage to their property caused by the robot.

**Under evaluation (not offered):** Product Liability, Cyber and Remote Takeover, Software and Autonomy Error, Downtime, and Recall Expense. Software, Cyber, and Recall cover would require per-event caps and reinsurance before launch.

**Planned exclusions:** intentional misuse, unapproved hardware modifications, war or terrorism, known unpatched vulnerabilities beyond a grace period, wear and tear, and operation outside the manufacturer's stated limits.

## 6. Claims
Our goal is for claims to be handled by robotics specialists once a licensed carrier partner is in place. Claims cannot be filed today.

## 7. The token
The UniWind token is the project token for UniWind on machine.fun. It is a way to participate in the project's public market on that platform. Supply is up to 1,000,000,000, with the final figure set at token creation.

The token is not insurance. It does not represent a policy, a share of premiums, or any right to coverage or payouts, and it carries no yield or promise of returns. Holding it is not a way to insure a robot. Creator fees and token proceeds fund project development only and will never fund premiums, a claims reserve, or claim payouts.

## 8. Roadmap
Project phases are published on the [roadmap](/roadmap/).

## 9. Risks and disclosures
- UniWind is not a licensed insurance product. Offering real coverage requires a licensed carrier or MGA partner and regulatory filings, and neither is in place yet.
- Hazard-based pricing is an untested approach with no loss history.
- Example estimates and demo figures are illustrative and are not offers of coverage.
- Tokens are volatile and may lose all value. Nothing here is financial advice or a promise of returns.
- Plans may change or may not proceed.
