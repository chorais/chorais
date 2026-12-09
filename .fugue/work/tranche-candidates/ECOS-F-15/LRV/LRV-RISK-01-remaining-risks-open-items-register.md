# LRV-RISK-01 — Remaining Risks & Open Items Register

**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Commissioned by: AUTHORITY-ECOS-F-15-LRV-S6-DISPOSITION-01-R1 §10 (filed of record; EX-P5 **COMPLETE · ACCEPTED**).
Programme: ECOS-F:15 Lattice Realisation Validation.
Classification vocabulary (per §10): **Resolve During LRV** · **Resolve During LRV2** · **Resolve During WS-F** · **Resolve During WS-S** · **Accept As Future Concern**.
Every row records: item of record (with citations), risk if unresolved, §10 classification, and an **explicit venue recommendation** (LRV2 / WS-F / WS-S / Future Programme Work / LRV). Recommendations are the executor's; determinations are the Authority's.

---

## R-1 — Confidence-Family Journal Visibility

| Field | Record |
| --- | --- |
| Item | Confidence-family labels are enforced fail-closed at binding time and observable in the captured documents (evidence artefacts of record), but are **not surfaced in journal text** (0 hits across the EX-P5 estates; families ride compound reference keys). Deterministic pack §9.1; live comparison §8.1; recorded by the Authority as **DIS-O1 — DISCLOSED ACCEPTABLE DIFFERENCE** (S6-DISPOSITION-01-R1 §8). |
| Risk if unresolved | A journal-only reviewer cannot see which confidence family governed each proposal without opening the capture estate; weakens the journal-as-trust-surface posture for family evidence specifically. |
| Classification | **Resolve During LRV** |
| Venue recommendation | **LRV** — descriptor-driven J-4 role enrichment (family labels appended to the input-artefact role strings); no generation change; additive; EX-K1/EX-SUN/EX-P5 descriptors of record would need re-authored successors (R1 descriptors pattern) or the enrichment deferred to the next corpus examples. If the Authority prefers zero descriptor churn, reclassify **Accept As Future Concern**. |

## R-2 — PerspectiveConfidenceProfiles Typing

| Field | Record |
| --- | --- |
| Item | `PerspectiveConfidenceProfiles map[string]any` on the Assertion struct should be typed to `map[string]confidence.Profile` (additive, mechanical). Carried since §209, recorded in §211/§212 carries; **unaddressed by any disposition of record** (PC02-DISPOSITION-01-R1 did not dispose of it). |
| Risk if unresolved | Untyped profile payloads bypass compile-time guarantees on a now-accepted architectural dimension (Confidence Family); drift risk grows as corpus and LRV2 build on it. |
| Classification | **Resolve During LRV** |
| Venue recommendation | **LRV** — mechanical additive change; full-suite re-run; no evidence impact (structural, like the RB-PC-1 class). |

## R-3 — PerspectiveInterpretations Typing and Governance Registration

| Field | Record |
| --- | --- |
| Item | `PerspectiveInterpretations []map[string]any` requires **an Authority register act** to strengthen (typing is not self-authorisable because the interpretation vocabulary is governance-bearing). Carried since §209; unaddressed. |
| Risk if unresolved | Interpretation payloads remain schema-free; a future consumer could attach ungoverned meaning to assertion-level interpretations. |
| Classification | **Resolve During LRV** (implementation) with a mandatory **Authority register act** precondition (vocabulary) |
| Venue recommendation | **LRV** for the typing once the Authority register act exists; if the Authority defers the act, the item moves to **Future Programme Work**. Surfaced here so the register act can be commissioned alongside corpus continuation. |

## R-4 — Runtime Citation Reconciliation Carried from S3b

