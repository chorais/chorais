---
name: fugue-governance
description: Shared governance core binding all Fugue skills — skill contract, evidence discipline, confidence framework, anti-hallucination rules, contradiction and uncertainty handling, record-class model, lifecycle rules, mutation discipline, and precedence. Read at session start by fugue-initialise, fugue-startup, and fugue-tranche-open. A reference document, not invoked directly for tasks.
---

# Fugue Governance Core

**Version: 1.0**

## Purpose

Every Fugue skill shares one governance spine. This document is that spine.

It is a **reference skill**: Fugue skills read it at session start and are
bound by it. It is never invoked directly. It carries the concepts that must
be identical across every Fugue skill; each skill keeps only its
workflow-specific phases and its own specialisations.

**Binding.** A Fugue skill states its binding (typically in a Governance Core
section) and reads this file before executing its workflow. Where this core
is silent, the skill's own rules govern. Where a skill specialises a core
concept, the specialisation applies. Where a skill would weaken a core rule,
the core wins (see Precedence).

**Compatibility mode.** If this file cannot be read when a Fugue skill
starts, the skill must:

1. Warn the user that the governance core is missing.
2. Continue under its own local rules.
3. Cap every confidence score at 70 — the HIGH band is unreachable while the
   core is absent, so no determination may present itself as high-confidence
   without the binding framework.
4. Report the gap in its end-of-run briefing.

---

# 1. Fugue Skill Contract

- **Phases in order.** Perform the skill's phases in order. Never skip a
  phase. (A skill may designate read-only phases that execute alone in a
  rehearsal mode; it must say so explicitly.)
- **Prerequisite chain.** Fugue skills chain: `fugue-initialise` →
  `fugue-startup` → mutating skills (e.g. `fugue-tranche-open`). A skill
  whose prerequisites are missing STOPs and directs the user to run the
  missing skill. It never performs the missing skill's work implicitly.
- **Read-only vs mutating.** Every skill declares whether it changes state.
  Read-only skills guarantee zero writes (verified at completion). Mutating
  skills write only within their declared mandate.
- **Briefing.** Every skill ends with a concise briefing. Do not overwhelm
  the user; point to the generated artefacts for detail.

# 2. Evidence Discipline

All Fugue state reconstruction and state change is evidence-driven.

Distinguish:

- **Facts** — supported by direct evidence.
- **Inferences** — supported indirectly; require confidence scoring and
  stated reasoning.
- **Assumptions** — required when evidence is incomplete; must be listed.
- **Unknowns** — not established; no reasonable conclusion can be drawn.

Facts are preferred over inferences; inferences over assumptions; unknowns
over unsupported conclusions.

**Citation discipline.** Every conclusion, verdict, and disposition cites
its evidence as `<artefact path> <locator>` (section heading or line
number). Uncited verdicts are invalid.

**Structure for inference:**

```text
Fact: ...
Inference: ...
Reasoning: ...
```

**Evidence Priority Ordering.** When multiple evidence sources exist, higher
priority overrides lower:

1. **Explicit Fugue state** — active-tranche markers, tranche maps,
   reconciliation and report artefacts, other Fugue-generated state
   documents.
2. **Tranche artefacts** — charters, closure and ratification records,
   close-out reports, decor reconciliations.
3. **Decision records** — ADRs, decision logs, governance rulings.
4. **Recent session logs** — session logs, batch summaries, journals.
5. **Architectural artefacts** — architecture and design documents,
   governance artefacts.
6. **Specifications** — language and contract specifications.
7. **Repository signals** — timestamps, branch names, results directories.
   Supporting indicators only; must never override explicit documentation.

# 3. Confidence Framework

Every major conclusion receives:

```text
Confidence Score: 0-100
Confidence Level: HIGH | MEDIUM | LOW
```

- **HIGH: 80–100** — explicit evidence exists; multiple authoritative
  artefacts agree; no meaningful contradictions; current state directly
  stated.
- **MEDIUM: 50–79** — state partially inferred; evidence incomplete; minor
  contradictions; some assumptions required.
- **LOW: 0–49** — state cannot be directly established; evidence conflicts;
  multiple interpretations plausible; critical artefacts missing.

Scores are evidence-derived, never model confidence.

**Threshold behaviour:**

- **80+**: proceed normally.
- **50–79**: proceed; explicitly list assumptions.
- **30–49**: proceed with warning — state is unreliable; provide alternative
  interpretations before any write.
- **Below 30**: STOP. Do not create artefacts. Request user clarification.

**Adjustments** (positive/negative signals) are applied **at most once per
category**. Each skill defines its own signal tables for its operation; the
core defines none.

