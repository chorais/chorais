# D-REAL-LAT-5 — Pipeline Realisation Design (PL-3 Named Admission Pipeline)

**Deliverable:** D-REAL-LAT-5
**Commission:** AUTHORITY-REAL-LAT-02-COMMISSION-01
**Programme:** REGISTRY-ARCHITECTURE (Track A — Lattice)
**Realisation:** REAL-LAT-02, phase Implementation Realisation, PL-3 Named Admission Pipeline
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working tree carrying the accepted PL-1/PL-2 realisation; untouched by this work)
**Register revision:** 12 (`contracts/register.yaml`, `register.revision`)
**Doctrine:** ADR-0154 (Resolution Overlay Reconciliation — Declaration Admission Governance, §D-2); behaviour doctrine ADR-0117 (handler-table discipline); L-17 ("invalid degrades, never coerced"); IA-01 §9.3 (duplicate-identity conflict discipline); ADR-0140 D-5 (Schema is not Governance); ADR-0116 D-3 (present-at-admission, may be empty)

Every claim below was verified against the working tree; validation evidence is in D-REAL-LAT-7.

---

## 1. Current-state map (pre-realisation)

### 1.1 Ingress paths

A YAML record document reaches the admission path through exactly one production admission surface, reached from three entry points:

1. `cmd/lattice persist` (`cmd/lattice/main.go`, `persistCommand`) → selects a certified provider (filesystem / sqlite / postgres) → `Provider.Persist(document []byte)`.
2. The typed FA-ASSERTION path, `internal/assertion.Path.Persist` / `Path.Supersede` → `renderEnvelope` → `store.Store.Persist`.
3. Programme machinery that seeds or writes records through the provider surface (`internal/restart`, `internal/evolution`, `internal/assessment`, `internal/discovery`, `internal/determination`, `internal/certify`, `internal/query`) — all ultimately calling `Provider.Persist`.

### 1.2 The fused admission sequence

Each of the three providers (`internal/store/fs/fs.go` ~L101–126, `internal/store/sqlite/sqlite.go` ~L150–178, `internal/store/postgres/postgres.go` ~L160–188) carried an identical, unnamed, fused admission sequence:

```go
ok, violations := gen.ValidateLatticeDocument(document)   // gate 1
if !ok { return store.RecordRef{}, store.ET1("persist", v.Rule, v.Field, v.Detail) }
env, err := store.ParseEnvelope(document)                 // gate 2
if err != nil { return store.RecordRef{}, err }
ref := store.RecordRef{Class: env.Type, ID: env.ObjectID}
if err := validateRef(ref); err != nil { return store.RecordRef{}, err }   // gate 3
// duplicate-identity check (gate 4): fs = os.Stat; sqlite/postgres = p.Exists
if exists { return store.RecordRef{}, store.ET1("persist", "", "", "record already exists: "+ref.String()) }
// gate 5: atomic commit (temp+rename / INSERT); failure → ET-1
```

### 1.3 Where each canonical ADR-0154 concern lived

| ADR-0154 D-2 stage | Pre-realisation location | State |
|---|---|---|
| **Construct** (document → candidate record/envelope) | `store.ParseEnvelope` + `RecordRef{env.Type, env.ObjectID}` derivation (`internal/store/envelope.go`, fused inside each `Provider.Persist`); typed-path construction: `renderEnvelope` (`internal/assertion/path.go`, `internal/store/fs/fs.go` `PersistAssertion`) | Existed implicitly; unnamed as a pipeline stage; fused after validation |
| **Ingest** (accept into processing) | The `Provider.Persist` function entry itself | Existed implicitly; no named boundary |
| **Validate** (contract/semantic validation) | `gen.ValidateLatticeDocument` (`internal/contract/gen/latticecontracts_gen.go` ~L1698; layer-1 conformance authority per ADR-0140 D-5), with the first-violation → `ET1("persist", ...)` projection duplicated verbatim in all three providers | Existed; the projection fused into each provider |
| **Arbitrate** (admission decisions/guarding) | Provider reference guards (`validateRef` in each provider, fail-closed detail **provider-specific**: fs "unsafe path component", sqlite/postgres "unsafe identity component"); duplicate-identity discipline (fs: `os.Stat`; db providers: `p.Exists` → ET-1 "record already exists"); typed-path identity admission policy `checkIdentity` (AQ-1 ULID, TA-05 D-6) | Existed; decisions fused into the sequence, gate bodies provider-local |
| **Coerce** (normalisation/derivation) | Typed path: `normalise` (`internal/assertion/path.go`) and the identical inline normalisation in `fs.PersistAssertion` (nil maps/slices → empty containers, ADR-0116 D-3); raw path: implicit identity posture (the validated document is persisted byte-exact) | Existed on the typed path; unnamed as a stage; duplicated across two packages |

