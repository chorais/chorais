# ECOS-F:6:5 D-6 — Repository Truth Inspection Report

Execution deliverable for **CP3-C8** (closing repository truth
inspection, VB-12), produced under the ECOS-F:6:5 commission (S-8).
Non-sampled, complete inspection of implementation, tests, fixtures,
evidence, traceability and certification claims. Documentation never
counts as implementation. Submitted for the ECOS-F:6:5 Disposition
Review; no self-acceptance occurs.

---

# 1. Inspection Method

- **Non-sampled**: every certification assertion in D-1..D-5 was
  traced to executable artefacts; every search was run over complete
  populations (full source trees, full fixture estates, full test
  function inventories), not samples.
- **Fresh**: all inspections executed this session; all cited test
  results come from this session's `-count=1` battery.
- **Read-only**: no production code, test or fixture was modified
  (C-1/C-2 compliance); the inspection itself altered nothing.

# 2. Claim → Code → Test → Evidence Reconciliation

Per-claim reconciliation for the certification assertions in
D-1..D-5:

| Claim | Code | Test | Fresh evidence |
|---|---|---|---|
| Read-only enumeration contract | `internal/store` enumeration surface + shared comparator | `TestOrderingDigestStability` + store tests within VB-3 | 1293/1293 fresh; `cross-enum.yaml` 3/3 AGREE |
| Discovery runtime behaviour | `internal/discovery` pipeline + `invocation.KindDiscovery` registration | `TestDiscoveryEndToEnd` + 12 further discovery tests | VB-3 fresh PASS; `cross-disc.yaml` 3/3 AGREE |
| Query runtime behaviour (IA-04 §1–18) | `internal/query` parser/validator/evaluator/outcome | 22 query test functions | VB-3 fresh PASS; `TestQueryCorpusIA04Coverage` PASS |
| Visibility gated at access, never cached | `VIS-EVAL-AT-ACCESS` assertions in query+discovery runtime | `TestQueryVisibilityEvaluationAtAccess`, `TestDiscoveryEvaluationAtAccessNoCache` | VB-3 fresh PASS |
| Trust consumed, never cached | `TR-EVAL-AT-USE` assertions; proposal-detected resolution | `TestQueryTrustConsumption`, `TestQueryTrustNoCache` | VB-3 fresh PASS |
| Fail-closed validation semantics | `E-BOOLEAN-OPERATOR`, `E-REGISTRY-SURFACE`, `E-EVALUATION-CONTEXT`, `E-UNKNOWN-FIELD` enforcement | `TestQueryParseMalformed`, `TestQueryTrustFailClosedBoundaries`, `TestQueryRegistrySurfaceFailClosed` + negative fixtures | VB-3 fresh PASS |
| Provider equivalence | three certified providers, shared ordering authority | 4 equivalence test functions + corpus provider gates | VB-10 fresh PASS; 4 compare manifests 12/12 AGREE |
| Restart equivalence (SD-1) | `cmd/restartcheck` fresh-process phases | per-phase reports | D-4 §2 — 3×7 phases, 0 failures |
| Register Revision 11 / layer-1 stability | `cmd/registergen`, `internal/contract/gen` | regeneration gate + CP-1 fixture population | `registergen -verify` PASS (empty diff); `certify` PASS fresh |
| Corpus & traceability (90 fixtures) | `tests/fixtures/{discovery,query}/` + corpus runners | 7 corpus gate functions | VB-6 fresh PASS; `behaviourgen -verify` 0 orphans |

**Result: every certification claim possesses repository evidence;
no claim rests on narrative alone.**

# 3. Documentation-Only Claim Search

Searched for assertions supported by documentation but not by
executable code/tests: **none identified**. Each 6:5 deliverable
cites commands run this session and artefacts verifiably present on
disk (`/tmp/ecos-f-6-5-restart/` reports and compare manifests;
tranche-folder deliverables). The tranche's behaviour claims trace
to the accepted 6:2/6:3 implementations, which remain in the
uncommitted work estate and re-verified fresh (VB-1..VB-11).

# 4. Shadow-Implementation Search

Full-population search over non-test Go in `internal/query`,
`internal/discovery`, `internal/invocation`, `internal/store` for
`TODO|FIXME|not implemented|unimplemented|panic(` — **2 hits, both
benign** (fresh this session):

1. `internal/query/outcome.go:246` — panic on unsupported internal
   `mapNode` type: fail-closed internal invariant protecting the
   outcome materialiser; unreachable via validated input; consistent
   with the accepted fail-closed posture (6:3-F-3).
2. `internal/store/fs/fs.go:75` — design comment "Everything not
   implemented is declared false": the capability-declaration
   doctrine, not an unimplemented capability.

**No shadow implementation exists.**

# 5. Observations Carried Forward (surfaced, not repaired)

| Observation | State at CP-3 |
|---|---|
| OBS-6:4-A — vacuous legacy `TestQueryNonMutation` invariant (classScheme keys, not values) | RECORDED at 6:4; superseded by the corpus population invariant; remains passing in VB-3; correction/retirement stays recommended to a future implementation-authorised unit (no remediation authority here, C-2) |
| OBS-6:3-A — IA-04 §16 registry mode fail-closed | RECORDED at 6:3; carried to platform authority; `TestQueryRegistrySurfaceFailClosed` PASS fresh |
| OBS-6:4-C — inert runner pointer fields | RECORDED at 6:4; transparency note; no behavioural effect |
| R-1 — PostgreSQL availability precondition | SATISFIED fresh (D-4 §4); standing precondition carried |
| 6:1 F-1 — case-insensitive filesystem characteristic | RECORDED; implementation characteristic, not divergence |
| 6:1 F-2 — canonical ordering authority | ADOPTED; singular comparator confirmed fresh (`cross-enum.yaml`: 42 classes, identical canonical order ×3 pairs) |

# 6. CP3-C8 Determination

**CP3-C8 — CERTIFIED PASS.** Repository truth is established through
non-sampled inspection: implementation claims map to executable code,
executable tests, executable fixtures and executable results; no
documentation-only claim exists; no shadow implementation exists; all
observations are surfaced with explicit dispositions.

End of D-6.
