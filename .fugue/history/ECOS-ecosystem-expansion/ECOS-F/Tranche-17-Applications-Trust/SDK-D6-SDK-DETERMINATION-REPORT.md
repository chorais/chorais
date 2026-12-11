# SDK-D6 — SDK Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§8 SDK-D6) · ADDENDUM-01 (§7 strong acceptance criteria, §8 thresholds, §11 authority intent)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)
> Consolidates: SDK-D1 (CLI surface audit) · SDK-D2 (package boundary assessment) · SDK-D3 (stewardship surface matrix) · SDK-D4 (developer experience analysis) · SDK-D5 (suitability assessment) · SDK-M1 (boundary matrix).

## 1. Determination of record

**An SDK is appropriate for Lattice — but narrow, and not yet realised.**

- 10 capability candidates (OUTCOME-B) are suitable for a future public SDK: query (dual form), inspection, import (facade-bound), export, understanding execution, executor pattern, persist (facade-bound), exchange export, exchange import (B→C), registry read-side (`SDK-M1 §1`).
- 38 surfaces remain CLI-only by design; 2 demonstration binaries remain internally classified; 22 of 42 `internal/` packages must remain internal; 17 require facades; 3 may become public vocabulary (`SDK-D1 §6`, `SDK-D2 §5`).
- Service API posture (OUTCOME-C) is reserved for multi-consumer surfaces — registry writes, exchange import at scale, future Synthesis service — behind AG-4/P5, and is **not** authorised or realised by this commission.
- `lrv` is untouched and excluded from all extraction analysis (ADDENDUM-01 §6; DECOR R-17-2/3).

## 2. Acceptance criteria — act §9 (AC-SDK-1..6)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-SDK-1 | All CLI surfaces classified | **SATISFIED** | 96/96 (`SDK-D1 §6`) |
| AC-SDK-2 | All stewardship domains reviewed | **SATISFIED** | 7/7 (`SDK-D3 §3`) |
| AC-SDK-3 | All proposed SDK surfaces traceable to stewardship responsibilities | **SATISFIED** | every candidate maps Responsibility → Behaviour → Surface (`SDK-D3 §2`) |
| AC-SDK-4 | No stewardship boundary violated | **SATISFIED** | governance acts, trust decisions, recovery mechanisms have no SDK candidate (`SDK-D3 §4.1`) |
| AC-SDK-5 | No replay/governance assumptions weakened | **SATISFIED** | mechanisms stay internal; write paths admission-wrapped (`SDK-D5 §3` conditions SDK-C1/C2) |
| AC-SDK-6 | Independent reviewer can explain why an SDK should exist | **SATISFIED** | SDK-1 five-need analysis + narrow-suitability verdict (`SDK-D4 §1`, `SDK-D5 §4`) |

## 3. Acceptance criteria — ADDENDUM-01 §7 (AC-SDK-7..12)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-SDK-7 | Every command surface classified | **SATISFIED** | 96/96 incl. operator/developer axis (`SDK-D1 §6–§7`) |
| AC-SDK-8 | Every stewardship domain represented | **SATISFIED** | 7/7 with explicit protection reasoning where SDK surface = none (`SDK-D3 §3`) |
| AC-SDK-9 | No SDK proposal lacks business/stewardship justification | **SATISFIED** | 0 unjustified (TD-SDK-7); every row cites accepted evidence |
| AC-SDK-10 | No internal-only capability promoted without explicit reasoning | **SATISFIED** | 3 public-vocabulary promotions each carry conditions (`SDK-D2 §4`) |
| AC-SDK-11 | Every candidate SDK capability possesses accepted evidence | **SATISFIED** | SDK-X3 column ✓ for 10/10 (`SDK-D5 §1`) |
| AC-SDK-12 | Independent reviewer can explain CLI/SDK/API/internal placement | **SATISFIED** | four-boundary summary (§4 below) + per-capability matrix (`SDK-M1 §1`) |

## 4. Quantitative thresholds — act §10 + ADDENDUM-01 §8 (TD-SDK-1..8)

| TD | Threshold | Result |
|---|---|---|
| TD-SDK-1 | 100% of realised command surfaces classified | **96/96 = 100%** |
| TD-SDK-2 | 100% of stewardship domains reviewed | **7/7 = 100%** |
| TD-SDK-3 | 0 unclassified surface candidates | **0** |
| TD-SDK-4 | 0 unjustified public-surface proposals | **0** |
| TD-SDK-5 | 100% of realised command surfaces classified | **96/96 = 100%** |
| TD-SDK-6 | 100% of proposed SDK surfaces traced to accepted evidence | **10/10 = 100%** |
| TD-SDK-7 | 0 unjustified SDK candidates | **0** |
| TD-SDK-8 | 0 unclassified runtime surfaces | **0** |

**All eight thresholds satisfied.**

## 5. The four boundaries (ADDENDUM-01 §11 authority intent)

| Boundary | Contents |
|---|---|
| **CLI** | 38 stewardship/diagnostic/visualisation surfaces + registry write-side steward acts (`SDK-D1 §6`) |
| **SDK (candidates, unrealised)** | 10 capability candidates through 17 facades over 3 public-vocabulary packages; 6 conditions of record SDK-C1..C6 (`SDK-D5 §3`) |
| **Service API (future)** | registry write services, exchange import at scale, future Synthesis service — OUTCOME-C, behind AG-4/P5 |
| **Internal** | 22 packages: replay, conditioning, governance, lineage mechanisms + programme instruments + 2 demonstration binaries + 1 vacant directory (`SDK-D2 §2`) |

## 6. Disclosures

1. This commission changed no runtime, governance, replay, or recovery behaviour; no code was modified; no package was published (act §3, §7 exclusions held).
2. All SDK surfaces remain **candidates**; realisation requires a future Authority commission (R-17-4 serial commissioning). Nothing in this assessment upgrades a candidate to delivered.
3. `internal/record/` was found vacant (zero files) and is flagged for removal-or-definition rather than silently absorbed (`SDK-D2 §2`).
4. The working note of a 33-package `internal/` count is superseded by the verified 42-package enumeration (`SDK-D2 §1`); no classification depends on the earlier figure.
5. WS-S owns `internal/identity` and all Trust Fabric responsibilities; no trust claims are made by this assessment (CANONICAL-01-DISPOSITION-01 §10 discipline continues).

## 7. Next authority points

1. **SDK realisation commission** (if the Authority accepts the narrow-SDK determination): would authorise facade implementation of the 10 candidates under conditions SDK-C1..C6 — a behavioural-boundary change requiring its own act (ADDENDUM-01 §5–§6 discipline for `lrv` does not apply to `lattice`, but governance framing does).
2. **P5 service interface posture**: registry write services, exchange import API, Synthesis service — deferred behind AG-4, unchanged by this assessment.
3. **WS-S commencement** remains READY · NOT YET COMMENCED, inheriting CF-WSS-1/CF-WSS-2 and all Trust Fabric responsibilities.
4. **`internal/record` disposition**: removal or definition — workstream-internal, flagged for the next WS-G execution window.

## 8. Closing statement

The commission asked: *should Lattice expose a supported SDK surface, and if so, what belongs in it?* The determination: **yes — a deliberately narrow SDK of ten evidence-backed capabilities behind facades, with a clear internal boundary protecting the mechanisms that must stay free to evolve.** The goal of the review — Intentional Exposure, not maximum exposure — is met.

**Confidence Score: 86 · Level: HIGH** — all twelve acceptance criteria and eight thresholds satisfied against verified source enumeration and accepted evidence of record.
