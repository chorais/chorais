# D-REAL-LAT-10 — Implementation Changes Inventory

**Deliverable:** D-REAL-LAT-10
**Commission:** AUTHORITY-REAL-LAT-03-COMMISSION-01 (REAL-LAT-03)
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-03 (PL-4 Trust Layer A And Provenance Chain)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice`
**Register revision:** 13 (`contracts/register.yaml`, `register.revision`)
**Date:** 2026-11-26

This document inventories **every file changed by REAL-LAT-03** and why. The lattice working tree is intentionally uncommitted and also carries the prior PL-1..PL-3 realisations; the cumulative `git diff --stat` vs HEAD reads 515 files, +3614/−703. Figures below are the REAL-LAT-03 deltas (tracked files: from `git diff --numstat`; new files: `wc -l`).

**Nothing was committed. No file outside this commission's mandate was touched. `docs/adr/` and all doctrine records are untouched (AC-RLAT3-8).**

---

## 1. Register and generator (the contract-change entry point)

| File | Change | Why |
|---|---|---|
| `contracts/register.yaml` (+223/−4) | Revision 12→13; revised date; revision-13 note; three new machinery blocks after `enumeration_authority` / before `families_dir`: `provenance_chain` (PR-1..PR-6 with verbatim questions, surfaces, carriage_model, per-element surface_notes), `authority_trust` (claim surface `Authority`/`StructuredRecord`, failure classes FF-3/FF-9, four bounds), `declared_trust_context` (LD-6 dispositions a–d, subject `FB-TRUST-POSTURE-RECORD`, discipline). | The register is the only legitimate entry point for contract-surface change (S-4; WP-04 directive A-1). Machinery-level declaration only: no field or class contract change, no source record amended (ADR-0157 D-4). |
| `internal/registergen/model.go` (+177/−1) | New declaration types `ProvenanceChainElement`, `ProvenanceChainDeclaration`, `AuthorityTrustDeclaration`, `DeclaredTrustContextDeclaration`; `Register` fields; fail-closed accessors `ProvenanceChainDeclaration()` / `AuthorityTrustDeclaration()` / `DeclaredTrustContextDeclaration()`; consts `ProvenanceChainElementIDs`, `AuthorityTrustClaimField/Type`, `DeclaredTrustContextSubjectClass`. | The generator's register model must carry the new machinery declarations; accessors fail closed on absence (no silent default). |
| `internal/registergen/generate.go` (+621/−8) | `emitMachineryDeclarations` renders the `@@CHAIN@@` template slot: `ProvenanceChainElement` type + `provenanceChain` var + `ProvenanceChain()`; `AuthorityClaimSurface` type + `authorityClaimSurface` var + `DeclaredAuthorityClaimSurface()` + `AuthorityClaimClasses()` (mechanical over the class registry, sorted); `DeclaredTrustContext` type + `DeclaredTrustContextSubjectClass` const + `DeclaredTrustContextOf(data)` (fail-closed extraction) + `DeclaredTrustContextDiscipline` const. `validateRegister` extended: chain exactly PR-1..PR-6 in canonical order, must-answer, non-empty name/question, surfaces-or-envelope; authority_trust exact claim surface and failure classes; declared_trust_context subject match, exactly four dispositions, subject class implemented+active. Header "Owning records" line extended with ADR-0157; `legacyTypeComments["FB-TRUST-POSTURE-RECORD"]` carries the LD-6 prose. | Register declarations must become generated contract data (RLQ-6 depth 3) and the register itself must be machine-validated (the generator is the enforcement surface for the carriage model). |
| `internal/contract/gen/latticecontracts_gen.go` (+463/−11) | **Regenerated** by `go run ./cmd/registergen` — never hand-edited. Adds the chain/claim-surface/declared-trust-context machinery above. | CR-8 regeneration discipline. |
| `internal/behaviourgen/generate.go` (1 line) | Dark-fixture edit literal `revision: 12` → `13` (the `fa-assertion-envelope-dark.yaml` edit anchors on this string). | Register advance re-derivation (revision bump ripples through the behavioural corpus edit machinery). |

## 2. New packages (the realisation)

| File | Lines | Why |
|---|---|---|
| `internal/provenance/chain.go` (new) | 272 | The mechanical provenance-chain resolver (D-REAL-LAT-9 §2): `Resolve(document) (Chain, error)`, determinacy predicate, envelope-answered PR-6, PL-1 identity via `gen.IdentityOf` fail-closed. Read-only, deterministic, never becomes trust. |
| `internal/provenance/chain_test.go` (new) | 274 | Chain unit tests: verbatim register declaration, defensive copy, positive-fixture resolution with per-element expected answering surfaces, identity triples, vacuous-surface indeterminacy, unresolvable-document refusal, determinism, RecordRef extraction. |
| `internal/authoritytrust/gate.go` (new) | 132 | The Layer A admission gate (D-REAL-LAT-8 §1): `Evaluate(document) Verdict`, `AdmitGate(ref, document) error` (typed `store.ET1`), FF-3/FF-9 refusal classes, mechanical claim-class scope, stateless, no Layer B coupling. |
| `internal/authoritytrust/gate_test.go` (new) | 185 | Gate unit tests: positive acceptance (in scope), FF-3 origin refusal (incl. unparseable documents), FF-9 provenance refusal in canonical order, out-of-scope classes accepted unexamined, typed AdmitGate refusal, determinism. |
| `tests/trust_layer_test.go` (new) | 261 | Estate-level operational validation (TL-1..TL-5): Layer A in the real provider admission path; fail-closed refusal with nothing written; provenance chain create→persist→retrieve→re-resolve preservation; identity preservation; ADR-0157 §16 Layer B equivalence with Layer A active. |

## 3. Admission pipeline and providers (Layer A wired into admission)

| File | Change | Why |
|---|---|---|
| `internal/store/admission/admission.go` | `Pipeline` gains `AuthorityTrustGate func(store.RecordRef, []byte) error`; nil gate is refused fail-closed (`admission: authority trust gate must be supplied`); exported stage `AuthorityTrust(ref, document)` invoked in `Run` after Arbitrate, before Coerce; package documentation gains the Authority stage. | Layer A must sit at the admission decision point of the canonical ADR-0154 pipeline, and must not be bypassable. (Directory is new-since-HEAD — created by the PL-2/PL-3 pipeline realisation; this commission adds the gate field, stage, and doc.) |
| `internal/store/admission/admission_test.go` | `runPipeline` helper supplies an observation-only `runTrustGate`; `TestArbitrateGateFailClosed` updated; new `TestAuthorityTrustGateMustBeSupplied`, `TestAuthorityTrustStageOrdering` (arbitrate→authority-trust order; refusal returned unchanged). | Negative and ordering evidence for the new stage. |
| `internal/store/fs/fs.go` (+49/−30, cumulative) | `Persist` pipeline gains `AuthorityTrustGate: authoritytrust.AdmitGate`. | Filesystem provider admission now gates authority claims (Layer A instantiation, TL-1). |
| `internal/store/sqlite/sqlite.go` (+26/−17, cumulative) | Same wiring. | Provider parity. |
| `internal/store/postgres/postgres.go` (+26/−17, cumulative) | Same wiring. | Provider parity. |

## 4. LD-6 runtime representation (Declared Trust Context distinct from Trust Decision)

| File | Change | Why |
|---|---|---|
| `internal/assessment/assess.go` (+12/−3) | `posture` type → `declaredTrustContext` with the LD-6 documentation (declared state, never a verdict, never bypasses local evaluation). | RLQ-9: the distinction is structural naming of the runtime type. |
| `internal/assessment/assessment.go` (+60/−42, cumulative) | `enumeratePostures` → `enumerateDeclaredTrustContexts`; Stage-6 prose and `resolveTrust` doc updated (declared context → decision only via local evaluation); `RegisterRevision = 13`. | Same, plus the revision advance. |
| `internal/behaviour/trust.go` (+13/−0) | Header documentation block: "Declared Trust Context is distinct from Trust Decision (LD-6)". | The L-21 (Layer B) machinery declares what it consumes and that its output is the only trust decision. **Doc-only: Layer B behaviour unchanged** (ADR-0157 §16 equivalence tested). |

## 5. Register advance re-derivation 12→13 (mechanical ripple, convention-preserving)

Every pin in the estate that names the register revision was advanced by re-derivation, not by editing semantics:

| File(s) | Change |
|---|---|
| `internal/assessment/assessment.go`, `internal/determination/determination.go`, `internal/discovery/discovery.go`, `internal/evolution/foundation.go`, `internal/query/query.go` | `RegisterRevision` const 12→13. |
| `internal/assessment/corpus_test.go`, `internal/determination/corpus_test.go`, `internal/discovery/corpus_test.go`, `internal/evolution/corpus_test.go`, `internal/query/corpus_test.go` | `PinnedRegister != 13` pin + comment. |
| `tests/fixtures/{assessment,determination,discovery,foundation,query}/index.yaml` | `pinned_register: 13` + comment (5 files). |
| `tests/fixtures/*/seeds/*.yaml` (32 hand-authored seed files) | `revision: 13` (re-derivation event convention; revision 12 remains in `supported_revisions`). |
| `internal/determination/determination_test.go` | 3 revision assertions → 13. |
| `internal/determination/doc.go` | Register revision references → 13. |
| `internal/query/query_test.go` | Revision header assertion `"12"` → `"13"` (L536). |
| `internal/semantic/classify.go`, `internal/semantic/corpus.go` | Doc comments naming the register revision → 13. |

(Generated fixtures under `tests/fixtures/generated/` were regenerated by the registergen/behaviourgen gates, not hand-edited.)

## 6. Explicit exclusions honoured

No federation runtime; no cross-domain exchange; no registry-seam activation (PL-5 separate); no family constructs; no addressability rework; no new record types; no new failure classes (FF-3/FF-9 reused); no doctrine record touched; nothing committed.

**Deliberate scope decision (RQ-RLAT3-5):** `internal/evolution/foundation.go` carries its own separate `posture`/`resolveTrust` reading — a distinct, already-local declared-trust consumption surface with no Layer B coupling. It was deliberately **not** renamed to the `declaredTrustContext` vocabulary: it is outside the LD-6 subject surface chosen by this commission (the assessment runtime is the LD-6 surface), and renaming a foundation-surface type is a foundation-mandate concern. Flagged for Authority awareness; fail-closed posture unaffected.

## 7. Working tree hygiene

- Unrelated pre-existing dirty files were left alone.
- Pre-existing formatting outliers (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go` flagged by `gofmt -l` at HEAD as well) were **not** "fixed" — estate does not enforce gofmt on those generated/legacy files.
- New code is `gofmt`-clean.