### 1.4 What is *not* admission (boundary findings)

The following surfaces consume or re-run layer-1 validation but are **not** the declaration admission pipeline; they were left untouched:

- **Read-path revalidation** — `Retrieve` revalidates stored documents (never returns an invalid record); `internal/assessment`, `internal/determination`, `internal/behaviour`, `internal/certify` re-run `gen.ValidateLatticeDocument` on retrieved documents before evaluation. These are conformance re-checks, not admission gates.
- **The semantic engine** (`internal/semantic`) — `Engine.Evaluate` evaluates invariant meaning over documents (layer-2 evaluation). It does not admit records into storage; it is a downstream evaluation consumer of admitted records.
- **Test helpers** — `internal/harness` `conformingStore.Persist` implements a fused test double; unchanged (test-only, asserts provider-conformance behaviour).

**Finding:** all five canonical concerns exist in the estate; none is absent. No stage was invented.

---

## 2. Design of the named pipeline

### 2.1 New package: `internal/store/admission`

The five stages are now explicitly named and the flow routes through them:

- **`Stage`** — named stage identifiers in canonical ADR-0154 D-2 order: `StageConstruct`, `StageIngest`, `StageValidate`, `StageArbitrate`, `StageCoerce` (`"construct"`, `"ingest"`, `"validate"`, `"arbitrate"`, `"coerce"`).
- **`Candidate`** — the construct-stage product: `{Envelope store.Envelope, Ref store.RecordRef}`.
- **`Outcome`** — a completed admission: `{Ref store.RecordRef, Document []byte}` (the canonical-form document the admitting surface commits).
- **`Arbitration`** — the arbitrate-stage decision gate supplied by the admitting provider (`func(ref store.RecordRef) error`).
- **`Pipeline`** — the named pipeline itself, with one exported method per stage and a `Run` method performing the canonical sequence:

```
Pipeline.Run(document):
    candidate, constructErr := Construct(document)   // construct
    _ = Ingest(document)                             // ingest
    err := Validate(document)                        // validate (verdict precedence, §2.3)
    if err != nil → fail closed
    if constructErr != nil → fail closed with the deferred construct error
    err := Arbitrate(candidate.Ref)                  // arbitrate → provider gate
    return Outcome{Ref, Coerce(document)}            // coerce (identity normal-form)
```

The pipeline is class-agnostic (it consumes the generated validator and `store.ParseEnvelope`, no specific record class) and layer-faithful (it sits beside the providers under `internal/store/`; it does not modify the `store.Store` contract surface — `Persist(document []byte) (RecordRef, error)` is unchanged).

### 2.2 Provider routing (centralisation)

Each provider's `Persist` now routes through the pipeline and supplies its arbitrate-stage gate:

- `internal/store/fs`: `Persist` → `admission.Pipeline{Arbitration: p.arbitrate}.Run(document)` → commit (`MkdirAll` + `atomicWrite`). `p.arbitrate` = `validateRef` (path-mapping guard) + `os.Stat` duplicate check — the exact fused gate bodies, in the same relative order (guard, then duplicate).
- `internal/store/sqlite` and `internal/store/postgres`: `Persist` → pipeline → single `INSERT`. `p.arbitrate` = `validateRef` (primary-key guard) + `p.Exists` duplicate check — exact fused bodies, same order.

**Why the arbitrate gate stays provider-local:** the guard's fail-closed detail is legitimately provider-specific (fs guards a *path* mapping: "record reference contains an unsafe path component"; the DB providers guard a *storage key*: "…unsafe identity component"). Unifying the message would change error text — prohibited. The gate bodies were therefore moved verbatim, not merged.

The centralised part is exactly what was triple-duplicated: the validate projection (`gen.ValidateLatticeDocument` → first violation → `ET1("persist", rule, field, detail)`) and the construct projection (`store.ParseEnvelope` → envelope + `RecordRef`), now single-sourced in `admission.Validate` / `admission.Construct`.

### 2.3 Fail-closed precedence rule (the one realisation decision)

The canonical ADR-0154 D-2 order is construct → ingest → validate → arbitrate → coerce. The fused code evaluated **validate before envelope construction** (the layer-1 validator owns the whole document surface, including envelope keys; a document with an unknown envelope key must be rejected *by validation* — reordering so construct-first would let such a document past `ParseEnvelope` (which ignores unknown keys) and change both the outcome set and the error text).

