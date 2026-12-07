# WS-E-SR-D3 — Signal Type Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §7 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: Outcome Class declarations added per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §9. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §9): Outcome Class declarations added (§3A)
- **Parent review:** `WS-E-SR-review-report.md` §2 ST-2 (Signal = typed observation carriage — commission wording "runtime interpretation" surfaced as a conflict there, not silently resolved)
- **Families:** per `WS-E-SR-D1-signal-family-inventory.md` §3

---

## 1. Catalogue posture

1. **Types are routing labels, recorded-not-enumerated.** This catalogue is the reviewed *initial candidate set* per family; it is not a closed registry (DP-UE-C: categories never act as registry classes; SIG-2: no SIGNAL record class). New types are added by recording them against their family, not by reopening this catalogue.
2. **ST-2 correction applies throughout.** Every type carries an observation; no type carries an interpretation (parent report §2 ST-2 Conflict Detected).
3. **Expected behaviour is candidate-shaped.** No type's expected behaviour includes direct mutation (IA-06 §11.3; IA-05 §11.2).
4. **Payload = `SignalEnvelope` canonical fields** (IA-06 §4; `lattice/internal/stimulus/envelope.go`): `SignalType`, `SignalCategory` (family), `Subjects[]`, `EventID` (lineage anchor ER-S2), `Source` (Historical/Replay), `Magnitude` (uninterpreted, IA-06 §4.4), `Context`, `Metadata`, `Provenance`, attribution fields (DP-ID-E on understanding emissions). Types may specify *required* fields beyond the canonical minimum; they may not add semantics to `Magnitude`.

## 2. Types by family

### F-1 Usage
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `KNOWLEDGE_ACCESSED` | Knowledge surface consulted | Subjects (assertion/engram refs) | Observation only; feeds reinforcement-as-evidence vocabulary (F5) |
| `KNOWLEDGE_UTILISED` | Knowledge used in downstream derivation | Subjects + Context (utilising event) | Maturity evidence carried to IA-08 via BF-1 |

### F-2 Interpretation
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `UNDERSTANDING_COMPLETED` | RS-15 event completion | EventID; carriage preserved verbatim (`Metadata["carriage"]`, ADDENDUM-05 §7) | Observer outcomes; usage/maturity evidence carry (BF-1) |
| `UNDERSTANDING_FAILED` | Runtime failure disclosure | EventID; failure classification | Typed failure handling; no retry beyond RET-1..4 |
| `DERIVED_ASSERTION_PRODUCED` | RS-13 candidate generation | Candidate ref; DP-ID-E attribution | Carriage to governance intake (DP-DA-A..H unchanged) |
| `DISSONANCE_DETECTED` | Interpretive conflict surfaced | Subjects; EventID | Dissonance candidate (BF-4); never resolution by handler |

### F-3 Lifecycle
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| ST-9 machinery types (seven classes, SIF-9-1..6 typed identity) | ST-9-1..7 machinery stimuli | Typed identity; closed SCR-9-2 handling | Exactly one of: REVAL request / lifecycle record / both / typed failure (BF-7). **Closed set — new types prohibited in F-3 without ST-9 review** |
| `LIFECYCLE_ADVANCED` | Governance-executed lifecycle transition observed | Record ref; Source | Governance-Notifier observation (BF-3); maps commission example `LifecycleAdvanced` |

### F-4 Review
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `MATURITY_EVIDENCE_OBSERVED` | Maturity evidence arrives (usage, assessment axes) | Subjects; evidence refs | Evidence carried to IA-08; **commission example `EvidenceObserved` maps here** |
| `EVIDENCE_CONTRADICTED` | Contradiction against held knowledge | Subjects; contradicting refs | Dissonance/review candidate only (BF-4) |
| `CONFIDENCE_SHIFTED` | Assessment confidence delta | Subjects; T-channel context (no formula — WS-B-1-D3 SILENT) | Re-Evaluation Candidate (BF-2); **commission example `ConfidenceChanged` maps here** |
| `RELATIONSHIP_ESTABLISHED` | New relationship materialised | Subject pair | Review candidacy / IA-08 evidence (BF-6); **commission example maps here** |
| `RELATIONSHIP_CHANGED` | Relationship strength/polarity changed | Subject pair; direction | Review candidacy (BF-6) |
| `RELATIONSHIP_DECAYED` | Synaptic decay observation | Subject pair | Review candidate only; reversible posture (ADR-0118 D7) |
| `KNOWLEDGE_STALE_OBSERVED` | Staleness/decay signal | Subjects; observation basis | Review candidate only (BF-5); ADR-0136 D1 |

### F-5 Runtime
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `HANDLER_DELIVERED` | Dispatch delivered | Handler ref; SignalID | Audit telemetry |
| `HANDLER_FAILED` | Handler execution failed | Handler ref; typed failure | Typed failure record (BF-10); bounded retry first (RET-1..4) |
| `DISPATCH_UNROUTED` | No handler registered for type | SignalType; SignalID | Closed outcome recorded; nothing dropped silently |