| Field | Record |
| --- | --- |
| Item | The S3b citation review (LRV-H1-D6 CR-1..CR-4; S3b disposition §3) **carried CT-1 (Missing Source set) and CT-2 (Documentation-Gap set) into the WS-F Preservation Audit for administrative reconciliation only** — not blockers to LRV. CT-1: `WS-E-RETENTION-DISPOSITION-01` (37 sites/10 files, load-bearing outcome classes, RET-1..4, RL-1, F-1..F-8) and `WS-E-6-COMMISSION-ADDENDUM-01/-02` (65 sites/3 files, load-bearing governance decision classes GD-1..5, execution rules, replay sequencing). CT-2: WS-E-ARCHITECTURE-ADOPTION-01, WS-E-1-COMMISSION-01+ADDENDUM-01 (FindingKind vocabulary), WS-E preserved packages, candidate-estate sub-IDs, pre-F:15 VL/RC posture acts (Accept As Historical recommended). The AC-H1-11 observation (none of the uncovered citations participates in the EX-K1 execution path or journal digest) stands of record. |
| Risk if unresolved | Load-bearing runtime vocabularies remain citation-backed by unfiled acts; provenance chain incomplete for a preservation audit. |
| Classification | **Resolve During WS-F** (already the recorded destination) |
| Venue recommendation | **WS-F** — administrative reconciliation per the CR-4 recommendations already of record (Re-Issue U-1/U-2 + WS-E-1 pair; Replace adoption/preserved rows; Accept As Historical VL/RC). No LRV action. |

## R-5 — LRV2 Persisted-Knowledge Validation Scope

| Field | Record |
| --- | --- |
| Item | `AUTHORITY-ECOS-F-15-LRV2-COMMISSION-01` stands **FUTURE PREPARATION ONLY**: Empty Lattice → Knowledge Seeding → Assertions → Relationships → Engrams → Query → Selection → Understanding → Evolution over **persisted artefacts the runtime previously generated**. LRV validates Descriptor → Understanding → Journal over ephemeral estates (LRV-RA-01 of record); LRV2 must validate what LRV deliberately does not: persistence, seeding, query, selection over stored knowledge, evolution, engram admission, governance decisions, behaviour. |
| Risk if unresolved | The platform's knowledge lifecycle (creation → retrieval → conflict → evolution → replay on stored knowledge) remains unvalidated; the Sun/Disease corpora prove the understanding plane only. |
| Classification | **Resolve During LRV2** |
| Venue recommendation | **LRV2** — prepare the LRV2 commissioning package (seed model, storage surfaces, query/selection acceptance criteria) as the next preparation act; LRV2 itself is never self-executed. |

## R-6 — Capability-Map Items Not Exercised by the Current Corpus

Sub-rows from the realised matrices (RV-01/03/04 of record) and the corpus actually executed (EX-K1, EX-SUN, EX-P5 — understanding-plane only):

