# D-REAL-LAT-8 — Trust Layer A Design (Authority Trust Admission, M-L5; LD-6 Declared Trust Context, M-L6)

**Deliverable:** D-REAL-LAT-8
**Commission:** AUTHORITY-REAL-LAT-03-COMMISSION-01 (REAL-LAT-03)
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-03 (PL-4 Trust Layer A And Provenance Chain)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff at time of writing: 515 tracked files changed vs HEAD, +3614/−703, cumulative with prior PL-1..PL-3 realisations; this commission's own changes are inventoried in D-REAL-LAT-10)
**Register revision:** 13 (`contracts/register.yaml`, `register.revision`)
**Date:** 2026-11-26

This document describes the design of the Layer A authority-trust admission gate (M-L5) and the LD-6 Declared Trust Context disposition (M-L6) as implemented. Every claim below was verified against the working tree and the generation gates (`go run ./cmd/registergen -verify` → `REGENERATION GATE: PASS (empty diff)`; `go run ./cmd/behaviourgen -verify` → `BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)`; `go test ./...` → 487 top-level tests, 0 failures — see D-REAL-LAT-11).

---

## 1. Layer A: what was built

Layer A asks exactly one question: **"may this authority claim be accepted?"** It is an **admission** concern, layered above the canonical ADR-0154 admission pipeline and strictly distinct from the Layer B use-posture layer (L-21, `internal/behaviour/trust.go`):

```
Layer A — admission:  may this authority claim be accepted at all?
Layer B — use posture: how may this be used, by whom, at what level?
```

### 1.1 The gate is real machinery, not prose

- **Package `internal/authoritytrust`** (`gate.go`): `Evaluate(document []byte) Verdict` and `AdmitGate(ref store.RecordRef, document []byte) error`.
- **Verdict** is `{Accepted, FailureClass, ElementID, Detail, InScope}` — admission conditions, never records. Nothing is persisted, cached, or propagated; the gate holds no state.
- **Admission point:** a new named pipeline stage `Pipeline.AuthorityTrust(ref, document)` (`internal/store/admission/admission.go`), invoked in `Run` **after Arbitrate and before Coerce**. The canonical ADR-0154 stage sequence is unchanged; the Authority stage is additive and sits exactly where admission decisions happen.
- **Providers wired:** every estate provider (`internal/store/fs/fs.go`, `internal/store/sqlite/sqlite.go`, `internal/store/postgres/postgres.go`) constructs its pipeline with `AuthorityTrustGate: authoritytrust.AdmitGate`. A pipeline with a nil gate is refused fail-closed (`admission: authority trust gate must be supplied`) — Layer A cannot be bypassed by omitting it.
- **Register-declared:** `contracts/register.yaml` `authority_trust` (revision 13) declares the purpose, claim surface, failure classes and bounds; the generator emits the claim surface and scope resolution as generated contract data (`gen.DeclaredAuthorityClaimSurface()`, `gen.AuthorityClaimClasses()`).

### 1.2 Scope: what is an authority claim

Scope is resolved **mechanically** from the generated class registry: exactly the classes whose contracts carry a field named `Authority` of type `StructuredRecord` — the register-declared claim surface. At the working tree this resolves to exactly `[FA-ASSERTION, FA-ENGRAM, FA-RELATIONSHIP]` (verified by `TestEvaluateAcceptsPositiveClaims`).

Classes that do not carry the surface are **accepted unexamined** (`Verdict.InScope = false`). Notably, `FB-GOVERNANCE-RECORDS` carries an `"Authority Class"` enum but no structured Authority surface: it **records acts of authority and never exercises authority** (INV-4/INV-5 posture), so it is outside claim scope. This substrate reading is disclosed in the register `claim_surface_note` and routed as RQ-RLAT3-2 (§5).

### 1.3 The gate's question is the provenance chain

Layer A consumes the canonical provenance chain (PR-1..PR-6, `internal/provenance` — design in D-REAL-LAT-9) and refuses on the **first unanswered element in canonical order**:

| Unanswered element | Refusal class | Meaning |
|---|---|---|
| PR-1 Authority Origin | **FF-3** | origin unestablishable (or claims contradict) |
| PR-2..PR-6 | **FF-9** | required provenance unanswerable |
| Document unresolvable at all | **FF-3** (PR-1) | an unresolvable document has no answerable origin (RQ-RLAT3-1, §5) |

