# WSG-P3REAL01 - P3 Operator Surface Completion Programme - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01
Byte-faithful concatenation of P3-D1..P3-D10. Verification hash recorded in session-log, not here.

---

# P3-D1 — RegistryHub Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the RegistryHub operator surfaces of record (Resolve, Query, Enumerate, Validate, Audit, Reconcile, Export) constitute a complete, fail-closed, traceable operator surface set (P3-1), and do any visibility gaps require closure under this commission?

## 2. Surfaces assessed

Assessed against `cmd/lattice/registry.go` (command surface) and `sdk/registry.go` (SDK facade), both realisations of the RegistryHub doctrine of record (RegistryHub Phase-1 COMPLETE per AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01).

| P3-1 surface | Command surface | SDK surface | Visibility posture |
|---|---|---|---|
| Resolve | `registry resolve` — FOUND / NOT_FOUND / AMBIGUOUS fail-closed outcome model | `Registry.Resolve()` (mirror) | Full revision disclosure, lineage, deterministic |
| Query | `registry query` | `Registry.Query()` | Explicit contract failure for invalid queries (accepted RR-D2 divergence) |
| Enumerate | `registry enumerate` | `Registry.Enumerate()` | Deterministic listing |
| Validate | `registry validate` | `Registry.Validate()` | Contract validation report, no write |
| Audit | `registry audit` | `Registry.Audit()` | Audit posture of record |
| Reconcile | `registry reconcile` | `Registry.Reconcile()` | Reconciliation report |
| Export | `registry export` | `Registry.Export()` | Registry-scoped export |
| Families | `registry families` | `Families()` + `Registry.FamilyName()` / `Registry.Scope()` | Family disclosure |

Additional read/revision surfaces of record: `Registry.ResolveRevision()`, `Registry.ResolveLineage()` (RR-8 SDK contract realised); `Registry.Search()` (declared search spec, distinct from discovery).

## 3. Findings

- **F1.1** Every P3-1 named surface exists on both surfaces of record. No missing RegistryHub operator surface was found.
- **F1.2** The Registry Resolve SDK closure and its CLI parity acceptance (`TestSDKRegistryResolveCLIParity` and companion battery) were realised and accepted under the Registry Resolve commission; this assessment re-confirms the surfaces unchanged.
- **F1.3** The SDK Registry facade is strictly read-plane plus validation/reconciliation reporting. The governed write plane (`registry create/update/remove` through `registryMutate`) remains CLI stewardship surface only — consistent with the SDK-C2 governance gate and AC-SDK-R7. This is a doctrinal posture, not a parity gap.
- **F1.4** Resolve outcome transparency (FOUND / NOT_FOUND / AMBIGUOUS / INVALID-as-contract-failure) is preserved verbatim through both surfaces; no silent fallback exists (RR-1, SP-5).

## 4. Gaps requiring closure

None. P3-1 is complete as realised. No new RegistryHub surface is created by this commission (architectural constraint: RegistryHub semantics unmodified).

## 5. Determination

RegistryHub operator surfaces: **COMPLETE — no gaps requiring closure.**

# P3-D2 — Pathfinder Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Pathfinder operator surfaces of record (Discover, Traverse, Explore, Differential, Explain, Collections, Relationships) preserve the discovery doctrine of record — **Discovery Influence NOT ESTABLISHED** — without amendment (P3-2, P3T-6), and are any surface gaps disclosed rather than silently present?

## 2. Surfaces assessed

Assessed against `cmd/lattice/pathfinder.go` and the new SDK closure `sdk/pathfinder.go` (this commission).