### F-6 Governance
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `GOVERNANCE_ACT_OBSERVED` | Any governance act (promotion, confidence act, ratification) | Act ref; Subjects | Telemetry + candidate inputs; **never** governance itself (BF-3) |
| `ENGRAM_PROMOTED_OBSERVED` | Engram promotion executed | Engram ref | Observation only; **commission example `EngramPromoted` maps here** — note the `_OBSERVED` suffix is doctrinally forced (DP-DA-C: the act is governance's, the signal only sees it) |

### F-7 Discovery
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `DISCOVERY_ADMISSION_OBSERVED` | Governance-driven discovery admission | Knowledge ref | Telemetry only; never feeds admissibility (DP-2=A; ADR-0131) |
| `VISIBILITY_CHANGE_OBSERVED` | Visibility-stage change (DG-09 chain) | Knowledge ref | Telemetry only (BF-9) |

### F-8 Replay
| Type | Trigger | Required payload emphasis | Expected behaviour |
|---|---|---|---|
| `REPLAY_REQUESTED` | Audit/verification/recovery request | EventID range; requester | Replay routing (BF-8) |
| `REPLAY_COMPLETED` | Replay execution finished | Outcome classification RO-1..RO-5 | Audit trail recorded (DG-10) |
| `REPLAY_OUTCOME_ASSIGNED` | Outcome assignment surface fires | RO class; digest refs | Core WS-E surface (D7; code gap #1) |
| `AUDIT_TRAIL_REQUESTED` | Explanation/audit query | Signal/Event refs | Explanation chain reconstruction (D6) |

## 3. Commission §7 example reconciliation

All seven commission examples are covered: `EvidenceObserved`→`MATURITY_EVIDENCE_OBSERVED`; `EvidenceContradicted`→`EVIDENCE_CONTRADICTED`; `ConfidenceChanged`→`CONFIDENCE_SHIFTED`; `RelationshipEstablished`→`RELATIONSHIP_ESTABLISHED`; `EngramPromoted`→`ENGRAM_PROMOTED_OBSERVED` (renamed per DP-DA-C); `LifecycleAdvanced`→`LIFECYCLE_ADVANCED`. The commission's own caveat holds — the list is not exhaustive; §2 is the open method.

## 3A. Outcome Class declarations (ADDED per RETENTION-DISPOSITION-01 §9)

Resolution class for each type, per its family's adopted outcome matrix (AC-D3 §2). Outcome Class is independent of Retention Class and Replay Guarantee — e.g. `REPLAY_COMPLETED` resolves as **Observational** yet is retained **RT-3 Historical**: the classes classify behaviour, retention decides survival.

| Type | Outcome Class |
|---|---|
| `KNOWLEDGE_ACCESSED`, `KNOWLEDGE_UTILISED` | Observational |
| `UNDERSTANDING_COMPLETED` | Observational |
| `UNDERSTANDING_FAILED` | Operational |
| `DERIVED_ASSERTION_PRODUCED`, `DISSONANCE_DETECTED` | Candidate |
| ST-9 machinery types | SCR-9-2 closed set: Governed (lifecycle record) / Candidate (REVAL request) / Operational (typed failure) |
| `LIFECYCLE_ADVANCED` | Governed |
| `MATURITY_EVIDENCE_OBSERVED` | Observational (evidence carriage) |
| `EVIDENCE_CONTRADICTED`, `CONFIDENCE_SHIFTED`, `KNOWLEDGE_STALE_OBSERVED` | Candidate (family contract) |
| `RELATIONSHIP_ESTABLISHED`, `RELATIONSHIP_CHANGED`, `RELATIONSHIP_DECAYED` | Candidate (family contract; recorded de-duplication aside) |
| `HANDLER_DELIVERED` | Observational |
| `HANDLER_FAILED`, `DISPATCH_UNROUTED` | Operational (ledger entry RT-3; RL-1 identifiers embedded) |
| `GOVERNANCE_ACT_OBSERVED` | Observational (Governed record where a lifecycle record materialises) |
| `ENGRAM_PROMOTED_OBSERVED` | Governed |
| `DISCOVERY_ADMISSION_OBSERVED`, `VISIBILITY_CHANGE_OBSERVED` | Observational |
| `REPLAY_REQUESTED`, `AUDIT_TRAIL_REQUESTED` | Operational |
| `REPLAY_COMPLETED`, `REPLAY_OUTCOME_ASSIGNED` | Observational (retained RT-3 Historical) |

## 4. Acceptance contribution

Satisfies commission §7 (Signal Type Review) and feeds D4 (handler signatures per type class) and D6 (replay per family).

*End of WS-E-SR-D3.*
