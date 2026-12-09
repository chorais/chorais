# LRV-H1-D6 — Runtime Citation Traceability Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Acts: AUTHORITY-ECOS-F-15-LRV-S3B-COMMISSION-01 (§10 CR-1..CR-4 directive, §11 AC-H1-10/11) + AUTHORITY-ECOS-F-15-LRV-S2-DISPOSITION-01 (§3 RV-O3 — documentation-gap posture; RV-O2 preservation-audit dependency) + AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 (§7 findings classification) -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Stage:** S3b — deliverable LRV-H1-D6
- **Status:** CANDIDATE — executed 2026-12-07; commission receipt at session-log §191; execution receipt at §192
- **Method:** full sweep of every `AUTHORITY-* / WS-* / ADDENDUM-n / ADR-nnnn` citation token in lattice Go source (2,618 citation sites incl. tests; 248 distinct raw tokens), each resolved against the filed estate (`[ECOS-F]` history acts, `docs/adr/`, preserved candidate estate). Compact hyphenation variants (`WS-E5-M2` ≡ `WS-E-5-M2`) collapsed by canonical form. This sweep is a fresh re-derivation, not a reconciliation of the prior partial sweep; deltas are flagged in §5, not silently merged.

---

## CR-1 — Inventory of citations without a corresponding filed source

