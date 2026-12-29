# Aerospace research

**Which limits actually decide whether a mission can fly?** Installation volume mattered for some jet missions. On shaft profiles, the mass budget remained binding. Aircraft geometry and usable pack energy deserve separate sensitivity tests.

[Research questions](docs/research/mission-limits/README.md) · [References](REFERENCES.md) · [Read the findings](docs/findings.md) · [Results explorer](docs/index.html) · [Versioned sibling manifest](research-workspace.json)

Open the HTML file locally for filtering and comparisons. The catalogue works offline. Linked reports on GitHub point to the reviewed commits.

## How the projects connect

AE-09 supplies fuel comparisons to AE-03. AE-06 rechecks mass closure for AE-03 and AE-10. AE-02 consumes stored-energy evidence. Keep encounter evidence in AE-11 distinct from navigation and sensing experiments.

The propulsion comparison consumes AE-09 fuel properties from the initial grid. The separate continuous blend result refines the economic ranking. AE-06 re-exports its pinned inputs from the two propulsion studies and the airframe study. Flight-safety observations and the illustrative alert scenarios have separate evidence requirements. See the [NTSB investigation](https://www.ntsb.gov/investigations/Pages/ERA25MA171.aspx) for the accident findings.

## Reproduce the checks

Place this coordinator and each listed repository in one directory as independent Git checkouts. Use CPython 3.12 from this coordinator. Review the pinned code in a trusted checkout before execution. These commands do not fetch, switch branches, install dependencies or capture new outcomes.

```sh
python3.12 -B field.py inventory
python3.12 -B field.py verify
python3.12 -B field.py replay
python3.12 -B field.py synthesis
python3.12 -E -S -B test_field.py
python3.12 -B catalog.py --verify
```

Append a repository name to `verify` or `replay` for one component. Full replay also runs the field evaluation. `run` is an alias for replay. Inventory is informational. Verification checks the declared files and reports local HEAD separately. Add `--strict` to require the exact Git revision as well. A matching revision does not certify every working file. Preserved local branches can legitimately differ from review branches. For a full release check, use clean sibling checkouts at the manifest revisions.

## Components and integration order

| Owner | Revision | Reviews | Checks |
| --- | --- | --- | --- |
| AE-01 · sensing-aircraft | [85eb5f7d21](https://github.com/alvarovillalbaa/sensing-aircraft/tree/85eb5f7d2175eb4368abb3a9f48c82a71488a020) | [#2](https://github.com/alvarovillalbaa/sensing-aircraft/pull/2) | Artifact checks |
| AE-02 · civilian-air-taxi | [5c47fa70ac](https://github.com/alvarovillalbaa/civilian-air-taxi/tree/5c47fa70ace5b2d132e08785e7b3279a19233eec) | [#2](https://github.com/alvarovillalbaa/civilian-air-taxi/pull/2) → [#3](https://github.com/alvarovillalbaa/civilian-air-taxi/pull/3) | 1 replays |
| AE-03 · propulsion-architectures | [6861bfcd4b](https://github.com/alvarovillalbaa/propulsion-architectures/tree/6861bfcd4b4949b99772607d78bbbdd710474b85) | [#2](https://github.com/alvarovillalbaa/propulsion-architectures/pull/2) → [#3](https://github.com/alvarovillalbaa/propulsion-architectures/pull/3) | 3 replays |
| AE-04 · drone-coordination | [ad7493088a](https://github.com/alvarovillalbaa/drone-coordination/tree/ad7493088ad93380126262fb0ad06eca44d207ac) | [#2](https://github.com/alvarovillalbaa/drone-coordination/pull/2) | Artifact checks |
| AE-05 · propulsion-durability | [319823465b](https://github.com/alvarovillalbaa/propulsion-durability/tree/319823465bda50009c187b303f8711c581042721) | [#2](https://github.com/alvarovillalbaa/propulsion-durability/pull/2) | Artifact checks |
| AE-06 · coupled-flight-validation | [a7ea89c659](https://github.com/alvarovillalbaa/coupled-flight-validation/tree/a7ea89c659d46346426267dac6348cf392ab798e) | [#2](https://github.com/alvarovillalbaa/coupled-flight-validation/pull/2) → [#3](https://github.com/alvarovillalbaa/coupled-flight-validation/pull/3) | 2 replays |
| AE-07 · reflight-inspection | [5bd8a5e4ed](https://github.com/alvarovillalbaa/reflight-inspection/tree/5bd8a5e4edab0c2dd73d2744e126941febb6e986) | [#2](https://github.com/alvarovillalbaa/reflight-inspection/pull/2) | Artifact checks |
| AE-08 · propellant-management | [e89b731012](https://github.com/alvarovillalbaa/propellant-management/tree/e89b73101297624cc6d6c1f1bf8ec21996ef69d4) | [#3](https://github.com/alvarovillalbaa/propellant-management/pull/3) | Artifact checks |
| AE-09 · aviation-biofuels | [bbd830f9af](https://github.com/alvarovillalbaa/aviation-biofuels/tree/bbd830f9afc035dc09ae32fe38e1458bf2017019) | [#1](https://github.com/alvarovillalbaa/aviation-biofuels/pull/1) | 2 replays |
| AE-10 · commercial-airframes | [c47209425d](https://github.com/alvarovillalbaa/commercial-airframes/tree/c47209425d49dd44c84a8f72e86934035c895e1b) | [#1](https://github.com/alvarovillalbaa/commercial-airframes/pull/1) | 1 replays |
| AE-11 · airborne-hazards | [34504da368](https://github.com/alvarovillalbaa/airborne-hazards/tree/34504da3682a04b62b490dc02f2dd4f4339c1dab) | [#1](https://github.com/alvarovillalbaa/airborne-hazards/pull/1) | 1 replays |

Review earlier evidence first where a project has two PRs. Check the downstream base after integrating a parent. Update pins only after reviewing the new evidence. Some older experiments rely on locally held sources. Historical publication records list the scope and any exclusions.

## Updating the field

Retain previous protocols, negative outcomes and first refusals. Add a successor in its owning project, rerun the portable checks, and update the reviewed revision, artifact digests and transfer checks together. Record all changed assumptions in the findings. Edit `docs/results.json` and run `python3.12 -B catalog.py` to regenerate the explorer.
