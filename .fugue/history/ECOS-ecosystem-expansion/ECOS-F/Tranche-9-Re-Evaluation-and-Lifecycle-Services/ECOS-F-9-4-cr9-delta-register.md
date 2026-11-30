# ECOS-F:9:4 — CR-9 Delta Register (Realisation Deltas ΔR-1..ΔR-16)

> Work unit: **ECOS-F:9:4** — RE-EVALUATE Engine Realisation.
> Commission: **AUTHORITY-ECOS-F-9-4-COMMISSION-01** (verbatim at this
> directory: `AUTHORITY-ECOS-F-9-4-COMMISSION-01.md`). Date: 2026-11-27.
>
> **IMPLEMENTATION RECORD — FIRST CODE-WRITING WORK UNIT OF ECOS-F:9.**
> This deliverable produces the CR-9 classification register for every
> delta introduced by the realisation (commission D-5/D-6 obligation;
> AC-9-4-14/15 support; D-CON-1 CR-9 authorised-behavioural-delta
> discipline, per the :8:3/:8:9 precedent). It classifies deltas; it
> introduces no behaviour beyond the classified set, amends no doctrine,
> no ADR and no D-CON register, modifies no BX-9 exclusion and no SR
> requirement, and reopens no accepted determination.

---

## 1. Commission question answered

CR-9 (D-CON-1) is the conformance principle **conformance ≠ total
realisation**: consuming a certified surface conforms to it without
totally realising it, and every delta a class introduces against
certified machinery is classified rather than silently assumed. :9:2
D-5 and :9:3 D-5 mapped the constraints at specification grade; :9:3
left the register unpopulated because no implementation activity was
authorised. ECOS-F:9:4 realised the S-1 engine in code; realisation
necessarily introduces concrete deltas against the certified estate
that no specification-grade record covers. This register classifies
each such delta. Every entry states: classification, **revision
impact** (none — the register stays Revision 14, additive in-14 only),
and **fail-closed impact** (no weakening of any fail-closed posture, no
new failure class). Every file fact was verified by direct reading
before citation.

## 2. Register construction rule and classification values

The delta set is enumerated from what the realisation actually touched:
the new family contract and registered class, the generated contract
surface, the generated fixture estate, the corpus-constant test
maintenance, the new package and demonstration CLI, the trigger-origin
wire-form decision, the outcome-class token decision, the two scan
vocabularies, the pause vocabulary, the RI-4/RI-5 posture, the
two-grade admissibility classification, the A-1 enforcement point, the
non-understanding digest pins, the additive enumeration accessors and
the duplicate-evaluation posture. No delta is unclassified; no
classification introduces behaviour. Classification values are consumed
from ECOS-CON-ADM-01 §3/§4 and the :8:9 precedent (none invented):
**Conformant**, **Conformant (generated, verify-clean)**, **Conformant
(assertion maintenance, behavioural no-op)**,
**Authorised-behavioural-delta candidate → conformant, no widening**,
plus the realisation-grade value **Realisation of an accepted
obligation** (the delta is the concrete mechanism chosen for an
obligation the accepted corpus already imposes, per the :8:1 D-2 §5
posture: a requirement is never a mechanism) and **Documented
adaptation** (a mechanism choice with a recorded divergence rationale,
flagged for Authority review).

## 3. CR-9 classification register (ΔR-1..ΔR-16)

### ΔR-1 — New family file F-ECOS-R and the ECOS-REEVAL register class (45th class)

