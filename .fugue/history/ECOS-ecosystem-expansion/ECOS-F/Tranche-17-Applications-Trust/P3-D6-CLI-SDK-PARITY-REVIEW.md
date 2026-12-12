# P3-D6 — CLI / SDK Parity Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

For every realised capability, does equivalent operator capability exist in both the CLI and the SDK (P3-6, P3T-5)? Where parity is absent, is it documented and justified — never silent?

## 2. Method

Every SDK-exported operation was inventoried from the package of record (`sdk/`) and matched against the command surfaces of record (`cmd/lattice`, `cmd/lattice-exchange`). Parity status vocabulary: **PARITY** (both surfaces, accepted CLI↔SDK equivalence evidence exists or was produced by this commission) · **CLI-ONLY — DOCTRINAL** (command surface only by accepted governance/doctrine posture) · **CLI-ONLY — JUSTIFIED** (command surface only with a disclosed, commissioned justification) · **SDK-ONLY — JUSTIFIED** (SDK convenience without a command counterpart, disclosed).

## 3. Parity matrix of record

### 3.1 Knowledge plane (Session facade — `sdk/knowledge.go`, `sdk/write.go`, `sdk/exchange.go`, `sdk/executors.go`)

| Capability | CLI | SDK | Status | Evidence |
|---|---|---|---|---|
| Persist | `lattice persist` | `Persist()` | PARITY | SDK Foundation Realisation battery |
| Import | `lattice import` / `lattice-exchange import` | `ImportRecord()` / `ExchangeImport()` | PARITY | SDK battery + exchange tests |
| Export | `lattice export` / `lattice-exchange export` | `ExportRecord()` / `ExchangeExport()` | PARITY | SDK battery + exchange tests |
| Query (executors) | `lattice query` | `Query()` / `Dispatch()` | PARITY | `sdk/executors_test.go` |
| Discover (executors) | `lattice discovery` family | `Discover()` | PARITY | SDK battery |
| Object query / inspect / explain / trace / verify | `lattice query/inspect/explain/trace/verify` | `ObjectQuery()` / `Inspect()` / `Explain()` / `Trace()` / `VerifyRecord()` / `VerifyAddress()` | PARITY | SDK battery |
| Status | `lattice status` | `Status()` | PARITY | SDK battery |
| Enumerate | `lattice enumerate` | `Enumerate()` | PARITY | SDK battery |
| Lookup | `lattice lookup` | `Lookup()` | PARITY | SDK battery |
| Resolve (address) | `lattice address` resolve path | `Resolve()` / `resolveMirrored()` | PARITY | SDK battery |
| Understand | `lattice understand` | `Understand()` | PARITY | `sdk/understand_test.go` |
| Provider/capabilities | `lattice capabilities` | `Capabilities()` | PARITY | SDK battery |
| Assertions/perspectives/lenses/engrams lifecycle | `lattice assertion|perspective|lens|engram …` | — | CLI-ONLY — DOCTRINAL | Governance lifecycle verbs are stewardship acts (E-ENUM-MEMBERSHIP, ADR-0121 D-9 — transitions are governance acts); write planes remain CLI stewardship surfaces (SDK-C2) |

### 3.2 RegistryHub (Registry facade — `sdk/registry.go`)

| Capability | CLI | SDK | Status | Evidence |
|---|---|---|---|---|
| Resolve | `registry resolve` | `Registry.Resolve()` | PARITY | `TestSDKRegistryResolveCLIParity` + RRV battery (Registry Resolve commission) |
| ResolveRevision / ResolveLineage | revision/lineage disclosure within resolve | `Registry.ResolveRevision()` / `Registry.ResolveLineage()` | PARITY | RR-8 SDK contract; RRV-5 |
| Query | `registry query` | `Registry.Query()` | PARITY | Registry battery |
| Enumerate | `registry enumerate` | `Registry.Enumerate()` | PARITY | Registry battery |
| Search | `registry search` | `Registry.Search()` | PARITY | Registry battery |
| Validate | `registry validate` | `Registry.Validate()` | PARITY | Registry battery |
| Audit | `registry audit` | `Registry.Audit()` | PARITY | Registry battery |
| Reconcile | `registry reconcile` | `Registry.Reconcile()` | PARITY | Registry battery |
| Export | `registry export` | `Registry.Export()` | PARITY | Registry battery |
| Families | `registry families` | `Families()` / `FamilyName()` / `Scope()` | PARITY | Registry battery |
| Create/Update/Remove | `registry create/update/remove` | — | CLI-ONLY — DOCTRINAL | Governed write plane (SP-3); SDK-C2 gate |

