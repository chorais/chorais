# WSF-D5 — Operational Governance Model

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P4 — Operational Model
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P4
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** OPM (F:12) §1–§14; DFM (F:10) §6, §11, §15; KEM (F:11) §4, §9; WSF-D1..D4 (same directory). Locators as in WSF-D1 §2.

## 1. Purpose

Answers the WSF-P4 core question — *How does the fabric behave when it runs continuously?* — across persistent state, operational governance, recovery and observability, under real conditions (ADDENDUM §7: "Persistent State, Operational Recovery, Long-Lived Runtime Behaviour, Provider Diversity, Service Interaction, Operational Governance … explicitly move beyond the All Other Things Being Equal assumption").

## 2. Persistent State Model (OPM §4–§5, §11)

### 2.1 Persistence tiers (accepted of record)

| Tier | Rule | Contents | Failure impact |
|---|---|---|---|
| Tier 1 — Authoritative Knowledge | Must persist | Assertions, relationships, collections, governance metadata, provenance, trust metadata (OPM §4 Tier 1) | Knowledge loss |
| Tier 2 — Materialised Understanding | Should persist | Engrams, engram derivation instructions, understanding provenance, understanding snapshots (OPM §4 Tier 2) | Understanding drift (not knowledge loss) |
| Tier 3 — Operational Knowledge | Optional persistence | Derived assertions, discovery results, candidate sets, activation windows, hydration state (OPM §4 Tier 3) | Regenerable loss |
| Tier 4 — Runtime State | Transient | Live sessions, temporary context, streaming operations, traversal state, work queues (OPM §4 Tier 4) | None — "runtime state need not survive restart" |

Principles of record: an engram may be regenerated, and a regenerated engram is not guaranteed identical to the original (OPM §4 Tier 2 Principle); deletion is exceptional — archive preferred over deletion, recovery preferred over recreation (OPM §2).

### 2.2 Local operational storage (OPM §5 F:12.4)

All nodes require operational storage for caching, hydration, streaming, temporary processing, snapshot and recovery operations. "Operational storage does not participate in authoritative knowledge governance" (OPM §5) — it never becomes a Tier-1 authority surface.

### 2.3 Storage tiers (OPM §11 F:12.10)

Hot → Warm → Cold → Archive → Dark. The Dark Tier holds deletion metadata, reason, authority and timestamp — proof of deletion, not deleted knowledge (OPM §11 Dark Tier; NOM §7).

### 2.4 WS-F binding rule

Persistence survives interruption (commission-adjacent acceptance AC-WSF-3 of OPENING-01; carried set AC-WSF-1..15 govern): Tier-1 must-persist state is the invariant the fabric guarantees across restarts, provider failures and node lifecycle transitions (DFM §15 node lifecycle: Suspend/Disconnect/Reconnect preserve persistent state; only Tier-4 is disposable).

## 3. Operational Governance Model (OPM §14 F:12.13)

"Operational activities are governed independently from knowledge activities" (OPM §14).

| Operation class | Operations | Governance posture |
|---|---|---|
| Knowledge operations | Create assertion / relationship / engram / collection | Governed as knowledge (F:15 governance machinery of record) |
| Preservation operations | Snapshot, backup, archive, restore, rehydrate | Governed as preservation (Iceberg stewardship; retention policy from Governance) |
| Fabric operations | Replication, placement, hydration, recovery, re-evaluation | Governed as fabric (mesh policy; placement policies of record DFM §14: resource, locality, capability, usage, resilience, governance, cost) |
| Destructive operations | Delete assertion / engram / archive, purge snapshot | Explicitly governed; exceptional (OPM §2); Iceberg executes, Governance approves |

AI-assistance posture of record: AI may recommend review/archive/rehydrate; AI may archive only where explicitly authorised by governance policy; AI-controlled delete is "Not Recommended" without explicit governance approval (OPM §14 AI Assistance / AI Controlled Archive / AI Controlled Delete). Snapshot-assisted review may nominate review candidates from vitality/decay/usage/relationships (OPM §14).

Placement is policy-driven with evidence-informed decisions, and is **placement-neutral**: no invalid placement assumptions (DFM §14 Placement Neutrality). Placement policies are governance objects, not infrastructure tuning (commission §10 non-goal honoured — the policies exist for governance and resilience, not performance).

## 4. Recovery Model (OPM §9 F:12.8; DFM §11)

### 4.1 Ordered restoration (accepted of record)

```
Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational
```
(OPM §9 Restoration Sequence.) Recovery is hierarchical: "Lattice restoration should be performed through ordered knowledge-layer restoration rather than monolithic restore operations" (OPM §9 F:12.8 Finding). Tier-2 engram restoration follows Tier-1 knowledge (dependency ordering carried in the snapshot manifest, OPM §6).

### 4.2 Recovery inputs

Backups = snapshots + manifest + archive references + backup metadata + verification data + signatures + encryption metadata (OPM §8 Backup Contents); backups are lattice-scoped; meshes coordinate backup operations while "Lattices remain the authoritative backup boundary" (OPM §8 Multi-Lattice Environments).

### 4.3 Cross-service recovery posture (summary; full analysis in WSF-D6)

Node failure is a lifecycle state, not a catastrophe: planned suspension, disconnect detection, and reconnection are defined lifecycle stages (DFM §15). Graceful degradation governs failure behaviour (DFM §11 F:10.13). Every recovery step is an auditable governed operation (§3 Preservation/Fabric operation classes).

## 5. Observability Model (OPM §13 F:12.12)

"The fabric must expose operational and knowledge health metrics" (OPM §13). Knowledge health is distinct from infrastructure health (OPM §13 Principle).

| Metric family | Examples of record | Consumer |
|---|---|---|
| Infrastructure | CPU, memory, storage, network, queue lengths, cache health | Operators |
| Service | Discovery health, understanding health, re-evaluation health, stewardship health | Operators + stewards |
| Knowledge health | Vitality score, decay candidates, relationship density, connectivity, archive candidates, knowledge growth | Stewards + governance review |
| Understanding | Engram creation, engram refresh, repeated query patterns, collection utilisation, perspective quality | Synthesis stewardship |
| User quality | False result reports, perspective challenges, lens challenges, governance challenges | Governance |

Technology support is exemplary, not prescriptive (OPM §13: OpenTelemetry, Prometheus, Grafana as examples). For WS-F the model requires the *families*, not the tooling (non-goal guard: no infrastructure benchmarking).

## 6. AC Traceability (contributions)

- AC-WSF-3 (governance responsibilities defined) — §3 operational governance classes.
- AC-WSF-7/8 groundwork (replay possible; recovery auditable) — §4 + §3 preservation-operation governance; completed in WSF-D6.
- AC-WSF-F7/F8 (ADDENDUM set) — §4.
- AC-WSF-9 groundwork — §2.1 Tier-2 rules keep understanding recoverable across interruption.
- F:15 foundations preserved (AC-WSF-15 groundwork) — contradiction preservation and governance history are Tier-1/invalid-optimisation protected: "removing provenance, removing contradictions, removing relationships, removing governance history" are invalid optimisations (OPM §12).