| P3-2 surface | Command surface | SDK surface | Assessment |
|---|---|---|---|
| Discover | `pathfinder discover` | — (deliberate) | Discovery execution is a governance-adjacent materialisation act producing FD-DISCOVERY-RESULT-RECORDS; it remains a CLI stewardship surface. SDK read-plane consumption of the *result* is provided via Explain. |
| Collections | `pathfinder collections` | `Pathfinder.Collections()` | **Closed by this commission** (was SDK parity gap) |
| Traverse | `pathfinder traverse` | `Pathfinder.Traverse()` | **Closed by this commission**; depth bound required 1..8, unbounded refused fail-closed on both surfaces |
| Explore | `pathfinder explore` | `Pathfinder.Explore()` | **Closed by this commission**; depth-0 defaulting to 2 is disclosed on both surfaces, never silent |
| Relationships (survey) | `pathfinder relationships` | `Pathfinder.SurveyRelationships()` | **Closed by this commission**; outside-vocabulary filter values refused fail-closed on both |
| Explain | `pathfinder explain` | `Pathfinder.Explain()` | **Closed by this commission**; VR-4 posture preserved — record never rewritten |
| Differential | `pathfinder differential` | — (justified absence) | The differential evidence harness is a comparator instrument operated by the operator, not a read-plane capability; see P3-D6 §Differential |

## 3. Discovery doctrine verification

- **F2.1** Every SDK Pathfinder method wraps the identical internal functions the command surface wraps (`pathfinder.ListCollections`, `Traverse`, `Explore`, `SurveyRelationships`, `Explain`) over the same store and the same `VisibilitySession` of record. Divergence between surfaces is structurally impossible without diverging the internals.
- **F2.2** Denied and uncharted relationship records are disclosed content-free through the SDK mirrors exactly as the command surface discloses them (`Denied`, `Uncharted` carriers); nothing is silently dropped.
- **F2.3** Filtered survey results are disclosed through the `TotalCount`/`ShownCount` delta on both surfaces — the filtered-out is counted, never hidden.
- **F2.4** No SDK surface searches, expands, recommends, infers or discovers beyond accepted Pathfinder semantics. Resolution (RegistryHub) and Discovery (Pathfinder) remain distinct capability classes (RR-PD-4, RR-PD-9 preserved). **Discovery Influence remains NOT ESTABLISHED, without qualification.**

## 4. Gaps requiring closure

The five read-plane SDK gaps (Collections, Traverse, Explore, SurveyRelationships, Explain) were **closed by this commission** via `sdk/pathfinder.go` with CLI-parity acceptance tests (`sdk/pathfinder_test.go`). The two remaining absences (Discover execution, Differential harness) are disclosed and justified in P3-D6 — they are not silent gaps.

## 5. Determination

Pathfinder operator surfaces: **COMPLETE — doctrine preserved, read-plane SDK parity closed.**

# P3-D3 — Synthesis Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Synthesis operator surfaces of record (Run, Compare, Explain, Refresh, Understand) provide the replay visibility, input disclosure and formation transparency the commission requires (P3-3), and does any surface require authorised completion under P3 scope?

## 2. Surfaces assessed

Assessed against `cmd/lattice/synthesis.go` (command surface) and the realised SDK surfaces (`sdk/understand.go`).

| P3-3 surface | Command surface | SDK surface | Assessment |
|---|---|---|---|
| Run | `synthesis run` | — (justified absence, see §3) | Formation act with full conditioning disclosure (`perspective-weights`, `perspective-explanations`, `conflict-strategy` disclosures at invocation) |
| Compare | `synthesis compare` | — (justified absence) | Differential formation comparison instrument |
| Explain | `synthesis explain` | — (justified absence) | Formation explanation surface |
| Refresh | `synthesis refresh` | — (justified absence) | Refresh/revision posture |
| Understand | `lattice understand` | `sdk.Understand()` | Realised and parity-accepted under the SDK Foundation Realisation (AT-1 battery, `sdk/understand_test.go`) |

## 3. Formation-act posture (justified SDK absence)