| Field | Classification record |
|---|---|
| Delta | New family contract `contracts/families/f-ecos-reeval.yaml` (family id F-ECOS-R) carrying one class, **ECOS-REEVAL** (Re-Evaluation Record), `status: field-level-implemented`, `generation: active`, with the owning ADR/determination chain (ECOS-F:9:2 D-1..D-8; ECOS-F:9:3 D-1..D-8; AUTHORITY-M-7-DEFINITION-01; AUTHORITY-ECOS-F-9-1-REVIEW-01; AUTHORITY-ECOS-F-9-2-REVIEW-01; AUTHORITY-RC-9-0-1-DISPOSITION-01). ECOS-REEVAL becomes the 45th registered class |
| Surfaces | `contracts/families/f-ecos-reeval.yaml` (whole file); crosswalk/manifest regeneration (ΔR-2); the seam prefix list is **not** touched — `ECOS-` is already carried by the seam/register from :8:9 ΔR-1 (family header L16–20 records this) |
| Classification | **Authorised-behavioural-delta candidate → conformant, no widening** — the ratified F:9 specification estate (:9:2 REQ/RI/RO/PO/LC + :9:3 lifecycle/integration/certification estates) is being admitted to machinery whose per-family behaviour is otherwise unchanged; the family file is exactly the act the accepted specification estate requires of its realisation. No existing class, prefix or scheme is altered |
| Revision impact | **None.** Register stays **Revision 14, additive in-14**: `go run ./cmd/registergen -verify` → `REGENERATION GATE: PASS (empty diff)`; the revision is sourced from `registryseam.RegisterRevision` and never invented (`artefact.go` L25–33 refuses unsourced revisions) |
| Fail-closed impact | **No weakening.** The class brings 17 INV-9 invariants (INV-9-1..17) whose violation paths are typed and fail closed (FF-8/FF-9/FF-10 posture; F-5/F-6 scan refusals); no failure class is removed and no rejection rule relaxed |
| Provenance | :9:2 D-1..D-8 and :9:3 D-1..D-8 (specification estate); family file read and verified; regeneration gate PASS |

### ΔR-2 — Generated contract surface: `gen.Reeval`, class doc, manifest and crosswalk

| Field | Classification record |
|---|---|
| Delta | The generated register artefacts gained the ECOS-REEVAL class: `internal/contract/gen/latticecontracts_gen.go` (+51 lines — the `gen.Reeval` type at L95–113 with fields Trigger Origin (string carriage), Pinned Inputs, Requested Scope, Outcome Class, Evaluation Basis, Governance Routing Record, Replay Context, Canonical Evaluation Digest, Authority, Provenance, Supersedes, Derived From, Metadata); generated class document `docs/contracts/generated/ECOS-REEVAL.md`; `docs/contracts/generated/manifest.md` and `crosswalk.md` regeneration rows (45th class; derivation status 44 field-level implemented) |
| Surfaces | The generated contract layer (`internal/contract/gen`); the generated documentation estate produced by `cmd/registergen` |
| Classification | **Conformant (generated, verify-clean)** — the artefacts are register-derived generation output, not hand-authored semantics; the regeneration gate passes with empty diff (`REGENERATION GATE: PASS (empty diff)`) |
| Revision impact | **None** — Revision 14, additive in-14; generated at Rev 14 |
| Fail-closed impact | **No weakening.** Generation output only; no rule relaxed, no failure class added |
| Provenance | File diffs read and verified; regeneration gate PASS |

### ΔR-3 — Generated fixture estate: 14 ECOS-REEVAL fixtures + index rows

| Field | Classification record |
|---|---|
| Delta | The generated validator-fixture estate gained the ECOS-REEVAL class: **14** generated fixtures (`tests/fixtures/generated/ecos-reeval-*.yaml`) — 2 positive (`positive-full`, `positive-ref-layers`), 12 negative (`unknown-field`, `missing-required`, `cardinality`, `ref-untyped`, `ref-wrong-type`, `ref-embedding`, `ref-locator-malformed`, `ref-designation-vocabulary`, `ref-null`, `malformed-value`, `yaml-profile-alias`, `version-violation`) — plus 14 corresponding index rows in `tests/fixtures/generated/index_gen.yaml` (+40 lines, expected accepted/rejected with `expected_rule` per row) |
| Surfaces | The generated estate produced by `cmd/registergen`; the fixture corpus consumed by validator/certification/layering tests |
| Classification | **Conformant (generated, verify-clean)** — register-derived generation output; the regeneration gate passes with empty diff |
| Revision impact | **None** — Revision 14, additive in-14 (each fixture carries `revision: 14`) |
| Fail-closed impact | **No weakening.** The 12 negative fixtures are fail-closed demonstrations of the existing rejection rules (E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-REF-TYPING, E-ENUM-MEMBERSHIP, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION); no rule relaxed, no failure class added. The `ref-null` fixture extends reference-typing coverage additively beyond the :8:9 set |
| Provenance | Fixture files enumerated and counted directly (**14**, not an inherited claim); index diff verified |

