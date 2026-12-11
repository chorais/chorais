# PFR2-D3 — Isolation Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Variable isolation per leg

For each executed leg: what was held constant, what was altered, and which service could in principle have caused any observed delta.

| Leg | Held constant | Altered | Possible delta-causing service | Observed candidate delta | Observed understanding delta |
|---|---|---|---|---|---|
| 01 | declared inputs, perspective, lenses, question, confidence, estate | arm posture only (PF-DI1 blind vs PF-DI2 governed chain) | Discovery (the only declared variable) | NONE — byte-identical `9f3ae5b3…` | NONE — identical result/document/materialised digests |
| 02 | declared inputs, estate | arm posture (PF-RI1 blind vs PF-RI2 one-hop expansion) | Relationship interpretation / expansion | NONE — `9f3ae5b3…`; expansion additions: 0 | (not the EI-2 surface; mechanism probe) |
| 03 | declared inputs identical to leg 01 | estate only (base → tension estate) | Synaptic artefacts (accepted rung, contradiction entity), tension disclosure, DP-2 dereference | NONE — byte-matches leg 01 | PRESENT — result digests `3747dfa7…` → `578830f3…` (fully attributed, leg 13) |
| 04/05 | everything vs leg 01 | nothing (replay over pristine copies) | none | NONE — byte-identical to leg 01 (headers stripped) | NONE |
| 06 vs 07 | perspective, lenses, question, 3-id evidence shared | evidence-set membership (4-id vs 3-id) | formation inputs only | n/a | PRESENT — instrument sensitivity control holds |
| 06b vs 07 | declared evidence (identical 3-id), question, perspective | estate corpus membership (asrt-flow-001 present/absent) | corpus dereference | n/a | NONE — content-identical (headers stripped) |
| 08 vs 09 | estate, request, everything else | `-tension` disclosure flag | tension disclosure (advisory) | n/a | NONE after TENSION CONTEXT strip — byte-identical |
| 12 | declared inputs, denial estate | arm posture | governance visibility (B-7 fail-closed) | NONE — parity, `9f3ae5b3…` both arms | NONE — criterion-identical |
| 13 | declared evidence (identical 4-id) | estate (base vs tension) | dereference-by-effect projection | n/a | PRESENT — attributed to DP-2 relationship projection |

## 2. Attribution matrix for the single observed cross-estate understanding divergence

The only understanding divergence observed anywhere in the battery that was not a designed input change is leg 01 (base) vs leg 03 (tension estate). Its attribution:

| Candidate cause | Evidence | Verdict |
|---|---|---|
| Discovery selection/filtering/expansion/exclusion | Leg 03 candidate digests byte-match leg 01 (`9f3ae5b3…`); leg 02 expansion additions 0; leg 12 denial parity | **EXCLUDED** — discovery formed identical candidate sets under both estates |
| Tension in the discovery chain | Leg 11 static grep over `internal/discovery`, `internal/addressing`, `internal/pathfinder`: no matches (positive + negative controls hold) | **EXCLUDED** — structurally absent |
| Tension altering formation behaviour | Leg 08 vs 09 byte-identical after TENSION CONTEXT strip; TI battery TIT-15..TIT-23 already proven | **EXCLUDED** — advisory disclosure only |
| Governance / visibility behaviour | Leg 12: B-7 denial parity, criterion-identical arms; leg 01/03 governance filter admitted 4 of 4 both arms | **EXCLUDED** |
| RegistryHub / meaning | Estate assertions identical (FA-ASSERTION unchanged in tension estate, verified in build counts) | **EXCLUDED** |
| DP-2 dereference-by-effect projection (Synaptic relationship channel, IMPLEMENTATION-04 Relationship Influence) | Leg 13: manifest base `4 assertion blocks, 1 relationship blocks` vs tension `4 assertion blocks, 7 relationship blocks`, declared corpus identical (4 declared corpus references); DP-2 disclosure lines name each projected FA-RELATIONSHIP | **ATTRIBUTED — sole cause** |

## 3. Structural isolation findings (code of record, `internal/pathfinder/arms.go`)

| Finding | Code basis | Consequence for EI-1 |
|---|---|---|
| PF-DI1 and PF-DI2 selection semantics are criterion-identical by construction | `DiscoveryBlindArm` = `blindCandidates` (enumerate FA-ASSERTION + B-7 at access); `DiscoveryEnabledArm` = governed DM-1 chain over the same class whose results are re-evaluated through the same B-7 at access | The candidate differential is unreachable except through fail-closed events (denials). Leg 12 executed exactly that boundary condition: parity held. |
| PF-RI2 one-hop expansion is structurally incapable of adding candidates | Expansion destinations must exist, be admissible FA-RELATIONSHIP records, and be visible at access (B-7); the blind arm already enumerates **all** visible FA-ASSERTION, so every visible expansion destination is already a blind candidate | Executed confirmation, leg 02: `one-hop expansion additions: 0`. |

## 4. Service isolation summary (PFR2-I3)

| Service | Could it explain the observed deltas? | Disposition |
|---|---|---|
| RegistryHub | No — meaning records identical across compared estates | Exonerated |
| Synaptic | Only via the pre-existing, proven Relationship Influence channel (DP-2 projection of FA-RELATIONSHIP records into declared evidence) — leg 13 | Attributed (not discovery) |
| Synthesis | No — formation behaviour byte-invariant under tension disclosure (legs 08/09); sensitive only to declared formation inputs (legs 06/07) | Exonerated |
| Tension | No — structurally absent from the discovery chain (leg 11); advisory-only at formation (legs 08/09) | Exonerated |
| Governance | No — filter and B-7 behaviour criterion-identical across arms and estates (legs 01, 03, 12) | Exonerated |
| **Discovery (Pathfinder)** | The declared variable in every EI-1 leg; produced **no** candidate differential under any tested condition | **Null retained** |
