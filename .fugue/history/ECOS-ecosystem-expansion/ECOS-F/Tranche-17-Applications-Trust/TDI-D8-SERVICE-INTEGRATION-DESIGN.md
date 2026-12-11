# TDI-D8 — Tension Service Integration Design

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D8 (Service Integration Design)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable produces the formal integration model for Tension across
the estate: producer matrix, consumer matrix, stewardship matrix and
dependency matrix, each with concrete integration points in the current
runtime. It carries the TD-7 service interaction matrix and the candidate
matrix forward into implementation-grade specificity, under the ratified
ownership model (ADR-0160 §5) and the import discipline (TDI-D2 §4).

## 2. Producer Matrix

| Service | Produces? | Axis | Concrete integration points |
|---|---|---|---|
| Synaptic | Yes | Relationship (and Assertion for assertion-stage submissions) | After `classifyAgainstGraph` (graph.go) during relate; after `persistContradictionEntities` (promote.go:158) during promotion; read-side via `ListContradictions` (trace.go:180), `NegationOf`/`NegationPairs` (vocabulary.go:172). Emits TensionSignals from relationship records, contradiction entities, confidence state, provenance chains |
| Synthesis | Yes | Understanding | From `Formulate` (synthesis.go:164) and `replay.go`: competing understanding digests over one formation scope (divergence-of-record). Engram candidates excluded (DESIGN-04 D-6) |
| Governance estate (`internal/reeval`) | Yes | Governance | From recorded routing/evaluation state (`governanceRouting`, reeval/governance.go:34; engine.go:392): unsettled repeated review/escalation of the same subject (per TDI-D6 input 5 conditions) |
| RegistryHub | No | — | Definition consumer only; no derivation surface under this design |
| Pathfinder | Future-possible | Assertion/Relationship (discovery pressure) | TD7: discovery pressure may surface tension candidates — a future discovery-side derivation surface, gated by its own commission |
| Lattice | No | — | Host of underlying records only |
| Iceberg | No | — | Preservation/replay witness support (R2, TDI-D5) only |

## 3. Consumer Matrix

| Service | Consumes? | Permitted consumption (ADR-0160 §9) | Concrete integration points |
|---|---|---|---|
| Governance estate | Yes | Inform / highlight / prioritise / surface — never determine | Governance review queues and briefing surfaces may present assessments alongside review-required routing; tension never sets `governanceRouting` outcomes (reeval/governance.go:34) |
| Pathfinder | Yes | Surface in discovery results | Discovery results may carry relationship/understanding tension bands as advisory context (per TD7: Pathfinder consumer). Gated by CF-PFR-2 caution: **Discovery Influence = NOT ESTABLISHED** — tension surfaces discovery context; it must not silently resolve or promote CF-PFR-2 (DESIGN-05 disposition §10) |
| Synthesis | Yes | Inform understanding formation context | Formation inputs may include relationship-tension assessments as advisory context; tension never participates as a declared corpus member by itself — it is derived, not knowledge (RegistryHub boundary) |
| Synaptic | Yes | Prioritise review queues, surface contradiction context | Review-required queues may order by tension band; contradiction surfacing already precedes tension (TDI-D9) |
| RegistryHub | Possible | Inform definitional maintenance | Definitional records may carry assessments as evidence of contested usage; no ownership implied |
| Lattice / Iceberg | Indirect | Witness/replay support | R2 witnessed derivations and record revisions (Iceberg-preserved) enable R1 recompute |
| `cmd/lrv`, `cmd/lattice` | Yes (read-only display) | Surface in operator output | Operator-facing display of assessment bands; the `cmd/lrv` provider-disclosure sense ("disclose the tension in EXPLANATION", provider_llm.go:173) remains a conditioning/LLM surface outside the primitive and is untouched by C-4 |

## 4. Stewardship Matrix

No service stewards the primitive. Stewardship entries denote scoped
custody of derivation surfaces for their own emissions only.

| Service | Steward role |
|---|---|
| `internal/tension` (the plane) | Owns the primitive vocabulary, scoring, banding, identity — the only steward of the primitive itself |
| Synaptic | Scoped derivation-surface custody: relationship (and assertion) tension emissions |
| Synthesis | Scoped derivation-surface custody: understanding tension emissions |
| Governance estate | Scoped derivation-surface custody: governance tension emissions |
| Everyone else | None |

