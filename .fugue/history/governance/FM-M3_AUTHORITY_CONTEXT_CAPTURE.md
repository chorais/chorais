# Methodology Candidate Record — FM-M3 Authority Context Capture

```text
DRAFT ONLY — NOT ISSUED

Status:   Draft methodology candidate recorded for trial carriage and
          future consideration after live operational validation.

Issued:   NO
Ratified: NO
Binding:  NO

No governance status change occurs from this document.
```

**Record ID:** FM-M3 (Authority Context Capture)
**Series:** Fugue Model methodology amendments (FM-M series)
**Recorded:** 2026-10-19
**Authority source:** figurativelycthulhu (Tech Lead). Consumption instruction, verbatim, 2026-10-19:

> "Before moving to ECOS-C I will need to add a new Fugue Methdology Candidate proposal, so ask for that at the end of this turn so it can be consumed and acknowledged"

followed by the candidate supplied verbatim and recorded in §1–§6 below.

**Placement:** `.fugue/history/governance/` — **sister record** to `FM-M1_M2_RATIFICATION_DIRECTIVE.md`, created under the authority instruction of 2026-10-19 ("create a sister file … so that we can record evidence as a second persistent file without amending the initial draft ratification directive"). The initial draft ratification directive remains **unamended**; FM-M3 is recorded here as a separate persistent file.

**Discoverability:** catalogued as row **B18** of the ECOS entry debt register (`.fugue/history/ECOS-ecosystem-expansion/programme-debt-register.md` §B), routed to the **combined FM-M1/FM-M2/FM-M3 review** after ECOS-B closure (§9).

**Standing of this record:** this record holds the Authority's FM-M3 candidate verbatim and records its trial carriage into the Fugue skill set (§8). It issues nothing, ratifies nothing, and changes no governance semantics. FM-M3 uses the same recording posture applied to FM-M1 and FM-M2 (§7). Revisit trigger: the post-ECOS-B combined FM-M1/FM-M2/FM-M3 review.

---

## 1. Context and Rationale

ECOS-A and ECOS-B both demonstrated situations where:

- The records were correct.
- The evidence was correct.
- The interpretation frame was incomplete.

Examples:

- **ECOS-A** — Apparent duplication ≠ authority conflict.
- **ECOS-B** — Multiple paths ≠ multiple pipelines.

The authority subsequently introduced additional conceptual framing that materially improved interpretation but was not present in the formal artefacts. Examples include:

- **Single Resolution**
- Composition over hierarchy
- Future architectural direction
- Long-running programme intent

FM-M3 exists to surface that context **before investigation begins**.

**Objective.** Improve tranche-opening interpretation by capturing strategic, architectural, and conceptual context that may exist in authority thinking but may not yet be represented in:

- Charters
- DECOR
- ADRs
- Closure Records
- Reconciliation Reports
- Successor Charters
- Programme Documentation

The amendment **does not alter evidence collection**. The amendment **supplements evidence interpretation**.

---

## 2. Amendment — New Tranche-Open Step

Immediately after the formal tranche-opening interview and **before DECOR generation**, Fugue shall perform:

**Authority Context Review**

Step placement in `fugue-tranche-open`: new **Phase 3A**, between the Phase 3 opening interview and Phase 4 (authoritative active-tranche state) — therefore before DECOR generation (Phase 5), as the candidate requires.

---

## 3. Question Template

```text
Authority Context Review

In plain language:

Based on the tranche charter,
opening interview,
known evidence,
and opening mandate,

my current understanding is that
this tranche exists to achieve:

<plain-language summary generated
from opening materials>

Before I continue:

Is there anything about this domain,
its future direction,
its architecture,
its strategic objective,
its intended end state,
or the way you think about the problem
that is not currently visible in the
records and that I should take into
account during this tranche?

Examples:

- future architectural direction
- composition models
- strategic design principles
- known anti-patterns
- expected programme evolution
- conceptual distinctions
- assumptions that should not be made

This is not an authority decision.

This is context capture intended to
improve interpretation of evidence.
```

---

## 4. Recording Rules

