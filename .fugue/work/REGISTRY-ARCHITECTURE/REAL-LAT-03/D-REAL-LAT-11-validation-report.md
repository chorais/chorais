# D-REAL-LAT-11 — Validation Report

**Deliverable:** D-REAL-LAT-11
**Commission:** AUTHORITY-REAL-LAT-03-COMMISSION-01 (REAL-LAT-03)
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-03 (PL-4 Trust Layer A And Provenance Chain)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice`
**Register revision:** 13
**Date of validation:** 2026-11-26

All commands were run from the lattice repository root on the final working tree. Output is reproduced verbatim (key lines). Evidence items map to the commission's validation requirements; test symbols are real and verified.

---

## 1. Estate gates

### 1.1 Register generation gate (registergen)

```
$ go run ./cmd/registergen
GENERATION: OK

$ go run ./cmd/registergen -verify
REGENERATION GATE: PASS (empty diff)
```

**Result: PASS.** The generated contract surface (`internal/contract/gen/latticecontracts_gen.go`) and generated fixtures are byte-identical to what the generator produces from register revision 13 — no drift between register and generated artefacts.

### 1.2 Behaviour generation gate (behaviourgen)

```
$ go run ./cmd/behaviourgen
GENERATION: OK

$ go run ./cmd/behaviourgen -verify
BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)
```

**Result: PASS.** The behavioural corpus is consistent with revision 13; no orphaned fixtures.

### 1.3 Go test suite

```
$ go test ./...
```

**Result: PASS — every package `ok`, zero failures.** 487 top-level tests pass across the repository (`go test ./... -v | grep -c '^--- PASS'` → 487; zero `FAIL` lines). Notable packages: `internal/assessment` (14.5s), `internal/determination` (15.6s), `internal/discovery` (16.5s), `internal/evolution` (15.9s), `internal/query` (15.7s), `internal/registergen`, `internal/store/admission`, `internal/store/{fs,sqlite,postgres}`, `tests` — all `ok`.

### 1.4 New focused tests (REAL-LAT-03)

| Package | Top-level test functions | With subtests |
|---|---|---|
| `internal/provenance` | 7 (`TestDeclaredChainCanonical`, `TestResolvePositiveFixtures`, `TestResolveIdentityTriple`, `TestVacuousSurfaceIsIndeterminate`, `TestUnresolvableDocumentIsRefused`, `TestResolveDeterminism`, `TestRecordRefExtraction`) | 13 PASS / 21 subtests (with `internal/authoritytrust`) |
| `internal/authoritytrust` | 6 (`TestEvaluateAcceptsPositiveClaims`, `TestEvaluateRefusesUnestablishableOrigin`, `TestEvaluateRefusesUnanswerableProvenance`, `TestEvaluateOutOfScopeClassesAcceptedUnexamined`, `TestAdmitGateTypedRefusal`, `TestEvaluateDeterminism`) | " |
| `tests/trust_layer_test.go` | 4 (`TestLayerAAdmissionPathInstantiated`, `TestLayerARefusalFailClosed`, `TestProvenanceChainPersistenceRoundTrip`, `TestLayerBOutcomeEquivalenceWithLayerAActive`) | 8 PASS symbols with `-run` filter |

All green; **17 new top-level test functions**, all passing.

---

## 2. Validation requirements — item by item

### 2.1 Layer A instantiation — **PASS**

- `TestLayerAAdmissionPathInstantiated` (`tests/trust_layer_test.go`): all three generated positive authority-claim fixtures (`FA-ASSERTION`, `FA-ENGRAM`, `FA-RELATIONSHIP`) persist through the **real filesystem provider**, whose admission pipeline carries `AuthorityTrustGate: authoritytrust.AdmitGate` — 3/3 subtests PASS, refs correct, records present.
- Unit scope: `TestEvaluateAcceptsPositiveClaims` (`internal/authoritytrust`) — 3/3 accepted, `InScope: true`.
- Ordering: `TestAuthorityTrustStageOrdering` (`internal/store/admission`) — the Authority stage runs after arbitrate, its refusal returned unchanged; canonical ADR-0154 stage sequence intact.
- Bypass impossibility: `TestAuthorityTrustGateMustBeSupplied` — a pipeline without the gate is refused fail-closed.

### 2.2 Provenance record creation — **PASS**

- The chain is created mechanically over the document as received: `provenance.Resolve` over the three positive fixtures yields 6/6 answered elements with the expected per-element answering surfaces (`TestResolvePositiveFixtures`).
- Vacuous surfaces (layer-1-valid) do not create answers: `TestVacuousSurfaceIsIndeterminate` — vacuous `Authority` mapping leaves PR-1 unanswered; vacuous `Provenance` mapping leaves PR-3 unanswered (PR-1/PR-5 still answered); `Evidence: []` leaves PR-4 unanswered.

### 2.3 Persistence — **PASS**

- `TestLayerAAdmissionPathInstantiated` — persisted records exist (`st.Exists`).
- Refusal path persists nothing: `TestLayerARefusalFailClosed` — layer-1-valid claims with unanswerable provenance are refused with violation rules **FF-3** (vacuous origin) and **FF-9** (empty evidence); `st.Exists` is false for the refused ref — admission failed closed, nothing written.

### 2.4 Retrieval — **PASS**

- `TestProvenanceChainPersistenceRoundTrip`: `st.Retrieve(ref)` returns the persisted document; the chain re-resolves over the retrieved bytes (`provenance.Resolve(persisted)` — no error, fully answerable).

### 2.5 Chain preservation — **PASS**

- Same test: every element of the chain resolved over the persisted bytes is identical to the chain resolved over the admitted document (element-wise equality of `Resolution{ElementID, Name, Question, AnsweredBy, Value, Answerable}`), and `after.RecordRef == ref`.

### 2.6 Identity preservation — **PASS**

- Same test: `latticecontracts.IdentityOf("FA-ASSERTION", 13)` matches the chain identity; canonical form `FA/ASSERTION@13` (PL-1 triple). Package-level: `TestResolveIdentityTriple` verifies `FA/ASSERTION@13`, `FA/ENGRAM@13`, `FA/RELATIONSHIP@13` and agreement with `gen.IdentityOf`.

### 2.7 Equivalent local evaluation outcome (ADR-0157 §16 equivalence) — **PASS**

- `TestLayerBOutcomeEquivalenceWithLayerAActive` (`tests/trust_layer_test.go`): with Layer A active in the provider admission path, the assessment executor (`assessment.NewExecutor`) consumes declared trust contexts seeded **through the gated provider** and resolves exactly as before:
  - declared Strong (Trust Level Strong, lineage Full) → `Trust.Resolved == "Strong"`, consumed, matched 1, not ambiguous;
  - declared None → `Trust.Resolved == "None"`, not ambiguous.
- Layer B behaviour unchanged is also covered by the untouched behavioural runtime: `internal/behaviour/trust.go` changed documentation-only; the full `internal/behaviour`, `internal/assessment`, `internal/query`, `internal/evolution` suites pass unmodified apart from the revision bump.

### 2.8 Operational validation evidence — **PASS**

- Real provider (`internal/store/fs`) exercised end-to-end for admission, refusal, retrieval and equivalence (tests above) — no mocks, no test doubles in the admission path.
- All evidence captured on register revision 13 with both generation gates verified (§1).

---

## 3. No-regression checks

- `go run ./cmd/registergen -verify` → PASS (empty diff) — generated artefacts not hand-edited.
- `go run ./cmd/behaviourgen -verify` → PASS (empty diff, 0 orphans).
- `go test ./...` → 487 top-level PASS, 0 failures.
- Doctrine untouched: no file under `docs/adr/` modified (AC-RLAT3-8; verified by working-tree inspection — all doctrine records outside the lattice repo and untouched within it).

## 4. Residual validation risk

None blocking. Routed questions (RQ-RLAT3-1..6) are conservative fail-closed interpretations recorded in D-REAL-LAT-8 §5 and D-REAL-LAT-9 §4; each is test-anchored and separately amendment-gated.
