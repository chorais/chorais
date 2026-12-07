# WS-E-SR-D1 — Signal Family Inventory

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §6 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §3 (Family determination), §2 (ST-1/ST-2/ST-3)
- **Evidence discipline:** every row cites ratified doctrine or realised code. Corpus-silent items are marked SILENT.

---

## 1. What a Signal Family is (RECOMMENDED determination)

A **Signal Family** is the primary behavioural abstraction of the stimulus surface: a routing, audit and derivation grouping of signal types that governs — and is derived from — ratified doctrine, such that:

1. signal-type naming and routing labels derive from their family;
2. handler signature class, required lineage and attribution derive from their family;
3. replay projection semantics derive from their family;
4. audit/telemetry classification derives from their family;
5. the closed outcome space of handler behaviour derives from their family.

**Families are never:** registry classes (SIG-2 — no first-class SIGNAL record class in F:15; DP-UE-C — categories never act as registry classes), governance authorities, a ranking surface, or a tenth knowledge surface (ED-31 §7; ADR-0128 no-tenth-surface; ADR-0131 no analytics feedback into admissibility).

## 2. Stratification preserved (SIG-1)

The Family model governs only the **behavioural plane** (stimulus-surface carriage). The five ratified stimulus/signal concepts keep their separate postures and feed the plane as emitters and carriers — never unified:

| Ratified stratum | Posture preserved | Feeds the plane as |
|---|---|---|
| IA-05 Understanding Signals | Descriptive utilisation signals; "Signals describe utilisation. Signals do not directly modify Knowledge" (IA-05 §11.2); SIG-1/SIG-3 carriage-only | Usage / Interpretation emitters |
| IA-06 Observation Stimuli | Immutable, transient observations; never durable behavioural history by themselves (IA-06.13/.14); §11.3 no-direct-modification (AC14) | Canonical stimulus plane (realised: `internal/stimulus`) |
| ST-9 Trigger Stimuli | Closed seven-class machinery plane (ST-9-1..7); fail-closed SCR-9-2; materialises ECOS-LIFECYCLE records; in force, untouched (SIG-4) | Lifecycle emitters |
| Reinforcement-as-evidence | Vocabulary of usage as maturity evidence (F5); no reinforcement counter-surface | Usage-family evidence vocabulary |
| Deferred telemetry | ADR-0131 telemetry posture; no feedback into admissibility | Discovery / Governance telemetry (when activated) |

## 3. The Inventory (RECOMMENDED: eight families)

Five families align with the realised IA-06 §5 categories; three extend the realised set along ratified doctrine (ADR-0136 four-family set; ADR-0131; DG-10 replay outcomes). No realised code is invalidated by the extensions — they are observational groupings of the same envelope, and `CategoryReview`/`CategoryLifecycle` constants already exist.