No new failure classes are created (ADR-0157 D-8): FF-3 and FF-9 already exist in the estate's failure taxonomy. `AdmitGate` returns a typed `store.ET1("persist", <FF-class>, <PR-id>, detail)` — the refusal flows through the estate's established typed-failure plumbing.

**Additive and tightening (CR-2):** every refused document was previously admitted without examination. The gate refuses; it never relaxes. Anything it accepts is a document that would previously have been admitted — its downstream handling is untouched.

## 2. RLQ-5 — How is Layer A represented WITHOUT becoming Layer B?

Four structural separations, each enforced in code and each tested:

1. **Different pipeline stage, different verdict vocabulary.** Layer A runs in the admission pipeline (construct → ingest → validate → arbitrate → **authority-trust** → coerce → commit). Layer B (L-21) runs in the behavioural runtime (`internal/behaviour/trust.go`, Evaluate/Proposals over declared trust contexts). Layer A's verdict is an admission refusal typed FF-3/FF-9; Layer B's output is a use-posture resolution (trust level) at use. There is no type, function, or data path shared between them: `internal/authoritytrust` imports the contract generator, the provenance resolver, and `internal/store` — and **nothing** from `internal/behaviour`, `internal/assessment`, or any posture machinery.
2. **Layer A never consults trust postures.** `Evaluate` reads one document; it enumerates no corpus, retrieves no record, evaluates no posture, and produces no trust level. The register `authority_trust.bounds` states it in the owning record: *"the gate never evaluates use, never consults trust postures, never produces a use outcome."*
3. **Layer A is a pure function of the document as received.** It is stateless — no caching, no records, no persistence (register bound; enforced by construction: the gate body is a single `provenance.Resolve` + a mechanical refusal). Layer B, by contrast, is the no-cache tri-phase consumption discipline at use.
4. **The directions of tightening are disjoint.** Layer A can only make admission *stricter* (it refuses); Layer B behaviour is *unchanged* (ADR-0157 §16 equivalence, verified in `TestLayerBOutcomeEquivalenceWithLayerAActive`, `tests/trust_layer_test.go`: declared Strong/None postures seeded through the gated provider resolve exactly as before).

Negative evidence is tested: `TestAuthorityTrustGateMustBeSupplied` (a pipeline without Layer A is refused) and `TestAuthorityTrustStageOrdering` (Layer A runs after arbitrate and its refusal is returned unchanged).

## 3. RLQ-7 — How is local trust evaluation preserved fail-closed?

Local evaluation is preserved fail-closed by keeping the entire trust decision path exactly where it was, and by ensuring Layer A cannot be mistaken for it:

- **No propagation channel exists.** Layer A produces an in-process `Verdict` and an `error`; neither is a record type, neither is persisted, neither crosses a domain boundary. `Provenance may travel; trust remains local` is structural: the only thing that travels with a document is the document itself (its provenance surfaces); the gate's verdict dies at admission.
- **Remote evaluation can never satisfy local evaluation.** There is no code path by which any remote or foreign trust computation enters the estate: the estate has no federation runtime, no cross-domain exchange (explicit exclusions honoured — see D-REAL-LAT-10 §4), and the gate itself creates none. A receiving domain that wants a trust decision must run local evaluation (ADR-0157 §16), which is precisely what the assessment/behaviour runtime does (`resolveTrust` in `internal/assessment/assessment.go`: declared context → local Evaluate → resolved level, fail-closed to None).
- **Declared context is not a decision (LD-6).** See §4: the only path from declared state to a trust decision runs through local evaluation, and that is preserved verbatim.
- **Fail-closed defaults retained:** unknown/unresolvable inputs refuse at Layer A (FF-3); missing declared contexts resolve to None at Layer B (`trustNoneLevel`, ADR-0157 §16 posture, unchanged).

## 4. RLQ-9 — How is the LD-6 disposition represented without creating trust propagation?

The Authority has determined (LD-6, PL-0 D-L1, **CLOSED**): the Trust Level persisted in `FB-TRUST-POSTURE-RECORD` **is not** trust propagation when (a) it represents declared state only, (b) it is not a trust verdict, (c) it does not bypass local evaluation, (d) consumption remains subject to ADR-0157 local trust posture requirements.