Synthesis Run, Compare, Explain and Refresh are **formation-act surfaces**, not read-plane surfaces: each invocation forms understanding artefacts under perspective conditioning, conflict strategy and declared evidence. The accepted programme doctrine (repo precedent — the un-commissioned-surface posture of record) refuses SDK mirrors of formation acts pending wire-stabilised conditioning disclosure; the same reasoning the Authority accepted when it deferred the Formulate contract family (SCD-PD-7: *Formulate remains deferred, owned by future contract design, not rejected* — FD-1..FD-4).

Consequently:

- **F3.1** No SDK synthesis-run mirror is created by this commission. Creating one unilaterally would amend formation disclosure doctrine without authority. This absence is recorded as a **justified deferral** and is carried to the Authority as a recommendation in P3-D8 §5.
- **F3.2** Replay visibility, input disclosure and formation transparency are assessed as complete on the command surface of record: `synthesis run` discloses perspective conditioning, conflict strategy, declared evidence and the formed understanding provenance at invocation time; replay of a formed understanding is exercised through the accepted understanding surfaces.
- **F3.3** The `Understand` capability (understanding derivation) is realised in both surfaces with accepted parity evidence.

## 4. Gaps requiring closure

None requiring execution under P3 scope. The synthesis formation-act SDK mirror is a candidate future surface, routed as a recommendation (P3-D8 §5), consistent with SCD-PD-7 sequencing expectation (post-WS-S, post-trust fabric, pre-service realisation).

## 5. Determination

Synthesis operator surfaces: **COMPLETE at command level; SDK formation-act mirror deliberately deferred and disclosed** — no un-disclosed gap exists.

# P3-D4 — Synaptic Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Synaptic operator surfaces of record (Relate, Contradictions, Explain, Trace, Relationship Impact) keep provenance and lineage visibility complete (P3-4), and are any parity gaps closed without amending the governed write plane?

## 2. Surfaces assessed

Assessed against `cmd/lattice/synaptic.go` (command surface) and the new SDK closure `sdk/synaptic.go` (this commission).

| P3-4 surface | Command surface | SDK surface | Assessment |
|---|---|---|---|
| Relate | `synaptic relate` | — (doctrinal posture) | Governed write plane: candidate → assertion → governance review → accepted relationship of record. Remains CLI stewardship surface only (SDK-C2 governance gate; AC-SDK-R7). |
| Contradictions | `synaptic contradictions [-impact]` | `RelationshipContradictions(withImpact)` | **Closed by this commission**; contradiction entities + impact assessment keyed identically to the command surface |
| Explain | `synaptic relationship-explain` | `RelationshipExplain()` | **Closed by this commission**; full provenance/authority/behaviour/metadata disclosure mirrored field-for-field (WSG-SYNP6) |
| Trace | `synaptic relationship-trace` | `RelationshipTrace()` | **Closed by this commission**; promotion chain Relationship → Decision → Assertion → Candidate → Evidence → Source; missing links disclosed, never fabricated (A1 AC-11) |
| Relationship Impact | `synaptic supports / corroborates / relationship-impact` | — | Refused future-candidate surfaces of record (DESIGN-05 disposition §11): the command surface itself declines these verbs; no SDK mirror is possible or warranted against a refused surface |

## 3. Provenance and lineage verification

- **F4.1** The SDK `Relationship` mirror carries all sixteen contract fields of the FA-RELATIONSHIP surface — including Provenance, Authority, Behaviour, PerspectiveContext, DerivedFrom and Contradictions — field-for-field, nil-preserving. Nothing is elided, nothing is fabricated (WSG-SYNP6).
- **F4.2** Contradiction impact assessment is keyed by the entity's FA-RELATIONSHIP identifier on both surfaces; an entity with no dependent records discloses an empty impact set, never a silent omission (A1 CE-6).
- **F4.3** The contradiction recipe exercised in acceptance (trusted `Causes` auto-accept, then trusted `Does-Not-Cause` escalation surfacing the Logical contradiction entity of record) is the certified TestTIT15 posture; the SDK surfaces the identical entity identity and `conflict_type` the CLI discloses.
- **F4.4** The SDK write-plane refusal holds: no SDK relate path exists, compile-time and runtime. The governed write plane's stewardship ownership is unchanged.

