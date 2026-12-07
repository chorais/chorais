# WS-E-SR-D6 — Replay & Audit Requirements

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §11 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: retention/replay guarantee requirements (RT-1..RT-4, RL-1, RL-2) added per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §9. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §9): §4 derivation verification; §7 retention/replay requirements added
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

**AMENDED (WS-E-RT-D5 §5, adopted):** the surface must also verify **derivation-based replay** — envelopes re-derived from the Event's verbatim carriage (DP-UE-C; ADDENDUM-05 §7) confirm that HISTORICAL-by-derivation guarantees hold without transient storage.

## 5. Rejections (commission §11 — architecture-level)

The review **rejects** any behavioural architecture requiring:

1. **Hidden state** — prohibited by SRP-3/CONC-1 (bounded dispatcher, no unbounded queues/goroutines) and HR-1 (unrecorded handler state does not exist).
2. **Untracked mutation** — prohibited by SR-5, IA-06 §11.3, IA-05 §11.2, MUT-1..8 (mutation only via governed succession over immutable history).
3. **Non-replayable behaviour** — prohibited by envelope immutability (RAT-B4-3-17), lossless projection (DP-UE-C), carriage preservation (ADDENDUM-05 §7), and G-R1..G-R12.

Any WS-E implementation proposal that requires any of the three is invalid without further review — this is a structural rejection, not a scoring judgement.

## 7. Retention & Replay Guarantee Requirements (ADDED per RETENTION-DISPOSITION-01 §9)

The replay/audit/explain posture of §2 now operates within the adopted retention architecture (independent dimensions: Outcome Class, Retention Class RT-1..RT-4, Replay Guarantee NONE/SUMMARY/HISTORICAL/AUTHORITATIVE):

- **RR-1 — Recording ≠ persisted.** Recording = resolved + classified + observable (RETENTION-DISPOSITION-01 §4); Retention Policy independently decides what survives. No silent outcome (HR-1) is unaffected.
- **RR-2 — RL-1 Durable Witness (ADOPTED §5):** every durable artefact referencing transient signalling input embeds Signal Identity, Event Identity, Subject References and Source References (where applicable). Lineage never depends on preservation of transient signal instances.
- **RR-3 — RL-2 Replay Floor (ADOPTED §6):** Deployment Policy may exceed but never undershoot a family's declared Replay Guarantee; undershoot is a **Conformance Failure**, not a Deployment Choice.
- **RR-4 — RT-4 superset (ADOPTED §7):** every RT-4 artefact satisfies all RT-3 guarantees; Governance Records, Candidates and Governed Outcomes are always RT-4 where ambiguity exists.
- **RR-5 — Family declarations binding:** the per-family Retention Class and Replay Guarantee declarations (WS-E-SR-D1 §6; WS-E-RT-D2 §2) are the floors against which handler registration (WS-E-1) and the replay-execution surface (WS-E-6) are conformance-checked.
- **RR-6 — Derivation satisfies guarantees:** where content is deterministically derivable from durable records (F-2 case), transient storage is fully HISTORICAL-compliant — verified at WS-E-6.

## 8. Acceptance contribution

Satisfies commission §11 (replay/audit/explain per family and handler; the three rejections) and the RETENTION-DISPOSITION-01 §9 amendment; feeds D7 (replay execution and retention conformance as Core WS-E) and D8 (WS-E-6 milestone).

*End of WS-E-SR-D6.*
