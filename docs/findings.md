# Which limits actually decide whether a mission can fly?

Installation volume mattered for some jet missions. On shaft profiles, the mass budget remained binding. Aircraft geometry and usable pack energy deserve separate sensitivity tests.

The propulsion comparison consumes AE-09 fuel properties from the initial grid. The separate continuous blend result refines the economic ranking. AE-06 re-exports its pinned inputs from the two propulsion studies and the airframe study. Flight-safety observations and the illustrative alert scenarios have separate evidence requirements. See the [NTSB investigation](https://www.ntsb.gov/investigations/Pages/ERA25MA171.aspx) for the accident findings.

## AE-03-H2 · Hydrogen installation limits

**0 / 4** failed shaft cases recovered by extra space. A 50% volume allowance alone failed to restore the four combustion cases. Mass constraints still mattered. The commercial jet calculation reached a different conclusion on some routes.

Fixed installation assumptions omit the mass and drag of a larger envelope. Safety and airport infrastructure require separate evidence. Compare certified tank-system masses, storage losses and payload on matched missions.

[Report](https://github.com/alvarovillalbaa/propulsion-architectures/blob/e7d6d28f366f4b00446ae2bbd88fcced476b87f3/studies/AE-03-H2/README.md) · [PR](https://github.com/alvarovillalbaa/propulsion-architectures/pull/3)

## AE-03-E · Battery and drive mass

**4 / 12** missions recovered by doubling specific energy. Doubling drive power per kilogram alone recovered zero missions at 250 Wh/kg. A finer threshold search still found benefits from lighter drives, especially on regional profiles.

The calculation uses assumed usable energy and installation mass limits. Recheck the range boundary with reserve, pack cooling and aging tied to discharge power.

[Report](https://github.com/alvarovillalbaa/propulsion-architectures/blob/e7d6d28f366f4b00446ae2bbd88fcced476b87f3/studies/AE-03-E/README.md) · [PR](https://github.com/alvarovillalbaa/propulsion-architectures/pull/3)

## AE-09 · Aviation biofuel blends

**24.13%** modeled lifecycle reduction. The finer search favored 29.18% used-cooking-oil HEFA by volume at equal delivered energy. The coarse ranking changed with blend resolution and can change again with price.

A constrained feedstock and cost scenario. No universal fuel winner or engine approval follows. Test geographically matched supply, price and lifecycle uncertainty together.

[Report](https://github.com/alvarovillalbaa/aviation-biofuels/blob/bbd830f9afc035dc09ae32fe38e1458bf2017019/studies/AE-09/README.md) · [PR](https://github.com/alvarovillalbaa/aviation-biofuels/pull/1)

## AE-10 · Commercial airframe choices

**11 / 12** blended-body comparisons clearing 5%. The slender wing cleared the same energy threshold in four matched kerosene cases. Increasing installed mass eroded the blended advantage in the independent check.

Concept-level mass and drag assumptions omit airport fit, evacuation, full trim and certification. Trade measured drag against installed structure and cabin constraints at fixed payload.

[Report](https://github.com/alvarovillalbaa/commercial-airframes/blob/c47209425d49dd44c84a8f72e86934035c895e1b/studies/AE-10/README.md) · [PR](https://github.com/alvarovillalbaa/commercial-airframes/pull/1)

## AE-02 · Urban air taxi service

**18 / 45** stress-case service slots retained. Choosing the larger worst-case energy margin retained three more slots than selecting for nominal energy alone. Every selected concept missed at least one stress case.

A modeled four-occupant mission. No urban noise, operational approval or flight validation. Add time-resolved wind, diversion energy and turnaround constraints on one measured route.

[Report](https://github.com/alvarovillalbaa/civilian-air-taxi/blob/5c47fa70ace5b2d132e08785e7b3279a19233eec/studies/AE-02/README.md) · [PR](https://github.com/alvarovillalbaa/civilian-air-taxi/pull/3)

## AE-11 · Rotorcraft and airborne hazards

**2 / 6** synthetic conditions meeting both targets. The study separates forecast lead time and false alerts from structural impact tolerance. The Hudson River investigation motivates both questions. Neither analysis establishes that this particular flight could have been saved.

Encounter samples are enriched. Reporting rates and synthetic scores cannot establish crash probabilities. Validate with exposure-matched benign periods and independent impact-tolerance evidence.

[Report](https://github.com/alvarovillalbaa/airborne-hazards/blob/34504da3682a04b62b490dc02f2dd4f4339c1dab/studies/AE-11/README.md) · [PR](https://github.com/alvarovillalbaa/airborne-hazards/pull/1)

## AE-06 · Independent aircraft mass check

**4 / 26** distinct jet failures recovered by extra space. An extra 50% volume allowance recovered four distinct jet failures and zero of four shaft failures. Deduplicating shared reference geometries changed the jet denominator from 35 to 26.

An alternative implementation with shared physical assumptions. This is a supporting check. Charge larger tanks for structure and drag and repeat the mass closure.

[Report](https://github.com/alvarovillalbaa/coupled-flight-validation/blob/ed90e8c31b2f6b723423547ed22479ab32c88649/studies/AE-06/README.md) · [PR](https://github.com/alvarovillalbaa/coupled-flight-validation/pull/3)
