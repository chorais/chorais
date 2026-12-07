# BR-D1 — Current Model Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) §§1–2 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: this pack is dispositioned by the conclusions of AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (AC-D1..D6, same tranche-candidates tree) per the commissioned run order. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Subject under assessment:** the WS-E-SR recommended chain `Stimulus → Signal → Handler → Candidate → Governance → Evolution`

---

## 1. The challenge is upheld

The Authority's challenge (§2) is **correct**: the SR chain over-generalised the evolution pathway. The Assumption Challenge falsified universality from the model's own sources (AC-D1 §1):

1. WS-E-SR-D2's own row BF-9 terminates with no candidate, governance or evolution;
2. the realised dispatcher's `DispatchOutcome` space (delivered / failed / Unrouted) contains non-governed outcomes by design;
3. SCR-9-2's closed set permits record-only and typed-failure resolutions;
4. HR-3 as drafted already admitted records and telemetry as outputs.

Three of eight signal families make the evolution chain **Invalid** (Runtime, Discovery, Replay); one makes it **Required** (Review); the rest **Optional** (AC-D2 §3).

## 2. What the assessment finds in the current model

| Component | Verdict | Detail |
|---|---|---|
| `Stimulus → Signal → Handler` | **Sound — universal** | Ratified and realised (IA-06; `internal/stimulus`; M-B4-3). No challenge evidence touches it. |
| `Handler → Candidate` | **Not universal — family-bounded** | Candidacy is doctrine-granted to specific families (F-4 Required; F-2/F-3 conditional) and prohibited in three (AC-D3 §2). |
| `Candidate → Governance` | **Sound — branch-local** | Within the branch, intact and strengthened: candidacy is now the exception, so every candidate reaching governance is doctrine-justified. |
| `Governance → Evolution` | **Sound — branch-local** | Succession-only evolution (MUT-1..8; DG-10 §16) untouched by the challenge. |
| Chain as a whole, claimed universal | **Falsified** | AC-D2 §5: "specialised and a broader model required" — defensible; universality indefensible. |

## 3. The behaviours the current model cannot host (commission §2 list)

Tracing, alerting, metrics, telemetry, replay monitoring, security watches, runtime diagnostics — all evaluated in AC-D1 §2 (CX-1..CX-15). All terminate lawfully as Observational or Operational outcomes; **security watches** are corpus SILENT (no ratified surface — Future Concern, AC-D6 §3.4). None requires candidacy; none may be forced through governance intake without doctrinal violation (F-5/F-7/F-8 candidacy prohibitions are independently grounded — AC-D3 §3.3).

## 4. Root cause of the over-generalisation

Not architectural error — **jurisdictional drift in drafting**: the SR chain was derived for evolution behaviour and then stated as governing all flows (D2 preamble) and all handler outputs (HR-3 "governed outcomes"). The estate itself never supported the universal claim. The correction is terminological and scoping, not structural (AC-D6 §1: "the architecture survives; the universality claim does not").

## 5. Assessment conclusion

The current model is **half right and precisely wrong where it overreaches**: correct as the law of the knowledge-evolution branch; incorrect as the law of behaviour. BR-D5 states the corrected canonical chain.

*End of BR-D1.*
# BR-D2 — Behavioural Outcome Classification

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) §4 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions (AC-D5 §2 is the classification of record). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Determination

The commission's proposed four-class taxonomy — **Observational / Operational / Candidate / Governed** — is **adopted as the behavioural outcome classification**, with sharpened definitions and two cross-cutting invariants (per AC-D5 §2, which is the classification of record; this pack ratifies its fitness for the BR question).

**Alternative classifications considered and rejected:**

| Alternative | Why rejected |
|---|---|
| Adding a fifth "Failure" class | Typed failures are bounded, pre-ratified Operational/Governed-record outcomes (RET-1..4; SCR-9-2); a separate class would fragment audit and imply failures escape classification. The realised `DispatchOutcome` already treats failure as first-class within its closed space. |
| Two-class split (governed vs ungoverned) | Collapses the decisive distinction *within* ungoverned outcomes between inert observation (Observational) and bounded self-execution (Operational) — the distinction that lets replay stay side-effect-free while health machinery acts. |
| Outcome classes per handler instead of per family | Families are the doctrine-anchored unit; per-handler classes would multiply bespoke spaces and break the family→type→handler derivation chain (AC-D3 §1). |
| "Recorded" as a fifth class | Recording is not an outcome kind — it is an **invariant over all outcomes**. Classifying it as a kind would license unrecorded members of the other four classes. |

## 2. The classification (of record — AC-D5 §2)

| Class | One-line definition | Governance relation | Plane effect |
|---|---|---|---|
| **Observational** | Recorded observation; no effect on durable behaviour | Governed by rule | Inert |
| **Operational** | Bounded self-executed act under pre-ratified closed rules | Governed by rule | Inert |
| **Candidate** | Proposition placed in governance intake with mandatory lineage | **Requires governance by decision** | Loads the knowledge plane |
| **Governed** | Record of an executed governance act, or doctrine-mandated materialisation | Is governance (decided) | Reflects the knowledge plane |