## 4. Gaps requiring closure

The three read-plane SDK gaps (Contradictions, Explain, Trace) were **closed by this commission** via `sdk/synaptic.go` with CLI-parity acceptance tests (`sdk/synaptic_test.go`). The relationship-impact verb family is a refused surface of record — disclosed, not a gap.

## 5. Determination

Synaptic operator surfaces: **COMPLETE — provenance and lineage visibility complete; write-plane stewardship untouched.**

# P3-D5 — Tension Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Tension surfaces of record provide assessment visibility, disclosure and replay visibility (P3-5) while preserving the **Advisory Only** doctrine — no new decision pathways created?

## 2. Surfaces assessed

| P3-5 surface | Surface of record | Assessment |
|---|---|---|
| Assessment execution | `lattice assess` (B-11 assessment executor, ECOS-F:7:1) — host of the assessment executor kind | Realised command surface |
| Assessment disclosure | `lattice assess` output posture: assessment posture, advisory routing, tension context disclosure (TIT-15 advisory-context posture of record) | Realised; advisory framing disclosed at invocation |
| Replay visibility | Replay of assessments through the replay estate of record | Realised through the replay machinery of record |
| Tension derivation surface (Understanding Tension Derivation) | **NOT REALISED** — standing WS-G backlog item (Understanding Tension Derivation Surface), explicitly out of P3 scope | Carried in backlog, unchanged |

## 3. Doctrine verification

- **F5.1** Tension remains **Advisory Only**. Every tension surface of record routes assessment outcomes as disclosed advisory posture; no surface converts a tension into a decision, a governance act or an automatic lifecycle transition. No new decision pathway was created by this commission — no Tension code was modified at all.
- **F5.2** Assessment visibility and disclosure are complete on the command surface of record; the SDK Foundation Realisation realised the executor dispatch surface (`Session.Dispatch`) through which the assessment executor kind is reachable, with accepted parity evidence (`sdk/executors_test.go`).
- **F5.3** A standalone tension SDK surface (assessment-verb mirror) does not exist. As with the synthesis formation acts, an un-commissioned SDK tension surface would risk converting advisory assessment into an invocable programmatic act — the exact doctrinal boundary P3-5 forbids. This absence is disclosed and routed as a recommendation in P3-D8 §5.

## 4. Gaps requiring closure

None under P3 scope. The Understanding Tension Derivation Surface remains the standing backlog item it was before this commission; its status is unchanged.

## 5. Determination

Tension operator surfaces: **COMPLETE — Advisory Only doctrine preserved without amendment; standalone SDK surface deferred and disclosed.**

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

# P3-D7 — Surface Consistency Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do all operator surfaces of record behave consistently in naming, diagnostics, error reporting, traceability and replay reporting under CF-WSG-4 and CF-WSG-5 (P3-7)?

## 2. Consistency assessment

Assessed across the surfaces of record (`cmd/lattice` domain surfaces, `cmd/lattice-exchange`, `sdk`). Status vocabulary: **CONSISTENT** · **CONSISTENT-WITH-DISCLOSED-VARIATION** (variation is deliberate, disclosed, and doctrine-grounded).

