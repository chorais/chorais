# D-REAL-LAT-6 — Implementation Changes (PL-3 Named Admission Pipeline)

**Deliverable:** D-REAL-LAT-6
**Commission:** AUTHORITY-REAL-LAT-02-COMMISSION-01
**Repository:** `/Users/calum.shaw-mackay/dev/lattice`

Change footprint: **1 new package (2 files), 4 edited files.** No generator contract surface change (`contracts/register.yaml` and families untouched by this work; the `contracts/register.yaml` modification visible in `git status` is the pre-existing PL-1/PL-2 revision-12 realisation). No existing test file edited.

---

## 1. New: `internal/store/admission/` (the named pipeline)

### `admission.go` — package `admission`

| Symbol | Kind | Content |
|---|---|---|
| `Stage` | type | Named stage identifier (string type). |
| `StageConstruct`, `StageIngest`, `StageValidate`, `StageArbitrate`, `StageCoerce` | consts | Canonical ADR-0154 D-2 stage vocabulary, in canonical order. |
| `Candidate` | type | Construct-stage product: `Envelope store.Envelope`, `Ref store.RecordRef`. |
| `Outcome` | type | Completed admission: `Ref store.RecordRef`, `Document []byte` (canonical-form document to commit). |
| `Arbitration` | type | `func(ref store.RecordRef) error` — the provider-supplied arbitrate-stage gate. |
| `Pipeline` | type | The named pipeline; field `Arbitration` (must be supplied). |
| `Pipeline.Run(document) (Outcome, error)` | method | Canonical stage sequence: Construct → Ingest → Validate → Arbitrate → Coerce, with the fail-closed precedence rule (construction failure deferred behind the validate verdict). Nil-gate refusal is a programming-error guard, unreachable through any document or provider path. |
| `Pipeline.Construct(document)` | method | `store.ParseEnvelope` + `RecordRef{env.Type, env.ObjectID}` — moved verbatim from the fused provider sequence. |
| `Pipeline.Ingest(document)` | method | Named no-check entry boundary: accepts the document unmodified. |
| `Pipeline.Validate(document)` | method | `gen.ValidateLatticeDocument` → first violation → `store.ET1("persist", rule, field, detail)` — moved verbatim (previously triple-duplicated in the providers). |
| `Pipeline.Arbitrate(ref)` | method | Names the decision point; delegates to the supplied provider gate. |
| `Pipeline.Coerce(document)` | method | Identity normal-form (raw path): returns the document byte-exact (L-17: invalid degrades, never coerced). |

### `admission_test.go` — package `admission` (new, observation-only)

Asserts the inherited behaviour; no new semantics, no existing test edited:

- `TestStageNames` — pins the canonical stage vocabulary.
- `TestRunAdmitsConformantDocument` — conformant fixture (`tests/fixtures/generated/assertion-positive-full.yaml`) constructs to its envelope ref, arbitrates through the supplied gate, commits byte-exact.
- `TestValidateVerdictPrecedesConstructFailure` — the precedence rule: validate's error wins for documents failing both stages (byte-identical to the fused order).
- `TestConstructErrorIdentity` — construct stage preserves `ParseEnvelope`'s ET-1 error identity (IR-1 absence), asserted on the stage directly.
- `TestArbitrateGateFailClosed` — the provider decision returns unchanged; failed admission produces a zero `Outcome.Ref`.
- `TestCoerceStageIsIdentity` — the raw-path coerce stage never rewrites the document.

---

## 2. Edited: `internal/store/fs/fs.go` (filesystem provider)

| Symbol | Change |
|---|---|
| `(*Provider).Persist` | **Rerouted** through `admission.Pipeline{Arbitration: p.arbitrate}.Run(document)`; the fused validate/construct/guard/duplicate body removed; commit phase (`recordPath` + `MkdirAll` + `atomicWrite`) unchanged, now writing `out.Document` (byte-identical — coerce is the identity normal-form). Doc comment names the pipeline. |
| `(*Provider).arbitrate` | **Added** — the provider's arbitrate-stage gate: `validateRef` (moved verbatim call) then `os.Stat` duplicate check with the exact fused error (`ET1("persist", "", "", "record already exists: "+ref.String())`); stat errors other than existence still fall through to commit (fused semantics). |
| `(*Provider).coerceCanonicalForm` | **Added** — the inline nil-container normalisation of `PersistAssertion` extracted verbatim into a named coerce-stage method (same operations, same order). |
| `(*Provider).PersistAssertion` | Calls `p.coerceCanonicalForm`; doc comment updated to name the coerce stage. Body otherwise unchanged. |
| `validateRef` | **Unchanged** (also used by `Retrieve`/`Exists`; provider-specific fail-closed detail preserved). |
| imports | `+ admission "github.com/chorais/lattice/internal/store/admission"`. |

## 3. Edited: `internal/store/sqlite/sqlite.go`

| Symbol | Change |
|---|---|
| `(*Provider).Persist` | **Rerouted** through the pipeline (as fs); single `INSERT` commit unchanged, now using `out.Ref` / `out.Document` (byte-identical). Doc comment names the pipeline. |
| `(*Provider).arbitrate` | **Added** — `validateRef` then `p.Exists` duplicate check; `Exists` errors propagate unchanged (op `"exists"`); exact fused duplicate error. The single-record-atomicity comment moved with the existence check. |
| `validateRef` | **Unchanged.** |
| imports | `+ admission`. |

## 4. Edited: `internal/store/postgres/postgres.go`

Identical shape to sqlite: `Persist` rerouted through the pipeline; `(*Provider).arbitrate` added (`validateRef` + `p.Exists`, verbatim bodies and errors); `validateRef` unchanged; `+ admission` import.

## 5. Edited: `internal/assertion/path.go` (typed path — naming only)

| Symbol | Change |
|---|---|
| `normalise` → **`coerceCanonicalForm`** | **Renamed** (unexported; no external callers, no test references); doc comment names it as the typed path's coerce stage. Body unchanged. |
| `(*Path).Persist`, `(*Path).Supersede` | Call sites updated to `coerceCanonicalForm`; `Persist` doc comment now names the typed-path stage sequence (coerce → arbitrate(identity policy) → construct(render) → provider raw pipeline). Body logic unchanged. |
| `checkIdentity` | **Unchanged** body; doc comment names it as the typed path's arbitrate-stage admission policy (AQ-1 ULID, TA-05 D-6). |
| `renderEnvelope`, `decodeEnvelope`, `referencesRecord`, `Path.Retrieve`, `Path.Exists` | **Unchanged.** |

---

## 6. Not changed (explicit)

- `contracts/register.yaml`, contract families, `internal/contract/gen`, `internal/registergen` — untouched by this work.
- `internal/store/store.go` (`Store` interface, `Error`/`ET1`/`ET2` taxonomy, `RecordRef`) — unchanged; no contract surface change.
- `internal/store/envelope.go` (`ParseEnvelope`) — unchanged (consumed by the construct stage).
- Read-path revalidation surfaces (`Retrieve`, assessment, determination, behaviour, certify) — unchanged.
- `internal/harness` test double — unchanged.
- All pre-existing test files — unchanged (the only test addition is the new observation-only `admission_test.go`).
- The pre-existing PL-1/PL-2 working-tree realisation — untouched.
