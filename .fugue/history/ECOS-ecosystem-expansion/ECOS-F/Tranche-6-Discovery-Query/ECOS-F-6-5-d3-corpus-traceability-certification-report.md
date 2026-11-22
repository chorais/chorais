# ECOS-F:6:5 D-3 — Corpus & Traceability Certification Report

Execution deliverable for **CP3-C3** (corpus & traceability
certification), produced under the ECOS-F:6:5 commission (S-3).
Certifies the corpus estate prepared by ECOS-F:6:4 against fresh
execution. Submitted for the ECOS-F:6:5 Disposition Review; no
self-acceptance occurs.

---

# 1. Corpus Estate Certification

The estate is intact and matches the accepted 6:4 record (verified
fresh this session by direct enumeration):

| Element | Count (fresh) | Location |
|---|---|---|
| Discovery fixtures | **28** (`dis-*.yaml`) | `lattice/tests/fixtures/discovery/` |
| Discovery materialisation seeds | 2 (`mesh-assertion.yaml`, `second-assertion.yaml`) | `tests/fixtures/discovery/seeds/` |
| Query fixtures | **62** (`qry-*.yaml`) | `lattice/tests/fixtures/query/` |
| Query materialisation seeds | 8 (incl. trust-posture variants) | `tests/fixtures/query/seeds/` |
| Index manifests | 2 (`index.yaml`, one per estate) | per estate |
| Corpus runner test functions | 3 discovery + 4 query | `internal/discovery/corpus_test.go`, `internal/query/corpus_test.go` |

Seeds are corpus materialisation inputs, not fixtures; the certified
fixture population remains 28 + 62 = **90 fixtures**, exactly as
accepted at ECOS-F:6:4.

Fresh certification: `TestDiscoveryCorpusEstateIntegrity`,
`TestDiscoveryCorpusConformance`,
`TestDiscoveryCorpusProviderConformance`,
`TestQueryCorpusEstateIntegrity`, `TestQueryCorpusIA04Coverage`,
`TestQueryCorpusConformance`, `TestQueryCorpusProviderConformance`
— all PASS inside fresh VB-3 (1293/1293, 0 failures). **Orphan
absence**: `go run ./cmd/behaviourgen -verify` → BEHAVIOURAL CORPUS
GATE: PASS (empty diff, **0 orphans**), fresh this session.

# 2. IA-04 Traceability Certification

The clause → behaviour → code → test → fixture → outcome → CP-3
component traceability estate (established at 6:4 D-3) is certified
fresh by the corpus coverage gate `TestQueryCorpusIA04Coverage`:

- **IA-04 §1–§18**: all clauses allocated and traced; no clause
  untraced; no conformance assertion relies on narrative.
- **§11, §12**: evidenced no-op dispositions (accepted lineage from
  6:0 F-3 through 6:3-F-2 and 6:4-F-3) — explicit treatment, not
  silent omission.
- **§16**: fail-closed disposition (OBS-6:3-A RECORDED), executed by
  `TestQueryRegistrySurfaceFailClosed` — PASS fresh.
- **§18**: validation fail-closed semantics certified (D-2 §3).

# 3. Coverage Doctrine Compliance (CD-1..CD-6)

| Doctrine | Certification evidence | State |
|---|---|---|
| CD-1 discovery positive/negative/boundary | discovery fixture families: 4 positive, 15 negative, 1 boundary (`dis-boundary-empty-corpus`), dark/denial/ambiguity families — estate-integrity gate PASS | SATISFIED |
| CD-2 query positive/negative/boundary/dark-path | query fixture families incl. 5 boundary fixtures and dark-path family — IA04Coverage + Conformance gates PASS | SATISFIED |
| CD-3 every fail-closed branch tested | negative + dark fixtures enumerate failure classes (`E-BOOLEAN-OPERATOR`, `E-REGISTRY-SURFACE`, `E-EVALUATION-CONTEXT`, `E-UNKNOWN-FIELD`, unsafe class, ambiguity, mesh) — PASS | SATISFIED |
| CD-4 visibility-consumption paths tested | `TestQueryVisibilityGateMeshDenial`, `TestQueryVisibilityEvaluationAtAccess`, `TestDiscoveryVisibilityDenialMesh`, `TestDiscoveryGateRefusalDenied` + denial fixtures — PASS | SATISFIED |
| CD-5 trust-consumption paths tested | `TestQueryTrustConsumption`, `TestQueryTrustNoCache`, `TestQueryTrustFailClosedBoundaries` + trust seeds — PASS | SATISFIED |
| CD-6 traceability over percentages | certification claims are clause/surface-traced (D-2 §1–§2, D-3 §2), not percentage-based | SATISFIED |

# 4. Dark-Path Certification (S-4 cross-reference)

All nine commissioned dark-path categories are evidenced by executed
fixtures and tests: malformed requests; unsupported operators;
visibility denial; trust refusal; unavailable capabilities (§16
fail-closed); restart inconsistency (compare manifests, D-4 §3);
provider divergence (malformed-equivalence, D-4 §3); ambiguity
handling (`VIS-CLASS-AMBIGUITY` posture); fail-closed pathways
(CD-3). Dark-path **execution** is evidenced inside fresh VB-3 and
VB-11 — not asserted narratively.

# 5. CP3-C3 Determination

**CP3-C3 — CERTIFIED PASS.** Fixture completeness, traceability
completeness, IA-04 coverage, orphan absence and coverage-doctrine
compliance are all certified against fresh execution. The corpus
estate location reconciliation (CP3-C3 planned at
`tests/fixtures/generated/behaviour/`, realised at
`tests/fixtures/{discovery,query}/` under WP-04/GE-1 discipline) was
accepted at ECOS-F:6:4 (OBS-6:4-B ADOPTED) and carries unchanged.

End of D-3.
