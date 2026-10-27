# D3 — Blast Radius Matrix
## ECOS-E Preparatory Evidence Review — Plugin Architecture Authority Discussion Review

Status: executor evidence review — non-binding.
Ratings are executor assessments (Inferred from Observed structure): **L**ow / **M**edium / **H**igh / **VH** (Very High). Surfaces: RT runtime · REG registry · LOW lowering · GOV governance · EXE execution · PER persistence · FED federation · DIA diagnostics · REP replay · TRU trust · SCH scheduling.

---

## 1. Matrix

| # | Proposal (by topic) | RT | REG | LOW | GOV | EXE | PER | FED | DIA | REP | TRU | SCH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | T1 · Plugin manifest & distribution model | M | **H** | L | M | M | M | M | M | M | M | L |
| P2 | T1 · Version-is-identity + `name@version` freeze | **H** | **H** | M | M | **H** | **H** | M | M | **H** | L | L |
| P3 | T1 · Atomic deployment | M | **H** | L | M | L | M | M | L | M | L | L |
| P4 | T1 · Metadata hydration completion (boundary fix) | L | M | L | L | L | L | M | M | M | M | L |
| P5 | T2 · Capability/trait registry categories + vocabulary | M | **H** | M | M | M | M | M | M | M | L | L |
| P6 | T2 · Capability-based dependencies (`requires capability:`) | M | M | M/H | M | M | L | L | M | M | L | L |
| P7 | T2 · Matching engine (predicate matching) | **H** | M | M | M | M | L | M | M | M | L | L |
| P8 | T3 · Resource registry category + declaration wiring | M | M | L | M | M | M | M | M | L | L | M |
| P9 | T3 · Measurement/availability surfaces + collectors | M | L | L | M | M | M | **H** | M | L | L | M |
| P10 | T3 · Observation federation + freshness | M | L | L | M | L | M | **H** | M | L | M | M |
| P11 | T3 · Exposure consents first-class | L | M | L | M | L | L | L | L | L | M | L |
| P12 | T4 · Plugin-origin provenance + INFO/DEBUG/TRACE levels | M | M | L | M | M | M | M | M | M | M | L |
| P13 | T4 · Integrity events + change tolerances | M | M | L | **H** | M | M | M | M | M | **H** | L |
| P14 | T4 · Trust classifier input extension | M | L | L | M | L | L | M | M | L | **H** | M |
| P15 | T4 · Replay-under-current-trust | M | L | L | **H** | M | M | L | M | **H** | **H** | L |
| P16 | T5 · Matching as distinct pipeline stage | **H** | M | M | M | M | L | M | M | M | L | L |
| P17 | T5 · Selection policy precedence lattice | **H** | M | M | **H** | M | M | M | M | **H** | M | M |
| P18 | T5 · Resolution-may-fail (FB-3 disposition) | M | M | L | M | M | L | M | M | M | M | L |
| P19 | T5 · Admission inexpensive-first ordering | M | L | L | M | M | L | L | M | L | M | L |
| P20 | T5 · Registry-candidate progression (fail → next candidate) | **H** | L | M | M | M | M | L | M | **H** | M | M |
| CS | T6 · Candidate Set first-class runtime type | **H** | M | L/M | M | M | M/H | M | M | M | M | M |
| P22 | T6 · Query surfaces (operators, find/map/filter/query) | **H** | M | M | M | M | M | M | M | M | M | L |
| P23 | T6 · Candidate persistence / rehydration | M | L | L | M | L | **H** | M | M | **H** | M | L |

**Very High cells: none.** No single proposal is rated VH on any surface; the highest concentrations are P2 (four High surfaces) and P17 (runtime/governance/replay triple). Inferred: the architecture is decomposable such that no change requires simultaneous Very-High disruption — supporting the phased sequencing in D6.

---

## 2. Primary / Secondary Change Locations and Hidden Coupling (major proposals only)

### P2 — Version-is-identity + name@version freeze (highest total radius)

- **Primary:** `chorais/execution/discovery.py` — version hardcode `"1.0.0"` (L451; builder path L785–789); `chorais/execution/hub.py` — FB-3 fallback fabrication `(1,0,0)`/`workspace`/empty metadata (L395–417, Inherited).
- **Secondary:** `canonical_registry_contract.py` INV-1 uniqueness triple `(category, namespace, id)` (L662–666) — plugin dimension is additive because INV-25 (L774–780) freezes category values on existing entries; `registry_entry_boundary_adapter.py` marker drop (L105–119, Inherited); `context.py` `ExecutionContext` identity fields (L380–385, Inherited) gain the frozen plugin version; envelope hashing (L80–201, Inherited) extends to cover it.
- **Hidden coupling:** replay equality (ADR-0100 AF-6) and ADR-0096 byte-identity both consume whatever identity freezes into execution context — changing identity composition silently changes replay evidence. Diagnostics profiles that record `selection_phase` also become identity-bearing.