### ΔR-4 — Corpus-constant test maintenance (45-class register population)

| Field | Classification record |
|---|---|
| Delta | Hardcoded corpus constants updated for the 45th class family: `internal/behaviour/integration_test.go` L165–174 (`45 / 44 / 1` classes/implemented/determined; **305** invariants); `internal/semantic/engine_test.go` L65–110 (`45/44/1`; `305`; `KindDoctrineBound: 255`; matrix `rows != 305`); `internal/registergen/generate_test.go` L24–31 (full 45-class register population) |
| Surfaces | The three test files cited; the realised corpus they assert |
| Classification | **Conformant (assertion maintenance, behavioural no-op)** — the tests assert the realised state of the corpus; the constants track the corpus. No production code, no register content and no doctrine is touched |
| Revision impact | **None** — Revision 14, additive in-14; the 45/44/1, 305 and 255 counts are the realised in-14 corpus state |
| Fail-closed impact | **No weakening.** The assertions are strengthened coverage of the additive state (a wrong count fails the suite loudly); no failure class changes |
| Provenance | All three diffs read and verified (figures cited are the verified values); suites pass (`internal/semantic`, `internal/behaviour`, `internal/registergen`) |

### ΔR-5 — New `internal/reeval` package and demonstration CLI `cmd/reeval`

| Field | Classification record |
|---|---|
| Delta | New capability package `internal/reeval/` (11 files: `identity.go`, `outcomes.go`, `inputs.go`, `trust.go`, `admission.go`, `artefact.go`, `engine.go`, `governance.go`, `replay.go`, `evidence.go`, `reeval_test.go`) plus demonstration CLI `cmd/reeval/main.go` (byte-reproducible transcript; flags `-root`, `-evidence-out`) |
| Surfaces | The layering consumed unchanged: generated contract layer (`gen.Reeval`), provider layer (`internal/store`, `internal/store/fs` — certified pipeline Construct → Ingest → Validate → Arbitrate → Coerce), seam layer (`internal/registryseam` — consumed, never widened), and the two class paths consumed additively (ΔR-15) |
| Classification | **Authorised-behavioural-delta candidate → conformant, no widening** — a new class path attached to the canonical stage names: no new pipeline stage, no new resolution pathway, no new failure class; every class check is a typed narrowing addition. No existing semantic is altered (the two additive `Enumerate` accessors are ΔR-15) |
| Revision impact | **None** — Revision 14, additive in-14; the package sources the revision from the seam (`registryseam.RegisterRevision`) and never invents one |
| Fail-closed impact | **No weakening.** The package's entire failure surface is typed and fail closed (ET-1/ET-2 taxonomy; FF-8/FF-9/FF-10; F-5/F-6 refusals) with refusals persisting nothing (INV-9-8); 15/15 package tests PASS and the live CLI execution is byte-reproducible (D-7/D-8) |
| Provenance | Commission D-1..D-5; package files read and verified; `go test ./internal/reeval/` → `ok` |

### ΔR-6 — Trigger Origin string carriage (wire-form decision)

| Field | Classification record |
|---|---|
| Delta | Trigger Origin is realised in the generated contract type as a **string** carriage (`TriggerOrigin string`, `gen.Reeval` L100) while the family contract types the field as `RecordReference` (mapping `{target_class, identifier}`): the wire boundary parses/renders the deterministic `<class>:<identifier>` form — `parseTriggerOrigin`/`renderTriggerOrigin` (`inputs.go` L145–168), `wireReeval` conversion (`artefact.go` L145–243). Malformed forms (no colon, leading/trailing colon, a second colon in the identifier) fail closed typed FF-8 |
| Surfaces | Family contract `f-ecos-reeval.yaml` L129–137 (`type: RecordReference`; `value_rule` typed reference only); generated type L100; `artefact.go` `toWire`/`fromWire` |
| Classification | **Realisation of an accepted obligation** with a **documented adaptation** — the accepted obligation is INV-9-15 typed-reference linkage (never an embedded copy, never a discovery expression, never a locator). The string carriage is the deterministic internal form; the persisted wire form is exactly the RecordReference mapping the contract validates, so the contract surface is conformant. The render/parse round-trip is total for well-formed values and typed-FF-8 otherwise. **Authority flag:** the divergence between generated-type carriage (string) and contract type (RecordReference mapping) is recorded here for review; if the Authority prefers a native mapping carriage in the generated type, that is a contract-surface revision requiring a separate authority act |
| Revision impact | **None** — Revision 14, additive in-14; the persisted document is the contract-conformant mapping form |
| Fail-closed impact | **No weakening.** Every malformed string form fails closed typed (FF-8) before persist; a valid form round-trips byte-identically (Coerce posture). No failure class added |
| Provenance | `inputs.go` L145–168; `artefact.go` L145–243; family L129–137 — read and verified; T-DARK-1 exercises the malformed forms |