## 5. Dependency Matrix

| Edge | Direction | Status |
|---|---|---|
| Synaptic → tension | Consumer + producer | Permitted (first provider) |
| Synthesis → tension | Consumer + producer | Permitted |
| reeval → tension | Consumer + producer | Permitted |
| Pathfinder → tension | Consumer (future) | Permitted, gated by CF-PFR-2 caution |
| tension → contract/gen, store | Read-only seam | Permitted |
| tension → any service | — | **Prohibited** (ADR-0160 §5; TD-WP4) |
| Service A → Service B via tension | — | **Prohibited** (sibling services never import each other — §33/§35 audit) |
| tension → internal/generation | — | **Prohibited** (C-4) |
| Any package → materialised tension evidence as authoritative source | — | **Prohibited** (ADR-0160 §7) |

## 6. Integration Sequences (illustrative, design-level)

### 6.1 Relationship tension on contradiction surfacing

```
Synaptic relate pipeline
  → classifyAgainstGraph detects conflict
  → governance routing (reeval) classifies (existing behaviour — unchanged)
  → persistContradictionEntities writes contradiction entity (existing behaviour — unchanged)
  → [tension surface] Synaptic emits TensionSignal:
      scope = subject relationship scope
      axis  = Relationship
      contributors = the two opposing records + digests + sides
  → tension plane Assess → TensionAssessment (band ≥ MODERATE per TDI-D9 floor)
  → advisory consumers may read the assessment
```

Existing Synaptic and Governance behaviour is untouched; the tension
surface reads what promotion already recorded.

### 6.2 Understanding tension at formation

```
Synthesis Formulate produces/encounters divergent understanding digests
  → [tension surface] Synthesis emits TensionSignal (axis Understanding)
  → tension plane Assess
  → formation context may carry the advisory band
```

### 6.3 Replay of a historical assessment (R1)

```
Consumer cites assessment identity
  → tension replay: recover contributor digests from identity/evidence
  → verify digests against store (read-only)
  → re-Assess under recorded DerivationRevision
  → identical score/band ⇒ replay PASS; divergence ⇒ determinism defect of record
```

## 7. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D8-1 | Every service interaction in TD-7 maps to real integration points | Runtime audit: promote.go:158, trace.go:180, vocabulary.go:172, synthesis.go:164, reeval/governance.go:34 | §2/§3 matrices name exact functions | Implementation consumes specific seams, not abstractions |
| TR-D8-2 | Existing governance behaviour must be untouched by tension | CAV-4; ADR-0160 §9; C-3 (governance boundary binding) | §6.1 sequence: routing/classification unchanged; tension reads afterwards | No governance modification in TENSION-IMPLEMENTATION-01 |
| TR-D8-3 | Discovery consumption must not resolve CF-PFR-2 | DESIGN-05 disposition §10 (Discovery Influence NOT ESTABLISHED, routed to Future LRV2) | §3 Pathfinder caution embedded in consumer matrix | Tension surfacing ≠ discovery influence promotion |
| TR-D8-4 | Engram candidates excluded from all integration | DESIGN-04 D-6 | §2 Synthesis producer note | Understanding tension derives from divergence-of-record only |
| TR-D8-5 | Operator surfaces read but never write tension | C-4; LRV protection; ADR-0160 §7 | §3 cmd/* read-only display | Provider disclosure sense subsumed on implementation only |
| TR-D8-6 | No service-to-service coupling may arise through tension | Sibling-import discipline (§33/§35 audit); TD-WP4 | §5 dependency matrix prohibitions | Tension is a shared plane, not a broker |

## 8. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: all integration points read recorded state; scoring stays plane-side |
| A-2 | Replay requirements are achievable | Verified: §6.3 replay path uses only store digests + revision constants |
| A-3 | All derivation providers share a common contract | Verified: three initial providers bind the same SignalBuilder/Assessor surfaces |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — no integration point writes tension |
| A-5 | Existing service boundaries remain valid | Verify at implementation: §5 prohibited edges must hold in code review and CI import checks |

## 9. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
