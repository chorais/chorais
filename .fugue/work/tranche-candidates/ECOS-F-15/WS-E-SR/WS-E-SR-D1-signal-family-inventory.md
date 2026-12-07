# WS-E-SR-D1 — Signal Family Inventory

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §6 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: approved changes applied per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §9 (outcome-space and retention/replay declarations). Behavioural model adopted as WS-E architectural basis per §§10, 13. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §9); family model sits within the adopted WS-E architectural basis (§§10, 13)
- **Parent review:** `WS-E-SR-review-report.md` §3 (Family determination), §2 (ST-1/ST-2/ST-3)
- **Amendment sources:** AC-D3 §2 (outcome matrices, accepted); WS-E-RT-D2/D5 (retention & replay declarations, accepted substantially as submitted)
- **Evidence discipline:** every row cites ratified doctrine or realised code. Corpus-silent items are marked SILENT.

---

## 1. What a Signal Family is (RECOMMENDED determination)

A **Signal Family** is the primary behavioural abstraction of the stimulus surface: a routing, audit and derivation grouping of signal types that governs — and is derived from — ratified doctrine, such that:

1. signal-type naming and routing labels derive from their family;
2. handler signature class, required lineage and attribution derive from their family;
3. replay projection semantics derive from their family;
4. audit/telemetry classification derives from their family;
5. the closed outcome space of handler behaviour derives from their family;
6. the family's **Outcome Space Declaration** (Permitted/Required/Prohibited outcomes — AC-D3 §2, adopted) and its **Retention Class / Replay Guarantee declarations** (WS-E-RT-D2/D5, adopted) are governed family properties.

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

## 6. Outcome Space and Retention Declarations (ADDED per RETENTION-DISPOSITION-01 §9)

Per-family declarations of record, consolidated from AC-D3 §2 and WS-E-RT-D2 §2 / D5 §2 (all adopted). Outcome class (Observational/Operational/Candidate/Governed), Retention Class (RT-1..RT-4) and Replay Guarantee (NONE/SUMMARY/HISTORICAL/AUTHORITATIVE) are independent dimensions (RETENTION-DISPOSITION-01 §4).

| Family | Permitted outcomes | Required | Prohibited | Retention (default) | Replay Guarantee (floor) |
|---|---|---|---|---|---|
| F-1 Usage | Observational | Recording | Mutation; governance acts | RT-2 (materialised evidence RT-3) | SUMMARY |
| F-2 Interpretation | Observational · Candidate | Lossless carriage; DP-ID-E attribution | Signal-side interpretation; mutation | RT-2 (transient carriage) | HISTORICAL — by derivation |
| F-3 Lifecycle | SCR-9-2 closed set (Governed / Candidate / Operational) | Exactly-one resolution | Outside the closed set | RT-4 records · RT-3 failures | AUTHORITATIVE / HISTORICAL |
| F-4 Review | Candidate (contract) · Observational | Candidacy or recorded de-duplication | Handler governance; decay mutation; unrecorded termination | RT-4 candidates · RT-2 observations | AUTHORITATIVE |
| F-5 Runtime | Observational · Operational | Recording; closed space | Candidacy; knowledge-plane effects | RT-1 transient · RT-3 ledger | NONE / HISTORICAL (ledger, failures, dead-letter) |
| F-6 Governance | Observational · Governed | Recording with act reference | Self-candidacy; ranking; mutation | RT-2 telemetry · RT-4 records | SUMMARY / AUTHORITATIVE |
| F-7 Discovery | Observational only | Recording (when activated) | Candidacy; admissibility feedback | RT-2 | SUMMARY |
| F-8 Replay | Observational · Operational | Source discipline; order preservation | Candidacy; knowledge-plane mutation | RT-1 requests · RT-3 outcomes/audit | HISTORICAL |

**RT-4 clarification (RETENTION-DISPOSITION-01 §7):** RT-4 is a stronger form of RT-3 — every RT-4 artefact satisfies all RT-3 guarantees, not vice versa. Where ambiguity exists, Governance Records, Candidates and Governed Outcomes are always classified RT-4. This resolves the overlap flagged in WS-E-RT-D5 §6.

## 7. Prohibitions binding all families

- Families never create a SIGNAL record class (SIG-2) and never act as registry classes (DP-UE-C).
- Families never rank, score, or feed analytics into admissibility (ADR-0131; ED-31 §7).
- Families never unify the five ratified strata (SIG-1).
- No family introduces a tenth knowledge surface (ADR-0128).
- Family extension or renaming requires a reviewable act; this inventory is a candidate, not a registry.

## 8. Acceptance contribution

Satisfies commission §6 ("minimum review families … and any others identified") and feeds D2 (flows), D3 (types per family), D4 (handler signatures per family), D6 (replay/audit per family).

*End of WS-E-SR-D1.*