### 3.3 Pathfinder (this commission — `sdk/pathfinder.go`)

| Capability | CLI | SDK | Status | Evidence |
|---|---|---|---|---|
| Collections | `pathfinder collections` | `Pathfinder.Collections()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKPathfinderCollectionsCLIParity` |
| Traverse | `pathfinder traverse` | `Pathfinder.Traverse()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKPathfinderTraverseCLIParity` |
| Explore | `pathfinder explore` | `Pathfinder.Explore()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKPathfinderExploreCLIParity` |
| Relationships survey | `pathfinder relationships` | `Pathfinder.SurveyRelationships()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKPathfinderSurveyCLIParity` |
| Explain (discovery session) | `pathfinder explain` | `Pathfinder.Explain()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKPathfinderExplainCLIParity` |
| Discover (execution) | `pathfinder discover` | — | CLI-ONLY — DOCTRINAL | Discovery execution is a materialisation act producing FD-DISCOVERY-RESULT-RECORDS; SDK consumers read the record via Explain. Preserves discovery doctrine unchanged. |
| Differential | `pathfinder differential` | — | CLI-ONLY — JUSTIFIED | The differential harness is an operator-operated comparator instrument producing evidence, not a read-plane capability; no SDK mirror is warranted. Disclosed absence. |

### 3.4 Synaptic (this commission — `sdk/synaptic.go`)

| Capability | CLI | SDK | Status | Evidence |
|---|---|---|---|---|
| Contradictions (+ impact) | `synaptic contradictions [-impact]` | `RelationshipContradictions(withImpact)` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKRelationshipContradictionsCLIParity` |
| Relationship explain | `synaptic relationship-explain` | `RelationshipExplain()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKRelationshipExplainCLIParity` |
| Relationship trace | `synaptic relationship-trace` | `RelationshipTrace()` | **PARITY — CLOSED BY THIS COMMISSION** | `TestSDKRelationshipTraceCLIParity` |
| Relate | `synaptic relate` | — | CLI-ONLY — DOCTRINAL | Governed write plane (candidate → assertion → governance review); SDK-C2 gate; AC-SDK-R7 |
| Supports / Corroborates / Relationship-impact verbs | refused of record | — | N/A — REFUSED SURFACE | DESIGN-05 disposition §11; both surfaces decline |

### 3.5 Synthesis

| Capability | CLI | SDK | Status | Evidence |
|---|---|---|---|---|
| Understand | `lattice understand` | `Understand()` | PARITY | SDK battery (§3.1) |
| Run / Compare / Explain / Refresh | `synthesis run/compare/explain/refresh` | — | CLI-ONLY — JUSTIFIED (deferred) | Formation-act doctrine; mirrors SCD-PD-7 Formulate deferral (FD-1..FD-4). Routed to Authority as recommendation (P3-D8 §5). |

### 3.6 Tension / assessment

| Capability | CLI | SDK | Status | Evidence |
|---|---|---|---|---|
| Assess (B-11 executor kind) | `lattice assess` | `Dispatch("assess", …)` executor path | PARITY | `sdk/executors_test.go` |
| Standalone tension assessment surface | `lattice assess` disclosure posture | — | CLI-ONLY — JUSTIFIED (deferred) | Advisory-only doctrine: an invocable programmatic tension act would risk a new decision pathway (P3T-7). Routed as recommendation (P3-D8 §5). |

## 4. Parity determinations

- **PD-6.1** Every read-plane capability realised by the programme now has both CLI and SDK surfaces, or carries a disclosed, justified, doctrinally grounded CLI-only posture. **Zero silent parity gaps remain** (P3T-5).
- **PD-6.2** Eight parity gaps were closed by this commission's implementation: five Pathfinder read-plane surfaces, three Synaptic read-plane surfaces. All eight carry new CLI-parity acceptance tests executed against the real binaries.
- **PD-6.3** The write plane remains uniformly CLI-only across all stewardship domains (registry mutate, synaptic relate, lifecycle verbs) — one consistent governance posture, not a per-domain accident (SDK-C2).
- **PD-6.4** Justified deferrals (synthesis formation acts, standalone tension surface, differential harness, discovery execution) are all disclosed with doctrinal grounds and none is a silent gap.

## 5. Determination

**CLI/SDK parity review: COMPLETE.** Eight closures realised; all remaining asymmetries disclosed and justified.