**Representation: Declared Trust Context, structurally distinct from Trust Decision.** The distinction is made structural in four places:

1. **The register (revision 13).** `declared_trust_context` declares the subject class (`FB-TRUST-POSTURE-RECORD`), the four dispositions verbatim, and the discipline: *"Declared Trust Context is distinct from Trust Decision. A trust decision is always the outcome of local evaluation (ADR-0157 §16); declared context is an input to that evaluation. No trust decision is a record type and no trust verdict is propagated."*
2. **Generated contract data.** The generator emits `gen.DeclaredTrustContext` (type + `DeclaredTrustContextSubjectClass` const + `DeclaredTrustContextOf(data)` — fail-closed extraction of Id/Holder/Subject/Trust Level/Posture Status) and a `DeclaredTrustContextDiscipline` const carrying the discipline text verbatim. The LD-6 disposition is therefore machine-checkable and ships with every build of the contract layer.
3. **Runtime naming.** The assessment runtime's internal type for enumerated posture records is renamed `posture` → **`declaredTrustContext`** (`internal/assessment/assess.go`), the enumerator `enumeratePostures` → **`enumerateDeclaredTrustContexts`** (`internal/assessment/assessment.go`), with the Stage-6 prose and `resolveTrust` documentation updated to state the declared-context→decision-only-via-local-evaluation rule. `internal/behaviour/trust.go` (L-21) carries the discipline statement in its header documentation — the Layer B machinery explicitly declares that what it consumes is declared context, and what it produces is the only trust decision.
4. **Type discipline.** No new record type is created for a trust decision; no verdict type exists anywhere in the estate. The verdict-shaped structures that *do* exist (`authoritytrust.Verdict`) are admission conditions inside the admitting process, never records.

**Why this does not create propagation:** the declared context is an *input* to local evaluation, not a substitute for it. The only code that reads `FB-TRUST-POSTURE-RECORD` Trust Level is `enumerateDeclaredTrustContexts` + `resolveTrust` (`internal/assessment`), which always runs the local behavioural evaluation (`e.runtime.Evaluate(...)`) against the declared document and fail-closes to None on divergence or absence. Persisting the record is unchanged; nothing new consumes it; nothing exports its level as a decision.

**Deliberate scope note (RQ-RLAT3-5):** `internal/evolution/foundation.go` carries its own separate `posture`/`resolveTrust` reading (the foundation/evolution realisation's own declared-trust consumption). It was **left untouched**: it is a distinct, already-local evaluation surface with no Layer B coupling, and renaming it is a foundation-surface concern outside this commission's mandate. Flagged in D-REAL-LAT-10 §3 as a deliberate scope decision.

## 5. Authority-routed questions (recorded, conservative fail-closed choices taken)

| ID | Question | Conservative choice taken |
|---|---|---|
| RQ-RLAT3-1 | What failure class applies when a document cannot be resolved at all at Layer A (unparseable, no envelope)? | **FF-3 / PR-1** — an unresolvable document has no answerable authority origin. FF-9 was the defensible alternative; FF-3 is chosen because the origin is the first unanswered question and the refusal must be maximally specific about the earliest failure. Recorded in `gate.go` documentation and tested (`TestEvaluateRefusesUnestablishableOrigin`). |
| RQ-RLAT3-2 | Is `FB-GOVERNANCE-RECORDS` (carrying an `"Authority Class"` enum, no structured Authority surface) in claim scope? | **Out of scope.** It records acts of authority and never exercises authority (INV-4/INV-5 posture); mechanically it does not carry the declared claim surface (`field: Authority`, `field_type: StructuredRecord`). Disclosed in the register `claim_surface_note`; tested (`TestEvaluateOutOfScopeClassesAcceptedUnexamined`). |
| RQ-RLAT3-3 | Do refusal verdicts for known claim classes report `InScope`? | **Yes** (fixed during this realisation): a refusal of a resolved, known claim class sets `InScope: true`; only the unresolvable-document path reports `InScope: false` (class undetermined). `TestEvaluateRefusesUnestablishableOrigin` asserts it. |

---

*Closed items: RLQ-5 answered structurally (§2); RLQ-7 answered structurally (§3); RLQ-9 answered structurally (§4). RLQ-6 and RLQ-8 are answered in D-REAL-LAT-9 (provenance chain and identity linkage).*