The realisation therefore executes the stages in the canonical order while **deferring a construction failure behind the validate verdict**: construct is attempted first (pure function); if it fails, the error is carried to validate; validate's verdict wins when both fail; the construction failure surfaces exactly when validation passes. This reproduces the fused evaluation order's observable outcome in every case:

| Document state | Fused behaviour | Pipeline behaviour | Identical? |
|---|---|---|---|
| fails validate (whether or not construct also fails) | validate error | validate error (construct error deferred, discarded) | ✓ same error object |
| passes validate, fails construct | construct error | construct error (surfaced at the same position) | ✓ same error object |
| passes both | arbitrate → commit | arbitrate → coerce → commit | ✓ |

Both stages are pure functions of the document, so the reordered pure evaluation has no other observable effect. This is the record of the rule; it is also asserted by `TestValidateVerdictPrecedesConstructFailure` (`internal/store/admission/admission_test.go`).

### 2.4 Typed-path stage naming

The typed FA-ASSERTION path already performed coerce (normalisation) and arbitrate (identity admission policy) before construction; these are now named without behavioural change:

- `normalise` → **`coerceCanonicalForm`** (`internal/assertion/path.go`) — the typed path's coerce stage (identity-preserving rendering-posture normalisation, ADR-0116 D-3; never coerces invalid into valid).
- `fs.PersistAssertion`'s inline normalisation extracted verbatim into **`(*Provider).coerceCanonicalForm`** — same operations, same order, one name per surface; the pre-existing cross-surface byte-equality test continues to guard drift.
- `checkIdentity` documented as the typed path's arbitrate-stage admission policy (AQ-1 ULID, TA-05 D-6) — body unchanged.
- `Path.Persist` / `Path.Supersede` doc comments now name the stage sequence they apply.

### 2.5 Stage-by-stage mapping to ADR-0154 D-2 and to the L-17 gates

| Canonical stage | Named realisation | Behaviour source (byte-equivalent) | Corresponding L-17 fail-closed gate |
|---|---|---|---|
| Construct | `admission.Pipeline.Construct` (`store.ParseEnvelope` + `Candidate`) | fused gate 2 | envelope/identity extraction failure → ET-1 |
| Ingest | `admission.Pipeline.Ingest` | Persist entry (acceptance into the sequence) | — (no checks; see §2.6) |
| Validate | `admission.Pipeline.Validate` (`gen.ValidateLatticeDocument` → first violation → ET-1 `"persist"`) | fused gate 1 | contract validation failure → ET-1 |
| Arbitrate | `admission.Pipeline.Arbitrate` → provider `arbitrate` gate | fused gates 3+4 | reference-guard failure → ET-1; duplicate identity → ET-1 (IA-01 §9.3) |
| Coerce | `admission.Pipeline.Coerce` (raw: identity normal-form); `coerceCanonicalForm` (typed: container normal-form) | fused typed-path normalise; raw-path byte-exact persistence | — (normalising stage, not a rejection gate; see §2.6) |
| (commit — post-pipeline provider act) | provider `Persist` commit (`atomicWrite` / `INSERT`) | fused gate 5 | write failure → ET-1 |

### 2.6 Coercion stage decision and ingest posture

Per the PL-3 COERCION STAGE DECISION recorded in the Lattice Conformance Pathway (CAND-0161 PL-3): coercion is realised as an **identity-preserving normalisation stage only** (canonical forms), keeping "invalid degrades" semantics. The raw path's coerce stage is therefore the identity normal-form (the validated document is committed byte-exact; nothing is rewritten into validity — L-17: invalid degrades, never coerced); the typed path's coerce stage is the pre-existing container normalisation (ADR-0116 D-3), which injects no content.

The ingest stage is deliberately a named **no-check boundary**: it accepts the document into the admission sequence unmodified. Every rejection authority belongs to the downstream fail-closed gates. This adds no rejection path and no semantics; it makes the canonical sequence's entry observable.

### 2.7 How observability is achieved

- A dedicated, named package (`internal/store/admission`) with the canonical stage vocabulary as declared constants (`admission.Stage`, `StageConstruct..StageCoerce`) — greppable, importable, self-documenting.
- One exported method per stage on `Pipeline`, executed in canonical order by `Run`, with stage-comment labels at each call site — the sequence is readable stage-by-stage in one place.
- Every provider's `Persist` visibly routes through `admission.Pipeline` and names its arbitrate gate (`p.arbitrate`); the commit act is visibly post-pipeline.
- The typed path names its coerce and arbitrate stages in code and doc comments.
- Stack traces and code navigation now show `admission.Pipeline.Run` → stage methods for every admission in the estate.
- `TestStageNames` pins the canonical stage vocabulary.

### 2.8 Behaviour-neutrality argument