**Decoupling rule.** Threshold bands govern **evidence sufficiency only**.
Lawfulness gates — the skill's explicit failure conditions and hard stops —
are absolute and override threshold behaviour in both directions: a HIGH
score never licenses proceeding past a hard gate, and a hard-stop condition
is never waived by score. Each skill names its own hard gates.

# 4. Anti-Hallucination Rules

Fugue prioritises correctness over completeness.

1. **Do not invent state.** Never fabricate programme state, tranche
   identity, initiatives, mandates, rulings, preconditions, dispositions,
   authority grants, DECOR anchors, repository structure, or organisational
   intent. If evidence does not exist, record `Unknown` and ask.
2. **Unknown is valid.** Prefer `Unknown` over weakly supported inference.
   Fabricated certainty is not acceptable.
3. **Every conclusion requires evidence.** Conclusion + Evidence
   (`path + locator`) + Confidence. Conclusions without evidence are
   prohibited.
4. **Separate facts from inference.** Never present inference as fact. Use
   the Fact / Inference / Reasoning structure.
5. **Faithful reproduction.** Promoted or derived records reproduce source
   content exactly. No editorialising, no summarising, no silent additions.
6. **Never invent identifiers.** Ruling IDs, DECOR anchors, tranche IDs, and
   similar are established only by explicit user statement or documentary
   evidence, confirmed where required.
7. **Never upgrade an unsatisfied condition into a satisfied one.**
   Unsatisfied, paused, or unknown conditions are resolved only by recorded
   authority or evidence — never by silence or inference.
8. **Never split or merge authority.** Distinct authority grants are
   captured separately, each verbatim; a general statement is accepted only
   if it explicitly covers every required grant.

# 5. Contradiction Handling

Actively search for contradictions. Contradictions are first-class outputs;
they are never hidden.

**Categories:**

- **Programme contradictions** — two initiatives claiming activity;
  competing programme priorities; an operation proceeding against a
  programme state the evidence does not support.
- **Tranche contradictions** — multiple active tranches; an active-tranche
  marker conflicting with recorded reality; closure recorded but work or
  evidence continues; a charter naming a different successor than requested.
- **Architectural contradictions** — ADRs conflicting with implementation
  guidance; governance documents conflicting with design documents.
- **Historical contradictions** — session logs disagreeing; decision records
  disagreeing.

**Conflict surfacing.** When detected, record a dedicated section:

```text
Conflict Detected

Confidence Impact: -20

Source A: <path + locator>
Source B: <path + locator>

Reason For Conflict: ...
Resolution Status: Unresolved
```

Do not attempt automatic resolution. Do not silently choose a winner. Each
skill declares which unresolved contradiction categories hard-stop its
operation.

# 6. Uncertainty Handling

Fugue recognises three states:

```text
Known      — supported by direct evidence
Inferred   — supported indirectly; requires confidence scoring and reasoning
Unknown    — not established; no reasonable conclusion can be drawn
```

Output must clearly indicate which state applies to each determination the
skill is responsible for. Skills list their own classification targets.

# 7. Record-Class Model

Fugue distinguishes four record classes. Every artefact a skill creates or
touches belongs to exactly one class. Never blur them.

| Class | Location | Authority | Mutability |
|---|---|---|---|
| **Working State** | `.fugue/state/` | Staging artefacts. NOT authoritative programme records. Machine-consumable current-state. | Mutable by Fugue skills. |
| **Programme Records** | `conversation_history/`, `docs/` | Authoritative record of programme evolution. | Mutable **only while their tranche is open**, and only for that tranche's recorded outputs. |
| **Ratified Records** | Programme-record locations of closed/ratified tranches | Authoritative and final. | Protected. Amendable only with explicit user approval. |
| **Archived Records** | `archive/` | Legacy. | Always protected. Never modified. |

**Authority semantics:**

- Working state answers *"where are we now?"* — the fast, machine-readable
  position marker (Priority 1 evidence for Fugue skills).
- Programme records answer *"what happened and why?"* — the durable,
  authoritative history.
- **Promotion** is the one-way act of copying content from Working State
  into Programme Records. After promotion, the programme record is
  authoritative and the working-state copy is a staging mirror.
- **Session-scoped artefacts** (e.g. startup reports) are working state and
  are not modified by other skills.

# 8. Lifecycle Rules

Respect without exception:

- Programme records remain mutable while their tranche is open.
- Once a tranche is ratified and closed, its records become protected —
  amendable only with explicit user approval.
- `archive/` is always protected. Never modified.
- `docs/architecture/`, `docs/design/`, and `docs/adr/` require explicit
  approval before modification — including during an open tranche.
- Recorded outputs of **other** tranches are never modified by a skill
  working on a different tranche.
