# ECOS-F Lattice — Implementation Feasibility Report

**Prepared for:** ECOS-F Architecture Authority
**Scope:** Ratified corpus ADR-0115 → ADR-0138 (24 ADRs), shared-understanding sources (F:1–F:12), register state (ECOS-F-01…05)
**Activity class:** Architecture analysis only — no drafting, no ratification text, no open-question resolution
**Method note:** Statements are tagged *(Ratified — ADR-xxxx)*, *(Shared Understanding — F:x)*, *(Open Question)*, or *(Inference)* where I extrapolate beyond recorded material. Confidence in every extraction below is high; all three ADR clusters were read in full.

---

## Section 1 — Executive Assessment

### Overall implementation readiness status

**BUILDABLE WITH GAPS.**

A standalone, single-node / single-estate Lattice implementation **can be built today** from the ratified corpus. This is not a concession — it is the corpus's own design: the ADRs ratify *responsibility-grade* models (structures, state machines, field envelopes, invariants, fail-closed disciplines, prohibitions) and explicitly exclude mechanics, storage engines, serialisation and deployment from doctrine (Non-Goals in ADR-0115 N:3, ADR-0120, ADR-0137, ADR-0138). ADR-0129 states in its own terms that the single-node degenerate case "is exactly the ADR-0126 model"; ADR-0130's Exchange Directive defaults to "No Directive"; ADR-0134's "no record = None, fail-closed" makes cross-fabric trust a no-op when there is no other fabric. The distributed seam is **reserved, not missing**.

The gaps are of three kinds, and they must not be conflated:

1. **Mechanics gaps (by design, estate-policy-bound).** Scoring functions for the nine ranking surfaces (ADR-0128), lifecycle signal computation ("deliberately informal", ADR-0136 F-5), snapshot serialisation formats, backup signing/encryption schemes (fields named, schemes free — ADR-0137 D4), metric thresholds ("no universal health standard", ADR-0138). The implementer must design these; the corpus constrains but does not supply them.
2. **Ratified-doctrine gaps (real, but scoped outside standalone).** The entire Distributed Fabric layer — fabric identity, node/mesh membership, placement policy (DF-A/B/C) — is unratified. Multi-node and multi-estate builds are **blocked in ratified terms**; ADR-0129's capability advertisement names DF-A as its owning successor, and F10-OQ3 (deployment model) is recorded *Deferred Unassigned*.
3. **Platform gaps (never intended for the corpus).** Authentication, secrets, deployment, APIs, tenant-isolation mechanics, ops tooling and migration procedures are silent across all 24 ADRs (Section 10). These are implementation-programme concerns, not unfinished architecture — but an authority deciding to build must know the corpus will not carry them.

### Confidence level

**High (≈85%)** for the standalone-buildability conclusion. The corpus was read in full; every build-blocking structure cited below was verified in determination text. Residual uncertainty: (a) no reference implementation exists to falsify the "responsibility-grade is sufficient" claim; (b) cross-ADR composition has been review-tested for contradiction but never for implementability under load *(Inference)*.

### Principal risks

- **R-1 — Governance mechanics vacuum.** ADR-0124 ratifies the authority model but formal RBAC, policy schemas, precedence mechanics and workflows are deferred to the GOV programme (F7-OQ1…OQ5, F7-FC2). An implementer must invent a policy engine that honours six authority classes and four instruments without a ratified representation format.
- **R-2 — Understanding layer is structure without supply.** ADR-0123 ratifies the Understanding Event contract but F6-FC1 explicitly warns "No successor may assume a standard strategy exists" — every Understanding Strategy and Provider is greenfield.
- **R-3 — Distributed seam retrofit cost.** The seams (five provenance classes, XB-1…XB-6, trust record classes, bridge lifecycle) are cheap to reserve now and costly to retrofit *(Inference — grounded in CAND-0135-NQ1: a sixth provenance class would require an authority act)*.
- **R-4 — Threshold vacuum in lifecycle.** Decay thresholds, vitality scoring (F12-FC2) and retention schedules are estate policy; inconsistent estate choices across future estates become a governance-alignment problem *(Inference)*.
- **R-5 — Platform concerns arriving late.** Because no ADR covers auth/identity issuance, an implementation programme will make security decisions with no architectural anchor — the exact failure mode the corpus's discipline exists to prevent.

### Principal strengths

- **Invariant density is implementation-ready.** Exact state names, field envelopes (14-field Assertion, 16-field Relationship, 19-field Understanding Event), closed sets (12 vocabulary types, 9 ranking surfaces, 5 triggers, 4 operation classes, 7 negations ×3), and fail-closed defaults are quoted normatively — an implementer can encode them as tests.
- **Recovery-state doctrine is unambiguous.** The never-recomputes list, restoration ordering and partial-recovery posture (ADR-0136 D8, ADR-0137 D5) remove entire categories of design ambiguity.
- **Technology neutrality is deliberate and consistent.** No ADR selects a store, format or language; fit assessments (Sections 5–6) are therefore about team/scale, not compliance.
- **Degenerate-case honesty.** The corpus states exactly what collapses in single-node rather than leaving it to inference.

---

## Section 2 — Architecture Coverage Assessment

