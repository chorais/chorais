# ECOS-F:6:5 D-2 — Discovery & Query Certification Report

Execution deliverable for **CP3-C1** (discovery & query realisation
completeness) and **CP3-C2** (semantic correctness), produced under
the ECOS-F:6:5 commission (S-1, S-2). Fresh execution only; every
evidence pointer below is from this session's battery. Submitted for
the ECOS-F:6:5 Disposition Review; no self-acceptance occurs.

---

# 1. CP3-C1 — Discovery (B-8) Realisation Completeness

Reconciled against the ECOS-F:6 charter, the ECOS-F:6:0 D-1 discovery
inventory (surfaces B8-1..B8-10) and the accepted invocation (INV-1,
INV-2) and Scoped Read-Path Enumeration dispositions:

| Surface | Certification evidence (fresh) | State |
|---|---|---|
| B8-1 Document model (Discovery = Query, IA-04 §1.2) | shared document model realised in `internal/query` (parser consumed by discovery); `TestRequestParseValid`, `TestRequestParseMalformed` PASS inside fresh VB-3 | REALISED |
| B8-2 Pipeline stages | seven-stage pipeline (`Request Parse → Scope Gate → Bounded Enumeration → Retrieval → Visibility Gate → Semantic Evaluation → Canonical Ordering & Round-Trip`) accepted at 6:2-F-2; fresh end-to-end `TestDiscoveryEndToEnd` PASS | REALISED |
| B8-3 Discovery-record round-trip | fresh SD-1 chain phases `discovery-persist`/`discovery-verify` per provider, all PASS (D-4 §2); collision fail-closed `TestDiscoveryIdentityCollision` PASS | REALISED |
| B8-4 Visibility interaction | `TestDiscoveryVisibilityDenialMesh`, `TestDiscoveryGateRefusalDenied`, `TestDiscoveryOutOfScopeContentFreeDenial`, `TestDiscoveryEvaluationAtAccessNoCache` all PASS | REALISED |
| B8-5 Trust-posture interaction | trust consumed within evaluation context; `TR-EVAL-AT-USE` (ADR-0134 D-4) holds — D-5 §4; 6:2 observation OBS-6:2-A closed by 6:3 acceptance | REALISED |
| B8-6 Semantic-evaluation interaction | evaluation via layer-2 substrate; no governance authority migrated (D-5 §3 grant-path search zero hits) | REALISED |
| B8-7 Canonical ordering | singular shared comparator; `TestOrderingDigestStability`, `TestDiscoveryDeterminism`, `TestDiscoveryCrossProviderOrderingEquivalence` PASS | REALISED |
| B8-8 Registry discovery mode | IA-04 §16 fails closed (OBS-6:3-A RECORDED at 6:3); `TestQueryRegistrySurfaceFailClosed` PASS fresh | FAIL-CLOSED (intentional, per accepted disposition) |
| B8-9 Non-mutation boundary | read-only enumeration; sole write path via validated `Persist`; store non-mutation probes inside fresh CP-1 `certify` and corpus provider gates | REALISED |
| B8-10 Execution scope | distributed discovery routed to ECOS-F:9 (E-5); routing record intact; nothing constructed | ROUTED (per charter) |

No capability was accepted by assumption: every realised surface
cites fresh executable evidence; every non-realised surface carries an
explicit, accepted disposition (B8-8 fail-closed, B8-10 routed).

# 2. CP3-C1 — Query (B-9) Realisation Completeness

Reconciled against the ECOS-F:6:0 D-2 query inventory (surfaces
Q9-1..Q9-14) and the IA-04 §1–§18 conformance matrix:

| Surface | Certification evidence (fresh) | State |
|---|---|---|
| Q9-1 Document parsing (§2) | `TestQueryParseValid`, `TestQueryParseMalformed` PASS | REALISED |
| Q9-2 Validation & capability advertisement (§18) | `TestQueryTrustFailClosedBoundaries`; failure classes `E-BOOLEAN-OPERATOR`, `E-REGISTRY-SURFACE`, `E-EVALUATION-CONTEXT`, `E-UNKNOWN-FIELD` exercised by corpus gates and negative fixtures — D-3 §3 | REALISED |
| Q9-3 FROM search space (§3) | resolved only through the Scoped Read-Path Enumeration; enumeration-consumption boundary evidenced by corpus gates | REALISED |
| Q9-4 USING evaluation context (§4) | context binding consumed by semantic evaluation; missing-required context fails closed (D-3 §3) | REALISED |
| Q9-5 Conjunctive WHERE (§5) | boolean-operator rejection evidenced (`E-BOOLEAN-OPERATOR`) | REALISED |
| Q9-6 Filter operators (§6) | `TestQueryFilterOperators` PASS fresh | REALISED |
| Q9-7 Field classes (§8–§10) | intrinsic/computed/canonical resolution against `internal/contract/gen`; nothing invented (E-1/E-7) | REALISED |
| Q9-8 SORT (§13) | `TestQuerySortAndLimit` PASS; singular canonical ordering authority (F-2 adopted) | REALISED |
| Q9-9 LIMIT (§14) | boundary fixtures `qry-boundary-limit-{zero,exact,over}.yaml` PASS | REALISED |
| Q9-10 AS output scopes (§15) | `TestQueryResultShapes` PASS fresh | REALISED |
| Q9-11 Enumeration consumption | read-only, ordered, scoped consumption; no out-of-bound access | REALISED |
| Q9-12 Failure semantics | fail-closed throughout; ET-1/ET-2 taxonomy reuse; malformed-equivalence `TestQueryProviderMalformedEquivalence` PASS | REALISED |
| Q9-13 Knowledge mode (§17) | intrinsic + computed + canonical + payload evaluation over realised records | REALISED |
| Q9-14 Registry mode (§16) | fails closed (OBS-6:3-A); `TestQueryRegistrySurfaceFailClosed` PASS | FAIL-CLOSED (intentional) |

IA-04 §1–§18: every clause explicitly dispositioned; §11/§12 evidenced
no-ops (per the accepted 6:0/6:3/6:4 lineage); §16 fail-closed; no
clause remains partially implemented or unallocated.

# 3. CP3-C2 — Semantic Correctness: Outcomes

Certification verifies behaviour, not merely implementation presence:

- **Positive outcomes**: discovery multi-class/multi-result,
  single-class, persisted-materialisation fixtures and query
  operator/sort/limit/result-shape fixtures all produce their expected
  outcomes — fresh corpus gates
  (`TestDiscoveryCorpusConformance`, `TestQueryCorpusConformance`)
  PASS inside VB-3.
- **Negative/fail-closed outcomes**: every fail-closed branch
  exercised (CD-3) — malformed, unsafe-class, unknown-field,
  boolean-operator, registry-surface, evaluation-context,
  ambiguous-class (`VIS-CLASS-AMBIGUITY`), mesh denial
  (`VIS-CLASS-MESH`) — fresh corpus estate-integrity gates PASS.
- **Validation outcomes**: malformed and unsafe inputs fail closed
  with provider-equivalent error surfaces
  (`TestQueryProviderMalformedEquivalence` PASS).

# 4. CP3-C2 — Semantic Correctness: Doctrine Outcomes

- **Visibility Evaluated At Access** (`VIS-EVAL-AT-ACCESS`,
  ADR-0133 D-3): `TestQueryVisibilityEvaluationAtAccess`,
  `TestDiscoveryEvaluationAtAccessNoCache` PASS fresh — outcomes are
  evaluated at access, never cached, never bypassed (M4-3 component).
- **Trust Never Cached** (`TR-EVAL-AT-USE`, ADR-0134 D-4):
  `TestQueryTrustConsumption`, `TestQueryTrustNoCache` PASS fresh;
  positive resolution proposal-detected (`TRUST-USE-DECISION`), never
  a governance grant (OBS-6:3-C adopted).
- **Determinism**: `TestQueryDeterminism`, `TestDiscoveryDeterminism`,
  `TestOrderingDigestStability` PASS fresh; restart equivalence
  byte-identical (D-4 §3).

# 5. CP3-C2 — Provider-Level Semantic Equivalence

Cross-provider outcomes and error surfaces are equivalent across
Filesystem, SQLite, PostgreSQL: corpus provider-conformance gates
PASS fresh (VB-10); restart-chain compare manifests
`cross.yaml`, `cross-enum.yaml`, `cross-disc.yaml`, `cross-qry.yaml`
each record `agree: true` for all 3 provider pairs with
`pass: true` (D-4 §3). No provider-specific semantic divergence
requires exception treatment.

# 6. CP3-C1/C2 Determination

**CP3-C1 — CERTIFIED PASS. CP3-C2 — CERTIFIED PASS.**
B-8 and B-9 exist as executable runtime capability reconciled against
charter, IA-04, invocation surface and enumeration surface, with
fresh semantic-correctness evidence; nothing was accepted by
assumption.

End of D-2.