| # | Family | Definition (governing question) | Governing doctrine | Stratum alignment | Realised code status |
|---|---|---|---|---|---|
| F-1 | **Usage** | Signals describing utilisation of knowledge by consumers | IA-05 §11.2; IA-06 §5; F5 reinforcement-as-evidence vocabulary | IA-05 + IA-06 | **Realised.** `CategoryUsage` (`lattice/internal/stimulus/envelope.go` L77–86) |
| F-2 | **Interpretation** | Signals carrying understanding-runtime progress and outputs (interpretation remains an RS-3..RS-6 word; signals carry, never interpret) | DG-03 (DP-UE-C pass-through); SIG-1/SIG-3; ADDENDUM-05 §2 binding statement | IA-05 + IA-06 | **Realised.** `CategoryInterpretation`; lossless projection `understandingevent/signals.go` |
| F-3 | **Lifecycle** | Signals from machinery and record-lifecycle transitions | ST-9 (ST-9-1..7); SCR-9-2 fail-closed; SIG-4 | ST-9 | **Realised.** `CategoryLifecycle` |
| F-4 | **Review** | Signals nominating knowledge for review — decay observation, maturity evidence, dissonance, confidence shifts | ADR-0136 D1 (six-state lifecycle; signals → review candidacy ONLY); ADR-0117 D10; ADR-0118 D7; IA-08 AC9/AC10 | IA-06 | **Realised (constant).** `CategoryReview`; no production handlers yet |
| F-5 | **Runtime** | Signals of runtime orchestration, dispatch and handler outcomes | DG-10 (RS-1..RS-16, G-R1..G-R12); ADDENDUM-05 §8 ("the Runtime family"); SRP-3/CONC-1 bounded dispatch | IA-06 | **Realised.** `CategoryRuntime`; `dispatch.go` Dispatcher outcome space |
| F-6 | **Governance** | Signals observing governance acts (promotion, confidence acts, lifecycle decisions, ratification) as telemetry and candidate inputs — never as governance itself | ADR-0136 four-family set; DP-DA-C (promotion governed, never automatic); MUT-1..8 | IA-06 observation of governance plane | **Contracted, not implemented.** No category constant; rides Runtime/Lifecycle today |
| F-7 | **Discovery** | Telemetry of discovery and visibility admissions | DG-09 chain (Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation); DP-V10; DP-2=A (confidence never an admission stage); ADR-0131 | Deferred-telemetry stratum | **Future WS-E.** Telemetry formality deferred (F12-FC2); `internal/discovery` exists as machinery, no signal emission |
| F-8 | **Replay** | Signals of replay and audit: replay requests, replay outcomes (RO-1..RO-5), audit trails | DG-10 replay outcomes RO-1..RO-5; G-R1..G-R12 replay guarantees; RAT-B4-3-15 (order-preserving re-dispatch); ADDENDUM-05 §7 carriage preservation | IA-06 | **Partially realised.** Historical/Replay source distinction (`envelope.go` L70–75); re-dispatch tested; **no replay-execution outcome-assignment surface** (code inventory gap #1) |

## 4. Commission-minimum mapping table (divergence reconciled, not silently)

The commission's §6 minimum family list does not name the realised IA-06 §5 categories. The reconciliation is recorded here as the deliverable artefact; the **inventory in §3 is the governing set**.

| Commission minimum family | Disposition | Maps to |
|---|---|---|
| Evidence | Subsumed as signal **types** within F-4 Review (e.g. `MATURITY_EVIDENCE_OBSERVED`, `EVIDENCE_CONTRADICTED`) and F-2 Interpretation (dissonance carriage) | F-4, F-2 |
| Knowledge | Subsumed as types within F-2 Interpretation (derived assertions) and F-6 Governance (knowledge-change acts observed) | F-2, F-6 |
| Relationship | Subsumed as types within F-4 Review (`RELATIONSHIP_ESTABLISHED`, `RELATIONSHIP_DECAYED` — ADR-0118 D7) | F-4 |
| Confidence | Subsumed as types within F-4 Review (`CONFIDENCE_SHIFTED` → confidence candidates, T-1..T-5 channels) | F-4 |
| Lifecycle | **Aligned** — F-3 (realised category) | F-3 |
| Governance | **Aligned** — F-6 (extension, contracted) | F-6 |
| Replay | **Aligned** — F-8 (extension, partially realised) | F-8 |
| Discovery | **Aligned** — F-7 (extension, future) | F-7 |

Commission's Evidence/Knowledge/Relationship/Confidence are **not rejected** — they are realised as type-level vocabulary inside families whose realised groupings already exist. This preserves DP-UE-C (categories never act as registry classes) while honouring the commission's family intent.

## 5. Derivation authority (commission §15 question)

**RECOMMENDED:** Signal Families become the primary contract **from which downstream signal types and handler signatures are derived** — the Family → Signal Type → Handler Signature model is adopted as the governing model of the behavioural plane (full determination in parent report §3). Derivation is one-directional: types and handlers must remain conformant to their family; a family never derives from its members. This gives WS-E its replayability spine: every behaviour traces type → family → doctrine → ratified clause.

## 6. Prohibitions binding all families

- Families never create a SIGNAL record class (SIG-2) and never act as registry classes (DP-UE-C).
- Families never rank, score, or feed analytics into admissibility (ADR-0131; ED-31 §7).
- Families never unify the five ratified strata (SIG-1).
- No family introduces a tenth knowledge surface (ADR-0128).
- Family extension or renaming requires a reviewable act; this inventory is a candidate, not a registry.

## 7. Acceptance contribution

Satisfies commission §6 ("minimum review families … and any others identified") and feeds D2 (flows), D3 (types per family), D4 (handler signatures per family), D6 (replay/audit per family).

*End of WS-E-SR-D1.*
# WS-E-SR-D2 — Behaviour Flow Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §9 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §1.1 (canonical chain), §2, §4
- **Families referenced:** per `WS-E-SR-D1-signal-family-inventory.md` §3 (F-1..F-8)

---

## 1. Canonical chain

All flows below instantiate the RECOMMENDED canonical chain (parent report §1.1 — Correction 1):

```text
Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution
```

Behaviour = candidate emission plus governed consequence. **Evolution itself is never a handler effect** — it is governance-executed succession over immutable history (SR-5; INV-3; DP-3=B; MUT-5; ADR-0136 D1; DP-DA-C).

## 2. Flow matrix

Each row is a candidate behavioural path for WS-E realisation. "Candidate(s)" names the governed artefact the handler may produce; nothing downstream occurs without a governance act.

| # | Stimulus (ST-1) | Signal (family / type) | Handler (class per D4) | Candidate(s) / outcome | Governance step | Evolution consequence | Governing clauses |
|---|---|---|---|---|---|---|---|
| BF-1 | Understanding completion (RS-15 event completion) | F-2 Interpretation / `UNDERSTANDING_COMPLETED` (lossless projection) | Observer | Usage telemetry; maturity-evidence observation carried forward | IA-08 evaluates evidence against ACA-07/AC9/AC10 | Engram maturity transition via **Maturity Transition Candidate** only | DP-UE-C; IA-08 AC9/AC10; ADDENDUM-05 §2; RAT-B4-3-15 |
| BF-2 | Confidence shift (assessment delta, T-channel movement) | F-4 Review / `CONFIDENCE_SHIFTED` | Candidate Producer | **Re-Evaluation Candidate** (never auto-execution) | Governance decides re-evaluation (DP-R9/SD-5) | Re-evaluation executes under governance; knowledge succession via new Events | D13 DP-3=B; MUT-5; DG-10 DP-R9; WS-B-1-D1/D2/D3 (T-1..T-5) |
| BF-3 | Governance act (promotion, confidence act, ratification) | F-6 Governance / `GOVERNANCE_ACT_OBSERVED`, `ENGRAM_PROMOTED_OBSERVED` | Governance Notifier | Lifecycle record and/or telemetry; candidate inputs for downstream review | Governance already occurred — the signal only observes it | Evolution is recorded, never caused, by this family | DP-DA-C; ADR-0136 four-family set; IA-05 §11.2 |
| BF-4 | Contradiction / dissonance detected in interpretation | F-2 Interpretation / `DISSONANCE_DETECTED`, `EVIDENCE_CONTRADICTED` | Candidate Producer | **Dissonance / Maturity Transition Candidate** | Governance reviews per ADR-0136 lifecycle | Review candidacy only; state changes only by governance act | ADR-0136 D1; IA-08; DP-DA-F (mandatory candidate lineage) |
| BF-5 | Decay observation (staleness, access-pattern evidence, Synaptic relationship decay) | F-4 Review / `KNOWLEDGE_STALE_OBSERVED`, `RELATIONSHIP_DECAYED` | Observer | **Review Candidate only** | Governance decides any consequence | No decay engine mutates anything; relationship decay is reversible (ADR-0118 D7) | ADR-0136 D1; ADR-0117 D10; ADR-0118 D7 |
| BF-6 | Relationship change (established, strengthened, weakened) | F-4 Review / `RELATIONSHIP_ESTABLISHED`, `RELATIONSHIP_CHANGED` | Observer | Review candidacy / evidence carried to IA-08 | Governance decides | Maturity/review consequences only through Transition Candidates | IA-08; ADR-0118 D7; IA-06 §11.3 |
| BF-7 | Machinery trigger (ST-9-1..7 typed stimulus) | F-3 Lifecycle / ST-9 machinery types (SIF-9-1..6 identity) | Router (closed handling) | Exactly one of: REVAL request / lifecycle record / both / **typed failure** (SCR-9-2) | Governance evaluates request | ECOS-LIFECYCLE record materialised; re-evaluation only if decided | ST-9; SCR-9-2; SIG-4 |
| BF-8 | Replay request (audit, verification, recovery) | F-8 Replay / `REPLAY_REQUESTED` → `REPLAY_COMPLETED` | Router → Audit handler | Replay execution with outcome classification **RO-1..RO-5**; audit trail | Governance consumes replay evidence as required | No knowledge change; history re-derivation only (Historical vs Replay source preserved) | DG-10 RO-1..RO-5; G-R1..G-R12; RAT-B4-3-15; ADDENDUM-05 §7 |
| BF-9 | Discovery / visibility admission (governance-driven) | F-7 Discovery / `DISCOVERY_ADMISSION_OBSERVED` | Observer | Telemetry only | Admission itself is a governance act upstream | None — telemetry never feeds admissibility | DP-2=A; DP-V10; DG-09 chain; ADR-0131 |
| BF-10 | Handler / dispatch failure | F-5 Runtime / `HANDLER_FAILED`, `DISPATCH_UNROUTED` | Router | Typed failure record; closed outcome (delivered / failed / Unrouted — nothing silently dropped) | Governance reviews failures as required | No partial or hidden state retained | SRP-3/CONC-1; RET-1..4; `dispatch.go` DispatchOutcome; SCR-9-2 (failure pattern); F-MB44-A disclosure |

## 3. Prohibitions binding every flow

1. **No direct mutation.** Stimulus Events shall not directly modify Assertions, Relationships, Engrams, Confidence, Trust or Maturity (IA-06 §11.3, AC14); Signals do not modify Knowledge (IA-05 §11.2).
2. **No auto-execution.** Re-evaluation never auto-executes (DP-3=B; MUT-5); promotion never automatic or threshold-driven (DP-DA-C).
3. **No silent outcome.** Every dispatch resolves inside the closed outcome space; every handler execution resolves to a governed outcome or a typed failure (D4 HR-1, generalising SCR-9-2).
4. **No new authority.** Flows may not mint record classes (SIG-2), confidence formulae (corpus SILENT — WS-B-1-D3), or governance surfaces (DG-10 D7 prohibitions).
5. **Source honesty.** Replay-sourced signals are labelled `Source: Replay` and never re-produce history (ADDENDUM-05 §7; `envelope.go` L70–75).

## 4. Rows not enumerated

This matrix is the reviewed candidate set, not a closed registry. Additional flows (e.g. lifecycle-advanced observations BF-7/BF-3 hybrids) follow the same chain and prohibitions; any addition at WS-E implementation is recorded, not assumed (types are recorded-not-enumerated — D3 §1).

## 5. Acceptance contribution

Satisfies commission §9 (mapping Stimulus → Signal → Handler → Outcome for all candidate behavioural paths) and feeds D3/D4/D6/D8.

*End of WS-E-SR-D2.*
# WS-E-SR-D3 — Signal Type Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §7 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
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

## 4. Acceptance contribution

Satisfies commission §7 (Signal Type Review) and feeds D4 (handler signatures per type class) and D6 (replay per family).

*End of WS-E-SR-D3.*
# WS-E-SR-D4 — Handler Signature Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §8 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §2 ST-3 (Handler determination)
- **Ground truth:** `lattice/internal/stimulus/envelope.go` (SignalHandler interface), `dispatch.go` (Dispatcher, DispatchOutcome); M-B4-3 ratified properties (SRP-4/HM-1..4, CXL-1..3, RET-1..4, RAT-B4-3-15/17/19)

---

## 1. Handler contract (HR-1 … HR-7, RECOMMENDED)

| ID | Requirement | Grounding |
|---|---|---|
| **HR-1** | **Closed handling.** Every handler execution resolves to exactly one of a closed outcome set — governed outcome(s) delivered, or a **typed failure** — never a silent drop, never partial hidden state. This generalises the SCR-9-2 closed-handling discipline from the ST-9 machinery plane to all handler classes. | SCR-9-2; `dispatch.go` DispatchOutcome (delivered/failed/Unrouted); CONC-2 |
| HR-2 | **Cloned immutable input.** The handler receives a clone of the immutable `SignalEnvelope`; the envelope is never mutated in flight (clone-per-handler delivery, RAT-B4-3-17). | `envelope.go`; RAT-B4-3-17 |
| HR-3 | **Governed outcomes only.** Handler outputs are candidates, requests, records, or telemetry. A handler never governs, promotes or mutates knowledge except through a separate governed process. | SR-5; ADDENDUM-05 §6 (`envelope.go` L176–183) |
| HR-4 | **Mandatory lineage propagation.** Every candidate or record a handler produces carries `SignalID`, `EventID` (ER-S2 lineage anchor), `Subjects[]`, and `Source` (Historical/Replay) from its envelope. | DP-DA-F (mandatory candidate lineage); ER-S2 |
| HR-5 | **Attribution.** Understanding-emission signals carry DP-ID-E attribution; handlers preserve attribution into downstream candidates unchanged. | DP-ID-E |
| HR-6 | **Idempotent replay.** Handler-level bounded retries (RET-1..4) never duplicate Events/Engrams/Assertions on retry (RET-2); re-dispatch preserves generation order (RAT-B4-3-15); Replay-sourced envelopes never re-produce history. | RET-1..4; RAT-B4-3-15; ADDENDUM-05 §7 |
| HR-7 | **Context honesty.** Handlers honour context/cancellation (CXL-1..3) and run within the bounded dispatcher (SRP-3/CONC-1 — no unbounded queues or goroutines). | CXL-1..3; SRP-3; CONC-1 |

**Interface (realised, unchanged):** `SignalHandler` = registered consumer of `SignalEnvelope` with context; explicit registration (HM-3); zero-or-many handlers per type (HM-4); handlers are extensions, not the surface (SRP-4/HM-1); composable and replaceable (HM-1).

## 2. Handler classes (derivation from family)

Handler signature class, required lineage, replay semantics and audit classification **derive from the handler's family** (D1 §5 derivation authority). Four classes cover the inventory:

| Class | Signature intent | Permitted outputs | Families served |
|---|---|---|---|
| **Observer** | Observe and carry — enrich telemetry, carry evidence to IA-08 | Telemetry, evidence carriage | F-1, F-4 (decay/relationship), F-7 |
| **Candidate Producer** | Emit governed candidates | Re-Evaluation Candidates, Dissonance/Transition Candidates, Review Candidates | F-2, F-4 (confidence/contradiction) |
| **Router** | Closed-set routing under SCR-9-2-style handling | REVAL request / lifecycle record / both / typed failure | F-3, F-5, F-8 |
| **Governance Notifier** | Record governance acts | Lifecycle records, telemetry | F-6, F-4 (promotion observation) |

A handler classifies into exactly one class; multi-role handlers compose (HM-1) rather than conflate.

## 3. Catalogue — candidate production handler set for WS-E

| Handler | Class | Family / types consumed | Input | Output (governed) | Required lineage | Attribution | Replay semantics |
|---|---|---|---|---|---|---|---|
| `MATURITY-EVIDENCE` | Observer | F-2/F-4: `UNDERSTANDING_COMPLETED`, `MATURITY_EVIDENCE_OBSERVED`, `KNOWLEDGE_UTILISED` | Cloned envelope + IA-08 evidence intake | Maturity-evidence carriage to IA-08 assessment axes | SignalID, EventID, Subjects, Source | DP-ID-E where understanding-emitted | Idempotent carriage; duplicate evidence collapses on Subjects+EventID |
| `REEVAL-CANDIDATE` | Candidate Producer | F-4: `CONFIDENCE_SHIFTED` (and ST-9 REVAL requests via F-3) | Cloned envelope + T-channel context | **Re-Evaluation Candidate** (persisted via `internal/evolution` trigger records; execution stays governance-decided) | SignalID, EventID, Subjects, Source + assessment refs | Preserved from envelope | Idempotent — one candidate per (Subject, trigger-digest); RET-2 honoured |
| `GOVERNANCE-OBSERVER` | Governance Notifier | F-6: `GOVERNANCE_ACT_OBSERVED`, `ENGRAM_PROMOTED_OBSERVED`, `LIFECYCLE_ADVANCED` | Cloned envelope + act reference | Lifecycle record and/or telemetry | SignalID, EventID, Subjects, Source + governance-act ref | Act attribution preserved | Audit-only; replay re-observes, never re-executes the act |
| `REPLAY-AUDIT` | Router | F-8: `REPLAY_REQUESTED` → `REPLAY_COMPLETED`/`REPLAY_OUTCOME_ASSIGNED` | Cloned envelope + EventID range | RO-1..RO-5 outcome classification; audit trail | Full envelope lineage + digest refs | Requester recorded | Order-preserving re-dispatch; Historical/Replay source never conflated |
| `LIFECYCLE-ROUTER` | Router | F-3: ST-9 machinery types | Cloned envelope + typed identity | SCR-9-2 closed set: REVAL request / lifecycle record / both / typed failure | Typed identity (SIF-9-1..6), SignalID, Source | Machinery attribution | Fail-closed; typed failures surfaced to F-5 |
| `DISSONANCE-CANDIDATE` | Candidate Producer | F-2/F-4: `DISSONANCE_DETECTED`, `EVIDENCE_CONTRADICTED` | Cloned envelope + conflicting refs | Dissonance/Maturity Transition Candidate | SignalID, EventID, Subjects, Source | Preserved | Idempotent per conflict-digest |

**Fact:** zero production handlers are registered today (code inventory gap #3); the surface is ratified correct with zero handlers (RAT-B4-3-19). This catalogue is WS-E's first inhabitation plan.

## 4. Prohibitions

- No handler emits unadjudicated knowledge, formulae, or governance decisions (HR-3; DP-DA-C; WS-B-1-D3).
- No handler persists intermediate state outside recorded outcomes (HR-1; SRP-3).
- No handler treats a Signal as an interpretation (parent report §2 ST-2).
- No handler is registered against a type without a recorded family conformance check (D1 §5).

## 5. Acceptance contribution

Satisfies commission §8 (Handler Signature Review) and feeds D6 (replay per handler) and D8 (WS-E-1/WS-E-2 milestones).

*End of WS-E-SR-D4.*
# WS-E-SR-D5 — Evolution Ownership Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §10 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §4 (summary table — this pack expands it)

---

## 1. Ownership determination

Commission §10 asks WS-E's scope review to determine ownership of five evolution concerns, and to classify each as **Signal Driven / Handler Driven / Governance Driven / hybrid**. Every concern is **already owned by ratified doctrine**; WS-E realises the bindings, it does not re-own. The matrix states the full lifecycle stage-by-stage.

| Concern | Owning doctrine (unchanged) | Intake — Signal Driven | Candidacy — Handler Driven | Decision & Execution — Governance Driven | Driver classification | WS-E realisation role |
|---|---|---|---|---|---|---|
| **Engram Maturity** | IA-08 (ACA-07 D-2 supersession: IA-07 supplies evidence only); transitions only via Transition Candidates (IA-08 AC9/AC10) | Maturity evidence arrives as F-1/F-2/F-4 signals (BF-1) | Observer handlers carry evidence; Transition Candidates assembled | IA-08 evaluates; governance decides transitions; Lattice persists via succession | **Hybrid** — signal-driven intake · handler-driven candidacy · governance-driven transition | `MATURITY-EVIDENCE` handler (D4 §3); Transition-Candidate machinery binding |
| **Re-Evaluation** | D13 DP-3=B; MUT-5; DG-10 DP-R9/SD-5; ST-9 SCR-9-2; `internal/reeval` (F:9:4 engine, dormant) | Confidence deltas (F-4 `CONFIDENCE_SHIFTED`) and ST-9 REVAL requests (F-3) | Candidate Producer assembles **Re-Evaluation Candidates**; never auto-executes | Governance decides execution (DP-R9/SD-5); `internal/reeval` executes under decision | **Hybrid** — signal/threshold-driven trigger · handler-driven candidate · governance-driven execution | `REEVAL-CANDIDATE` handler; end-to-end binding of dormant `internal/evolution` + `internal/reeval` to the live handler plane (BF-2) |
| **Knowledge Decay** | ADR-0136 D1 (six-state lifecycle; decay signals → **review candidacy only**); ADR-0117 D10; ADR-0118 D7 (Synaptic relationship decay, reversible) | Staleness/decay observations arrive as F-4 signals (BF-5) | Observer produces **Review Candidates only** | Governance decides any consequence; no decay engine mutates anything | **Hybrid, candidate-locked** — signal-driven observation · governance-driven consequence (no independent handler authority) | Observer wiring only; explicit prohibition on any decay-execution surface (D7) |
| **Confidence Evolution** | WS-B-1-D1/D2/D3 (channels, thresholds T-1..T-5); DP-6=HYBRID; DP-7=B; **no formula — corpus SILENT** | T-channel movements surface as F-4 signals | Candidate Producer creates confidence candidates via thresholds | Governance-channel decides; thresholds nominate, governance disposes | **Governance-channel-driven (hybrid shape)** — signals nominate · thresholds create candidates · governance decides | Candidate plumbing only; WS-E must not mint a confidence formula (D7 prohibition) |
| **Interpretive Discovery** | DG-09 chain (Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation); DP-V10; DP-2=A (confidence never an admission stage); ADR-0131 | Admission/visibility telemetry as F-7 signals (BF-9) | Observer telemetry only | Admission itself is a governance act upstream of the signal | **Governance-driven admission · signal-driven telemetry only** | Telemetry family (F-7) activation is **Future WS-E**; machinery (`internal/discovery`) already exists |

## 2. Cross-cutting determinations

1. **No concern is purely Signal Driven.** The corpus forbids it: signals never directly modify knowledge (IA-06 §11.3, IA-05 §11.2), so a purely signal-driven evolution concern is doctrinally impossible.
2. **No concern is purely Handler Driven.** Handlers produce governed outcomes only (SR-5); a handler-owned evolution concern would violate DP-3=B and ADR-0136 D1.
3. **Every concern terminates in Governance.** The chain `Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution` is the same shape for all five; only the candidate type and decision surface differ.
4. **Doctrine is silent nowhere here.** Each ownership cell cites ratified clauses; nothing in this matrix was inferred into existence.

## 3. Architectural consequence (load-bearing for D7/D8)

There is **no mutation-engine work in WS-E**. Every evolution behaviour WS-E implements produces candidates and governance inputs; the evolution the Authority observes at WS-E exit is governance executing succession — new Events, Candidates, Transition Candidates, Confidence Candidates, lifecycle records — over immutable history.

## 4. Acceptance contribution

Satisfies commission §10 (ownership determination and driver classification) and feeds D7 (scope) and D8 (roadmap sequencing: candidacy machinery before decision surfaces).

*End of WS-E-SR-D5.*
# WS-E-SR-D6 — Replay & Audit Requirements

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §11 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §5 (summary — this pack enumerates)
- **Ground truth:** DG-10 (RO-1..RO-5 replay outcomes; G-R1..G-R12 guarantees; D15 acceptance-test discipline); ADDENDUM-05 §7 (carriage preservation); RAT-B4-3-15/17; RET-1..4; SRP-3/CONC-1; DP-DA-F

---

## 1. Baseline: the ratified answer structure

Commission §11 requires every proposed signal family and handler to answer three questions: **Can it replay? Can it audit? Can it explain itself?** The ratified estate already forces the shape of every answer:

- Signals replay — envelopes project losslessly from the completed Event's signal carriage (`understandingevent/signals.go`; `Metadata["carriage"]` verbatim, ADDENDUM-05 §7); Historical vs Replay sources are distinguished (`envelope.go` L70–75); re-dispatch preserves generation order (RAT-B4-3-15).
- Handlers replay — idempotent bounded retries (RET-1..4; RET-2 no duplicate artefacts); explicit closed outcomes (`DispatchOutcome`: delivered / failed / Unrouted).
- Behaviour is auditable — every handler execution resolves to a recorded outcome; SCR-9-2-class closed output sets; candidate lineage mandatory (DP-DA-F).
- Behaviour is explainable — the binding statement (*record → interpret → evaluate*, ADDENDUM-05 §2) plus provenance fields yields a per-signal explanation chain.

## 2. Requirements per family (RA-n, RECOMMENDED)

| ID | Family | Can replay? | Can audit? | Can explain itself? | Binding requirements |
|---|---|---|---|---|---|
| RA-1 | F-1 Usage | Yes — lossless envelope projection | Yes — usage telemetry with Subject lineage | Yes — subject + event + source | Usage never increments hidden counters; reinforcement stays evidence-vocabulary (F5) |
| RA-2 | F-2 Interpretation | Yes — carriage preserved verbatim | Yes — EventID-anchored | Yes — event → interpretation → emission chain | Understanding emissions carry DP-ID-E attribution; projection stays uninterpreted (DP-UE-C) |
| RA-3 | F-3 Lifecycle | Yes — machinery stimuli replayable as observations | Yes — ECOS-LIFECYCLE records | Yes — closed-set resolution recorded | SCR-9-2 closed set; typed failures recorded, never swallowed |
| RA-4 | F-4 Review | Yes | Yes — candidate lineage mandatory | Yes — observation → candidate → decision chain | Every Review signal's candidate consequences traceable end-to-end (DP-DA-F) |
| RA-5 | F-5 Runtime | Yes — dispatch outcomes recorded | Yes — closed outcome space | Yes — handler + outcome + retry count | SRP-3/CONC-1 boundedness; RET-1..4 visible in audit |
| RA-6 | F-6 Governance | Yes — acts replayable as observations | Yes — act references recorded | Yes — act → observation chain | Observation never re-executes the act; Source discipline (Historical/Replay) |
| RA-7 | F-7 Discovery | Yes — telemetry replayable | Yes — admission refs | Yes — admission → visibility → discovery chain (DG-09) | Telemetry never feeds admissibility (DP-2=A; ADR-0131) |
| RA-8 | F-8 Replay | Yes — replay of replay is defined and source-labelled | Yes — outcome classification recorded | Yes — RO-class + digest refs | RO-1..RO-5 assignment must be a persisted, deterministic surface (see §4) |

## 3. Requirements per handler (all handlers, per HR-1..HR-7)

1. Every handler execution resolves to a **closed outcome** or **typed failure** (HR-1) — both recorded.
2. Every produced candidate/record carries full lineage (HR-4) and attribution (HR-5).
3. Retries are bounded, visible, and idempotent (HR-6); replay-sourced deliveries never re-produce history.
4. Handler state that is not a recorded outcome **does not exist** (HR-1; SRP-3).

## 4. The open replay-execution surface (Core WS-E)

**Fact (code inventory gap #1):** the RO-1..RO-5 replay-outcome vocabulary is operational, but **no replay-execution surface assigns outcomes** — assignment exists today only as test-level digest re-derivation. This is also an implementation-checklist acceptance item ("DG-10 replay outcomes implemented").

**RECOMMENDED:** WS-E delivers a persisted, deterministic replay-execution surface that assigns RO-1..RO-5 outcomes and records them (F-8 types `REPLAY_OUTCOME_ASSIGNED`, `REPLAY_COMPLETED`). Routed as **Core WS-E** in D7 and sequenced as WS-E-6 in D8.

## 5. Rejections (commission §11 — architecture-level)

The review **rejects** any behavioural architecture requiring:

1. **Hidden state** — prohibited by SRP-3/CONC-1 (bounded dispatcher, no unbounded queues/goroutines) and HR-1 (unrecorded handler state does not exist).
2. **Untracked mutation** — prohibited by SR-5, IA-06 §11.3, IA-05 §11.2, MUT-1..8 (mutation only via governed succession over immutable history).
3. **Non-replayable behaviour** — prohibited by envelope immutability (RAT-B4-3-17), lossless projection (DP-UE-C), carriage preservation (ADDENDUM-05 §7), and G-R1..G-R12.

Any WS-E implementation proposal that requires any of the three is invalid without further review — this is a structural rejection, not a scoring judgement.

## 6. Acceptance contribution

Satisfies commission §11 (replay/audit/explain per family and handler; the three rejections) and feeds D7 (replay execution as Core WS-E) and D8 (WS-E-6 milestone).

*End of WS-E-SR-D6.*
# WS-E-SR-D7 — Recommended WS-E Scope

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §§12–13 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Parent review:** `WS-E-SR-review-report.md` §7 (summary — this pack enumerates), §8 (conflicts/risks)
- **Scope boundary inputs:** WS-E opening scope (Engram Maturity · Derived Assertions · Re-Evaluation · Confidence-Aware Retrieval · Interpretive Discovery); SC-15-E..H; A-5 entry criteria (corpus changes only via COND-DS-C; LS-1..LS-7 / G-1..G-10 untouched); implementation checklist Phase 4 items

---

## 1. Capability classification (commission §13)

| Capability | Classification | Basis |
|---|---|---|
| Signal Family Inventory + handler-contract formalisation (D1, D4 §1) | **Core WS-E** | The derivation contract the commission §15 asks to be adopted; prerequisite for every handler |
| Production handler set — `MATURITY-EVIDENCE`, `REEVAL-CANDIDATE`, `GOVERNANCE-OBSERVER`, `REPLAY-AUDIT`, `LIFECYCLE-ROUTER`, `DISSONANCE-CANDIDATE` (D4 §3) | **Core WS-E** | Zero handlers registered today (gap #3); WS-E is the first inhabitant of the ratified surface |
| Evolution candidate machinery (Transition Candidates, Re-Evaluation Candidates, Review Candidates bound to handlers) | **Core WS-E** | Dormant-but-contracted `internal/evolution`; D5 hybrid ownership requires the candidacy stage to be executable |
| Re-evaluation end-to-end (signal → candidate → governance decision → `internal/reeval` execution) | **Core WS-E** | SD-5; DP-R9; existing engine (F:9:4) needs only binding (gap: no dispatch→runtime bridge) |
| Governance decision surfaces (RS-16 promotion-path tooling; decision intake for candidates) | **Core WS-E** | DP-DA-C (promotion governed); DG-10 RS-16; without it candidates have no disposition path |
| Replay-execution surface assigning RO-1..RO-5 | **Core WS-E** | Gap #1; D6 §4; implementation-checklist acceptance item |
| Confidence-aware retrieval (T-2) | **Core WS-E** | WS-E opening scope item; WS-B-1-D1/D2 thresholds realised, retrieval consumption outstanding |
| Behaviour audit trail (per D6 RA-1..RA-8) | **Core WS-E** | Commission §11 mandatory |
| Dissonance machinery expansion (beyond candidate emission) | **Future WS-E** | Candidate emission is Core; full dissonance realisation exceeds the reviewed candidate set |
| Discovery telemetry family activation (F-7) | **Future WS-E** | Telemetry formality deferred (F12-FC2); machinery exists, emission not commissioned |
| Stimulus persistence (post FC-R1 review) | **Future WS-E** | ADDENDUM-07 FC-R1 schedules the re-review at WS-E start — run the review first; persistence only after disposition |
| Behaviour outcomes surfaced through services/surfaces; withholding disclosures (C-4) | **WS-F Consumer** | WS-B creates, WS-F exposes (DG-10 runtime-mapping partition) |
| Scenario corpus exercising behaviour end-to-end | **WS-S Consumer** | Corpus changes only via COND-DS-C reviewable act; LS-1..LS-7 / G-1..G-10 untouched (A-5) |
| Memory telemetry formality (F12-FC2) | **Future Concern** | Deferred by ratified deferral |
| Synaptic derived-knowledge term reconciliation (DP-DA-F) | **Future Concern** | Terminology, not behaviour |
| C-2 confidence review pass | **Future Concern** | Scheduled review posture |
| F5-FC1 memory reinforcement | **Future Concern** | Deferred reinforcement surface |

## 2. Inherited open surfaces (all scoped above)

1. **No replay-execution outcome assignment** (gap #1) → Core WS-E (replay surface).
2. **No dispatch→RS-1 bridge** — no signal enters the runtime today (gap #2) → Core WS-E (re-evaluation end-to-end + handler set).
3. **No production handlers registered** (gap #3) → Core WS-E (handler set).
4. **`Failed` Event lifecycle disclosed but uncommissioned** (F-MB44-A) → typed-failure handling in Core handlers; full commissioning remains with its owning gate posture — WS-E records failures, does not commission the lifecycle.

## 3. Prohibited scope (review-rejected, for the record)

- Any decay, promotion or re-evaluation **execution** outside governance decisions (SR-5; DP-3=B; MUT-5; DP-DA-C; ADR-0136 D1).
- A confidence **formula** — corpus SILENT (WS-B-1-D3); only T-channel plumbing is in scope.
- A tenth knowledge surface or a SIGNAL record class (ADR-0128; SIG-2; DP-UE-C).
- Analytics feedback into admissibility (ADR-0131; DP-2=A).
- Unification of the five ratified stimulus/signal strata (SIG-1).
- New governance authorities or surfaces beyond the RS-16 decision-path tooling above (DG-10 D7).

## 4. Boundary statement

WS-E **realises and inhabits** ratified behaviour doctrine; it does **not** redefine it. Every Core item above binds existing doctrine and existing code; nothing in Core requires new record classes, new gates, or new authority. Any item that would require one belongs to Future Concern until the Authority grants it by a reviewable act.

## 5. Acceptance contribution

Satisfies commission §§12–13 (deliverable D7; required-outcome classification) and is sequenced in D8.

*End of WS-E-SR-D7.*
# WS-E-SR-D8 — Recommended WS-E Roadmap

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §12 (D8) -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Sequencing principle:** candidacy before decision, decision before execution, replay throughout — matching the canonical chain `Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution` and the D5 hybrid-ownership shape.
- **Test discipline:** every milestone closes with acceptance tests in the DG-10 D15 discipline (named tests, named guarantees, replay assertions) against the WS-E scope commission (SC-15-E..H).

---

## Milestones (RECOMMENDED)

### WS-E-1 — Signal Family & Handler Contract formalisation
- **Contents:** adopt the Signal Family Inventory (D1) and handler contract HR-1..HR-7 (D4 §1) as the WS-E governing model; family-conformance check added to handler registration.
- **Entry:** Authority disposition of WS-E-SR deliverables; FC-R1 stimulus-persistence review run and dispositioned (ADDENDUM-07 schedules it at WS-E start).
- **Acceptance:** family/type/handler conformance check implemented; no handler can register without a family binding; no code doctrine changes (A-5).

### WS-E-2 — Production handler set (inhabit the surface)
- **Contents:** register the six candidate handlers (D4 §3): `MATURITY-EVIDENCE`, `REEVAL-CANDIDATE`, `GOVERNANCE-OBSERVER`, `REPLAY-AUDIT`, `LIFECYCLE-ROUTER`, `DISSONANCE-CANDIDATE`.
- **Acceptance:** every handler resolves to the closed outcome space or typed failure (HR-1); lineage (HR-4) and attribution (HR-5) verified on every produced candidate; idempotency tests (RET-2); RAT-B4-3-15 order preservation under re-dispatch.

### WS-E-3 — Dispatch → Runtime bridge (RS-1)
- **Contents:** bind signal dispatch to the Understanding Runtime entry (RS-1) — the missing bridge (code gap #2); Source discipline (Historical/Replay) enforced at the bridge.
- **Acceptance:** at least one end-to-end path Stimulus → Signal → Handler → Candidate exercised against the live runtime; no hidden state (SRP-3/CONC-1); bridge replay-safe.

### WS-E-4 — Evolution candidate machinery + governance decision surfaces
- **Contents:** executable Transition, Re-Evaluation and Review Candidate assembly (D5 candidacy column) and the RS-16 decision-path tooling that disposes them; promotion path governed-only (DP-DA-C).
- **Acceptance:** every candidate carries mandatory lineage (DP-DA-F); zero auto-execution paths (MUT-5, DP-3=B) — demonstrated by negative tests; governance decision produces new Events only via succession (MUT-1..8).

### WS-E-5 — Re-evaluation end-to-end (SD-5)
- **Contents:** wire `CONFIDENCE_SHIFTED` and ST-9 REVAL requests through `REEVAL-CANDIDATE` to governance decision and `internal/reeval` execution.
- **Acceptance:** full BF-2 flow demonstrable; confidence channels T-1..T-5 respected; no formula minted (WS-B-1-D3 SILENT posture preserved); replay of the whole chain re-derives the outcome.

### WS-E-6 — Replay-execution surface (RO-1..RO-5)
- **Contents:** persisted deterministic assignment of RO-1..RO-5 (D6 §4; code gap #1); `REPLAY_COMPLETED` / `REPLAY_OUTCOME_ASSIGNED` recorded in F-8.
- **Acceptance:** implementation-checklist item "DG-10 replay outcomes implemented" satisfied; assignment deterministic across repeated replays; Historical/Replay sources never conflated.

### WS-E-7 — Confidence-aware retrieval (T-2) + behaviour audit + integration validation
- **Contents:** T-2 confidence-aware retrieval consumption (WS-E opening scope item); behaviour audit trail per RA-1..RA-8; full-chain integration validation across RS-1..RS-16 with the handler plane live.
- **Acceptance:** retrieval honours thresholds without mutating them; audit trail answers replay/audit/explain for all eight families (D6 §2); WS-S scenario corpus may then exercise behaviour as consumer (COND-DS-C discipline); WS-F consumes disclosed outcomes only.

## Deferred (post-WS-E, per D7 classification)

- Dissonance machinery expansion; F-7 Discovery telemetry activation; stimulus persistence implementation (post FC-R1); F12-FC2 telemetry formality; DP-DA-F term reconciliation; C-2 confidence review; F5-FC1 reinforcement.

## Dependencies and risks

| Milestone | Depends on | Risk carried |
|---|---|---|
| WS-E-1 | Authority disposition of this review | Family-list divergence (report §8.2) must be dispositioned, not bypassed |
| WS-E-2 | WS-E-1 | Handler proliferation beyond reviewed classes — conformance check gates it |
| WS-E-3 | WS-E-2 | Bridge semantics for Replay-sourced signals — Source discipline must hold |
| WS-E-4 | WS-E-2 | Decision-surface scope creep into new governance authority — prohibited (D7 §3) |
| WS-E-5 | WS-E-3, WS-E-4 | None beyond inherited doctrine (engine exists) |
| WS-E-6 | WS-E-3 | Determinism of outcome assignment |
| WS-E-7 | WS-E-2..E-6 | WS-S/WS-F boundaries — consumers, not authors |

## Acceptance contribution

Satisfies commission §12 (deliverable D8). All milestones remain **RECOMMENDED** until the ECOS Authority's disposition act commissions WS-E scope; nothing here authorises work.

*End of WS-E-SR-D8.*
# WS-E Scope Review — Behaviour Realisation Architecture & Scope Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) -->
<!-- Review executor session; no authority act is created by this pack -->
<!-- Candidate location: .fugue/work/tranche-candidates/ECOS-F-15/WS-E-SR/ (promotion only by Authority disposition) -->

- **Authority:** ECOS Authority
- **Commission:** AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01
- **Programme:** ECOS-F:15 Understanding Realisation (OPEN · ACTIVE-TRANCHE)
- **Status:** REVIEW COMPLETE — RECOMMENDATIONS PRESENTED, AWAITING AUTHORITY DISPOSITION
- **Deliverables:** WS-E-SR-D1 … WS-E-SR-D8 (this directory)
- **Evidence classification:** every determination carries citations (`artefact path + locator`). Where the corpus is silent this is stated as SILENT — never inferred into existence. Recommendations are labelled RECOMMENDED and remain subject to Authority disposition. No gate is closed, no scope is granted, and no work is authorised by this review; only the Authority's disposition act does that.

---

## 0. Review posture and evidence base

The review was conducted against the ratified semantic gates and the realised estate:

| Review input | Status verified this session | Locator |
|---|---|---|
| DG-03 Understanding Event | CLOSED (DP-UE-A..G adopted) | `Tranche-15-Understanding-Realisation/DG-03-understanding-event-determination-pack.md` |
| DG-04 Derived Assertions | CLOSED (DP-DA-A..H + ADDENDUM-01 DA-1..5) | `Tranche-15-Understanding-Realisation/DG-04-derived-assertion-determination-pack.md` |
| DG-05 Signal Class | CLOSED (SIG-1..12, ratified as RC-15-4) | `Tranche-15-Understanding-Realisation/WS-A-D3-signal-class-determination-pack.md` |
| DG-10 Understanding Runtime | CLOSED (DP-R1..R10, G-R1..G-R12, RS-1..RS-16) | `Tranche-15-Understanding-Realisation/DG-10-understanding-runtime-determination-pack.md` |
| WS-B Foundations | COMPLETE · ACCEPTED · PRESERVED | `.fugue/state/ecos/active-tranche.md` §74; WS-B closure disposition |
| WS-C Behaviour | COMPLETE · ACCEPTED · PRESERVED | `AUTHORITY-ECOS-F-15-WS-C-CLOSURE-DISPOSITION-01.md` |
| WS-D Generation | COMPLETE · ACCEPTED · PRESERVED (incl. real-LLM validation, Lattice commit 47facab) | `AUTHORITY-ECOS-F-15-WS-D-CLOSURE-DISPOSITION-01.md`; active-tranche §156 |
| Realised code estate | Read-only inventory of `lattice/internal/{stimulus,understandingevent,perspective,lens,generation,evolution,reeval,assessment,discovery,behaviour}` | WS-E-SR-D1 §3; code locators throughout |

**Fact:** the commission's premise holds — the Foundation, Behaviour and Generation layers are complete and the Understanding Runtime is realised (16-stage RS-1..RS-16 model with 12 binding guarantees G-R1..G-R12; WS-D closure demonstrates the full chain end-to-end with replay).

---

## 1. The Core Review Question

> Is WS-E best understood as an Evolution Engine operating over Events, Engrams, Candidates and Knowledge through a Stimulus → Signal → Handler → Behaviour → Evolution processing model?

**RECOMMENDED determination: YES — WS-E is an Evolution Engine — with two mandatory corrections to the commission's model.**

### 1.1 What "Evolution Engine" means here (and what it must never mean)

WS-E is the workstream that makes evolution behaviour executable. It is **not** a second runtime beside the Understanding Runtime, and it is **not** a mutation authority. The governing partition is already recorded: WS-B creates execution records, WS-C interpretation state, WS-D understanding outputs, **WS-E creates evolution behaviour**, WS-F exposes services (`AUTHORITY-ECOS-F-15-DG-10-RUNTIME-MAPPING.md` L29–47).

The ratified runtime invariant already contains WS-E's boundary:

> *The IES is accumulated. The Lens Chain interprets. Understanding generates. Governance decides. Lattice persists.* (DG-10 pack §16)

Evolution in this estate is a **candidate-producing, governance-decided, succession-executed** behaviour — never a compute-and-commit engine:

- "Understanding creates candidates. Governance decides. Lattice persists. Knowledge emerges." (DG-04 pack header, ratified governing interpretation)
- Re-evaluation never auto-executes; confidence deltas create Re-Evaluation Candidates only (D13 DP-3=B; MUT-5; DG-10 DP-R9).
- Signals drive review candidacy; the only lifecycle consequence of decay is review candidacy (ADR-0136 D1).
- Promotion is governed, never automatic, never confidence- or threshold-driven (DP-DA-C).

**Correction 1 — the processing chain.** The commission's chain omits the governance step that every ratified doctrine requires. RECOMMENDED canonical chain for WS-E:

```text
Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution
```

Behaviour is candidate emission plus governed consequence; evolution itself is a governance-executed succession, never a handler effect. A handler that could evolve knowledge directly would violate SR-5, INV-3, DP-3=B and ADR-0136 D1 simultaneously.

### 1.2 What WS-E operates over

The commission's operand list is correct and maps onto ratified record surfaces:

| Commission operand | Ratified surface |
|---|---|
| Events | FA-UNDERSTANDING-EVENT — immutable execution records, the replay source (DG-03; DG-10 D3.2) |
| Engrams | FA-ENGRAM + Engram Candidates (RS-14; governance-materialised Engrams only) |
| Candidates | Derived Assertion Candidates (RS-13), Engram Candidates, Re-Evaluation Candidates (DP-3=B), Maturity/Dissonance Transition Candidates (IA-08 AC9/AC10), FF-EVOLUTION-CANDIDATE |
| Knowledge | FA-ASSERTION, FA-RELATIONSHIP, promoted knowledge — mutated only by governance through succession, never in place (MUT-1..8; no-removal invariant) |

### 1.3 The processing model is already half-built

**Fact:** the Stimulus → Signal → Handler stage of the commission's model is already realised and accepted (WS-B-4 M-B4-3, RAT-B4-3-1..21 PASS, ratified):

- `lattice/internal/stimulus/envelope.go` — `SignalEnvelope` (immutable, IA-06 §4 canonical fields, categories aligned to IA-06 §5, replay sources Historical/Replay) and `SignalHandler` interface.
- `lattice/internal/stimulus/dispatch.go` — `Dispatcher` with bounded concurrency, serial/concurrent delivery, panic isolation, and a **closed outcome space** (`DispatchOutcome`: delivered / failed / Unrouted — nothing silently dropped).
- Binding statement (ADDENDUM-05 §2): *"Stimulus records observation. Understanding interprets observation. Governance evaluates consequences."*

**Fact:** the evolution half is dormant-but-contracted: `internal/evolution` assembles inputs and persists trigger records with `re_evaluation_executed: false` (ECOS-F:7:3 foundation-only); `internal/reeval` is a full RE-EVALUATE engine (F:9:4); FF-EVOLUTION/FF-MATURITY classes are contracted but generation-deferred (TA-01 exclusions); maturity machinery exists as assessment axes only (`internal/assessment` B-11).

**Therefore WS-E's realisation task is primarily inhabitation and binding, not construction:** register the first production handlers, bind the dormant evolution machinery to the live handler plane, and execute the evolution chain under governance — without minting new record classes, new governance surfaces, or new confidence authority (all three are prohibited by SIG-2, DP-DA-C/D13, and the runtime prohibitions D7).

---

## 2. Stimulus Architecture (ST-1 / ST-2 / ST-3)

### ST-1 — Stimulus

**Commission candidate definition:** "An observed occurrence capable of generating behavioural change."

**RECOMMENDED determination (corrected):** A Stimulus is **an immutable observation, admissible to a stimulus surface, capable of producing behavioural candidates — never direct change.**

The correction is doctrinally forced. The corpus holds two stimulus planes, ratified as separate and non-unifiable (SIG-1):

1. **IA-06 Observation Stimuli** — "A Stimulus Event is an immutable observation" (IA-06 §3.1); transient, never durable behavioural history by themselves (IA-06.13/.14); "Stimulus Events shall not directly modify" Assertions, Relationships, Engrams, Confidence, Trust, Maturity (IA-06 §11.3, AC14). Realised as the WS-B-4 Stimulus Surface (`internal/stimulus`, emitter-agnostic).
2. **ST-9 Trigger Stimuli** — the closed seven-class machinery plane (ST-9-1..7), typed identity SIF-9-1..6, fail-closed handling under SCR-9-2 (exactly one of: REVAL request / lifecycle record / both / typed failure), materialising as ECOS-LIFECYCLE records. In force and untouched (SIG-4).

"Capable of generating behavioural change" would collapse the ratified stimulus→candidate→governance chain and contradict IA-06 §11.3, SCR-9-2 and DP-3=B. The examples in the commission (§4: new evidence, contradiction, approval, promotion, relationship change, confidence shift, lifecycle change) are all valid **stimulus sources**; each reaches behaviour only as a candidate through a handler.

### ST-2 — Signal

**Commission candidate definition:** "A typed runtime interpretation of one or more Stimuli."

**RECOMMENDED determination (corrected):** A Signal is **the typed, immutable carriage of one or more stimulus observations onto the stimulus surface** — typed for routing and audit, never an interpretation, never a record class.

**Conflict Detected** (surfaced, not silently resolved):

```text
Confidence Impact: -10 (definition-level only; no evidence conflict)

Source A: Commission §4 ST-2 — "A typed runtime interpretation of one or more Stimuli."
Source B: WS-B-4 ADDENDUM-05 §2 binding statement — "Stimulus records observation.
          Understanding interprets observation. Governance evaluates consequences."
          (lattice/internal/stimulus/envelope.go L11–15) + IA-06 §9.1 advisory delivery +
          IA-05 §11.2 "Signals describe utilisation. Signals do not directly modify Knowledge."

Reason For Conflict: "Interpretation" is a ratified term of art reserved to the
Understanding Runtime (RS-3..RS-6) and IA-05 Understanding Signals are expressly
carriage-only (SIG-1/SIG-3; FA-UNDERSTANDING descriptive block). Calling a Signal a
"runtime interpretation" would (a) collide with the ratified Interpretation boundary,
(b) imply signals carry semantics rather than observations, and (c) blur the
carriage-only posture that SIG-3 confirmed and DP-UE-C implemented as pass-through
(lattice/internal/understandingevent/signals.go — lossless projection, uninterpreted).
Resolution Status: Unresolved — RECOMMENDED resolution adopted in D3: Signal = typed
observation carriage; "interpretation" remains an Understanding Runtime word.
```

The realised type structure supports exactly this: `SignalEnvelope` carries `SignalType` (routing label), `SignalCategory` (IA-06 §5 grouping), `Subjects[]`, `EventID` (lineage anchor ER-S2), `Source` (Historical/Replay), `Magnitude` (uninterpreted, IA-06 §4.4), `Context`/`Metadata`/`Provenance`, and attribution (DP-ID-E on Understanding emissions). Categories group types "without affecting event semantics (IA-06.4) and never act as registry classes (DP-UE-C)" (`envelope.go` L77–79).

### ST-3 — Handler

**Commission candidate definition:** "A behavioural consumer of Signals."

**RECOMMENDED determination (confirmed, with the ratified boundary made explicit):** A Handler is **an explicitly registered behavioural consumer of Signals that observes, consumes and reacts by producing governed outcomes — it never governs, promotes or mutates knowledge except through a separate governed process** (SR-5, ADDENDUM-05 §6; `envelope.go` L176–183).

Grounded properties already ratified and tested (M-B4-3): handlers are extensions not the surface (SRP-4/HM-1); interface-driven, replaceable, composable (HM-1); explicit registration (HM-3); zero-or-many handlers per type (HM-4); context/cancellation honoured (CXL-1..3); handler-level bounded retries (RET-1..4); no duplicate artefact creation on retry (RET-2). The surface is correct with zero handlers (RAT-B4-3-19) — **WS-E is the first inhabitant** (code inventory gap #3: no production handler is registered today; no dispatch-to-runtime bridge exists).

---

## 3. The Signal Family model (commission §5 and §15)

> Should Signal Family become the primary behavioural abstraction — Family → Signal Type → Handler Signature as the governing model — from which downstream event types and handler signatures are derived?

**RECOMMENDED determination: YES — as the routing, audit and derivation contract of the behavioural plane; NO as a register taxonomy.**

1. **Families already exist as the grouping mechanism.** IA-06 §5 category alignment is implemented (`CategoryUsage/Interpretation/Lifecycle/Review/Runtime`, `envelope.go` L77–86) and ADDENDUM-05 §8 already speaks of "the Runtime family". WS-E should formalise this into a reviewed **Signal Family Inventory** (D1) as the primary behavioural abstraction.
2. **Derivation direction is correct.** Family governs: (a) signal-type naming and routing labels, (b) handler signature class and required lineage, (c) replay projection semantics, (d) audit/telemetry classification, (e) the closed outcome space. Signal types and handler signatures are derived from, and must remain conformant to, their family — this is exactly the "governing model" the Authority asks about.
3. **Families must never become:** registry classes (SIG-2: no first-class SIGNAL record class in F:15; DP-UE-C: categories never act as registry classes), governance authorities, a ranking surface, or a tenth knowledge surface (ED-31 §7 anti-pattern boundary; ADR-0128 no-tenth-surface; ADR-0131 no analytics feedback into admissibility).
4. **The five-concept stratification is preserved, not unified** (SIG-1). The Family model governs the *behavioural plane* (stimulus surface carriage); IA-05 Understanding Signals, IA-06 observation stimuli, ST-9 machinery stimuli, reinforcement-as-evidence-vocabulary and deferred telemetry keep their ratified postures and feed the plane as emitters/carriers. D1 records the family↔stratum mapping explicitly.

**Divergence surfaced (not silently resolved):** the commission's minimum family list (Evidence, Knowledge, Relationship, Confidence, Lifecycle, Governance, Replay, Discovery) does not match the realised IA-06 §5 categories (Usage, Interpretation, Lifecycle, Review, Runtime). D1 produces the reconciled inventory — eight families, of which five align with the implemented categories and three (Review, Governance, Discovery) extend the realised set along ratified doctrine (ADR-0136 four-family set; ADR-0131 telemetry) — with an explicit mapping table. No realised code is invalidated; the two category constants already present (Review, Lifecycle) are joined by families that are observational extensions of the same envelope.

---

## 4. Maturity, evolution, decay, re-evaluation, discovery ownership (summary; full matrix in D5)

Every concern the commission §10 names is already owned by ratified doctrine. WS-E realises; it does not re-own:

| Concern | Owning doctrine | Driver classification |
|---|---|---|
| Engram Maturity | IA-08 (ACA-07 D-2 supersession: IA-07 supplies evidence only); transition only via Transition Candidates (IA-08 AC9/AC10) | Hybrid: signal-driven intake · handler-driven candidacy · governance-driven transition |
| Re-Evaluation | D13 DP-3=B; MUT-5; DG-10 DP-R9/SD-5; ST-9 SCR-9-2; `internal/reeval` | Hybrid: signal/threshold-driven trigger · handler-driven candidate · governance-driven execution |
| Knowledge Decay | ADR-0136 D1 (six-state lifecycle; signals → review candidacy only); ADR-0117 D10; ADR-0118 D7 (Synaptic-owned relationship decay, reversible) | Signal-driven observation · governance-driven consequence; no decay engine mutates anything |
| Confidence Evolution | WS-B-1-D1/D2/D3 (channels, thresholds T-1..T-5); DP-6=HYBRID; DP-7=B | Governance-channel-driven; signals nominate, thresholds create candidates, governance decides; no formula (corpus SILENT) |
| Interpretive Discovery | DG-09 chain (Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation); DP-V10; ADR-0131; DP-2=A (confidence never a discovery admission stage) | Governance-driven admission · signal-driven telemetry only |

**Architectural implication (load-bearing for D7):** there is no mutation-engine work in WS-E. Every evolution behaviour WS-E implements produces **candidates and governance inputs**. The "evolution" the Authority will observe at WS-E exit is governance executing succession — new Events, new Candidates, Transition Candidates, Confidence Candidates, lifecycle records — over immutable history.

---

## 5. What must replay (summary; full requirements in D6)

Every signal family and handler must answer: can it replay, can it audit, can it explain itself. The ratified baseline already forces the answer structure:

- **Signals replay** — envelopes project losslessly from the completed Event's signal carriage (`understandingevent/signals.go` SignalEnvelopes; ADDENDUM-05 §7 carriage preservation verbatim under `Metadata["carriage"]`); replay distinguishes Historical from Replay sources (`envelope.go` L70–75) and re-dispatch preserves generation order (RAT-B4-3-15).
- **Handlers replay** — handler-level idempotency (RET-2: retries never duplicate Events/Engrams/Assertions), bounded retries (RET-3), explicit outcomes (CONC-2: delivered/failed/Unrouted).
- **Behaviour is auditable** — every handler outcome is recorded (`DispatchOutcome`); SCR-9-2-class closed output sets; candidate lineage mandatory (DP-DA-F).
- **Behaviour is explainable** — the binding statement (record → interpret → evaluate) plus provenance fields give a per-signal explanation chain.
- **Rejections hold by construction** — no hidden state (bounded dispatcher, no unbounded queues/goroutines, SRP-3/CONC-1); no untracked mutation (SR-5; mutation only via governed processes); no non-replayable behaviour (envelope immutability RAT-B4-3-17; clone-per-handler delivery).

**Open runtime surface inherited by WS-E (code inventory gap #1):** RO-1..RO-5 replay outcome vocabulary is operational, but **no replay-execution surface assigns outcomes** — assignment currently exists only as test-level digest re-derivation. D6/D7 route replay execution as a Core WS-E deliverable (it is also an implementation-checklist acceptance item: "DG-10 replay outcomes implemented").

---

## 6. Acceptance criteria self-check (commission §14)

| Question | Answer (RECOMMENDED, unambiguous) | Anchor |
|---|---|---|
| What is a Stimulus? | An immutable observation, admissible to a stimulus surface, capable of producing behavioural candidates — never direct change. Two ratified planes: IA-06 observation stimuli (transient) and ST-9 trigger stimuli (machinery, closed seven classes). | §2 ST-1; WS-A-D3 D3.2/D3.3 |
| What is a Signal? | The typed, immutable carriage of one or more stimulus observations onto the stimulus surface — typed for routing/audit, never an interpretation, never a record class. | §2 ST-2; SIG-1..3; `envelope.go` |
| What is a Signal Family? | The primary behavioural abstraction of the stimulus surface: a routing/audit/derivation grouping of signal types that governs handler signatures, replay projection and audit classification — never a registry class or governance authority. | §3; D1 |
| What is a Handler? | An explicitly registered behavioural consumer of signals producing governed outcomes only (candidates, requests, records, telemetry) — never direct knowledge change. | §2 ST-3; SR-5; `dispatch.go` |
| How does behaviour evolve? | Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution. Handlers produce candidates under closed outcome rules; governance decides; Lattice persists via succession; history is never rewritten. | §1.1; DP-3=B; MUT-5; ADR-0136 D1 |
| What must replay? | Every emitted signal (lossless projection), every handler execution (idempotent, outcome-recorded), every produced candidate (mandatory lineage), and every evolution consequence (replayable from recorded inputs; RO-1..RO-5 classification). | §5; D6 |
| What belongs in WS-E? | Core: signal family catalogue, production handlers, evolution candidate machinery, re-evaluation integration, governance decision surfaces (promotion path), replay execution, confidence-aware retrieval (T-2), behaviour audit. Deferred/Future: stimulus persistence review (FC-R1), dissonance full realisation, discovery telemetry family, telemetry formality (F12-FC2). | D7, D8 |

---

## 7. Required-outcome classification and scope boundary (summary; full in D7)

For every proposed capability (commission §13): **Core WS-E** — signal family catalogue + handler contract formalisation; production handler set (maturity evidence, re-eval candidacy, governance observation, replay audit); evolution candidate machinery; re-evaluation end-to-end (SD-5); governance decision surface (RS-16 promotion path tooling); replay execution surface; confidence-aware retrieval (T-2). **Future WS-E** — dissonance machinery expansion; discovery telemetry family activation; stimulus persistence (post FC-R1 review). **WS-F Consumer** — behaviour outcomes surfaced through services/surfaces; withholding disclosures (C-4). **WS-S Consumer** — scenario corpus exercises behaviour; corpus changes only via COND-DS-C reviewable act; LS-1..LS-7 / G-1..G-10 untouched (A-5 entry criteria). **Future Concern** — memory telemetry formality (F12-FC2), synaptic derived-knowledge term reconciliation (DP-DA-F), C-2 confidence review pass, F5-FC1 memory reinforcement.

## 8. Conflicts and risks surfaced by this review

1. **ST-2 definition conflict** (commission "interpretation" vs ratified carriage-only posture) — §2, RECOMMENDED resolution recorded.
2. **Commission family list vs realised IA-06 §5 categories** — §3 and D1 mapping table; no silent resolution; the inventory is the reconciliation artefact.
3. **Registry/state discrepancy (R-4):** the programme registry row still shows "DG-06/DG-09/DG-10 OPEN (refresh 170 posture)" while the state domain (`active-tranche.md`) records all three CLOSED (2026-12-03) — state domain wins; a registry refresh is proposed, not performed here (R-2: rows are written only by state-changing acts).
4. **Open runtime surfaces WS-E inherits:** no replay-execution outcome assignment; no dispatch-to-runtime bridge (no signal enters RS-1 today); no handler registered in production; `Failed` Event lifecycle disclosed but uncommissioned (F-MB44-A). All four are scoped in D7/D8.
5. **Name-collision caution:** `RT-1..RT-9` in `lattice/internal/platform/` means Repository Truth (packaging provenance), unrelated to DG-07 lens execution contracts. WS-E records should cite lens contracts by stage (RS-5/RS-6) or milestone reference, not bare `RT-n`.

## 9. What this review does not do

- It does not close, open, authorise or commission anything — the Authority's disposition act does.
- It does not modify code, contracts, register, or any ratified record (read-only review; deliverables are candidates).
- It does not amend the registry (R-2 discipline).
- It does not reopen any closed gate; every determination consumed here is cited from its dispositioned pack.

*End of WS-E-SR review report.*
