# AC-D5 — Revised WS-E Behaviour Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §§7–8 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** AC-D1 (falsification), AC-D2 (assessment), AC-D3 (family outcome matrices), AC-D4 (handler outcome matrix); WS-E-SR-D1/D2/D4/D6

---

## 1. The revised model

```text
UNIVERSAL LAW (all behaviour):

    Stimulus → Signal → Handler → Outcome
                                   (recorded, classified, closed)

SPECIALISED BRANCH (knowledge-plane evolution only, family-permitted):

    ... → Outcome: Candidate → Governance → Evolution
```

**The universal chain is `Stimulus → Signal → Handler → Outcome`.**
**The evolution chain `Candidate → Governance → Evolution` is a specialised, doctrine-granted branch** — required for the Review family, optional where families permit candidacy, invalid for Runtime, Discovery and Replay (AC-D2 §3).

## 2. The outcome classification (adopted for BR-D2)

Four classes, two cross-cutting invariants. The commission's proposed taxonomy (BR §4) is adopted with sharpened definitions; no fifth class is added.

| Class | Definition | Knowledge plane | Governance relation | Examples (AC-D1 rows) |
|---|---|---|---|---|
| **Observational** | Recorded observation of the system for humans and downstream consumers; no effect on any durable behaviour | Inert | Governed by **rule** (closed sets, ADR-0131 posture) | Tracing, metrics, telemetry, replay monitoring, audit records, diagnostics (CX-1..CX-6, CX-9, CX-12..CX-14) |
| **Operational** | Bounded self-executed act keeping the behavioural machinery healthy, under pre-ratified closed rules | Inert | Governed by **rule** (RET-1..4; SCR-9-2 typed failures; `DispatchOutcome`) | Handler failure recovery, dead-letter processing, alerts, replay orchestration, runtime threshold response (CX-7, CX-8, CX-10, CX-15) |
| **Candidate** | A proposition placed into governance intake, with mandatory lineage, awaiting decision | Loads the knowledge plane | **Requires governance by decision** — every candidate must be disposed | Re-Evaluation Candidates, Dissonance/Transition Candidates, Review Candidates, SCR-9-2 REVAL requests (CX-16) |
| **Governed** | A durable record of an executed governance act, or a record materialised under a doctrine-mandated closed rule | Reflects the knowledge plane | **Is** governance (already decided) or doctrine-mandated | ECOS-LIFECYCLE records, `ENGRAM_PROMOTED_OBSERVED` lifecycle records (CX-14) |

**Invariants (apply to every class):**

- **Recording (R):** every outcome is recorded — unrecorded termination is a conformance failure (HR-1; `DispatchOutcome`; SRP-3).
- **Closure (C):** every family's outcome space is closed and matrixed (AC-D3 §2); conformance is checked at handler registration.

**Why not a fifth class ("Failure")?** Typed failures are bounded operational acts with pre-ratified shape (RET-1..4; SCR-9-2 typed-failure pattern). Separating them would fragment audit and imply failures escape classification — exactly the hidden-state posture the corpus forbids. A failure is an Operational (or, where SCR-9-2 mandates, Governed-record) outcome that happens to report a fault. The failed/Unrouted outcomes are already first-class members of the realised `DispatchOutcome` space.

**Why not "Governed" merged into "Candidate"?** The distinction is temporal and authoritative: a Candidate **awaits** a decision; a Governed outcome **records** a decision already taken (or a rule-mandated materialisation). Merging them would make telemetry of executed acts look like open petitions — a category error with real audit consequences.

## 3. Relationship to the ratified corpus — nothing is broken

- **The binding statement survives verbatim:** *"Stimulus records observation. Understanding interprets observation. Governance evaluates consequences."* (ADDENDUM-05 §2). The revised model adds the previously unstated completion: **and not every observation requires evaluated consequences.** Governance evaluates the consequences that doctrine routes to it.
- **IA-06 §11.3 / IA-05 §11.2** (no direct modification) were the corpus's real universal invariants all along — they are plane invariants, not chain invariants. The revised model promotes them to exactly that role.
- **SCR-9-2, `DispatchOutcome`, RET-1..4, DP-UE-C, ADR-0131** all already behave as the revised model prescribes; no realised code or ratified clause contradicts it. The challenge corrects our recommendation, not the estate.

## 4. What the revised model preserves from WS-E-SR

| Preserved | Because |
|---|---|
| Canonical evolution chain for the knowledge plane | It is the *specialised branch*, intact: Candidate → Governance → Evolution |
| Signal Family as primary behavioural abstraction (D1) | Gains a dimension: families now govern outcome spaces too (AC-D3 §1) |
| Handler classes and production set (D4) | Output contracts amended, structure unchanged (AC-D4) |
| Replay/audit/explain requirements (D6) | Strengthened — terminal outcomes are now explicitly recorded and classified |
| All prohibitions (D2 §3, D7 §3) | Reaffirmed; some sharpened (F-5/F-7/F-8 candidacy prohibitions) |

## 5. Acceptance contribution

Satisfies commission §§7–8 (Revised Model; §8 verdict: **specialised + broader model required** — defensible, see AC-D2 §5). Feeds AC-D6 (scope impact) and the BR pack (BR-D1..D5), which is dispositioned by this pack's conclusions.

*End of AC-D5.*