### ΔR-7 — Outcome Class token realisation and the RO-2-as-record-carriage decision

| Field | Classification record |
|---|---|
| Delta | The closed outcome space (RO-1..RO-5, INV-9-12) is realised as the typed token set (`outcomes.go` L9–42; `isOutcomeClass`; contract membership enforced at admission). The RO-2 outcome is realised as **record carriage**: every evaluated request produces exactly one durable ECOS-REEVAL record regardless of classification (INV-9-12), so at :9:4 the admitted record itself satisfies the exactly-one-RO-2-record-per-evaluated-request obligation; the RO-2 token remains a member of the closed space and is demonstrated at admission grade (the `positive-full` fixture and the corpus tally treat RO-2 as the record outcome) |
| Surfaces | :9:2 D-3 (closed outcome space; AD-4 of the :9:2 review); `outcomes.go`; family INV-9-12 |
| Classification | **Realisation of an accepted obligation** — the closed outcome space and the exactly-one-record invariant were accepted at :9:2 grade; the record-carriage decision is the concrete mechanism chosen for RO-2 at engine grade. The choice is recorded, not silently absorbed: RO-2's engine-grade semantics (a distinct engine-emitted classification) remain available to :9:5 machinery without changing the closed space |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** Outcome Class outside the closed set is inadmissible (NSR-7 posture, FF-9/FF-8); T-DARK-5 demonstrates refusal of undefined outcomes. No failure class added |
| Provenance | `outcomes.go` read and verified; D-4 (outcome realisation deliverable); T-GOLD-1 corpus tallies verified |

### ΔR-8 — trustMarkers scan vocabulary (verbatim copy from the certified understanding estate)

| Field | Classification record |
|---|---|
| Delta | The INV-9-13 must-not-travel obligation is realised as the `trustMarkers` token list (`admission.go` L204–216) — **consumed verbatim** from the certified understanding estate's V-4 realisation (:8:6/:8:9 ΔR-6 vocabulary; no new trust vocabulary invented). Scans run over the six structured carriage surfaces (`carriageSurfaces` L272–281; `checkMustNotTravel` L238–248) and, at grade-2, over the request scope (`engine.go` L188–193) |
| Surfaces | INV-9-13 (F-5 posture); :8:9 ΔR-6 (source vocabulary); the six structured surfaces |
| Classification | **Realisation of an accepted obligation** — the obligation (no trust content travels) was accepted at :9:2/:9:3 grade; the verbatim copy preserves cross-class scan consistency. The scan is key-vocabulary based, deterministic, and never evaluates values (INV-9-13 posture; the VL-22 value-content coverage limitation remains recorded at its FCQR destination) |
| Revision impact | **None** — Revision 14, additive in-14; class-local scan policy |
| Fail-closed impact | **No weakening.** A hit is a typed FF-9 refusal persisting nothing; a clean record passes unchanged; no failure class added |
| Provenance | `admission.go` L204–248 read and verified; T-DARK-3/T-DARK-4 exercise the refusal paths |

### ΔR-9 — machineryMarkers scan vocabulary (documented adaptation)