Grades: **COMPLETE / SUFFICIENT / PARTIAL / INSUFFICIENT**.

| Layer | ADRs | Architecture Maturity | Implementation Readiness | Remaining Dependencies | Outstanding Questions |
|---|---|---|---|---|---|
| **Knowledge** | 0115, 0116, 0117 | **SUFFICIENT** | High — 14-field envelope, Fact ladder, 6 review outcomes, 4 behaviour profiles all normative | Serialisation/storage (implementation concern by design) | Status-history record format; confidence scales *(implementation)* |
| **Relationships** | 0118, 0119, 0120 | **SUFFICIENT** | High — 16-field record, 12-type registry, 4 storage classes, ASSERT-01-REL pattern | Aggregate model detail (F12-OQ2 → CAND-0121); strength value-grade semantics *(implementation)* | F8-OQ4 (`contains` collection semantics — Moderate) |
| **Collections** | 0125 | **SUFFICIENT** | High — membership record fields, governance profile, lifecycle, hierarchy all named | Eventing model (F8-OQ3 → optional candidate) | F8-OQ3 only; build proceeds without it |
| **Understanding** | 0121, 0122, 0123 | **PARTIAL** | Medium — record/event structures complete; **no strategy set, no provider framework, thin determinism semantics** | Provider architecture (F9-FC6/F6-FC2); standard strategies (F6-FC1 — explicitly none may be assumed) | F4-OQ4 (Paradigm), F6-FC1–FC8 |
| **Governance** | 0124, 0133 | **PARTIAL** | Medium — authority classes, instruments, audit tiers, visibility taxonomy complete; **no RBAC, no policy schema, no workflows** | GOV programme (F7-OQ1…OQ5, F7-FC2) | F7-OQ3 is the largest single governance gap |
| **Discovery** | 0126, 0127, 0128 | **SUFFICIENT** | High — 5-stage pipeline, 6 context classes, composition order, R-1…R-5, V-1…V-4, 9 surfaces | Scoring/fusion functions (implementer designs within rules) | F9-FC6 (provider architecture), F9-OQ1 (goal convergence) |
| **Exchange** | 0130, 0135 (partial) | **PARTIAL** | Low for federation / n/a standalone — XB rules and gates normative; **agreement artefact itself unratified** | F11-OQ2 (agreement venue — flagged three times), DF-A fabric identity | F11-OQ2/3/4/5/7; CAND-0135-NQ1–NQ4 |
| **Trust** | 0134 | **PARTIAL** | Medium — record classes, 5-level scale, alignment levels 0–3, event taxonomy complete; **policy content undefined** | DF-A (fabric identity); F11-OQ2 | What evidence moves which level *(open, F11-OQ8 resolved only in principle)* |
| **Bridge** | 0135 | **PARTIAL** | Low standalone — 4-leg posture, two-boundary discipline, lifecycle complete; wholly multi-estate | Second estate; CAND-0141-NQ1 (chaining, unowned) | None blocking standalone |
| **Lifecycle** | 0136 | **SUFFICIENT** | High — 7 states, 4 signal families, 5 tiers, 3 grades, default precedence, dark-tier records | Signal computation informal by design (F12-FC2 standards deferred) | F12-OQ1, F12-OQ4 (Moderate) |
| **Preservation** | 0137 | **SUFFICIENT** | High — 7 snapshot layers, 5 manifest fields, 7 backup contents, exact recovery ordering, fail-closed gates | Serialisation format, encryption/signing schemes, schedules *(all estate policy / implementation)* | CAND-0144-NQ1 (drift standards — unowned) |
| **Operational Governance** | 0138 | **SUFFICIENT** | Medium-High — 5 metric families, 4 operation classes, AI posture gates, health indicators | All thresholds/weights estate policy; transport/tooling exemplars only | F12-FC2 (vitality standards — load-bearing deferral) |

**Reading:** ten of twelve layers are SUFFICIENT for standalone build; Understanding and Governance are PARTIAL — not because doctrine is missing but because their *supply side* (strategies, providers, policy mechanics) was deliberately routed to deferred programme work.

---

## Section 3 — Standalone Lattice Feasibility

Single-node / single-estate assessment. "Can Build Now?" means from ratified doctrine without inventing new architecture (mechanics design is always required; that is not a gap).