**Invariants:** **Recording (R)** — every outcome recorded, no silent termination (HR-1; `DispatchOutcome`; SRP-3). **Closure (C)** — each family's outcome space is closed and matrixed (AC-D3 §2), checked at handler registration.

## 3. The governance split this classification encodes

The taxonomy encodes the challenge's key discovery (AC-D2 BR-2) as a design rule:

- **Governance-by-rule** — Observational and Operational outcomes are constrained *in advance* by closed ratified sets; no decision is taken at outcome time.
- **Governance-by-decision** — Candidate outcomes and Governed records involve the governance plane: prospectively (awaiting decision) or retrospectively (recording one).

This split is what makes the broader model **minimal** (Authority §9 intent): only outcomes that doctrine routes to the decision plane reach it.

## 4. Acceptance contribution

Satisfies commission §4 (Outcome Classification Review) and anchors BR-D3/D4 (necessity analyses) and BR-D5 (canonical chain).

*End of BR-D2.*
# BR-D3 — Candidate Necessity Analysis

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) — BR-1 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions (AC-D1, AC-D2 BR-1, AC-D3). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Answer to BR-1 (Must every signal produce a Candidate?)

**No — definitively.** Candidacy is necessary for exactly one purpose: placing a **knowledge-plane proposition** before governance. It is neither necessary nor lawful for outcomes that never load the knowledge plane.

## 2. When candidacy is necessary

A Candidate outcome is necessary iff all three hold:

1. **Knowledge-plane relevance** — the outcome proposes a change to, or evaluation of, durable knowledge (Assertions, Relationships, Engrams, Confidence, Trust, Maturity);
2. **Family permission** — the signal's family permits candidacy (AC-D3 §2);
3. **No closed rule already decides it** — where a ratified closed set resolves the matter without a decision (SCR-9-2 record-only resolutions), candidacy is not merely unnecessary but outside the permitted set.

## 3. When candidacy is prohibited (not merely unnecessary)

| Family | Prohibition | Independent ground |
|---|---|---|
| F-5 Runtime | No candidacy | Category error — runtime concerns escalate by new stimulus |
| F-7 Discovery | No candidacy | Admissibility purity — DP-2=A; ADR-0131 |
| F-8 Replay | No candidacy | Side-effect-freedom — G-R1..G-R12; ADDENDUM-05 §7 |

Three independent doctrinal grounds for the same prohibition mark it as architectural (AC-D3 §3.3).

## 4. Volume reality check

By count of reviewed flows and counterexamples (AC-D1, AC-D2), the large majority of behavioural outcomes by volume are Observational or Operational. Candidacy is the minority pathway — the one that matters most for the estate's purpose ("Understanding creates candidates. Governance decides. Lattice persists. Knowledge emerges.", DG-04 header), which is precisely why it must stay scarce, doctrine-granted, and family-bounded rather than universal.

## 5. Consequence for WS-E

- **Review family (F-4)** is the one family where candidacy is *required* per signal (recorded de-duplication aside) — this is WS-E's evolution engine core and it is unchanged.
- Candidate **machinery** remains Core WS-E (AC-D6 §3); what changes is that candidacy is recognised as the specialised branch, not the default expectation of every handler.

*End of BR-D3.*
# BR-D4 — Governance Necessity Analysis

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) — BR-2/BR-3 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions (AC-D2 BR-2/BR-3, AC-D3, AC-D5). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Answers

- **BR-2 (Must every signal reach Governance?):** **No.** Governance intake is reached only by Candidate outcomes and doctrine-mandated requests (e.g. SCR-9-2 REVAL). Observational and Operational outcomes are constrained *in advance* by closed ratified rules — governance-by-rule, not governance-by-decision (BR-D2 §3).
- **BR-3 (Must every signal cause Evolution?):** **No.** Evolution — governance-executed succession over immutable history — occurs only downstream of a governance decision. Most behavioural outcomes cause none (AC-D2 §2).

## 2. What requires governance (by decision)

| Requirement | Grounding |
|---|---|
| Any change to durable knowledge: Assertions, Relationships, Engrams, Confidence, Trust, Maturity | IA-06 §11.3; IA-05 §11.2; MUT-1..8 |
| Disposition of every Candidate (accept, reject, defer — but never ignore) | DP-3=B; DP-DA-F; DP-R9 |
| Promotion, lifecycle transitions, ratification acts | DP-DA-C; ADR-0136 D1 |
| Re-evaluation execution | DP-3=B; MUT-5; SD-5 |

## 3. What does NOT require governance (governed by rule, recorded)