| Dimension | Assessment | Finding |
|---|---|---|
| Naming | CONSISTENT | Domain-prefixed verb model of record holds: `registry <op>`, `pathfinder <op>`, `synaptic <op>`, `synthesis <op>`, plus base-plane verbs. New SDK surfaces follow the same verb vocabulary 1:1 (`Collections/Traverse/Explore/SurveyRelationships/Explain`; `RelationshipContradictions/RelationshipExplain/RelationshipTrace`). No invented synonyms. |
| Identity rendering | CONSISTENT | Canonical `CLASS/id` identity rendering holds across both surfaces (`FA-RELATIONSHIP/<id>`, `FA-COLLECTION/<id>`, `FD-DISCOVERY-RESULT-RECORDS/<id>`); the SDK `RecordRef.String()` and `Reference.String()` render the identical form. |
| Diagnostics | CONSISTENT | Service-identity banners of record (`SYNAPTIC: OK`, `PATHFINDER: …`, `REGISTRY: …`) on success; typed failure rendering on stderr with non-zero exit on failure. SDK surfaces return typed, wrapped errors with the `sdk: <domain> …: %w` prefix preserving the internal classification sentinels (`errors.Is` chain, ET-1/ET-2). |
| Error reporting | CONSISTENT | Fail-closed refusals render the refusal reason of record on both surfaces: unbounded traversal refused (PF-E105 posture), undeclared depth refused, outside-vocabulary filter refused, unknown identities refused. Dark cases are asserted on both surfaces in the acceptance battery. |
| Traceability | CONSISTENT | Provenance/lineage disclosure is field-for-field through the SDK mirrors; promotion-chain trace and missing-link disclosure render identically (A1 AC-11); discovery session explanation reconstructs from the record's own content on both surfaces (VR-4). |
| Replay reporting | CONSISTENT | Replay-relevant disclosures (depth defaulting, dead-end/depth-bound termination, shown/total count deltas, contradiction impact keys) are deterministic and identical across surfaces; no surface invents its own replay vocabulary. |
| Disclosure vocabulary | CONSISTENT | The "disclosed, never silent / never fabricated" vocabulary of record is preserved verbatim in the new surfaces' disclosures and tests. |

## 3. Disclosed variations

- **V-1** CLI renders human-oriented banners and aligned disclosure blocks; SDK returns structured data. Presentation differs; content does not. This is the accepted hybrid-surface-maturity posture (SP-6).
- **V-2** The exchange CLI (`lattice-exchange`) retains its flag-mode interface (`-mode export|import`) distinct from the `lattice` subcommand grammar — a disclosed, accepted legacy posture of the Model-1 exchange fabric realisation (LRV2 P2), unchanged by this commission.

## 4. Determination

**Surface consistency: CONSISTENT** under CF-WSG-4 and CF-WSG-5, with two disclosed variations, neither of which is a defect.

# P3-D8 — Gap Closure Realisation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What operator-surface gaps were identified by P3-D1..D5, what was closed under this commission, and what is routed onward?

## 2. Closures realised by this commission

Two new SDK surface files were realised in the implementation repository (`lattice`), together with their CLI-parity acceptance suites. Both files are strictly read-plane; no listener, endpoint, transport, trust seam or governance behaviour was created (P3T-9, P3T-10 hold by construction).

### 2.1 `sdk/synaptic.go` — Synaptic SDK read-plane closure (P3-4, P3-6)

- SDK-declared pure-data mirrors (AC-SDK-R7: no internal type in any exported signature): `Locator`, `Designation`, `Reference`, `Relationship` (all sixteen FA-RELATIONSHIP contract fields, provenance/authority/behaviour/metadata preserved field-for-field), `RelationshipTraceStep`, `RelationshipTraceResult`.
- Session operations closing the three parity gaps: `RelationshipContradictions(withImpact)` (contradiction entities + impact assessment keyed by entity identity, mirroring `synaptic contradictions [-impact]` exactly), `RelationshipExplain(id)` (full provenance/lineage explanation, WSG-SYNP6), `RelationshipTrace(id)` (promotion chain reconstruction with explicit missing-link disclosure, A1 AC-11).
- The governed write plane (`synaptic relate`) remains CLI stewardship surface only — stated in the file header of record.
- Acceptance suite `sdk/synaptic_test.go`: three CLI-parity tests including the certified contradiction recipe (trusted `Causes` auto-accept → trusted `Does-Not-Cause` escalation → single Logical contradiction entity of record) and dark cases on both surfaces.

