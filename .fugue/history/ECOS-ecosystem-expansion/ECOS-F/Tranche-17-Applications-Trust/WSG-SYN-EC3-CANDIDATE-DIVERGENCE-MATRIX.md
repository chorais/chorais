# SYN-EC3 — Candidate Divergence Matrix (ADDENDUM-02 SYN-EC3)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-01 §4/§8 · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Divergence definition of record (ADDENDUM-02)

Two candidates are **divergent** when source knowledge or conditioning changes and the resulting understanding, candidate or governance context materially differs.

## 2. Matrix

| Scenario | Mutation | Channel into formation | Observed divergence | Explanation |
|---|---|---|---|---|
| **Fixture B — source content** (battery `01` vs `10`, `41-fixture-b-echo-posture.txt`; package `TestFixtureBSourceContentMutation`) | `asrt-bob-001` Blue → Red, all identifiers identical | **none** (echo provider consumes declared references verbatim) | **No divergence** — identical result digest `a8611f90…0ff0d6`, identical event identity | The deterministic echo boundary of record: estate content behind a declared identifier never enters formation. Identified, explained, recorded honestly; flagged for Authority determination (SYN-RES-1). No widening performed — forcing divergence would trip the §14 rollback gate |
| **Fixture C — relationship participation** (package `TestFixtureCRelationshipMutation`) | FA-RELATIONSHIP reference `fa-relationship-901` added to the declared corpus | declared corpus membership (the accepted Pathfinder differential mechanism) | **Divergent** — different event identity, different result/candidate digests | Relationship participation enters formation through declared corpus membership; the working set, evaluation and understanding outcome change. Relationship influence over formation demonstrated at the candidate level (AC-SYN-33) |
| **Fixture D — conditioning (lens)** (battery `01` vs `02`; package `TestFixtureDConditioningMutation`) | declared lens chain `fa-lens-001` (conditioning vocabulary preservation/continuity) | declared lens conditioning | **Divergent** — result `a8611f90…` → `f2d4058a…267066`; event identity changes; lens conditioning digest `0264971f…a72a98` enters formation at surface and per candidate | Declared conditioning changes the understanding outcome and is fully attributable (AC-SYN-34). Source artefacts unchanged — pure conditioning mutation |
| **MPV conditioning extension** (battery `01` vs `03`) | perspective set `Governance,Climate`, weighted strategy, weights 1.0/2.0 | declared perspective-set conditioning | **Divergent** — result `6e83084a…429583c`; perspective-set digest `bfd05886…839c7c` enters formation; event identity changes | Multi-perspective conditioning changes the outcome; the conditioning digest is carried per candidate |

## 3. What changed / why (TD-SYN-9 — all divergences explained)

Every observed divergence traces to exactly one declared mutation channel: corpus membership (C) or conditioning (D, MPV). No divergence occurred without a declared cause; no declared cause failed to register. TD-SYN-10 (zero unexplained reformation mismatches) and TD-SYN-9 (100% divergences explained): SATISFIED.

## 4. Determination (Fact + Inference)

Divergence is **demonstrated through both mutation channels that exist at this surface** — relationship participation and declared conditioning — with full explanation and full replay validity (divergent runs 02/03 replay zero-divergence, AC-SYN-20). The source-content channel is **deterministically inert** at the echo surface (Fixture B row) — an honest, evidenced boundary recorded for Authority determination rather than silently resolved. **AC-SYN-30/33/34 SATISFIED; AC-SYN-32 NOT DEMONSTRATED (echo boundary of record).**