| Field | Classification record |
|---|---|
| Delta | The INV-9-14 absence-guarantee obligation is realised as the `machineryMarkers` token list (`admission.go` L218–236) — a **documented adaptation** of the understanding estate's V-5 set: the tokens `governance`, `lifecycle`, `re-evaluate`, `reevaluate`, `scheduling`, `stimulus`, `projection` and `visibility` are **removed** (they appear in this class's own normative vocabulary — governance-routing, evaluation-basis, lifecycle-scope surfaces — and would false-positive) and machinery-ownership forms are **added** (`distributed execution`, `federation runtime`, `mesh propagation`, `scheduler`, `scheduling engine`, `stimulus engine`, `projection engine`, `trust cache/caching/storage/persistence`, `layer-a`) |
| Surfaces | INV-9-14 (F-6 posture; BX-9-2..9; SR-4); `checkAbsenceGuarantees` L250–260; grade-2 scope scan (`engine.go` L194–199) |
| Classification | **Realisation of an accepted obligation** with **documented adaptation** — the class's own normative surfaces legitimately carry lifecycle vocabulary; the adaptation narrows the scan to machinery *ownership* forms so the guarantee remains meaningful without self-refusal. The removed tokens are exactly the class's own carriage vocabulary; the added tokens target the machinery the record must never own. Scan remains key-based and deterministic |
| Revision impact | **None** — Revision 14, additive in-14; class-local scan policy |
| Fail-closed impact | **No weakening.** A hit is a typed FF-8 refusal persisting nothing; the machinery forms the guarantee targets (`engram`, distributed-execution forms, engine forms, trust-caching forms, Layer-A) are all still refused. No failure class added |
| Provenance | `admission.go` L218–236 read and verified; adaptation rationale recorded in the source comment; T-DARK-3 (trust-caching attempts → FF-8 via machineryMarkers) exercises the path |

### ΔR-10 — pauseMarkers scan vocabulary (derived A-7 realisation)

| Field | Classification record |
|---|---|
| Delta | The A-7 pause-respect obligation is realised as the `pauseMarkers` token list (`inputs.go` L122–143) — derived from the recorded paused capabilities carried unlifted into ECOS: ADR-RX-01 implementation (P1); cluster execution/activation + unfencing authority (P1; expired grant); provider-path transport / CLI Mode B surface authority (C7); HITL-4 multi-node networked distributed-execution validation. The scan runs on request-scope keys only (grade-1, `engine.go` L233–248): a hit resolves to a **RO-5 first-class outcome** with typed deficiency `DEF-A-7-PAUSE` routed to governance — never a pause evaluation and never a pause lift (PO-8; BX-9-6) |
| Surfaces | A-7; BX-9-6; SR-5 posture; the programme pause record (thirteen standing pauses UNLIFTED); `f-ecos-reeval.yaml` INV-9 catalogue |
| Classification | **Realisation of an accepted obligation** with **documented adaptation** — the accepted corpus obliges pause respect but records no realisation vocabulary; the marker set is the concrete deterministic mechanism derived from the recorded pause subjects. **Authority flag:** the authoritative thirteen-pause enumeration remains a programme-record concern; this vocabulary is a request-scope key check derived from that record, not a definition of it. If the pause record evolves, the vocabulary requires maintenance (a covered, deterministic, additive act) |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** The condition fail-closes *into the typed outcome space* (RO-5 + DEF-A-7-PAUSE, routed to governance as data) rather than widening; T-GOLD-1/T-DARK-4 exercise it. No failure class added |
| Provenance | `inputs.go` L122–143; `engine.go` L233–248 — read and verified; T-GOLD-1 RO-5 example and T-DARK-4 boundary corpus |

### ΔR-11 — RI-4/RI-5 unrepresentability posture and family-note divergence (correction candidate)