### 2.2 `sdk/pathfinder.go` — Pathfinder SDK read-plane closure (P3-2, P3-6)

- SDK-declared pure-data mirrors: `Collection`, `CollectionMember`, `CollectionSummary`, `TraversalRequest`, `TraversalHop`, `DiscardedHop`, `TraversalOutcome` (hops, discards, denials, uncharted, termination posture all disclosed), `ExploreRequest`, `ExploreOutcome` (depth defaulting disclosed), `SurveyedRelationship`, `RelationshipGroup`, `RelationshipSurvey` (shown/total delta disclosure), `DiscoveryRecord`, `ExplainSession`.
- Read-only `Pathfinder` facade: `Session.Pathfinder()` hosting the visibility session of record; operations `Collections()`, `Traverse()`, `Explore()`, `SurveyRelationships()`, `Explain()` — each wrapping the identical internal functions the command surface wraps.
- Discovery doctrine preserved in the file header and behaviour of record: Discovery Influence remains NOT ESTABLISHED; nothing searches, expands, recommends, infers or discovers.
- Acceptance suite `sdk/pathfinder_test.go`: five CLI-parity tests (one per closed surface) with dark cases (unknown start/session, undeclared depth, outside-vocabulary filter) asserted on both surfaces.

### 2.3 Resulting state

- `go build ./...` clean; the full `go test ./sdk/` suite passes (52/52 test cases, see P3-D9).
- Every parity closure is verified against the real built binaries (`cmd/lattice`), never assumed (AT-1).

## 3. Gaps assessed and found absent

RegistryHub (P3-1): all named operator surfaces exist on both surfaces of record. No closure required.

## 4. Gaps assessed and accepted as disclosed asymmetries (not closures)

| Asymmetry | Disposition | Grounds |
|---|---|---|
| RegistryHub governed write (create/update/remove) SDK mirror | CLI-only, doctrinal | SP-3 governed write plane; SDK-C2 governance gate |
| Synaptic relate SDK mirror | CLI-only, doctrinal | Governed write plane; SDK-C2; AC-SDK-R7 |
| Lifecycle stewardship verbs (assertion/perspective/lens/engram) SDK mirror | CLI-only, doctrinal | Lifecycle transitions are governance acts (ADR-0121 D-9) |
| Pathfinder discovery execution SDK mirror | CLI-only, doctrinal | Materialisation act producing FD-DISCOVERY-RESULT-RECORDS; SDK consumes via Explain |
| Pathfinder differential harness SDK mirror | CLI-only, justified | Operator-operated comparator instrument, not a read-plane capability |

## 5. Recommendations routed to the Authority

The following candidate future surfaces were identified but **not** created (repo doctrine refuses un-commissioned surfaces). They are routed for Authority determination:

1. **Synthesis formation-act SDK mirror** (Run/Compare/Explain/Refresh): recommended for a future commission sequenced consistently with SCD-PD-7 (post-WS-S, post-trust fabric, pre-service realisation). Grounds: FD-1..FD-4 of the SCD disposition — formation acts are not yet wire-stabilised; premature fixation is the greater risk.
2. **Standalone tension SDK surface** (assessment-verb mirror beyond the existing executor dispatch path): recommended to remain deferred until the Understanding Tension Derivation Surface backlog item is addressed. Grounds: P3-5 advisory-only doctrine — an invocable programmatic tension act risks constituting a new decision pathway (P3T-7).

Neither recommendation blocks P3 acceptance: both asymmetries are disclosed and doctrine-grounded (P3T-5 satisfied by documentation + justification).

## 6. Determination

**Gap closure realisation: COMPLETE.** Eight parity gaps closed with acceptance evidence; four asymmetries disclosed as doctrinal; two recommendations routed to the Authority.

# P3-D9 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What execution evidence supports the P3 acceptance battery (P3-D10)?

## 2. Evidence inventory