| Capability | Can Build Now? | Enabling ADRs | Assumptions Remaining |
|---|---|---|---|
| **Storage** | **Yes** | 0120 (4 storage classes, identity/reference integrity, Tier-1 persistence), 0136 D2/D3 (tiers, grades) | Engine choice entirely free; must honour: independent addressability, rebuildable derived forms, storage-rejects-reserved-values *(Ratified invariants; engine is Inference)* |
| **Knowledge persistence** | **Yes** | 0116 (14-field envelope), 0117 (status + history) | Admit-at-Supposed minimal mode is doctrine-compliant; promotion machinery can be staged *(Inference from 0117 assignment matrix)* |
| **Governance** | **Yes (minimal)** | 0124 (admissibility vs acceptance, 6 authority classes, audit tiers), 0133 (visibility evaluation) | Human actors perform governance directly; attribution fields captured; no RBAC (F7-OQ3). Formal policy engine is post-build work |
| **Lifecycle** | **Yes** | 0136 D1/D2/D3 (states, signals, tiers, grades, dark records) | Minimal signal computation (timestamps, review age) suffices; decay thresholds are estate policy |
| **Preservation** | **Yes** | 0137 D2/D3/D4 (persistence envelope, snapshot layers, backup package) | Hash-based verification satisfies "verification data"; compression/encryption scheme free; no schedule mandated |
| **Recovery** | **Yes** | 0137 D5 (exact ordering, fail-closed partials, never-recomputes) + 0136 D8 | None of substance — the most fully specified operational path in the corpus |
| **Discovery** | **Yes** | 0126/0127/0128 (pipeline, context, ranking structures) | Scoring functions custom within R-1…R-5; collections optional; fail-closed denial normative |
| **Trust** | **Yes (vestigial)** | 0134 record classes | No other fabric ⇒ gates trivially pass; implement record classes as inert types to avoid schema migration later *(Inference — grounded in CAND-0140's expectation that classes exist)* |
| **Visibility** | **Yes** | 0133 (3-layer taxonomy, evaluation-at-access, fail-closed denial taxonomy, union/intersection rules) | Policy representation format is an implementation decision; evaluation discipline is fully normative |
| **Operational health** | **Yes — and deferrable** | 0138 | "Health is a capability, not an obligation" — no computation doctrine-required; prohibitions bind only once metrics exist. Safe to defer entirely |

**Conclusion:** every standalone capability is buildable now. The two PARTIAL layers (Understanding, Governance) degrade gracefully: a knowledge-store + discovery + preservation build is fully doctrine-compliant without Engram generation or formal governance mechanics.

---

## Section 4 — Distributed-Fabric Dependency Assessment

### Standalone Build Impact

**None blocking.** Verified in the ADRs' own terms:

- ADR-0129: single-node "is exactly the ADR-0126 model"; partitions, capability advertisement (F9-FC9 → DF-A), Federated Traversal and cross-node materialisation all defer wholesale. Residual local value: degrade-or-suspend failure semantics and contribution provenance *(Ratified)*.
- ADR-0130: "No Directive" default means XB-1…XB-6 never fire locally; the five provenance classes and the Discovery-Execution boundary seam should still be reserved in code *(Inference — justified by CAND-0135-NQ1 retrofit cost)*.
- ADR-0134/0135: wholly cross-fabric; nothing breaks if omitted; vestigial record classes recommended.

### Distributed Fabric Impact

| Build target | DF-A (fabric identity, foundations) | DF-B (node/mesh membership) | DF-C (placement policy) | Verdict |
|---|---|---|---|---|
| **Single-node Lattice** | Not needed | Not needed | Not needed | **Unblocked** |
| **Multi-node Lattice** | **Blocking** — node identity, capability advertisement granularity (F9-FC9 owner: DF-A), mesh semantics | **Blocking** — membership, leases | **Blocking** — locality/traversal budgeting (F9-FC10 owner: placement register) | **Blocked in ratified terms** |
| **Multi-estate Federations** | **Blocking** (fabric identity underpins every trust record and bridge leg) | Blocking | Blocking | **Blocked**, additionally by F11-OQ2 (agreement artefact unratified — "the single largest open item in the exchange family" per ADR-0134) |
| **Full ECOS-F** | Blocking | Blocking | Blocking | **Blocked**; also F10-OQ3 (deployment model) recorded Deferred **Unassigned** — no successor may treat an architectural floor as a deployment decision *(Ratified — ADR-0132)* |

The DF cluster is the only place where ratified architecture explicitly names an **unratified prerequisite**. ADR-0129, 0134 and 0135 are complete *relative to their own boundaries* but cannot be operationalised across nodes without DF-A/B/C.

---

## Section 5 — Python Implementation Feasibility

*(Inference throughout — the corpus is deliberately technology-neutral; these are engineering judgements against the ratified structures.)*

| Dimension | Advantages | Disadvantages | Architectural Risks |
|---|---|---|---|
| **Architecture fit** | Record/schema-heavy, rule-evaluation, state-machine corpus maps cleanly to Python dataclasses/enums/protocols; fast iteration on estate policy; typing discipline (mypy/pydantic) can encode field envelopes and closed sets as compile-time-ish checks | Dynamic typing invites silent invariant erosion (e.g., storing an unadmitted vocabulary value) unless typing is enforced | Weakest-link risk: the corpus's strength is its invariant density; Python's looseness is the inverse profile |
| **Storage suitability** | Engine-neutral corpus; mature Python clients for Postgres/graph stores; ADR-0120's derived/rebuildable pattern is easy to express | Traversal-heavy relationship graph (ADR-0118/0126) is slow in pure Python at scale | ASSERT-01-REL aggregate rebuild and multi-hop discovery traversal dominate cost; pushing traversal into the store is required at scale |
| **Governance engine suitability** | Excellent — policy objects, evaluator pipelines, conflict modes (ADR-0121 six modes) are natural Python | Rule performance at volume | Policy representation is an F7-OQ3 vacuum — Python flexibility masks the missing architecture rather than exposing it |
| **Rule execution** | Fail-closed disciplines (V-1…V-4, XB gates, denial taxonomy) are simple predicate logic | GIL constrains concurrent evaluation; multiprocessing complexity | Evaluation-at-access (ADR-0133) must never be cached past event — accidental memoisation is a compliance bug class |
| **Lifecycle processing** | Schedulers + state machines trivial | None significant | Signal computation is informal by design — no risk |
| **Discovery processing** | Pipeline staging, monotonic narrowing, provenance classes all natural | Pure-Python traversal/scoring slow at scale | Ranking fusion (R-1…R-5) must be provenance-complete — easy to get wrong dynamically |
| **Observability** | **Best-in-class fit** — ADR-0138 names OpenTelemetry/Prometheus/Grafana as exemplars; Python support is first-class | Metric overhead | Metrics-as-derived-never-authoritative is easy to violate via dashboard-driven decisions (DA-FC1 hazard) |
| **Operational simplicity** | Highest — rapid standalone build, rich ecosystem for the two PARTIAL layers (LLM providers for Understanding strategies are predominantly Python-first) | Weaker single-binary deployment story | — |

**Final assessment: GOOD FIT.** Fastest credible path to a doctrine-compliant standalone Lattice; the Understanding layer's provider work (F6-FC1 vacuum) is materially easier in Python; scale limits arrive at multi-node, which is doctrine-blocked anyway.

---

## Section 6 — Go Implementation Feasibility

*(Inference — same neutrality caveat.)*

| Dimension | Advantages | Disadvantages | Architectural Risks |
|---|---|---|---|
| **Architecture fit** | Static types encode record grades, state machines and closed sets structurally; "storage rejects rather than silently permits" (ADR-0120 D8) maps to type-level enforcement; concurrency for pipeline/recovery is native | More boilerplate for the corpus's many enumerated taxonomies; slower iteration on estate-policy representations | The corpus will keep evolving (optional candidates, GOV programme) — Go's change cost is higher |
| **Storage suitability** | Same neutrality; strong clients; recovery ordering (7-stage, ADR-0137 D5) with goroutines and strict sequencing is clean | Graph traversal libraries thinner than Python/Java ecosystems | — |
| **Governance engine suitability** | Deterministic, testable evaluators | Policy-as-data required (no dynamic evaluation ergonomics) | F7-OQ3 vacuum again unexposed |
| **Rule execution** | Excellent — V-1…V-4, XB gates, fail-closed defaults as pure functions; no memoisation-by-accident | Verbose for conflict-mode combinatorics (ADR-0121) | — |
| **Lifecycle processing** | Native schedulers, backpressure primitives align with ADR-0137 D11 (rates, quotas, batching, retry) | — | — |
| **Discovery processing** | **Excellent** — traversal, candidate-set construction and scoring at scale is Go's home turf | Scoring iteration slower to tune | — |
| **Observability** | Excellent — OTel native, Prometheus heritage | Dashboard/tooling glue more manual | — |
| **Operational simplicity** | Single static binary; deployment story is the corpus's missing platform layer partially self-solved | Development velocity | — |

**Final assessment: GOOD FIT** — trending **Excellent** specifically for the scale-critical paths (discovery traversal, aggregate rebuild, recovery) and for multi-node futures. Python is the better *first-build* choice; Go the better *scale* choice. Neither is doctrine-preferred, and no ADR constrains the choice *(Ratified neutrality — ADR-0120/0137 Non-Goals)*.

---

## Section 7 — ADR Coverage Matrix

Status values: **DC** = Direct Capability, **SC** = Supporting Constraint, **OD** = Operational Doctrine, **GD** = Governance Doctrine, **ObsD** = Observational Doctrine.

| ADR | Title | Primary Concern | Implementation Impact | Criticality | Build Required? | Status | Standalone Dependency | Open Implementation Questions? |
|---|---|---|---|---|---|---|---|---|
| 0115 | Ontology & Stewardship Foundations | Vocabulary, 7-service seams | Bounds every module boundary | **FOUNDATIONAL** | Yes (as constraint) | SC | Yes — semantic | None blocking |
| 0116 | Knowledge Assertion Model | Primary data model | Core record: 14-field envelope | **CORE** | Yes | DC | Yes | Serialisation format *(impl.)* |
| 0117 | Fact Status & Behaviour Profiles | Epistemic state | Status ladder + history + profiles | **CORE** | Yes (minimal: Supposed-only compliant) | DC | Yes | History record format *(impl.)* |
| 0118 | Relationship Model | Fabric structure | 16-field record, lifecycle, provenance classes | **CORE** | Yes | DC | Yes | Strength value-grade *(impl.)*; decay thresholds *(estate)* |
| 0119 | Relationship Vocabulary | Typed meaning | 12-type registry, pipeline, fallback discipline | **CORE** | Yes (12 core types suffice) | DC | Yes | Extended-type admission criteria *(qualitative only)* |
| 0120 | Relationship Storage Representation | Storage invariants | Identity, integrity, rebuildability, Tier-1, recovery order | **CORE** | Yes (as constraints) | SC | Yes | None — engine free by design |
| 0121 | Perspective & Lens Registry | Interpretation config | Registry artefacts, versioning, conflict classes/modes | IMPORTANT | If Understanding built | DC | Conditional | Registry storage *(impl.)*; Paradigm (F4-OQ4) |
| 0122 | Engram Model | Understanding artefact | 16-field envelope, trust metadata correction, preservation modes | IMPORTANT | If Understanding built | DC | Conditional | Reconstitution policy (→ 0124) |
| 0123 | Understanding Model | Reasoning process | Understanding Event, replay, determinism taxonomy | IMPORTANT | If Understanding built | DC | Conditional | **No standard strategies (F6-FC1)**; provider framework (F6-FC2) |
| 0124 | Governance Stewardship Model | Authority fabric | Admissibility/acceptance, 6 classes, 4 instruments, audit tiers | **CORE** | Yes (minimal: human governance) | GD | Yes | **RBAC/policies/workflows — F7-OQ1…OQ5 (GOV programme)** |
| 0125 | Collection Model | Organisation & scope | Membership records, governance profile, hierarchy | IMPORTANT | Recommended (cheap) | DC | No (deferrable) | F8-OQ3 eventing (optional candidate) |
| 0126 | Discovery Model & Boundary | Candidate construction | 5-stage pipeline, request/result schemas, fail-closed | **CORE** | Yes (if discovery) | DC | Yes | Matching algorithms per goal *(impl.)* |
| 0127 | Discovery Context Model | Accumulated state | 6 context classes, composition order, decay modes | **CORE** | Yes (if discovery) | DC | Yes | Attenuation functions *(impl.)* |
| 0128 | Ranking Strategy Model | Ordering discipline | Registry strategies, R-1…R-5, subscriptions, V-1…V-4 | **CORE** | Yes (if discovery) | DC | Yes | Scoring/fusion functions *(impl.)* |
| 0129 | Distributed Discovery Model | Node-local partition | Collapses to 0126 single-node | SUPPORTING | No (standalone) | OD | No | F9-FC9/FC10 (→ DF-A/DF-C) |
| 0130 | Federated Discovery Exchange | Cross-fabric boundary | XB-1…XB-6, participation gates, provenance floor | SUPPORTING | No (standalone) | GD | No | F11-OQ2; CAND-0135-NQ1–NQ4 |
| 0131 | Discovery Analytics | Read-only observation | Observation records, V-A…V-D, prohibited aggregations | IMPORTANT | No (optional capability) | ObsD | No | DA-FC1 preserved; metric formulas *(impl.)* |
| 0132 | Mesh Re-Evaluation & Contradiction | Event-driven reassessment | 5 triggers, 4 passes (mechanics open), 5 outcomes | IMPORTANT | Partially (import-trigger path) | OD | Partial | Pass mechanics (MC-FC2); F10-OQ3 unassigned |
| 0133 | Visibility Model | Governed seeing | 3-layer taxonomy, at-access evaluation, denial taxonomy | **CORE** | Yes | GD | Yes | Policy language *(impl.)* |
| 0134 | Federation Trust & Alignment | Per-fabric trust | Trust/Alignment records, 5-level scale, events | IMPORTANT | No (vestigial classes) | GD | No | Trust policy content *(open)*; DF-A identity |
| 0135 | Bridge Lattice Pattern | Cross-estate exchange | 4-leg posture, boundary discipline, lifecycle | SUPPORTING | No | GD | No | CAND-0141-NQ1 chaining (unowned) |
| 0136 | Knowledge Lifecycle & Storage Tiering | Lifecycle, tiers, grades, recovery-state | States, signals, tiers, grades, dark records, never-recomputes | **CORE** | Yes | OD | Yes | Signal computation *(deliberately informal)*; F12-OQ1/OQ4 |
| 0137 | Preservation, Snapshot, Backup, Recovery | Durability mechanics | Snapshot layers/manifest, backup package, recovery ordering, retention, rehydration | **CORE** | Yes | OD | Yes | Serialisation/crypto schemes *(impl.)*; CAND-0144-NQ1 |
| 0138 | Operational Governance & Knowledge Health | Observation doctrine | Metric families, operation classes, AI gates, health records | IMPORTANT | No (capability, not obligation) | ObsD | No | All thresholds *(estate policy)*; F12-FC2 |

**Matrix reading:** 10 ADRs are build-required for a doctrine-compliant standalone system (0115–0120, 0124-minimal, 0126–0128, 0133, 0136, 0137); 6 are conditional (Understanding cluster, Collections); 8 defer cleanly (distribution seam, analytics, health, bridge, trust-except-vestigial, re-evaluation-partial).

---

## Section 8 — Remaining Candidate Analysis

| Candidate | Purpose | Architectural Value | Implementation Value | Priority | Gap Closed | Classification |
|---|---|---|---|---|---|---|
| **CAND-0116** Chord Declaration/Storage/Execution Independence | Fix declaration-surface boundaries | Medium — positions Chord as declaration language | Low for standalone Lattice | Low–Medium | Declaration≠Storage≠Execution boundary | **Medium Value** |
| **CAND-0121** Relationship Storage Representation & Aggregates | Materialisation decision (F3-OQ10), full aggregate model | High — completes the ADR-0120 family | **High** — ASSERT-01-REL is named but unelaborated; F12-OQ2 closes here | **High** | F12-OQ2; aggregate maintenance mechanics | **High Value** |
| **Chord Knowledge Representation** | Assertions as first-class Chord artefacts | Medium | Low until declaration language adopted | Low | F:2.10 future | **Low Value** (standalone) |
| **Collection Subscription and Eventing** | F8-OQ3 eventing model | Medium — pairs with F11-OQ5 subscription taxonomy | Medium once subscriptions are live | Medium | F8-OQ3 | **Medium Value** |
| **RegistryHub Shared Ecosystem Fabric** | Cross-fabric registry ownership (F10-OQ1/FC8) | Medium-High for federation | Low standalone | Medium | Registry ownership model | **Medium Value** |
| **Governance Framework Implementation Form** | F7-FC2 — shared library vs service vs capability; formal RBAC (F7-OQ3) | **High** — the corpus's largest deferred mechanism | **High** — every multi-actor governance surface consumes it | **High** | F7-OQ1…OQ5, F7-FC2 | **High Value** (Essential for multi-actor) |
| **DF-A** Distributed Fabric Foundations | Fabric identity, foundations | **Essential** — named prerequisite of ADR-0129/0134/0135 | Zero until multi-node; total beyond | **Essential** (for distributed) | F9-FC9, F10-OQ3 context, fabric-identity lineage | **Essential** |
| **DF-B** Node and Mesh Membership | Membership, leases | Essential for multi-node | Zero standalone | **Essential** (for distributed) | Membership semantics | **Essential** |
| **DF-C** Placement Policy Framework | Locality, traversal budgets (F9-FC10) | Essential for multi-node | Zero standalone | **Essential** (for distributed) | Placement/locality | **Essential** |

**Highest single implementation value:** for a *standalone* build, **CAND-0121** (it converts a named-but-unelaborated aggregate pattern into a buildable model and closes F12-OQ2); for the *programme*, **DF-A** (everything distributed hangs from it).

---

## Section 9 — Open Question Assessment

| Item | Subject | Architecture Impact | Implementation Impact | Build Without? | Likely Owning Candidate | Closure Dependency | Severity |
|---|---|---|---|---|---|---|---|
| **F12-OQ1** | Perspective-specific confidence | Low — refinement of confidence profiles | Interpretation thresholds per perspective | Yes | None (unowned; jointly "CAND-0143/0144" recorded with **no claim**) | Authority claim required | **Moderate** |
| **F12-OQ2** | Relationship aggregate model | Medium | Aggregate maintenance design | Yes (minimal ASSERT-01-REL) | CAND-0121 | CAND-0121 authoring | **Moderate** |
| **F12-OQ4** | Governance profile templates | Medium | Reusable governance profiles | Yes | None (unowned) | Authority claim | **Moderate** |
| **CAND-0144-NQ1** | Formal drift-comparison standards | Low (drift observation discipline ratified; only standards missing) | Only matters if Engram regeneration is used | Yes — record drift observations, route to review | **Unowned** (protected: "Not A Metric Claim", ADR-0138 D6/D11) | Explicit claim | **Minor** |
| **DA-FC1** | Analytics-informed configuration feedback | Medium if automation desired | Blocks auto-tuning from metrics | Yes — feedback prohibited by default | ECOS-F Architecture Authority (F-4 amendment path) | Authority act | **Moderate** (Significant if automation is a goal) |
| **F12-FC1** | Autonomous lifecycle management | High if pursued | Autonomous lifecycle loop | Yes | None | Trigger recorded, no owner | **Moderate** |
| **F12-FC2** | Knowledge vitality standards | **High** — the "honest deferral"; thresholds vacuum is real | Vitality scoring, decay models | Yes (estate policy per estate) | None | Future-concern trigger | **Significant** |
| **F12-FC3** | Large-scale fabric operation | High at scale | Sharding/scale behaviour | Yes (standalone) | None | — | **Moderate** |
| **F12-FC4** | Knowledge tier optimisation | Low–Medium | Tier migration algorithms | Yes | None | — | **Minor** |
| **F12-FC5** | Historical understanding preservation | Low–Medium | Understanding-snapshot depth | Yes | None | — | **Minor** |
| **F12-FC6** | Operational digital preservation | Low–Medium | Decades-long regulated retention | Yes | None | — | **Minor** |
| **F7-OQ3** | Formal RBAC & policy mechanics | **High** | Blocks formal governance automation | Yes — human governance | GOV programme / Governance Framework Implementation Form | GOV programme | **Significant** |
| **F6-FC1** | Standard Understanding Strategy set | **High for Understanding layer** | "No successor may assume a standard strategy exists" | Yes — but every strategy is greenfield | None | — | **Significant** |
| **F11-OQ2** | Exchange/bridge agreement artefact | **High for federation** | Blocks agreement authoring | Yes (standalone) | CAND-0139 (flagged 3× for authority) | Authority venue decision | **Blocking** *(federation only)* |
| **F10-OQ3** | Distributed deployment model | High for multi-node | Runtime topology | Yes (standalone) | **Unassigned** — needs recommissioning | DF cluster | **Significant** |
| **F8-OQ3** | Collection subscription eventing | Medium | Eventing delivery | Yes | Optional Eventing candidate | — | **Moderate** |
| **F9-FC6** | Discovery/understanding provider architecture | Medium | Provider framework | Yes | None | — | **Moderate** |
| **F1-OQ1/OQ2** | Paradigms, Heuristics | Low | — | Yes | Deferred | — | **Minor** |
| **F3-FC1** | Governance framework (relationship-side) | — | — | Yes | GOV programme | — | **Minor** |

**Auto-closure check (Q4):** completing the remaining register would close **F12-OQ2** (CAND-0121), **F8-OQ3** (Eventing candidate), **F7-OQ1…OQ5/F7-FC2** (Governance Framework Implementation Form), **F9-FC9/F10-OQ3-adjacent** (DF-A), and the DF dependency chain. It would **not** close: F12-OQ1/OQ4 (unowned, require explicit claims), CAND-0144-NQ1 (unowned), DA-FC1 (authority-owned), F12-FC2 (trigger-gated), F11-OQ2 (venue decision precedes candidate authoring). Several register completions are therefore necessary-but-not-sufficient; four items need authority acts, not candidates.

---

## Section 10 — Architectural Gap Analysis

Concerns necessary for implementation that are **not represented anywhere in the corpus** (no ADR, candidate, OQ, or FC). Evidence: full-corpus read plus keyword scan across all 24 ADRs.

| Concern | Coverage | Evidence |
|---|---|---|
| **Authentication** | **Not Covered** | Silent across all 24 ADRs. Actor identity exists only as attribution fields (Created By, Approved By, Requested By…) and role names; no issuance, verification, or session doctrine. (The pre-ECOS corpus has registry security ADRs 0007/0018–0022, but those govern the RegistryHub/plugin estate, not the Lattice knowledge estate.) |
| **Actor identity** | **Partially Covered** | Roles recognised architecturally (ADR-0124: Curator, Reviewer, Approver, …); identity *recording* ratified; identity *establishment* absent |
| **Secrets / Key Management** | **Not Covered** | ADR-0137 D4 names `signatures` and `encryption metadata` as backup-package *fields* — no algorithm, no KMS, no rotation, no trust anchor |
| **Deployment / Runtime Architecture** | **Not Covered** | ADR-0115 N:3 explicit non-goal; ADR-0137/0138 silent on processes/schedulers; F10-OQ3 (deployment model) recorded **Deferred Unassigned** |
| **API Contracts / Wire Formats** | **Not Covered** | Uniformly silent; ADR-0128's Notification Contract is semantics (V-1…V-4), not transport; ADR-0137 D11 governs delivery *behaviour*, not protocol |
| **Versioning (schema/protocol)** | **Partially Covered** | Registry artefacts versioned (ADR-0121/0123); snapshot manifest carries recorded-state versions (ADR-0137 D3); no schema-evolution or wire-version doctrine |
| **Tenant Isolation** | **Partially Covered** | Lattice/estate boundary asserted (ADR-0136 "estate-level doctrine"); visibility model + V-A…V-D constrain information flow — but no isolation *mechanics* (namespacing, resource partitioning) |
| **Security Model (beyond visibility)** | **Partially Covered** | Fail-closed disciplines are ratified everywhere (0128/0130/0133/0134/0137); the primitives beneath them (authn, crypto, audit transport) are not |
| **Operations Tooling** | **Not Covered** | ADR-0138 names OpenTelemetry/Prometheus/Grafana as "implementation exemplars, never doctrine"; tooling explicitly a Non-Goal |
| **Data Migration** | **Partially Covered** | Estate-onboarding posture ratified (ADR-0137 D12: classify-at-adoption, first verified backup = recovery baseline); ADR-0120: "migration… no semantic effect" — but no procedure, tooling, or rolling-upgrade doctrine |
| **Concurrency / transaction semantics** | **Partially Covered** *(Inference — surfacing a gap the corpus does not name)* | Event immutability, evaluation-at-access and never-recomputes imply strong consistency requirements, but no ADR addresses concurrent mutation of interdependent records (e.g., relationship confidence update vs assertion review in flight) |
| **Cost / quota governance (general)** | **Partially Covered** | ADR-0137 D11 covers subscription delivery only; no general capacity doctrine |

**Critical observation:** none of these gaps is a *defect* — the corpus's scope was architectural doctrine, and it consistently excluded platform concerns by recorded Non-Goals. But an authority authorising a build must recognise that a Lattice implementation programme will carry an entire unwritten platform architecture (authn, deployment, APIs, KMS, tooling) with **zero ratified anchor**. That is the largest unmanaged surface in the programme.

---

## Section 11 — Roadmap Assessment

| | **Path A — Build Lattice Now** (standalone; reserve seams) | **Path B — Complete DF-A/B/C Before Build** | **Path C — Complete Entire Register Before Build** |
|---|---|---|---|
| **Benefits** | Immediate value; corpus is explicitly single-node-degenerate; early implementation feedback tests the responsibility-grade thesis; seams (provenance classes, XB rules, vestigial trust/bridge classes) preserved cheaply | Distributed build proceeds on ratified ground; fabric identity exists before trust/bridge records accumulate; avoids retrofit | Maximum confidence; every routed contract and open question with an owning candidate closed |
| **Risks** | Platform gaps (auth/deployment/APIs) decided without architectural anchor; mechanics divergence across future estates; retrofit risk if seams are skipped *(Inference)* | Delays all value by the full DF authoring cycle (3 commissions × authoring/review/readiness/disposition); DF design without implementation feedback risks the same untested-doctrine problem | Longest delay; much of the register (eventing, Chord, RegistryHub fabric) has low standalone value — effort spent before evidence of need; violates the programme's own trigger-gated futures discipline *(Ratified — futures "await their recorded trigger")* |
| **Time-to-Implementation** | Shortest — build can start immediately; the two PARTIAL layers stage in (Understanding last) | Medium-long — 3 serial commissions before any build | Longest — 3 DF + 2 reserved + 4 optional candidates, each through full serial commissioning |
| **Architectural Confidence** | High for standalone; moderate for distributed-future | High for distributed; untested for core mechanics | Highest on paper; **false confidence** — completeness of ADRs has never implied implementability, and the corpus's own standard (review-tested doctrine, not tested mechanics) wouldn't improve for optional candidates |

**Assessment:** Path A dominates unless multi-node is an immediate requirement. Path B is correct *only if* federated deployment is the near-term goal. Path C is not recommended — it contradicts the register's own trigger-gated design and adds confidence in precisely the areas (optional candidates) where confidence is already adequate.

---

## Section 12 — Final Authority Recommendations

**1. Is Lattice buildable today?**
**Yes — with the classified caveats.** A standalone single-estate Lattice implementing knowledge, relationships, collections, discovery, visibility, lifecycle, preservation and recovery is fully supported by ratified doctrine. It will be BUILDABLE WITH GAPS in exactly three respects: mechanics the corpus deliberately leaves to estate policy, the distributed seam (irrelevant standalone), and platform concerns the corpus never scoped.

**2. Minimum additional architecture required before implementation?**
Strictly for standalone: **none** — no further ADR is a precondition. The minimum *pre-implementation* work is not ADR authoring but three recorded decisions the corpus cannot make: (a) estate policy pack (retention policy, decay thresholds, verification scheme, snapshot schedules — each has a ratified default of fail-closed/retain, so a minimal v1 policy suffices); (b) platform architecture for authn/identity, deployment, and API surfaces — currently **unowned by anything in the corpus** and the most dangerous unmanaged surface; (c) a seam-reservation checklist (five provenance classes, XB boundary, vestigial trust/bridge/alignment record classes, R-2 act-record pattern) so the standalone build does not foreclose federation. *(The first two are implementation-programme items, not architecture candidates — I flag them, I do not propose them.)*

**3. What remaining candidate provides the highest implementation value?**
**DF-A (Distributed Fabric Foundations)** — it is the named prerequisite of three ratified ADRs (0129, 0134, 0135) and every distributed capability hangs from it; its absence is the only place the corpus explicitly depends on unratified work. For a *standalone-first* programme, **CAND-0121** (Relationship Storage Representation and Aggregates) is the highest-value authorable candidate, closing F12-OQ2 and elaborating the ASSERT-01-REL pattern. If multi-actor governance automation is planned, the **Governance Framework Implementation Form** (F7-FC2/F7-OQ3) ranks alongside DF-A.

**4. Single greatest remaining architectural risk?**
**The governance mechanics vacuum compounded by the platform gap.** ADR-0124 ratifies *what* governance is but defers *how it executes* to the GOV programme (F7-OQ1…OQ5), while authentication, identity issuance and policy enforcement have no owner anywhere in the corpus. Every record in the system carries governance-provenance fields that presuppose authenticated actors and enforceable policy — the corpus ratifies the fields and none of the machinery beneath them. An implementation that invents this layer ad hoc will make the corpus's most consequential unrecorded decisions.

**5. What should the authority do next?**
In priority order:
1. **Authorise the standalone build (Path A)** — the corpus supports it and implementation feedback is the only remaining test of the responsibility-grade thesis.
2. **Commission DF-A** in parallel (or immediately after first build milestone) — it unblocks the largest ratified-but-inoperable surface.
3. **Record ownership for the four unowned items** that no candidate will close — F12-OQ1, F12-OQ4, CAND-0144-NQ1, and F10-OQ3 — even if only to confirm they stay unowned; silent ownership drift is the failure mode the corpus itself guards against.
4. **Decide the venue for F11-OQ2** (agreement artefact) before any federation work, as flagged three times in the ratified corpus.
5. **Commission platform-gap analysis** (authn/identity, deployment, API contracts, key management) — as analysis or commissioning, at the authority's discretion — since Section 10 shows these are the corpus's true blind spot, and it is better recorded as a known gap than discovered during build.

---

*Analysis basis: full reads of ADR-0115–0138; register files ECOS-F-01/03/04; shared-understanding F:12 (operational model) and provenance-recorded source summaries within the ratified ADRs. All language-fit and feasibility judgements in Sections 5–6 and the roadmap timings are marked inference; every structural claim is traceable to determination text.*