| Category | Why rule-governed suffices | Grounding |
|---|---|---|
| Traces, metrics, telemetry, diagnostics | Pre-ratified posture: no admissibility feedback, bounded, recorded | ADR-0131; SRP-3; IA-06.13 |
| Audit records and replay outcomes | Recording is an obligation, not a decision | DP-DA-F; DG-10 RO-1..RO-5 |
| Retries, typed failures, dead-letter handling | Closed outcome space with pre-ratified shape | RET-1..4; SCR-9-2; `DispatchOutcome` |
| Alerts and health responses | Bounded operational acts; escalation by new stimulus if reviewable | CX-10/CX-15; AC-D3 F-5 row |
| Lifecycle **records of already-executed** acts | The decision happened upstream; the record reflects it | SCR-9-2; DP-DA-C |

## 4. The invariant that makes rule-governance safe

Rule-governed outcomes are safe without decisions **because their outcome space is closed and pre-ratified**. The safety property is not "a human/authority looked at it" but "nothing outside a ratified set can result". This is the same property that makes SCR-9-2 and `DispatchOutcome` trustworthy. Wherever a closed set cannot be stated, the outcome must route to the decision plane instead — that is the boundary rule:

> **If the outcome space can be closed by ratified doctrine, govern by rule. If it cannot be closed, it is a Candidate and governance-by-decision is required.**

## 5. Consequence for WS-E

- Governance intake remains exactly as scoped: candidate disposition surfaces (RS-16 decision-path tooling) are Core WS-E, sized for the *candidate* branch — not for the behavioural plane at large.
- The governance plane is **relieved**, not expanded: forced candidacy of operational/observational outcomes would have flooded intake with non-decisions. The revised model keeps governance decision-juice for knowledge-plane propositions — the minimal posture the Authority's §9 intent prefers.

*End of BR-D4.*
# BR-D5 — Recommended Canonical Behaviour Chain

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) §5 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions; consolidates AC-D5 (model of record) for the BR deliverable set. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Recommended canonical chain (consolidates AC-D5 §1 and BR-D2/D3/D4)

```text
UNIVERSAL (all behaviour):

    Stimulus → Signal → Handler → Outcome
                                   (recorded, classified, closed)

SPECIALISED BRANCH (knowledge-plane evolution, family-permitted):

    ... → Outcome: Candidate → Governance → Evolution
```

**Outcome classification:** Observational · Operational · Candidate · Governed — with the **Recording** invariant (never silent) and **Closure** invariant (family-matrixed spaces, AC-D3 §2).

**Family chain determinations:** Required — F-4 Review only. Optional — F-1, F-2, F-3, F-6. Invalid — F-5, F-7, F-8 (AC-D2 §3).

## 2. Why this chain and not the SR chain

| Criterion (Authority §9 preference) | SR chain (universal) | This chain |
|---|---|---|
| **Replayable** | Terminal outcomes unclassified — replay scope ambiguous | Every outcome recorded *and* classified; replay covers all four classes (RA-1..RA-8 as amended) |
| **Auditable** | "Governed outcomes" wording blurred rule vs decision governance | Explicit governance-by-rule vs governance-by-decision split (BR-D2 §3) |
| **Minimal** | Forced candidacy of all signals; governance intake flooded with non-decisions | Candidacy only where doctrine grants it; governance decides only knowledge-plane propositions |
| **Correct** | Invalid for 3 of 8 families; contradicted by its own sources | Matches the realised estate (`DispatchOutcome`, SCR-9-2, DP-UE-C, ADR-0131) with zero doctrinal breakage |
| **Merely consistent** | Internally consistent but architecturally false at plane scale | Favours architectural truth over preservation of prior structure — per the Authority's stated intent |

## 3. What the SR chain becomes under this model

`Candidate → Governance → Evolution` is retained **verbatim, intact, and strengthened** as the specialised branch: the contract of the Review family, the optional path where families permit candidacy, and prohibited where knowledge-plane inertness is doctrinally mandated. Nothing about evolution behaviour changes; what changes is that the estate stops pretending every signal is an evolution petition.

## 4. Binding consequences for WS-E (per AC-D6)

1. D1 gains the outcome-space derivation dimension; D2/D3/D4 amendments per the AC-D6 §2 register; `DEAD-LETTER` handler added to the production set.
2. WS-E-1 conformance check verifies: handler outcome class ∈ family's Permitted set; Required outcomes resolvable; Prohibited outcomes unreachable.
3. Escalation across families is by new Stimulus/Signal only (HR-8) — chains stay acyclic and lineage-complete.
4. Boundary rule for any future behaviour: *closeable by ratified doctrine → govern by rule; not closeable → Candidate → governance-by-decision* (BR-D4 §4).

## 5. Commission §6 acceptance answers

- **What outcomes exist?** Four classes: Observational, Operational, Candidate, Governed — all recorded, all inside closed family spaces.
- **Which outcomes require governance?** Candidate (by decision, always) and Governed (by having been decided or doctrine-mandated).
- **Which outcomes do not?** Observational and Operational — governed by pre-ratified closed rules, recorded, knowledge-plane inert.

Answered without ambiguity. **Recommended determination: the evolution chain is Specialised; the universal chain is Stimulus → Signal → Handler → Recorded Outcome.**

*End of BR-D5.*