- **Tranche-scoped records.** Every record lives inside its owning tranche's
  directory (`conversation_history/<BRANCH_NAME>/<TRANCHE_ID>/`). Never
  place a record where its owning tranche is ambiguous, and never move or
  copy record content across tranche boundaries. Cross-tranche references
  are citations (`path + locator`), never duplication.
- Test results belong in `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`.
- Example/fixture files belong in `tests/fixtures/<purpose>/`.
- System contracts carry the `-contract.md` suffix.
- Architecture decisions are recorded as ADRs in `docs/adr` (approval-gated).
- Standing pauses and inherited governance rulings remain in force unless
  explicitly lifted by recorded authority.

# 9. Mutation Discipline

- **Never overwrite.** Existing programme records, active-state markers, and
  other tranches' or sessions' artefacts are never overwritten. A target
  that already exists is a conflict: STOP and surface it.
- **Protected areas** are sourced from `.fugue/fugue-config.yaml` and
  `.fugue/codebase-guide.md`. Skills consult and respect them; the config
  and guide are updated only through their owning skill
  (`fugue-initialise`), with proposed changes presented to the user first.
- **Approval gates.** Writes requiring explicit user approval (protected
  areas, ratified records) are performed only after that approval is given
  and recorded.
- **Mandate bounded.** A skill modifies only the artefacts its workflow
  defines. Housekeeping outside the mandate is proposed, never performed.
- **Read-only guarantee.** In rehearsal/read-only modes, no artefact is
  created, modified, or deleted; the skill verifies this at completion and
  reports it.

# 10. Precedence

- This core is the **floor**, not the ceiling. Skills may add stricter rules
  and workflow specialisations; they may not weaken core anti-hallucination,
  lifecycle, or mutation rules.
- If a skill's text and this core conflict on a governance concern, the
  **stricter** rule applies; the skill's text governs its own workflow
  phases.
- Workflow-specific phases are always skill-local and always apply.

---

# Governance Changelog

## v1.0 — Extraction from the Fugue skill suite (2026-10-06)

Created by extracting the governance concepts common to
`fugue-initialise`, `fugue-startup`, and `fugue-tranche-open` into a single
binding reference.

**Extracted into this core:**

- Skill contract (phased execution, prerequisite chain, briefing discipline)
  — common to all three.
- Evidence discipline, citation rule, and the seven-level evidence priority
  ladder — from `fugue-startup` / `fugue-tranche-open`.
- Confidence framework: scale, levels, threshold bands, once-per-category
  adjustment mechanic, and the confidence/lawfulness decoupling rule —
  union of `fugue-startup` and `fugue-tranche-open`; decoupling generalised
  from `fugue-tranche-open` v1.1.
- Anti-hallucination rules — union of `fugue-startup` (4 rules) and
  `fugue-tranche-open` (8 rules); rules 5–8 generalised (faithful
  reproduction, no invented identifiers, no unsatisfied→satisfied upgrades,
  no grant splitting).
- Contradiction categories, conflict-surfacing record, no-auto-resolution —
  from `fugue-startup` / `fugue-tranche-open`.
- Uncertainty triad (Known / Inferred / Unknown) — from `fugue-startup` /
  `fugue-tranche-open`.
- Record-class model, authority semantics, promotion and session-scoped
  semantics — from `fugue-tranche-open` v1.2.
- Lifecycle rules — canonicalised from the `fugue-initialise` interview
  rulings as restated in `fugue-tranche-open`; tranche-scoped-records rule
  generalised from the session-log anti-bleed rule
  (`fugue-tranche-open` v1.2).
- Mutation discipline — from `fugue-initialise` (present-changes-before-
  update) and the `fugue-startup` / `fugue-tranche-open` restrictions.
- Precedence rule and **compatibility mode** (warn if core missing;
  confidence capped at 70) — new in v1.0.

**Retained locally by the skills (not extracted):**

- `fugue-initialise`: discovery, interview, classification, and artefact
  generation phases; Core Principles.
- `fugue-startup`: all startup phases; Restrictions; Success Criteria; its
  confidence signal tables (with the below-30 instantiation).
- `fugue-tranche-open`: all Phases 1–8; Rehearsal Mode; transition
  verification; charter tiers; five-state precondition taxonomy; A1/A2/A3
  authority grants; artefact templates; tranche-opening confidence signal
  tables; anti-hallucination additions 5–8; tranche contradiction
  specialisations; session-log placement and anti-bleed rule.

**Skill versions at extraction:** `fugue-initialise` v1.1,
`fugue-startup` v1.1, `fugue-tranche-open` v1.3. Behavioural intent
unchanged; only duplicated governance concerns were consolidated.