Responses shall be recorded under:

- **Authority Context**, or
- **Opening Context Notes**

inside tranche-opening records.

Captured context:

- Does not create scope
- Does not create work units
- Does not alter authority
- Does not alter evidence
- Does not amend DECOR
- Does not modify charter obligations

unless later converted into:

- Authority Ruling
- DECOR Statement
- ADR
- Governance Record
- Other authoritative artefact

through normal governance processes.

---

## 5. Example Derived From ECOS-B

The following is an example of context that FM-M3 exists to capture (verbatim):

> Future ECOS architecture should not
> be evaluated solely through the lens
> of single chains.
>
> Multiple producer paths,
> multiple consumer paths,
> and multiple composition layers
> do not violate O2 provided they
> resolve through the same
> authoritative semantic, lowering,
> and execution authorities.
>
> This observation does not alter the ECOS-B findings and does not
> change BQ-1.
>
> It is recorded as an interpretive consideration for future ECOS
> tranches and programme-level architecture evolution.

Cross-reference: `.fugue/history/ECOS-ecosystem-expansion/SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md` — the persistent record of this observation, which in ECOS-B was captured only after ECOS-B:5 reported. FM-M3 exists so that framing of this kind is captured **at opening**, before investigation begins.

---

## 6. Governance Position

FM-M3 is:

- **Methodology Amendment**
- Type: Interpretation Support
- Governance Impact: None
- Authority Impact: None
- Evidence Impact: None
- Compatibility: Fully Backwards Compatible

It improves:

- Tranche interpretation
- Architectural context awareness
- Authority intent visibility
- Investigation quality

without changing:

- Authority model
- Evidence hierarchy
- Ratification process
- Closure process
- Work-unit process

---

## 7. Trial Carriage and Version Alignment Deferral

Record FM-M3 using the same posture currently applied to FM-M1 and FM-M2:

| Posture element | State |
|---|---|
| Implementation | Implemented Candidate — carried into the Fugue skill set (§8) |
| Ratification | Not Ratified |
| Operational status | Trial Status |
| Version alignment | Deferred |
| Review | Post-ECOS-B Review Required — until the combined FM-M1/FM-M2/FM-M3 review is conducted |

- **First live application:** the next tranche opening (ECOS-C candidate). FM-M3 is a tranche-**open** mechanism; its trial evidence therefore begins accruing at the next opening, not retroactively.
- **ECOS-B unaffected:** fully backwards compatible. ECOS-B opened before FM-M3 was recorded and carries **no FM-M3 trial obligation** — recorded in the ECOS-B DECOR routed row (debt register §B17 + §B18).
- **Version alignment deferral** follows the FM-M1/M2 precedent: no version bumps or header alignments occur before ratification. Header `Version:` lines remain untouched (see §8 note).

---

## 8. Implementation Evidence (recorded, not ratified)

The skill-set implementations recorded by this candidate were applied 2026-10-19. This table records what exists; it ratifies nothing and defers all version alignment to §7.

| Artefact | FM-M3 coverage | Recorded state |
|---|---|---|
| `.agents/skills/fugue-tranche-open/SKILL.md` | Phase 3A — Authority Context Review (step placement after the opening interview, before DECOR generation; question template §3; recording rules §4; governance position); optional `Authority Context (FM-M3 — informational)` section in the `active-tranche.md` template; validation-checklist item; completion criterion 7; success-definition note | v1.5 (changelog: "Authority Context Capture (FM-M3)") |
| `.agents/skills/fugue-governance/SKILL.md` | §2 Authority Context Capture subsection — governance position and recording rules binding all Fugue skills | v1.4 (changelog: "Authority Context Capture (FM-M3)") |

Notes:

- No other skills touched: FM-M3 has no work-unit semantics (`work-model.md` unaffected), no close-phase semantics (`fugue-tranche-closure` and `closure-output-contract.md` unaffected), and no closure/ratification criteria effects.
- Header `Version:` lines remain untouched per §7 (the `fugue-governance/SKILL.md` header still reads `Version: 1.0` while its changelog reaches v1.4 — mismatch deliberate, deferral recorded in `FM-M1_M2_RATIFICATION_DIRECTIVE.md` §7 and extended here to FM-M3).
- FM-M1/FM-M2 carriage evidence remains recorded in `FM-M1_M2_RATIFICATION_DIRECTIVE.md` §8; this table records FM-M3 carriage only.

