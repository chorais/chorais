# ECOS-F:8:0 — D-4 Demonstration Estate Impact Review

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Commission question **Q4** answered: impacts arising
> from Alpha Demonstration, Demo Alignment, governed runtime execution,
> deterministic replay, Chord Assembly Graph execution and operator/
> developer surfaces — specifically whether any demonstrated capability
> materially alters Understanding production, lifecycle, certification or
> evidence requirements.
>
> **ANALYSIS RECORD — EVIDENCE CLASSIFICATION ONLY.** No implementation,
> no production artefacts, no behaviour change.

---

## 1. Standing rule

**Demonstration-grade ≠ owning-programme completion** (AP-6):
RESTART-BASELINE-01 records the demo estate as "live but
**demonstration-grade** ('shall not be interpreted as completion of the
owning programme')" (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/
POST-7-RESTART/RESTART-BASELINE-01.md` L50). Every demo capability below
is therefore consumed as **evidence of pattern viability**, never as a
certified capability claim for ECOS-F:8.

## 2. Demonstrated estate inventory (as realised)

| # | Demonstrated capability | Locator | Finding classification |
|---|---|---|---|
| 1 | Governed runtime execution path — governed congestion/Chorus execution, fail-closed governance (FAT1–3) | AD-SC-1; AD-REV §2; RESTART-BASELINE-01 §6/L104 | Integration of prior capability — runtime patterns ECOS-F:8's execution posture inherits; **Architectural consequence: none** (no new semantics) |
| 2 | Deterministic replay machinery — canonical runtime digest + persisted run evidence, trace corpus (159 traces) | AD-SC-7; `chord/test_runner/evidence.py` L45 `runtime_canonical_digest`, L78 `persist_run_evidence` | **New-pattern evidence for F:8** — materially supports M6-2/M6-10 achievability (D-7 §3). Classification: integration of prior capability as pattern; demo-grade, requires certified-grade re-realisation |
| 3 | Deterministic, provider-independent proposal/assessment artefacts; replay demonstrated end-to-end; round-trip byte-identity; restart/provider-stable trust | RESTART-BASELINE-01 §7 L120–125 (certified guarantee, CP-4 estate) | Integration of prior capability — **certified** (not demo); the strongest precedent: understanding production joins this determinism lineage (M6-2) |
| 4 | Chord Assembly Graph execution | ALPHA-DEMO:4, AC-1..8 | Existing capability extension; no Understanding-contact identified |
| 5 | Operator surfaces | `sutarti/web/api.py` | Existing capability extension; truthful read surfaces (DPI-WP-1, T-1..T-5) precedent for artefact read posture; no semantic impact on the class |
| 6 | Developer surfaces (replay/lineage/determinism commands) | `sutarti/cli/main.py`, `ensemble/cli/main.py` | Existing capability extension; evidence-generation UX patterns reusable for M6 evidence production; no semantic impact |
| 7 | Single-node truthfully bounded posture | AD-CH §7 exclusions; RESTART-BASELINE-01 L50 | No governance significance — bounds inherited, no class impact |
| 8 | Engram capability | **Absent from the demo estate** (absence verified by estate search coverage during evidence synthesis) | **No governance significance for F:8:0** — and materially useful: nothing in the demo estate presumes Engram construction, so the D-6 boundary faces no demo-era counter-pressure |

## 3. Impact answers (commission Q4 sub-questions)

**Does any demonstrated capability materially alter Understanding
production?** No. Production remains a deterministic Understanding Event
executed within the certified estate (D-1 §5). Demo execution patterns
(governed runtime, assembly graphs) provide the execution *context*, not
semantics. The one material support is negative-positive: nothing in the
demo estate performs Engram construction, so no demo-era behaviour
pressures the Understanding/Engram boundary (D-6).

**Does any demonstrated capability materially alter the Understanding
lifecycle?** No. The lifecycle (D-1 §5) is anchored in ACA-09 and the
certified admission/resolution surfaces. Demo surfaces (operator/
developer) offer read/evidence *presentations* only.

**Does any demonstrated capability materially alter Understanding
certification?** No — with one strengthening: the certified determinism
guarantee (RESTART-BASELINE-01 §7 L120–121) plus demo replay machinery
(`chord/test_runner/evidence.py` digest/persist patterns) together make
M6-10 demonstrable by consuming an existing, proven evidence pattern —
at certified grade, per AP-6. This is recorded as the D-7 recommendation.

**Does any demonstrated capability materially alter evidence
requirements?** No new requirement is created; the demo estate's
evidence patterns (canonical digests, persisted run evidence, trace
corpora) are adopted as the *shape* of the M6 evidence model, with all
claims certified against the CP-4 floor (DI-A), not the demo.

## 4. Classification summary

| Finding class | Items |
|---|---|
| New capability | None (no demo capability is new to the estate inventory) |
| Existing capability extension | 4, 5, 6, 7 |
| Integration of prior capability | 2, 3 (replay/determinism patterns into F:8 evidence posture) |
| Architectural consequence | None requiring action |
| No governance significance | 1 (as inherited posture), 8 (as absence) |

## 5. Routed concerns

None arise from the demonstration estate. The demo estate introduces no
doctrine contact, no trust/provenance surface, and no admission surface
beyond those already reconciled by ECOS-CON-ADM/DIS/TRUST-01.

*End of D-4.*
