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