**Resolved families (summary):** all 33 distinct cited ADRs resolve to filed `docs/adr/` records; all filed ECOS-F authority acts cited by name resolve (including `WS-B-5-PRESERVATION-PACKAGE-01` + addenda + checklist, `WS-B-CLOSURE-REVIEW-01`, `WS-C-M-C1-5-REVIEW-01`, `WS-D-LLM-VALIDATION-REVIEW-01`, `WS-D-RS15-DISPOSITION-01`, `QUANTITATIVE-FIDELITY-DISPOSITION-01`, `WS-B-1-REVIEW-01/-DISPOSITION-01`, `WS-B-2-M-B2-2-DISPOSITION-01` — the prior session's eight uncertain items, each verified filed this session); deliverable sub-IDs (`WS-E-n-Dx/Ax/Xn`, `WS-B-4-IMP-*`, `WS-C-M*-*`) resolve to their filed parent commissions/review dispositions; `WS-E-6-D1..D8` resolve inside filed WS-E-6 acts.

**Uncovered artefacts** (every row: sites measured this session in lattice non-journal Go source):

| # | Cited Artefact | CR-2 Class | Sites | Files | Load-Bearing? | What It Governs |
|---|---|---|---|---|---|---|
| U-1 | `AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01` (+ bare `RETENTION-DISPOSITION-01` refs) | **Missing Source** — issued in-session, never filed | 37 | 10: `stimulus/family/{family,outcome,retention,replay,handler}.go`, `stimulus/behaviour/{candidate,execution,ledger,policy,replay}.go` | **YES** | outcome classes §§2–3; retention classes RET-1..4 §4; RL-1 witness rule §5; storage ownership §8; F-1..F-8 family-set amendment §9; escalation §10; naming §13 |
| U-2 | `AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-ADDENDUM-01/-02` (cited as context-scoped bare `ADDENDUM-01/-02` inside the WS-E-6 commission scope) | **Missing Source** — zero occurrences in chorais under any form | 65 | 3: `stimulus/behaviour/execution.go` (56), `execution_test.go` (8), `deadletter.go` (1) | **YES** | governance decision classes (§4 closed vocabulary), execution rules of record §§3–9, replay sequencing RSQ-1..3, execution safety invariants |
| U-3 | `AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-ADOPTION-01` (+ bare `ADOPTION-01 §n`) | **Documentation Gap** — recorded in state/tranche-map and candidate packs only | 16 | 7: `stimulus/family/{family,outcome,retention,replay,verify}.go`, `stimulus/behaviour/{ledger,reevaluation}.go` | **YES** | adopted behavioural architecture (§§2,3,4,9), RETAIN naming §9 |
| U-4 | `AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01` **+ its ADDENDUM-01** (the family-scope addendum: FindingKind §2 classes, §3 cross-artefact, §4 boundary, D5 handler) | **Documentation Gap** — commission act and addendum unfiled; addendum checklist consumed by `WS-E-1-D6` candidate report | 7 (1 commission + 6 addendum) | 3: `family/family.go:3`, `family/handler.go:11`, `family/family.go:162`, `family/verify.go:8,30,340,385` | **YES** (FindingKind conformance vocabulary) | family provenance; Structural/Procedural/Anomaly finding classes |
| U-5 | WS-E-SR architecture package (`WS-E-SR-D1/D3/D4`; F-1..F-8 adopted family set) | **Documentation Gap** — preserved candidate estate; filed preservation act names the package but packs remain in `work/tranche-candidates/ECOS-F-15/WS-E-SR/` | 20 | 5: `family/{family,family_test,handler}.go`, `behaviour/{discovery_test,reevaluation_test}.go` | **YES** (F-1..F-8 set, family registry contract, signal-type vocabulary, handler catalogue) | the adopted family architecture as executable contracts |
| U-6 | WS-E-AC package (`WS-E-ASSUMPTION-CHALLENGE-01`) | **Documentation Gap** — preserved candidate estate | 2 | 2: `family/family.go:15`, `family/outcome.go:16` | supporting | assumption-challenge provenance of the universal-chain correction |
| U-7 | WS-E-RT package (`WS-E-RT-D2/D5`) | **Documentation Gap** — preserved candidate estate | 6 | 3: `family/{family,family/replay}.go`, `behaviour/ledger.go` | moderate | retention/replay elaboration; derivation-based replay standing case |
| U-8 | WS-E candidate-estate sub-IDs resolving only via preserved candidates (`WS-E3-A1/E1/R1`, `WS-E4-A1/C1/P1/T1`, `WS-E5-A1/M2/M3`, `WS-E6-A1/D9/D10/E1/R1/X1`, `WS-E7-A1/R1/X1`, `WS-E8-A1/E1/P1/R1/T1/X1`) | **Documentation Gap** — parent review dispositions are filed but the sub-ID forms appear only in candidate estate | ≈40 | behaviour + family packages | supporting-to-moderate | rule/rule-set/outcome IDs inside the WS-E packages |
| U-9 | `AUTHORITY-VL-9-DISPOSITION-01`, `AUTHORITY-VL-10-DISPOSITION-01`, `AUTHORITY-RC-9-0-1-DISPOSITION-01` (pre-ECOS-F:15 acts) | **Documentation Gap** — acts unfiled; provenance carried by filed Tranche-8/9 execution records and closed-tranche state | 6 | 5: `lifecycle/{identity,evidence,admission}.go`, `reeval/{replay,evidence,admission}.go` | moderate (evidence-posture provenance strings) | inherited narrowed evidence posture |

**Superseded:** 0.

## CR-2 — Classification notes

- U-1/U-2 are **Missing Source**: no filed act exists in any form. Both are load-bearing: they carry closed vocabularies (outcome classes; governance decision classes) that the runtime enforces structurally.
- U-3..U-8 are **Documentation Gap**: the artefacts exist (state records, preserved candidate packs under the filed `WS-E-CLOSURE-AND-PRESERVATION-01` §3 scope) but are not physically filed; S2 disposition RV-O2 already deferred filing-structure verification to the preservation audit.
- U-9 is a **Documentation Gap** of the pre-F:15 estate; the acts are narrated by filed execution records.

## CR-3 — Does any runtime behaviour depend on an unfiled source?

**Yes — at programme level.** The closed vocabularies of U-1 (outcome classes) and U-2 (governance decision classes) are enforced structurally in the stimulus/behaviour estate; the doctrine that defines them is unfiled. **No EX-K1-path dependency:** the EX-K1 chain (`cmd/lrv`: RS-3 → RS-15) traverses perspective, lens, generation and understandingevent only; U-1..U-8 live in the stimulus/behaviour estate and U-9 in lifecycle/reeval posture comments — none is on the EX-K1 execution path and none enters the EX-K1 journal digest. This scoping fact is recorded for the AC-H1-11 determination in LRV-H1-D5 §3 and remains **the Authority's to disposition**.

## CR-4 — Recommendations (per commission §10: Replace / Re-Issue / Accept As Historical)

| Row | Recommendation | Basis |
|---|---|---|
| U-1 | **Re-Issue** — file `WS-E-RETENTION-DISPOSITION-01` verbatim to `[ECOS-F]` | issued-with-disposition in-session (register records "DISPOSITION ISSUED · PASS"); filing restores chain law §5 completeness for the most-cited unfiled act |
| U-2 | **Re-Issue** — file `WS-E-6-COMMISSION-ADDENDUM-01` and `-02` verbatim | parent commission `WS-E-6-COMMISSION-01` **is filed**; only its addenda are missing |
| U-3 | **Replace** — re-point citations to the filed adoption-of-record `WS-E-1-REVIEW-DISPOSITION-01` (§§5–7 carry chain law, outcome taxonomy, orthogonality, RL-1/RL-2); any content unique to the adoption act → Re-Issue | the filed disposition is the adoption of record per the S3a review |
| U-4 | **Re-Issue** — file the WS-E-1 commission and its addendum verbatim | FindingKind vocabulary is load-bearing for conformance |
| U-5/U-6/U-7 | **Replace** — complete the preservation filing of the WS-E-SR/AC/RT packs (already inside the filed closure act's §3 preserve scope) so citations resolve to filed paths; dependent on the preservation audit (S2 RV-O2) | packs exist; the gap is filing, not content |
| U-8 | **Replace** — resolve via parent review dispositions + preservation filing | sub-IDs hang off filed workstream dispositions |
| U-9 | **Accept As Historical** — pre-F:15 acts; provenance carried by filed execution records | posture provenance, not runtime-critical logic |

## §5 — Deltas vs the prior (partially lost) sweep — surfaced, not reconciled

1. **U-2 confirmed:** the prior session recorded `WS-E-6-COMMISSION-ADDENDUM-01/-02` as load-bearing-uncovered but could not return the table. This sweep confirms it — and explains why name-based sweeps miss it: the citations are context-scoped bare `ADDENDUM-01/-02` tokens inside the WS-E-6 commission scope (65 sites).
2. **U-1 confirmed exactly:** 37 sites / 10 files, matching the prior sweep's figure.
3. **U-5 confirmed exactly:** 20 sites / 5 files, matching.
4. **ADR set:** 33 distinct ADRs cited, all resolve (prior session estimated "~39 under verification" — the difference is variant counting, not a gap; all resolve).
5. **Row granularity:** the prior sweep counted 11 Documentation Gap rows; this re-derivation folds the sub-ID and preserved-package rows into families (U-5..U-8). The artefact-level content of both sweeps is the same set; the two **Missing Source** rows (U-1, U-2) are identical in both.
6. **Zero Superseded** confirmed in both.
7. The eight uncertain items from the prior session are all verified **filed** (see CR-1 resolved families).

## Acceptance mapping

- AC-H1-10 (citation review complete): this pack.
- AC-H1-11: partially met — U-1/U-2 are load-bearing-unfiled at programme level; EX-K1-path scoping argued in LRV-H1-D5 §3; **determination reserved to the Authority**. RAT-H1-F5 (critical unfiled source raised) is demonstrated by the journal mechanism.

*End of LRV-H1-D6.*