---

## 9. Combined Post-ECOS-B Review (FM-M1 / FM-M2 / FM-M3)

This record **extends** — not amends — the review trigger in `FM-M1_M2_RATIFICATION_DIRECTIVE.md` §5. The post-ECOS-B methodology review is combined:

- **FM-M1** (Executive Summary Layer) — open-summary evidence already accruing: `FM-M1_M2_TRIAL_EVIDENCE.md` (Entry 1 — B-R6 usefulness ruling, including the "What This Means In Practice" improvement observation).
- **FM-M2** (Canonical Work Item Identifiers) — ECOS-B:1–6 executed under `ECOS-B:<id>` identifiers.
- **FM-M3** (Authority Context Capture) — first live trial at the next tranche opening.

FM-M3 review questions (parallel to the FM-M1/FM-M2 questions in the directive §5):

1. Did the Authority Context Review surface context that materially improved interpretation?
2. Did it create governance ambiguity (context later mistaken for scope or authority)?
3. Is the step placement (after interview, before DECOR) correct in practice?
4. Are amendments required?
5. Should FM-M3 be withdrawn or ratified unchanged?

All dispositions remain with the Authority. Nothing in this record predetermines the review outcome.

---

## 10. End Status

**Draft only. Held in reserve. Not issued. Not binding.**

Revisit trigger: the post-ECOS-B **combined FM-M1/FM-M2/FM-M3 review** — at which point Authority revisits this record together with `FM-M1_M2_RATIFICATION_DIRECTIVE.md` and amends/approves accordingly.

---

## Post-Record Addendum (2026-10-21) — Ratification Recorded

**AD-FM-M3-R1** (figurativelycthulhu, Tech Lead, 2026-10-21 — `.fugue/history/governance/AD-FM-M3-R1_FM-M3_RATIFICATION_DISPOSITION.md`) ratifies **FM-M3 — Authority Context Capture** as an accepted Fugue methodology. Sections above retain their original draft-era wording (append-only discipline, reconciliation §18 M6 precedent); the ratified posture is recorded here.

| Posture element | State after AD-FM-M3-R1 |
|---|---|
| Ratification | **RATIFIED** (Determination 4: no amendments — ratified in its existing form) |
| Trial status | COMPLETE — one full lifecycle (ECOS-C, open → archival), first live trial non-empty |
| Governance status | ACCEPTED |
| Placement | Interview → Phase 3A Authority Context Capture → DECOR Generation → Activation — unchanged, per the act |
| Coexistence | FM-M1 Retained · FM-M2 Retained · FM-M3 Retained and Ratified — distinct layers (Communication / Identity & Traceability / Interpretation); no supersession, withdrawal, or merger |
| Governance boundaries | Reaffirmed: Authority Context ≠ Authority Decision ≠ Authority Grant ≠ Scope Authorisation; conversion of captured context into scope/architecture/implementation/governance action continues to require existing governance processes and authority acts |
| Default designation | Declined at this time — evidence base limited to one complete lifecycle; future default consideration possible on additional lifecycle evidence |
| Version alignment | Ratification condition met for FM-M3; alignment not yet executed — entangled with FM-M1/M2 version state in the same skill files (their ratification remains open, register §B17), so alignment posture is flagged to Authority rather than executed by this addendum |
| Review evidence | `FM-M3_METHODOLOGY_REVIEW.md` (2026-10-21) — consumed by the act |

The §10 revisit trigger has fired and is discharged for the FM-M3 matter. The FM-M1/FM-M2 ratification question remains open under `FM-M1_M2_RATIFICATION_DIRECTIVE.md` (unchanged by the act; register §B17).

*Addendum recorded 2026-10-21 by the Fugue Executor — executor recording of AD-FM-M3-R1.*