| Row | Item | Record basis | Classification | Venue recommendation |
| --- | --- | --- | --- | --- |
| R-6a | **RS-1 (stimulus intake) and RS-16 (behaviour dispatch) not exercised by any corpus example** | RV-D1 explicit RS-1/RS-16 treatment; LRV-RA-01 boundary ("RS-1/RS-16 the documented out-of-scope boundary") | **Accept As Future Concern** for LRV (by design); validation belongs to the persisted-knowledge programme | **LRV2** (or Future Programme Work if LRV2's scope stays understanding-side) |
| R-6b | **Discovery pipeline not exercised** (Discovery ≠ Knowledge; DI-4) | RV-04 capability 2; discovery candidates exist in the runtime but no corpus example drives discovery through a descriptor | **Accept As Future Concern** for LRV | **LRV2** |
| R-6c | **Governance decision execution not exercised** (GD-1..GD-5; Decision ≠ Execution) — LRV journals record intake only, decide nothing | RV-04 capability 6; §2633 boundary of record | **Accept As Future Concern** for LRV | **LRV2** |
| R-6d | **Persisted knowledge estate: engram admission, query, selection, evolution** — not exercised (overlaps R-5; listed separately for capability-map completeness) | RV-D3 deferred/deferred-capability rows; LRV2 commission | **Resolve During LRV2** | **LRV2** |
| R-6e | **Belief→Knowledge named refusal class + DI-4 ADR header promotion** — RV-04 recorded unknowns: whether the Authority requires a named refusal class and canonical doctrine line before the capability scores beyond invariant-based demonstration; whether DI-4 should be promoted into an ADR of record | RV-04 Facts/Unknowns; `internal/stimulus/behaviour/discovery.go` code-carried doctrine | **Resolve During WS-F** (doctrine/ADR governance) | **WS-F** — Authority ADR/register determination |
| R-6f | **WS-E-* preserved test estate re-execution under S12** — RV-04 unknown: whether the Authority wishes the WS-E-* test batteries re-run under S12 rather than relying on preserved reports | RV-04 Facts/Unknowns; §2235 evidence-discipline note (PASS status carried from preserved verification estate) | **Resolve During WS-S** | **WS-S** — assessment-cycle determination |

## R-7 — RAT-PCX-G7 and ADDENDUM-03 §6 EX-P5 Checklist Formal Closure

| Field | Record |
| --- | --- |
| Item | RAT-PCX-G7 (*Disease perspectives generate distinct answer structures*) and the ADDENDUM-03 §6 EX-P5 checklist were **deferred "recorded, not waived"** at §209 (EX-P5 not then commissioned). EX-P5 is now COMPLETE · ACCEPTED with a live estate that materially satisfies both (distinct answer structures per disease theory — DV-L3 ×5/5; checklist rows: four disease models preserved, distinct causal explanations/confidence families/contradiction surfaces, re-evaluation posture). **No formal closure assessment pack exists of record.** |
| Risk if unresolved | A deferred-not-waived item lingers without a closing disposition; the PCX evidence chain has an open hook. |
| Classification | **Resolve During LRV** |
| Venue recommendation | **LRV** — a short closure addendum to PCX-D7 mapping RAT-PCX-G7 and the §6 checklist rows onto the EX-P5 live estate (evidence exists; only the assessment is missing). |

## R-8 — Bounded Confidence-Family Taxonomy Registry (≤ 25)

| Field | Record |
| --- | --- |
| Item | PC-02 EXECUTION-01 §7 directed a **≤ 25** confidence-family taxonomy; ADDENDUM-05A's non-repeated taxonomy remains live of record. Seven families are now **demonstrated in live evidence** (Historical-Belief · Historical-Interpretation · Scientific-Model · Scientific-Consensus · Observed · Measured · Modelled — accepted by S6-DISPOSITION-01-R1 §6). **No canonical registry act listing the bounded family set exists.** |
| Risk if unresolved | Families accrete per-descriptor without a governed vocabulary ceiling; the orthogonality rule (Family ≠ Value) is enforced structurally but the family *set* itself is ungoverned. |
| Classification | **Resolve During LRV** |
| Venue recommendation | **LRV** — Authority register act fixing the canonical family set (the seven demonstrated families plus any the Authority adds, bounded ≤ 25); binding-time vocabulary validation then enforces the registry. |

## R-9 — Preservation Estate Inclusion of the Conditioned and Disease Estates

| Field | Record |
| --- | --- |
| Item | S4-DISPOSITION-01 §9 directs inclusion of the LRV evidence chain within the future **Lattice Realisation Validation Preservation Estate** (LRV-H1 · LRV-H1-A1 · Journal Runtime Realisation · Descriptor Runtime Realisation "and all related evidence journals"). The estate has since grown materially: EX-K1-R1 · EX-SUN-R1 · S5-R1 (echo + live + captures) · PCX-D7 · EX-P5 (deterministic + live + captures) · LRV-RA-01 · all journals and comparative reports. |
| Risk if unresolved | Write-once evidence outside the preservation estate is vulnerable to workspace loss; the uncommitted posture concentrates risk. |
| Classification | **Resolve During WS-F** |
| Venue recommendation | **WS-F** — preservation audit takes custody of the full estate inventory; LRV-side action is limited to maintaining the inventory of record. |

---

## Register Summary

| Classification | Rows |
| --- | --- |
| Resolve During LRV | R-1, R-2, R-3 (Authority-act-dependent), R-7, R-8 |
| Resolve During LRV2 | R-5, R-6d |
| Resolve During WS-F | R-4, R-6e, R-9 |
| Resolve During WS-S | R-6f |
| Accept As Future Concern | R-6a, R-6b, R-6c (for the LRV plane; validation venue LRV2) |

**Zero rows are blockers to LRV corpus continuation.** R-1/R-2 are the only rows with near-term implementation cost; both are additive and evidence-neutral. R-3/R-8 require Authority register acts and are surfaced for commissioning alongside the authorised corpus continuation (S6-DISPOSITION-01-R1 §11).

## Carried to the Authority

1. Determination of the classification and venue for each row (recommendations above are the executor's).
2. Whether to commission the two register acts surfaced by this register: **PerspectiveInterpretations typing/vocabulary** (R-3) and the **bounded confidence-family registry** (R-8).
3. Whether R-1 (family journal visibility) should be implemented during LRV or accepted as a future concern (DIS-O1 recorded it as acceptance-neutral).
4. Whether the RAT-PCX-G7 / ADDENDUM-03 §6 closure addendum (R-7) should be produced before further corpus execution.

---

**Posture:** LRV-RISK-01 CANDIDATE filed against the minimum review set R-1..R-6 plus R-7..R-9 surfaced from the record; every item classified and venue-recommended; zero LRV blockers; COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded. No commits.

---

## Addendum (2026-12-08) — Determinations A–D Resolution Record

Recorded against the Authority determination record LRV-RISK-01 Resolution Record (AUTHORITY DETERMINATIONS, filed of record). This addendum records realisation posture only; classifications and dispositions remain the Authority's.

| Row | Determination of record | Realisation posture |
| --- | --- | --- |
| R-1 (Confidence-Family Journal Visibility) | **RESOLVE DURING LRV** — J-4 must surface Confidence Families | **Resolved-realised**: J-4 input-artefact family visibility implemented in `internal/journal` + `cmd/lrv` (Determination A). Digest-neutrality over the recorded estates verified by echo: EX-SUN-R1 36/36 and EX-K1-R1 3/3 run digests byte-match under the realised runtime (`lattice/.../LRV-VOCAB50-ECHO-VERIFICATION/`); comparative reports digest-identical |
| R-2 (PerspectiveConfidenceProfiles Typing) | resolved-realised earlier | **Resolved-realised**: operator surface typed `map[string]confidence.Profile`; contract surface remains `map[string]any` (generated, import-cycle boundary) with typed `confidence.Profile` values materialised post-gate — dual-posture pattern of record; closed-surface gate at craft, assertion path and persistence providers |
| R-3 (PerspectiveInterpretations Typing) | **COMMISSION AUTHORITY REGISTER ACT** | **Act commissioned, review approved, typing realised**: AUTHORITY-ECOS-F-15-LRV-REGISTER-ACT-01-REVIEW-01 → eight-class interpretation vocabulary APPROVED (GOVERNANCE-DISPOSITION-01 §2); typed `Interpretation` contract + `NormaliseInterpretations` closed-surface gate wired at operator craft, assertion path and persistence providers (`craft_interpretations_test.go` golden + refusals); digest-neutral over the recorded estate (echo evidence above) |
| R-8 (Confidence-Family Registry) | **COMMISSION AUTHORITY REGISTER ACT** (≤25 → ≤50; full list to Authority before filing) | **Act commissioned, registry approved and realised**: full 50-family list provided and approved (GOVERNANCE-DISPOSITION-01 §4; Epidemiological + Genomic RETAIN §5); runtime `FamilyVocabulary` extended to exactly 50 with bound test updated (`TestFamilyVocabularyBound`); CFR-R1 five registry properties carried in the registry review of record |
| R-7 (PCX-D7 Closure) | **RESOLVE DURING LRV** — closure addendum only | **Closed**: PCX-D7-CLOSURE-01 executed (PCX-C1..C3); GOVERNANCE-DISPOSITION-01 §6 — Perspective Conditioning COMPLETE · ACCEPTED · RETIRED |
| R-4, R-9 | WS-F (unchanged) | Carried per classification of record |
| R-5, R-6a–d | LRV2 (unchanged) | Carried per classification of record |
| R-6e | WS-F (unchanged) | Carried per classification of record |
| R-6f | WS-S (unchanged) | Carried per classification of record |

**Register posture after this addendum:** every Resolve-During-LRV row (R-1, R-2, R-3, R-7, R-8) is resolved-realised or closed with executable evidence; zero LRV-blocking rows remain; LRV2/WS-F/WS-S rows carry forward unchanged.