### P5 / P7 — Capability categories + matching engine

- **Primary:** `canonical_registry_contract.py` (new category members; INV-1 interplay); new matching subsystem consuming `required_capabilities`/`provided_capabilities` (`runtime_evaluator_invocation.py` L908–912).
- **Secondary:** admissibility envelope path (`ProviderCapabilityEnvelope`, L2204–2224) — currently zero constructions (ECOS-D CA-2); `required_tool_capabilities` seeding (L452–482, Inherited) — currently zero producers (CA-1); orchestration profile candidate logic (orchestration_surface.py L8760–8973) as the future consumer of matching output.
- **Hidden coupling:** ADR-0068 (Proposed, docs-layer capability catalogue) must be dispositioned (consume/supersede) by ADR-B or a second capability register will proliferate; breadth detection reads `required_capabilities` (L9075–9081) and its thresholds should move into the matching engine's evidence.

### P9 / P10 — Resource observation and federation

- **Primary:** new collectors (measurement/availability) — net-new build, no estate analogue.
- **Secondary:** `runtime_cache.py` federated scoping (L46–50) and `invalidate_for_federated_context` (L219–232); `hub.py` `invalidate_evaluator_cache_for_federated_change` (L938–942, Inherited) — the natural freshness-invalidation mechanism.
- **Hidden coupling:** `distributed_registry_sync_engine` runs `verify_signatures=False` (L184–224, Inherited) — observation federation must **not** inherit that posture, since observations feed trust. Scheduling (SCH M) gains resource-aware inputs only after freshness exists.

### P13 / P14 / P15 — Integrity, trust extension, replay-under-trust

- **Primary:** new integrity-event record type; governance decision pathway; composite-score input extension (`distributed_routing.py` L47–141; planner L238–263).
- **Secondary:** drift monitoring (`drift_detection.py` L528–532) as the event-source adjacency; `RegistrySignature` (canonical_registry_contract.py L100–108) as the signature-form anchor.
- **Hidden coupling:** change tolerances (dev/production) are governance-profile-shaped (AD decision pack F2) — an unacknowledged dependency between T4 and governance-profile work; replay-under-current-trust must be reconciled with AF-6 replay equality (SU T4 reconciliation: record equality ≠ right to re-execute) and with the debugger checkpoint/digest chain (runtime_debugger_v1.py L356–456).

### P16 / P17 / P20 — Pipeline formalisation

- **Primary:** `orchestration_surface.py` L8760–8973 refactor (matching extraction, precedence lattice, candidate loop).
- **Secondary:** admissibility check ordering (L2183–2224) for P19 — order-only change, governance outcomes byte-identical; stasis/retry machinery (L277–281, L748–779) for P20.
- **Hidden coupling:** `selection_phase="lexicographic"` is recorded in profiles and feeds evidence — stage renames surface in diagnostics and possibly certified-surface payloads (XM8 relevance); precedence changes alter selection outcomes and therefore every downstream hash — P17 is the single most determinism-sensitive change in the set.

### CS / P22 / P23 — Candidate sets

- **Primary:** new runtime type generalising the frozen `provider_selection` mapping (orchestration_surface.py L8967–8973); query object (does not exist); persistence schema (replay_contract.py versioning pattern).
- **Secondary:** grammar is **not** a change location for the core (A-class coverage: `WITH ALL` L526–528, `> parallel` L473–475, `> aggregate` L503–505, `> deterministic` L495–497); lowering gains only an empty-match failure class (currently admissibility-shaped; lowering itself is placeholder, `versioning.py`).
- **Hidden coupling:** persisted candidate sets entering certified surfaces trigger XM8 byte-identity expectations (78F census; no local refreeze); rehydration under changed trust interacts with replay-under-current-trust (P15) — sequence P15 positions before P23 matures.

---

## 3. Cross-Cutting Observations

1. **The registry is the highest-frequency surface** (H/M on nearly every proposal) — expected, since the architecture is registry-centric; additive category/namespace design keeps it Medium-or-below per change.
2. **Lowering is cheap everywhere** — because lowering is placeholder-stage. This is a time-limited advantage: once lowering matures, LOW/M columns rise. Sequencing plugin-architecture runtime models before lowering maturity is favourably priced (Inferred).
3. **Scheduling is mostly untouched** — the estate's backoff/stasis/scheduler machinery (admissibility L277–281, L775–779; retry_fallback_runtime L170–180; distributed_scheduler L90–95) already covers the SU "when" semantics; only resource-aware and candidate-aware scheduling add inputs.
4. **Determinism is the recurring hidden axis** — P2, P17, P20, CS, P23 all touch what freezes into replay evidence. Recommendation (executor, non-binding): any ADR in this set should carry an explicit "what enters the frozen selection" clause.