| ID | Evidence item | Location of record | Result |
|---|---|---|---|
| EV-1 | Implementation corpus: `sdk/synaptic.go`, `sdk/pathfinder.go` (read-plane SDK closures) | `lattice/sdk/` (implementation repository) | Realised, compiles clean |
| EV-2 | Acceptance corpus: `sdk/synaptic_test.go`, `sdk/pathfinder_test.go` (CLI-parity suites) | `lattice/sdk/` | 8 new parity test cases, all passing |
| EV-3 | Build verification: `go build ./...` | implementation repository | Clean (BUILD-OK) |
| EV-4 | Static verification: `go vet ./sdk/` | implementation repository | Clean (VET-OK) |
| EV-5 | Full SDK acceptance suite: `go test ./sdk/` | implementation repository | `ok github.com/chorais/lattice/sdk` — 52/52 test cases passing |

## 3. New parity evidence — execution of record

All eight new parity tests execute against the real built `cmd/lattice` binary over shared estates (AT-1: equivalence demonstrated, never assumed).

```
=== RUN   TestSDKRelationshipExplainCLIParity
--- PASS: TestSDKRelationshipExplainCLIParity (0.35s)
=== RUN   TestSDKRelationshipTraceCLIParity
--- PASS: TestSDKRelationshipTraceCLIParity (0.35s)
=== RUN   TestSDKRelationshipContradictionsCLIParity
--- PASS: TestSDKRelationshipContradictionsCLIParity (0.68s)
=== RUN   TestSDKPathfinderCollectionsCLIParity
--- PASS: TestSDKPathfinderCollectionsCLIParity (0.37s)
=== RUN   TestSDKPathfinderTraverseCLIParity
--- PASS: TestSDKPathfinderTraverseCLIParity (0.44s)
=== RUN   TestSDKPathfinderExploreCLIParity
--- PASS: TestSDKPathfinderExploreCLIParity (0.37s)
=== RUN   TestSDKPathfinderSurveyCLIParity
--- PASS: TestSDKPathfinderSurveyCLIParity (0.45s)
=== RUN   TestSDKPathfinderExplainCLIParity
--- PASS: TestSDKPathfinderExplainCLIParity (0.45s)
ok  	github.com/chorais/lattice/sdk	19.791s
```

## 4. Dark-case evidence

Fail-closed behaviour is asserted on both surfaces for every closed surface family:

- Relationship explain/trace of an unknown identity: SDK error + CLI exit non-zero.
- Pathfinder traverse of an unknown start node: SDK error + CLI exit non-zero.
- Pathfinder traverse without a declared depth bound (unbounded traversal refused by design): SDK error + CLI exit non-zero.
- Pathfinder relationships survey with an undeclared (outside-vocabulary) filter value: SDK error + CLI exit non-zero.
- Pathfinder explain of an unknown discovery session: SDK error + CLI exit non-zero.
- Synaptic contradictions over an empty estate: declared none-posture on both surfaces (`contradiction entities: none` / zero entities with an empty impact set) — an empty result is a disclosure, never a silent no-op.

## 5. Regression evidence

The pre-existing SDK acceptance corpus (registry read family, knowledge plane, understand, executors, exchange, write) continues to pass unmodified within the same suite run (EV-5, 52/52), evidencing that the closures introduced no regression across the realised read plane.

## 6. Determination

The evidence corpus is complete for the acceptance battery of record (P3-D10).

# P3-D10 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does the executed P3 programme satisfy every acceptance test (P3T-1..P3T-10) and release gate (P3-G1..P3-G5) of the commission, without violating any architectural constraint?

## 2. Acceptance tests