| Field | Classification record |
|---|---|
| Delta | RI-4 (lifecycle events) and RI-5 (stimulus events) possess **no register class at Revision 14** and are therefore unrepresentable in the closed typed target set: `inputClasses` admits exactly ECOS-UNDERSTANDING (RI-1), FA-ASSERTION (RI-2), FB-GOVERNANCE-RECORDS (RI-3), FF-EVOLUTION-CANDIDATE (RI-6) (`inputs.go` L17–47); an RI-4/RI-5 reference is refused as out-of-set (FF-8, grade-2) — the documented honest fail-closed realisation; S-2 machinery belongs to ECOS-F:9:5 |
| Surfaces | `inputs.go` L9–26 (package comment), L40–47; family contract `f-ecos-reeval.yaml` L129–137 |
| Classification | **Realisation of an accepted obligation** (the closed target set is the contract's `typed_targets`; RI-4/RI-5 have nothing to target) **plus a recorded divergence**: the family contract note (L137) describes RI-4 as "execution outcomes" and RI-5 as "determinations", but the accepted :9:2 input model (ECOS-F-9-2-d2-input-model.md, adopted AD-3 of the :9:2 review) numbers RI-2 = execution outcomes, RI-3 = determinations, RI-4 = lifecycle events, RI-5 = stimulus events. The code comment follows the :9:2 numbering (governing); **the family note is a labelling divergence** |
| Revision impact | **None** — Revision 14, additive in-14. **Family YAML untouched:** the note divergence is recorded here as a **correction candidate** for Authority disposition; no self-authorised edit is made |
| Fail-closed impact | **No weakening.** The refusal is typed and fail closed; no failure class added |
| Provenance | `inputs.go` and family L132–138 read and verified; :9:2 D-2 (governing numbering) consulted |

### ΔR-12 — Two-grade admissibility classification (grade-2 typed refusal; grade-1 RO-5)

| Field | Classification record |
|---|---|
| Delta | The A-1..A-7 admissibility model is realised as a **two-grade classification**: **grade-2** = request-shape conditions under which no admissible ECOS-REEVAL record could exist — zero pinned inputs (A-5), untyped/out-of-set/discovery-expression references (A-2; INV-9-2/9-15), an empty requested scope (the contract requires a non-empty mapping), trust vocabulary in scope keys (A-3 posture), machinery vocabulary in scope keys (A-6 posture) — each a typed FF-8/FF-9 refusal with nothing persisted and no record minted (`engine.go` `checkGradeTwo` L159–201); **grade-1** = estate conditions — dangling reference (A-1) and pause-gated scope vocabulary (A-7) — which resolve to a **RO-5 first-class outcome** plus a typed deficiency (`DEF-A-1-EXISTENCE` / `DEF-A-7-PAUSE`) routed to governance (`derive` L209–248) |
| Surfaces | :9:2 D-2 §A (A-1..A-7); REQ-9-10 (typed evaluation failure); INV-9-11 (fail-closed completeness; silence never an outcome) |
| Classification | **Realisation of an accepted obligation** — the accepted corpus fixes the failure surfaces but not the grade partition; the partition is the concrete mechanism preserving both fail-closed postures (nothing persists on request-shape failure; estate conditions surface as first-class reviewable outcomes rather than silent errors). The empty-scope grade-2 condition derives from the contract's non-empty-mapping requirement (the request frame carries the admission posture forward) |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** Both grades fail closed: grade-2 typed, grade-1 into the closed outcome space. Rule order is fixed (grade-2 → grade-1 → E1 → E2 → E3) and deterministic. No failure class added |
| Provenance | `engine.go` L159–248 read and verified; T-DARK-1 (grade-2) and T-GOLD-1 (grade-1 RO-5) exercise both grades |

### ΔR-13 — A-1 existence enforcement point (admission-never-resolves)

| Field | Classification record |
|---|---|
| Delta | A-1 (certified existence) is enforced at the **engine gate**, not in admission: existence is checked against the certified estate during derivation (`derive` L210–232, via `store.Exists`), before record construction; admission itself never resolves references (it validates carriage shape and typed-reference form only — `checkReferences` L143–202 enforces typing, never existence). The family note for Trigger Origin (L137) records "dangling/stale triggers fail closed typed **at admission and use**" |
| Surfaces | :9:2 D-2 §4 posture (admission never resolves references — inherited from the :8:3 admission discipline); family L137 note |
| Classification | **Realisation of an accepted obligation** with a **documented interpretation** — the accepted admission discipline fixes that admission never resolves or matches references, so existence evaluation is necessarily use-time (engine-grade); the engine gate implements exactly that, and the dangling condition surfaces as RO-5 (grade-1), a first-class reviewable outcome. **Authority flag:** the family note's "at admission and use" phrasing is interpreted as "at admission (shape) and use (existence)"; if the Authority prefers stricter note wording, that is a family-note correction candidate (with ΔR-11), not a behavioural change |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** The dangling condition cannot reach persistence: it resolves to RO-5 with `DEF-A-1-EXISTENCE` and a typed deficiency, and the admission gate would refuse any record whose references are untyped. T-GOLD-1 RO-5 example demonstrates the path. No failure class added |
| Provenance | `engine.go` L210–232; `admission.go` L143–202; family L137 — read and verified |

### ΔR-14 — Non-understanding input digest pins (identity-carriage posture)

| Field | Classification record |
|---|---|
| Delta | The fully-pinned replay context (REQ-9-08; INV-9-16) pins per-input digests: for ECOS-UNDERSTANDING inputs the certified canonical digest is pinned (`understanding.ComputeDigest`); for every other input class (FA-ASSERTION, FB-GOVERNANCE-RECORDS, FF-EVOLUTION-CANDIDATE — which expose no digest surface at Revision 14) and for dangling references in the RO-5 posture, the pin is the **honest identity carriage** `identity-carriage:<class>:<identifier>` — never an invented digest (`engine.go` `replayContext` L478–498) |
| Surfaces | REQ-9-08; INV-9-16 (fully pinned replay, nil-resolver valid); the narrowed digest-claim posture inherited from VL-10 (digest presence demonstrated; digest validation partially demonstrated) |
| Classification | **Realisation of an accepted obligation** with a **documented adaptation** — the accepted corpus obliges full replay pinning without a digest mechanism for the non-understanding classes; the identity carriage is the deterministic, honest pin (a divergence from a uniform digest pin is recorded, not silently absorbed). The inherited narrowed digest-claim posture is preserved: no digest-validation claim is made beyond the understanding-class surface |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** Every input is pinned (nothing unpinned, nothing approximated); a non-pinnable input is never silently skipped. No failure class added |
| Provenance | `engine.go` L478–506 read and verified; CLI replay transcript (`carried == recomputed, match=true`) |

### ΔR-15 — Additive `Enumerate` accessors on the understanding and assertion paths

| Field | Classification record |
|---|---|
| Delta | `Path.Enumerate()` added additively to `internal/understanding/artefact.go` L161–171 and `internal/assertion/path.go` L108–118 (+22 lines each): read-only listing of persisted records in canonical enumeration order via the provider's declared `store.Enumerate` surface, consumed by the E1 successor-detection rule |
| Surfaces | The certified Scoped Read-Path Enumeration posture (ECOS-F:6); the two class paths consumed unchanged otherwise |
| Classification | **Conformant (additive accessor, CR-9 additive posture)** — the accessors consume the provider's declared enumeration surface, never widen it; they add no write path, no resolution pathway and no new failure class. `internal/reeval.Path.Enumerate` (L101–120) is the same pattern within the new package (covered by ΔR-5) |
| Revision impact | **None** — Revision 14, additive in-14; understanding/assertion semantics otherwise unchanged |
| Fail-closed impact | **No weakening.** Read-only; enumeration failures are typed; no existing method altered. Neighbour suites pass unchanged (`internal/understanding`, `internal/assertion`) |
| Provenance | Both diffs read and verified (+22 lines each, additive only) |

### ΔR-16 — Duplicate-evaluation ET-1 refusal as intended posture

| Field | Classification record |
|---|---|
| Delta | A re-evaluation of an identical request against the unchanged certified estate produces the **identical record identity** (the record identity is a pure function of the request fingerprint — trigger, ordered inputs, scope, resolved rule — `engine.go` L348–410); re-admission therefore meets the certified ET-1 duplicate refusal, which is the **intended fail-closed posture**: determinism means an identical evaluation is already recorded (`engine.go` package documentation L39–43) |
| Surfaces | REQ-9-03 (determinism); INV-9-4 (pinned ordered input set, never ambient state); the certified Arbitrate duplicate discipline (ET-1) |
| Classification | **Realisation of an accepted obligation** — determinism (REQ-9-03) plus the certified duplicate discipline together fix this posture; the identical-identity property is the demonstration of determinism, and ET-1 is the certified refusal doing its job. Idempotency at engine grade (return the existing record on duplicate) remains available to :9:5 lifecycle machinery without changing admission |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** ET-1 is the certified catalogue refusal; nothing is overwritten, nothing is silently duplicated. No failure class added |
| Provenance | `engine.go` L39–43, L348–410 read and verified; T-GOLD-2 byte-identity corpus |

## 4. Register completeness statement

- **Every realisation delta classified.** The delta set is exactly
  ΔR-1..ΔR-16: the new family/register class (ΔR-1), the generated
  contract surface (ΔR-2), the generated fixture estate (ΔR-3), the
  corpus-constant test maintenance (ΔR-4), the new package/CLI (ΔR-5),
  the trigger-origin wire form (ΔR-6), the outcome-class/RO-2 decision
  (ΔR-7), the two scan vocabularies (ΔR-8/ΔR-9), the pause vocabulary
  (ΔR-10), the RI-4/RI-5 posture and family-note divergence (ΔR-11),
  the two-grade admissibility partition (ΔR-12), the A-1 enforcement
  point (ΔR-13), the non-understanding digest pins (ΔR-14), the
  additive enumeration accessors (ΔR-15) and the duplicate-evaluation
  posture (ΔR-16). No other admission-affecting behaviour was
  introduced by ECOS-F:9:4; any future admission behaviour outside this
  set is new Realisation Activity under D-CON-1 and requires separate
  authority commissioning.
- **No stage extension anywhere.** The certified pipeline stages were
  consumed unchanged; no delta constructs candidate sets, consults
  authority for grants, enacts reconsideration, invokes capability or
  touches distributed machinery (SI-1 remains binding).
- **Register stays Revision 14, additive in-14** — verified by the
  regeneration gate PASS and the in-14 corpus constants (ΔR-1, ΔR-4,
  ΔR-3).
- **No fail-closed weakening, no new failure class** — verified per
  entry above and by the 15/15 package tests including the full dark
  corpora (D-7).
- **Relation to prior registers:** the :8:9 ΔR-1..ΔR-9 records (Tranche
  8) remain valid and are consumed unchanged; this register adds the
  F:9 realisation deltas and reclassifies nothing. The `ECOS-` family
  prefix admission (:8:9 ΔR-1) is reused, not repeated.

## 5. Namespace registration recommendation (Authority flag — not self-authorised)

Commission §5 permits preparation of a registration recommendation;
actual approval remains an Authority act. The realisation demonstrates
a **stable namespace requirement**: the class identity is the fixed
tuple `ecos/reeval/re-evaluation-record@1.0.0` (`identity.go`
L69–102; INV-9-1 pins the namespace, never free text), every admitted
record carries it, and the demonstration CLI, fixtures and contract
surface all consume it. **Recommendation:** the Authority may consider
registering `ecos/reeval` as part of :9:4 implementation review or
deferring registration to :9:5/:9:6 certification assembly. Nothing
herein registers the namespace; `NamespaceReeval` remains the
PROPOSED constant pending that act (AUTHORITY-ECOS-F-9-2-REVIEW-01
AD-9 posture preserved).

## 6. Explicit non-claims

- This register classifies; it does not authorise, certify or validate.
  Classification is conformance evidence for Authority review (CR-9
  discipline; D-CON-1).
- No routed concern is proceeded against or resolved here; the settled
  corpus (BX-9-1..9, SR-1..SR-7, REQ-9-01..10, RI/RO/PO/LC/NSR estates,
  B-1..B-5, CR-5, M7-1..M7-10, INV-8/INV-9 catalogues) was consumed
  unchanged. M-7 remains unachieved.
- The three Authority flags recorded above (ΔR-6 trigger-origin
  carriage, ΔR-9/ΔR-10 vocabulary adaptations, ΔR-11/ΔR-13 family-note
  interpretation and divergence, §5 namespace recommendation) are
  submissions for review, not dispositions.
- Nothing herein is Certified or Validated; final certification and
  ECOS-F:9:V-01 remain the Authority's and the validation stage's acts.

*End of CR-9 delta register (ECOS-F:9:4).*