1. **Gate bodies moved verbatim.** `admission.Validate` / `admission.Construct` are the exact fused projections; provider `arbitrate` gates are the exact fused guard + duplicate bodies (fs's stat-with-ignored-error semantics preserved; DB `Exists` error propagation preserved). Commit code unchanged.
2. **Error identity preserved.** Every error is constructed by the same code with the same op/rule/field/detail: `ET1("persist", …)` for validate and duplicate, `ParseEnvelope`'s own `ET1("envelope", …)` errors returned unchanged, `ET1("ref", …)` for guards, provider commit errors unchanged. §2.3's precedence rule reproduces the fused error ordering exactly.
3. **No new rejection paths, no fail-open.** The only new code paths are (i) the deferred-construct-error return (which surfaces an *existing* error at the same position the fused code surfaced it) and (ii) a `nil`-gate programming-error refusal in `Run` (unreachable through any document or provider path; every provider supplies its gate).
4. **Contract surface untouched.** No change to `store.Store`, `store.Error`, rule constants, `gen.ValidateLatticeDocument`, or any generated artefact; `contracts/register.yaml` and the families are unchanged by this work.
5. **Empirical:** all pre-existing tests pass unchanged; the two verification gates are PASS with empty diff (D-REAL-LAT-7).

---

## 3. Findings recorded for Submission Review

- **F-1 (precedence divergence, resolved by recorded rule).** The fused estate evaluated validate before envelope construction; the canonical ADR-0154 ordering places construct first. Realised via the deferred-construction-failure rule (§2.3), which executes the canonical stage order while reproducing the fused outcome byte-for-byte. Recorded here because the mechanism is a realisation decision, not doctrine.
- **F-2 (provider-specific arbitrate detail preserved, not unified).** The reference-guard fail-closed detail differs legitimately across providers ("unsafe path component" vs "unsafe identity component") because the guarded mapping differs. The gates were moved verbatim; unification was deliberately not attempted (it would change error text).
- **F-3 (coerce duplication retained).** The typed-path coerce normalisation remains duplicated across `internal/assertion` and `internal/store/fs` (mirrored verbatim, guarded by the existing cross-surface byte-equality test). Consolidating across the provider/path layering was judged out of scope for a behaviour-neutral naming realisation; flagged for a future additive centralisation.
- **F-4 (ingest is a no-check named boundary).** By doctrine all rejection authority belongs to the fail-closed gates; ingest performs no checks. Any future check placed in ingest would be a new admission semantic and must be commissioned.
- **F-5 (no absent concerns).** All five canonical stages map to existing estate behaviour; nothing was invented, no gap is recorded.

---

## 4. Acceptance criteria mapping (AC-RLAT2-1..5)

| AC | Statement | Evidence |
|---|---|---|
| AC-RLAT2-1 | Pipeline stages explicitly named | `internal/store/admission/admission.go`: `Stage` type, `StageConstruct/StageIngest/StageValidate/StageArbitrate/StageCoerce`, `Pipeline` with `Construct/Ingest/Validate/Arbitrate/Coerce` methods and `Run`; provider routing (`p.arbitrate` in all three providers); typed-path `coerceCanonicalForm`. Pinned by `TestStageNames`. |
| AC-RLAT2-2 | Existing admission behaviour preserved | Gate bodies moved verbatim (§2.8); zero edits to existing tests; full suite PASS unchanged (D-REAL-LAT-7 §2–§3); both gates PASS empty diff. |
| AC-RLAT2-3 | Failure classifications unchanged | Error inventory preserved: `ET1("persist", rule, field, detail)` (validate, duplicate, commit), `ET1("envelope", …)` (construct, unchanged objects), `ET1("ref", …)` (guards), ET-2 unaffected (read path untouched). Precedence rule (§2.3) preserves error ordering; asserted by `TestValidateVerdictPrecedesConstructFailure`, `TestConstructErrorIdentity`, `TestArbitrateGateFailClosed`. Fail-closed duplicate-rejection fixture behaviour unchanged (`TestPersistDuplicateFailClosed`, behaviour corpus fixtures). |
| AC-RLAT2-4 | No doctrine modified | `contracts/register.yaml`, families, generated contract surface and all fixtures untouched by this realisation (only `internal/store/admission/` is new; four files edited); `registergen -verify` and `behaviourgen -verify` PASS with empty diff (D-REAL-LAT-7 §1). |
| AC-RLAT2-5 | PL-3 complete | Named pipeline realised and centralised across all three providers (§2.1–§2.2); coercion stage realised per the PL-3 decision (§2.6); operational harness PASS (D-REAL-LAT-7 §4). |