| Test | Requirement | Result | Evidence |
|---|---|---|---|
| P3T-1 | Every realised capability has an operator surface | **PASS** | P3-D6 parity matrix: every realised capability carries CLI and/or SDK surface with disclosed posture; no silent absence |
| P3T-2 | Every operator surface remains fail-closed | **PASS** | Typed failures on stderr with non-zero exit (CLI); typed error wrapping preserving classification sentinels (SDK); dark cases asserted on both surfaces for every closed family (P3-D9 §4) |
| P3T-3 | Every surface provides sufficient traceability | **PASS** | Provenance/lineage field-for-field mirrors (WSG-SYNP6); promotion-chain trace with explicit missing-link disclosure (A1 AC-11); VR-4 explanation posture (P3-D4, P3-D7) |
| P3T-4 | Every replay-capable capability exposes replay visibility | **PASS** | Depth defaulting, termination posture, count deltas, impact keying disclosed identically across surfaces (P3-D7 replay-reporting row) |
| P3T-5 | SDK and CLI parity demonstrated or justified | **PASS** | Eight closures with new parity tests; all remaining asymmetries documented + justified (P3-D6 §4) |
| P3T-6 | Discovery behaviour remains unchanged | **PASS** | No Pathfinder semantics modified; SDK closures wrap the identical internal functions; Discovery Influence remains NOT ESTABLISHED (P3-D2 §3) |
| P3T-7 | Tension remains advisory-only | **PASS** | No tension code modified; no new decision pathway; standalone SDK surface deferred and disclosed (P3-D5) |
| P3T-8 | No governance behaviour changes occur | **PASS** | No governance code touched; governed write planes remain CLI stewardship surfaces (P3-D8 §4) |
| P3T-9 | No trust or service-realisation behaviour introduced | **PASS** | Zero listeners, endpoints, transports, trust seams or authentication/authorisation behaviour created; read-plane only by construction |
| P3T-10 | No P5-R work performed | **PASS** | The commission's changes are two SDK read-plane files and their tests; nothing beyond (P3-D8 §2) |

## 3. Release gates

| Gate | Requirement | Result |
|---|---|---|
| P3-G1 | Surface inventory complete | **DISCHARGED** — P3-D1..D5 assessments + P3-D6 matrix of record |
| P3-G2 | Parity review complete | **DISCHARGED** — P3-D6 |
| P3-G3 | Consistency review complete | **DISCHARGED** — P3-D7 |
| P3-G4 | Gap closures complete | **DISCHARGED** — P3-D8 (eight closures + disclosed asymmetries + two routed recommendations) |
| P3-G5 | Acceptance battery passing | **DISCHARGED** — P3-D9 EV-5: `go test ./sdk/` 52/52 passing; build + vet clean |

## 4. Architectural constraints verification

| Constraint | Status |
|---|---|
| P5-D contracts unmodified | **HELD** — no contract file touched |
| Trust seams unmodified | **HELD** — no seam file touched |
| WS-S ownership preserved | **HELD** — no trust, identity, authorisation, governance behaviour |
| Discovery doctrine preserved | **HELD** — Discovery Influence NOT ESTABLISHED, unchanged |
| Tension doctrine preserved | **HELD** — advisory-only, unchanged |
| RegistryHub semantics preserved | **HELD** — no RegistryHub code modified |
| No listeners / endpoints / REST / RPC / gRPC / network / transport | **HELD** — none created (P3T-9) |
| No P5-R / trust-seam implementation / authn / authz | **HELD** — none performed (P3T-10) |

## 5. Resulting programme state

Upon Authority acceptance, the programme may state:

```
P3 — Operator Surface Completion
COMPLETE
```

and the active WS-G backlog reduces to:

- P4 Iceberg Preservation Package
- Understanding Tension Derivation Surface
- DP-1 .. DP-6 Documentation Obligations

prior to WS-S commencement in ECOS-F:18.

## 6. Self-assessment

The executing agent records this commission as **EXECUTED — COMPLETE against every acceptance test and release gate of record**, and submits the corpus (P3-D1..D10) for Authority disposition. Two recommendations (synthesis formation-act SDK mirror; standalone tension SDK surface) are routed for Authority determination and are recorded as disclosed, justified deferrals — they do not gate acceptance.
