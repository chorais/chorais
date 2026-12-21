---
name: fugue-governance
description: Shared governance core binding all Fugue skills — skill contract, evidence discipline, confidence framework, anti-hallucination rules, contradiction and uncertainty handling, record-class model, lifecycle rules, mutation discipline, and precedence. Read at session start by fugue-initialise, fugue-startup, and fugue-tranche-open. A reference document, not invoked directly for tasks.
---

# Fugue Governance Core

**Version: 1.9**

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

## Governance Reference Models

The Fugue Governance skill is composed of
a Governance Core and additional governance
reference models.

The Governance Core provides:

- authority
- evidence
- confidence
- contradiction
- uncertainty
- record precedence

Additional governance semantics are defined in:

- decor-model.md
- work-model.md
- execution-model.md

Skills should load and apply the governance
models relevant to the lifecycle activity
being performed.

Not every activity requires every model.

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

### Authority Context Capture (FM-M3)

Recorded 2026-10-19 per the methodology amendment **FM-M3 — Authority
Context Capture**, **ratified by AD-FM-M3-R1 (2026-10-21)**; methodology
set confirmed by AD-FM-M12-R1 (2026-10-21) — FM-M1/FM-M2/FM-M3 all
ratified. Interpretation-support change only: no authority model,
evidence hierarchy, DECOR requirements, closure criteria, ratification
criteria, or work-unit lifecycle semantics are altered. Recorded posture:
implemented, ratified, accepted; captured context remains informational
and non-authoritative — conversion into scope, architecture,
implementation, governance action, or authority disposition continues to
require existing governance processes and authority acts
(`.fugue/history/governance/FM-M3_AUTHORITY_CONTEXT_CAPTURE.md`;
ratification: `.fugue/history/governance/AD-FM-M3-R1_FM-M3_RATIFICATION_DISPOSITION.md`).

At tranche open, fugue-tranche-open performs an **Authority Context
Review** immediately after the formal opening interview and before DECOR
generation: a plain-language restatement of what the tranche exists to
achieve, followed by the standing question whether anything about the
domain's future direction, architecture, strategic objective, intended
end state, or the authority's framing of the problem is not yet visible
in the records.

**Governance position.** Captured context is informational and
non-authoritative. It is recorded under **Authority Context** (or
**Opening Context Notes**) in the tranche-opening records. It does not
create scope, create work units, alter authority, alter evidence, amend
DECOR, or modify charter obligations — unless later converted into an
Authority Ruling, DECOR Statement, ADR, Governance Record, or other
authoritative artefact through normal governance processes.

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
- **Project-artefact contradictions** — a Project Artefact (§8) conflicting
  with Programme Records or Working State.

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

# 7. History Root

The history root contains programme, tranche, authority, reconciliation, ratification, closure, determination, and governance records.

### Resolution Rule

Consumers resolve history root in the following order:

1. the canoncial history path as per .fugue/fugue-config.yaml
2. .fugue/history/
3. conversation_history/ (if it exists)

The first existing location becomes the
active history root.

> **2026-10-13 — History root relocation.** The former compatibility root
> `conversation_history/` was retired: the corpus moved to `.fugue/history/`
> and the retired original is preserved at `archive/conversation_history/`.
> Mapping: `conversation_history/<X>` = `.fugue/history/<X>`.

If multiple candidate history roots exist simultaneously, the highest-precedence location becomes the active history root and lower-precedence locations are treated as compatibility surfaces only.

Skills, procedures, and governance
activities must reference "history root"
rather than hard-coded filesystem paths.
Consumers should always resolve history root according to the Governance Core resolution rule rather than hard-coding paths.

# 8. Record-Class Model

Fugue distinguishes five record classes. Every artefact a skill creates or
touches belongs to exactly one class. Never blur them.

| Class | Location | Authority | Mutability |
|---|---|---|---|
| **Working State** | `.fugue/state/` | Staging artefacts. NOT authoritative programme records. Machine-consumable current-state. | Mutable by Fugue skills. |
| **Programme Records** | `history root/`, `docs/` | Authoritative record of programme evolution. | Mutable **only while their tranche is open**, and only for that tranche's recorded outputs. |
| **Ratified Records** | Programme-record locations of closed/ratified tranches | Authoritative and final. | Protected. Amendable only with explicit user approval. |
| **Archived Records** | `archive/` | Legacy. | Always protected. Never modified. |
| **Project Artefacts** | `.fugue/` root (or other project-level locations explicitly designated by Fugue governance) | **None.** Informative only — context, positioning, configuration, guidance. Never create authority; never approve, open, close, or ratify work; never override programme records. | Intentionally mutable — only through the artefact's defined owning mechanism or an explicit user-approved amendment process. |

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
- Project artefacts answer *"where is the project positioned and headed?"* —
  durable, project-scoped context. They are never operational state.

### Project Artefact Rules

Adopted 2026-10-15 per the governance change proposal **"Project Artefacts
Introduction"**. Foundation-only change: no skills modified, no lifecycle
behaviours mandated.

Project Artefacts record project-level context, positioning, configuration,
and guidance — understanding of the project as a whole rather than
authoritative records of programme execution. They may contain project
positioning, project direction, repository understanding, project
configuration, project-level inventories, and project-level reference
material.

**Precedence.** Where information differs between a Project Artefact and
Programme Records, Programme Records take precedence. Project Artefacts may
be updated to reflect Programme Records. Programme Records must never be
modified to align with a Project Artefact.

**Non-binding.** Project Artefacts are not contracts, commitments,
approvals, or programme charters. They represent current understanding
only. Future programme execution may confirm, refine, amend, split, merge,
reorder, or retire material recorded within them.

**Consumption.** Consumers must treat Project Artefact content as
positioning, not operational state. A Project Artefact must not be used as
the authoritative source of open/closed programme status, current tranche
state, or current execution state; consumers resolve operational state from
Programme Records, Working State, or Ratified Records as appropriate.

**Contradiction handling.** Where a contradiction exists between a Project
Artefact and Programme Records, it must be surfaced in the §5 contradiction
format. Consumers must not silently resolve contradictions. Resolution may
occur through Project Artefact amendment or later governance activity; the
contradiction remains a first-class record until resolved.

**Scoping and mutation.** Project Artefacts are project-scoped, not
tranche-scoped; the tranche-directory rule in §9 governs programme records
and does not apply to them. They remain bound by the core mutation
principles: never overwrite evidence, never rewrite history, prefer
amendment over replacement.

At adoption, `.fugue/project-roadmap.md` is the sole recognised member.
Classification of `codebase-guide.md`, `repository-map.md`, and
`fugue-config.yaml` under this class is deferred to future governance.

### Project Working Artefact Lifecycle (FM-M8)

Adopted 2026-12-15 per the methodology amendment **FM-M8 — Work-State and
Tranche Lifecycle Model**, ratified by
AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01
(`.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`;
issued for implementation by
AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-ISSUE-01).
Work-state lifecycle rules only: the five record classes, the evidence
hierarchy, DECOR, closure, ratification and mutation discipline are
unchanged. Adoption is forward-only — existing records, session logs and
completed Authority acts are unaffected.

Project working artefacts (for example, transient project-scoped work
products under governed working-artefact surfaces) are recognised within
existing record classes; FM-M8 creates **no new record class and no new
archive location**.

**Ownership (O-1, amended wording).** Ownership of a project working
artefact SHALL be established through: (1) an applicable Authority
instrument explicitly identifying the artefact population or its owning
commission; (2) the owning programme's authoritative state-domain records.
Where those sources do not establish ownership, the following MAY inform an
ownership recommendation: the programme registry; the future-concern
register; existing historical provenance; related programme or tranche
records. However, derived registry information, future-concern routing and
directory proximity SHALL NOT independently establish ownership or
authorise transfer. Where authoritative ownership remains unresolved,
O-2 SHALL APPLY: RETAIN WITHOUT MUTATION AND RETURN FOR AUTHORITY
DETERMINATION.

**Transitions.** Any work-state transition — classification, routing,
historical promotion/preservation, reference migration, working-copy
retirement, or cross-programme transfer — requires its applicable Authority
and lifecycle controls (PWA-6/CR-05 where applicable). Classification is
never commissioning and never implementation authority. Cross-programme
transfer requires the owning programme's authority. Historical records are
never rewritten to repair references; reference corrections use additive
mapping records.

**Preservation.** Work-state preservation follows the ten-stage
Work-State Preservation Pattern of the ratified FM-M8 directive: inventory
→ classify → verify ownership → authorise an existing permitted destination
→ preserve byte-faithfully → verify destination digests → establish
additive reference mappings → assess dependencies → determine retirement
eligibility → retire only under applicable Authority. The pattern
establishes required controls, not permission to execute them.

### Production-Surface Conformance (FM-M9)

Adopted per the ratified methodology instrument
**AUTHORITY-FUGUE-FM-M9-ROLE-APPROPRIATE-PRODUCTION-CONFORMANCE-METHODOLOGY-ADOPTION-01**
and its promotion addendum
**AUTHORITY-FUGUE-FM-M9-OFFICIAL-GOVERNANCE-AND-AGENT-SKILL-PROMOTION-ADDENDUM-01**.
Chorais records: `.fugue/history/governance/FM-M9/`.

**Standing principle.** A tranche SHALL NOT be declared complete — and a
capability SHALL NOT be represented as fully delivered — solely because
its unit, integration, golden, dark, mock or component test suites pass,
where an authorised user would reasonably expect to exercise that
capability through a production interface. Production conformance is
assessed against the intended user, the authorised interface, the
deployment environment and applicable security and governance
constraints.

**Role-appropriate surfaces.** The production surface is not
CLI-specific and not universal: an end user may be served by a web,
desktop, mobile or CLI surface; a developer by an SDK, API, CLI or IDE
integration; an administrator or operator by governed administration and
operational interfaces; a service by authenticated APIs and event
contracts; an internal subsystem by accepted internal production
consumers. FM-M9 does not require every capability to have a CLI.

**No automatic exposure.** No Executor may automatically expose
functionality merely to satisfy production-conformance acceptance.
Exposing internal, privileged, unsafe, deferred or test-only
functionality to make a conformance gate pass is prohibited.

**Exception precedence.** Security, governance and platform constraints
take precedence over production conformance. Where exposure would weaken
governance admission, bypass authentication or authorisation, introduce
a security vulnerability, expose privileged internal functionality,
enable prohibited execution or breach a standing pause, the capability
remains unexposed and every exception carries an explicit reason,
supporting evidence, responsible owner and Authority disposition.

**Tranche-completion controls.** At tranche completion (not
automatically at every milestone): reconcile accepted capabilities
against production reachability using the adopted controls —
TRANCHE-PROD01..PROD16 acceptance gates; production-conformance
classifications PC-1..PC-6 (PC-1 production-conformant is the default
required classification for delivered capabilities; PC-2/PC-3/PC-4/PC-6
SHALL NOT be silently treated as completed production delivery; PC-5
authorised downstream dependency requires explicit Authority acceptance
with an identified successor owner and successor acceptance obligation);
completion deliverables TP-D01..TP-D10; role-appropriate assessment
questions FM9-01..05; evidence classifications E1..E9, where E1 (actual
user-facing production execution) is the strongest end-user conformance
evidence.

**Golden/dark interpretation.** Golden and dark tests remain valid and
important acceptance evidence, but they do not independently prove that
a capability is reachable by an end user; some tests must remain tests,
and test-only functionality may remain intentionally unexposed.

### Executive Summaries (FM-M1)

Adopted 2026-10-19 per the methodology amendment **FM-M1 — Executive
Summary Layer**. Communication-layer change only: no authority model,
evidence hierarchy, DECOR requirements, closure criteria, ratification
criteria, or work-unit lifecycle semantics are altered.

`TRANCHE_OPEN_SUMMARY.md` (created by fugue-tranche-open) and
`TRANCHE_CLOSE_SUMMARY.md` (created by fugue-tranche-closure) are mandatory
tranche records. Each lives in its owning tranche's programme-record
directory (§9) and provides a human-readable entry point (why the tranche
exists, what it will deliver) and exit point (what it achieved, what
remains, what happens next) for readers who do not wish to consume the
full governance artefact set.

**Governance position.** Executive summaries are informational and
non-authoritative. They never create, alter, or substitute for authority,
evidence, rulings, or dispositions. The authoritative records remain: the
Session Log, DECOR, ADRs, Closure Records, and Ratification Records.

**Precedence.** Where information differs between an executive summary and
an authoritative record, the authoritative record takes precedence.
Summaries may be corrected to reflect authoritative records; authoritative
records must never be modified to align with a summary. Differences are
surfaced per §5, never silently resolved.

**Mutability.** Summaries follow tranche-record mutability (§9): mutable
while their tranche is open (or, for the close summary, while closure is in
progress), protected once the tranche is ratified and closed.

# 9. Lifecycle Rules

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
  directory (`history root/<BRANCH_NAME>/<TRANCHE_ID>/`). Never
  place a record where its owning tranche is ambiguous, and never move or
  copy record content across tranche boundaries. Cross-tranche references
  are citations (`path + locator`), never duplication.
- Test results belong in `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`.
- Example/fixture files belong in `tests/fixtures/<purpose>/`.
- System contracts carry the `-contract.md` suffix.
- Architecture decisions are recorded as ADRs in `docs/adr` (approval-gated).
- Standing pauses and inherited governance rulings remain in force unless
  explicitly lifted by recorded authority.

### Canonical Work Item Identifiers (FM-M2)

Adopted 2026-10-19 per the methodology amendment **FM-M2 — Canonical Work
Item Identifiers**. The canonical format, usage rules, and worked examples
are defined in the Fugue Work Model (`work-model.md` §1); the
backwards-compatibility guarantee below binds every Fugue skill.

**Backwards Compatibility**

Canonical Work Item Identifiers supplement existing work-item references.

Historical tranche records, ADRs, DECOR artefacts, session logs and
closure records are not required to be rewritten.

Where a historical work item already has a widely used identifier (for
example WU-3D, WU-8 or RET-1), that identifier remains a valid historical
alias.

For new work, the canonical identifier is authoritative and the
historical-style label is optional.

References may include both forms where helpful, for example:

```text
ECOS-A:3:D (WU-3D)
ECOS-A:R1 (RET-1)
```

This amendment improves traceability and searchability without altering
governance history.

### Programme Lifecycle States and Dormancy (FM-M5)

Adopted 2026-11-03 per the methodology amendment **FM-M5 — Programme
Dormancy, Reactivation and State Queryability** (M5-D3 authority
determination PARTIALLY ADOPT, AO-02; applied by FM-M5-APPLICATION-01,
application records `.fugue/history/governance/FM-M5/APPLICATION-01/`).
Capability specification of record:
`chorais/.fugue/history/governance/FM-M5/M5-T1/M5-D2-lifecycle-extension-draft.md`
§3, as dispositioned by `M5-D3-authority-determination.md`.

**Programme lifecycle state vocabulary.** A programme may stand in:

- `OPEN · ACTIVE-TRANCHE` — a tranche is active
- `OPEN · INTER-TRANCHE` — between tranches; the next constitutional
  decision is reserved to the programme authority
- `OPEN · DORMANT` — parked indefinitely with recorded restart conditions;
  valid, restartable, evidence-preserving, no authorised work, no planned
  tranche
- programme closed / retired — via the existing programme-close path only

**DORMANT state.**

```text
Entered only from:   OPEN · INTER-TRANCHE   (dormancy act — explicit
                     authority act)
Exited only to:      OPEN · INTER-TRANCHE   (restart act — explicit
                     authority act)

Entry conditions (all objectively checkable from recorded state —
M5-D2 §3.1.1):
C1  No active tranche — no active-tranche.md with Status: ACTIVE in the
    programme's state domain
C2  No planned or authorised successor work — no successor charter,
    planned tranche or authorised next step recorded in the tranche map,
    programme map or closure records
C3  Programme remains valid and restartable — restart conditions are
    recorded as checkable conditions on recorded state (not scheduled or
    ambition-based triggers)
C4  Populations preserved — governance corpus, active questions, active
    concerns and deferred territory remain recorded and are consumed by
    reference; the dormancy act mutates none of them

D-1 Dormancy Prohibition (M5-D2 §3.1.2):
A programme carrying a recorded completion determination (programme-close
eligible: completion authority + determination) shall NOT enter DORMANT.
Its terminal path is the existing programme-close / retirement path.
DORMANT ≠ RETIRED is a checkable rule, not a convention.
```

There is **no DORMANT → ACTIVE-TRANCHE edge**. Revival always passes
through the restart act into INTER-TRANCHE, after which the existing
tranche-opening machinery operates unchanged (M5-D2 §3.2; determination
point DP-3). Mid-tranche parking and direct DORMANT → PROGRAMME CLOSED
shortcuts are likewise not created.

**Dormancy is a recording act, not a mutation act.** The dormancy act
creates the state marker and record. It resolves, transfers, renumbers or
reclassifies no question, concern or governance item, and mutates no
accepted-governance corpus (M5-D2 §3.1.3). Applying this capability
transitions no programme: a dormant programme first appears only when a
programme authority issues a dormancy act.

**Marker priority.** A live `programme-dormancy.md` with
`Status: DORMANT` in a programme's state domain is Priority-1 state
evidence — same ladder position as `active-tranche.md`. Absence of the
marker means the programme is not dormant; dormancy is never inferred from
prose in closed markers, closure acts or history. A retired dormancy record
in programme records is history of a past episode, not live state. A live
DORMANT marker coexisting with contradicting live state in the same domain
(for example an `active-tranche.md` with `Status: ACTIVE`) is a state
contradiction: surface it and stop, per §5 Contradiction Handling — never
reconcile it silently by picking one artefact.

**Record types.** Two record types serve the two transitions; the live
marker and the queryability record are one combined file,
`programme-dormancy.md`, in the programme's state domain. Numbering is per
dormancy episode: PROGRAMME-DORMANCY-01, PROGRAMME-DORMANCY-02, …; restart
records are PROGRAMME-RESTART-<NN>. At restart the live marker is retired
verbatim into programme records — never overwritten or deleted. Canonical
templates (verbatim from M5-D2 §3.4.2 and §3.4.3 as dispositioned by
M5-D3 — no drift):

```markdown
# Programme Dormancy — <PROGRAMME>

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Record type: PROGRAMME-DORMANCY-<NN>. Live dormancy marker for <PROGRAMME>.
> Promoted copy: <programme-records-path>/PROGRAMME-DORMANCY-<NN>.md
> Created by dormancy act <ACT-ID> (<date>). This marker is a recording act:
> it creates no governance, resolves no questions, transfers no ownership,
> and mutates no programme population.

Status: DORMANT
State: OPEN · DORMANT
Programme: <PROGRAMME>
Dormancy act: <ACT-ID>
Date: <YYYY-MM-DD>
Authority: <authority grant / commission reference>

## Reason for dormancy

<One paragraph: why the programme stopped and why it is parked rather than
closed.>

## Last tranche and last decision

Last tranche: <Tn> (closed <date>) — closure record: <locator>
Last decision: <one-line summary of the final authority decision> — <locator>

## Governance position

Accepted governance in force: <corpus identifiers> — consumed by reference:
<locator(s)>. Unchanged by this act.

## Unresolved populations (consumed by reference — unchanged by this act)

Active questions: <count> ACTIVE — register references: <locator(s)>
Active concerns: <identifiers + statuses> — <locator(s)>
Deferred territory: <territory + status> — <locator(s)>
Residual risks / irregularities: <identifiers or "none recorded"> — <locator(s)>

## Restart conditions (all checkable against recorded state)

R1  <condition — objectively checkable against a named recorded artefact>
R2  <condition>

## Restart pathway

Restart requires an authority act consuming this record, citing which
restart condition(s) hold with evidence. The restart act restores
OPEN · INTER-TRANCHE (recorded as PROGRAMME-RESTART-<NN>); the existing
tranche-open machinery then operates unchanged. No direct
DORMANT → ACTIVE-TRANCHE transition exists.
```

```markdown
# Programme Restart — <PROGRAMME>

> Record type: PROGRAMME-RESTART-<NN>. Record of the restart act. This is a
> record, not a state (the programme's post-restart state is
> OPEN · INTER-TRANCHE).

Status: EXECUTED
Programme: <PROGRAMME>
Restart act: <ACT-ID>
Date: <YYYY-MM-DD>
Authority: <authority grant / commission reference>

Dormancy record consumed: <locator> (dormant since <date>)
What changed since dormancy: <evidence, with locators>
Why restart: restart condition(s) <Rn> now hold — <evidence locators>
Destination state: OPEN · INTER-TRANCHE
Marker disposition: programme-dormancy.md retired verbatim to
<programme-records-path>/PROGRAMME-DORMANCY-<NN>.md
```

**Skill consumption.** `fugue-startup` reports dormant state directly from
the record — reason, last decision, unresolved populations, restart
conditions — without replay, and never treats a dormant programme as
work-ready or proposes opening. `fugue-tranche-open` STOPs on a live
DORMANT marker before preconditions and requires a restart authority act.
`fugue-reconcile` treats dormancy as a recognised, expected stop cause.
Closure skills generate no dormancy artefacts: the closure-time generation
provision was explicitly not adopted (DP-4 severed) — no automatic or
semi-automatic dormancy generation exists anywhere in the skill suite.

### Programme Registry and Discovery (FM-M5-APPLICATION-02)

The canonical programme-discovery surface is
`.fugue/programmes/INDEX.md` — a derived, by-reference registry enabling
one-read answers to: what programmes exist, which are ACTIVE /
INTER-TRANCHE / DORMANT / CLOSED, what the current tranche and last
decision are, and which authority acts opened, parked or closed them.

- **Derived, not authoritative.** Programme state domains
  (`.fugue/state/<programme>/`) remain the only authoritative programme
  state. Registry rows consume them by reference (path + locator) and
  create no authority, grant nothing, and supersede nothing. The registry
  introduces no lifecycle states, transitions, dormancy or restart rules.
- **Precedence on contradiction.** Where a registry row contradicts a
  programme's state domain, the state domain is correct. Consumers report
  the discrepancy and propose a registry refresh; they never silently
  self-heal and never let the registry override observed state.
- **Write points.** Registry rows are written only by the act that changes
  programme state: programme open, tranche open, closure act, dormancy
  act, restart act — each an additive row edit (update in place; move the
  row to the correct state section on transition). Programme state
  domains are never modified to keep the registry in step.
- **Ownership attribution is by act.** The corpus deliberately tracks no
  people-ownership structures; "who opened / parked / closed" is answered
  by citing the authority act, which names its granting authority.
- **Dormancy unchanged.** `programme-dormancy.md` in the programme's own
  state domain remains the live dormancy marker (Priority-1). The registry
  only makes dormant programmes discoverable; it never replaces the
  marker, and absence of a marker still means not dormant.
- **Skill consumption.** `fugue-startup`, `fugue-tranche-open` and
  `fugue-reconcile` consult the registry for programme discovery and
  status reporting, then resolve per-programme detail from state domains
  as before. Discovery becomes one read; authoritative verification
  remains per-domain.

# 10. Mutation Discipline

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

# 11. Precedence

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

## v1.1 — Project Artefacts record class (2026-10-15)

Adopted per the governance change proposal **"Project Artefacts
Introduction"** (presented 2026-10-15). Foundation-only change: no skills
modified; no roadmap lifecycle behaviours mandated.

**Added:**

- Fifth record class **Project Artefacts** (§8): durable, project-scoped,
  non-authoritative context/positioning/configuration artefacts, mutated
  only through a defined owning mechanism or an explicit user-approved
  amendment process.
- Four Project Artefact governance rules (§8): **Precedence** (Programme
  Records take precedence; records never bend to artefacts), **Non-Binding**
  (current understanding only), **Consumption** (positioning, not
  operational state — resolve state from records), **Contradiction
  Handling** (first-class, never silently resolved).
- New §5 contradiction category: **Project-artefact contradictions**.
- Initial membership: `.fugue/project-roadmap.md` only.

**Immediate behavioural effect:** none. Skills consume Project Artefacts
only when future skill integrations define those behaviours.

## v1.2 — Executive Summary Layer (FM-M1) (2026-10-19)

Adopted per the methodology amendment **FM-M1 — Executive Summary Layer**.
Methodology enhancement only: no authority model, evidence hierarchy, DECOR
requirements, closure criteria, ratification criteria, or work-unit
lifecycle semantics altered.

**Added:**

- Executive-summary governance position (§8): `TRANCHE_OPEN_SUMMARY.md`
  (fugue-tranche-open) and `TRANCHE_CLOSE_SUMMARY.md`
  (fugue-tranche-closure) are mandatory tranche records, informational and
  non-authoritative; the authoritative records remain the Session Log,
  DECOR, ADRs, Closure Records, and Ratification Records.
- Executive-summary precedence rule (§8): authoritative records govern;
  summaries may be corrected to match records, records never bend to
  summaries; differences surfaced per §5.
- Executive-summary mutability (§8): tranche-record mutability per §9 —
  mutable while open, protected on ratification.

## v1.3 — Canonical Work Item Identifiers (FM-M2) (2026-10-19)

Adopted per the methodology amendment **FM-M2 — Canonical Work Item
Identifiers**. Methodology enhancement only: no artefact renames, no
rewriting of historical records, no invalidated references; authority
model, evidence hierarchy, and lifecycle semantics unchanged.

**Added:**

- Canonical Work Item Identifier subsection (§9): the required
  **Backwards Compatibility** paragraph, binding every Fugue skill —
  historical tranche records, ADRs, DECOR artefacts, session logs, and
  closure records are not required to be rewritten; widely used
  historical identifiers (WU-3D, WU-8, RET-1) remain valid legacy
  aliases; for new work the canonical identifier is authoritative.
- Normative canonical format, usage rules (Canonical ID + Friendly Name
  for every new work unit), and alias semantics defined in
  `work-model.md` v1.2 §1.

## v1.4 — Authority Context Capture (FM-M3) (2026-10-19)

Recorded per the methodology amendment candidate **FM-M3 — Authority
Context Capture** (DRAFT — NOT ISSUED — NOT RATIFIED; trial candidate).
Methodology enhancement only: no authority model, evidence hierarchy,
DECOR requirements, closure criteria, ratification criteria, or
work-unit lifecycle semantics are altered.

**Added:**

- Authority Context Capture subsection (§2): at tranche open, an
  **Authority Context Review** is performed immediately after the formal
  opening interview and before DECOR generation — a plain-language
  restatement of the tranche's purpose plus the standing question for
  strategic, architectural, or conceptual context not yet visible in the
  records.
- Governance position: captured context is informational and
  non-authoritative; recorded under **Authority Context** (or **Opening
  Context Notes**); it creates no scope, creates no work units, alters no
  authority/evidence/DECOR/charter obligations unless later converted
  through normal governance processes.
- Trial carriage: first live application at the next tranche opening;
  ECOS-B unaffected (backwards compatible). Version alignment deferred to
  the post-ECOS-B combined FM-M1/FM-M2/FM-M3 review.

## v1.5 — Methodology ratification & version alignment (2026-10-21)

- FM-M1 (v1.2), FM-M2 (v1.3) and FM-M3 (v1.4) **ratified** — AD-FM-M12-R1
  (FM-M1/FM-M2; methodology set confirmed) and AD-FM-M3-R1 (FM-M3).
  Methodology set: FM-M1 Communication Layer · FM-M2 Identity &
  Traceability Layer · FM-M3 Interpretation Layer — complementary,
  non-hierarchical, usable together; none retired, superseded, or merged.
- Header aligned `Version: 1.0` → `1.5` per the ratification directive's
  version-alignment deferral (§7), resolved by ratification.
- §2 Authority Context Capture posture updated from trial candidate to
  ratified; the trial-status wording in the v1.2–v1.4 entries is retained
  as the historical record of each change's state at the time.
- No behavioural change: governance rules, evidence hierarchy, DECOR,
  closure, ratification, and lifecycle semantics are unchanged.

## v1.6 — Programme dormancy lifecycle extension (FM-M5) (2026-11-03)

- Adopted and applied the FM-M5 lifecycle capability: one new programme
  state **DORMANT**, two authority transitions (INTER-TRANCHE → DORMANT;
  DORMANT → INTER-TRANCHE), two record types (PROGRAMME-DORMANCY-<NN>,
  PROGRAMME-RESTART-<NN>) with canonical templates, and the **D-1 dormancy
  prohibition** (DORMANT ≠ RETIRED).
- New §9 subsection "Programme Lifecycle States and Dormancy (FM-M5)":
  state vocabulary, entry conditions C1–C4, marker priority for
  `programme-dormancy.md` (Priority-1, same ladder position as
  `active-tranche.md`), recording-not-mutation discipline, absence
  fallback, contradiction rule, and skill consumption summary.
- Canonical templates transcribed verbatim from M5-D2 §3.4.2/§3.4.3 as
  dispositioned by M5-D3 — no drift, no enhancement (AC-5).
- Explicitly not adopted, and excluded from the applied methodology: the
  closure-time generation provision (DP-4 severed — no skill generates
  dormancy artefacts) and any DORMANT → ACTIVE-TRANCHE edge (DP-3).
- Application transitions no programme; ADR-GOV remains unchanged (AC-6,
  AC-7). Application records:
  `chorais/.fugue/history/governance/FM-M5/APPLICATION-01/`. Basis: M5-D3
  (PARTIALLY ADOPT, AO-02); M5-D4 §4 (G-2) and §8 (AC-1…AC-7); applied
  under FM-M5-APPLICATION-01 (project-local skills only; global-skill
  promotion is a separate later authority act).
- Behavioural additions only — no existing governance rule is weakened:
  evidence hierarchy, DECOR, closure, ratification and mutation discipline
  are unchanged.

## v1.7 — Programme registry and discovery surface (2026-11-03)

- New §9 subsection "Programme Registry and Discovery
  (FM-M5-APPLICATION-02)": `.fugue/programmes/INDEX.md` established as the
  canonical programme-discovery surface — one-read discovery of programme
  existence and lifecycle state (ACTIVE / INTER-TRANCHE / DORMANT / CLOSED)
  without scanning individual programme state domains.
- Registry discipline recorded: derived-not-authoritative (state domains
  remain the only authoritative programme state); precedence on contradiction
  (state domain wins, discrepancy reported, refresh proposed — never
  self-healed); write points limited to the acts that change programme state;
  ownership attribution by authority act, not people-ownership structures
  (FM-M5 non-goal preserved).
- Dormancy semantics untouched (C-02): `programme-dormancy.md` remains the
  live Priority-1 marker in the programme's own state domain; the registry
  only makes dormant programmes discoverable.
- Documentation/consultation addition only — no existing lifecycle rule,
  dormancy rule or mutation rule is modified.
- Applied under FM-M5-APPLICATION-02 (project-local skills only). Records:
  `chorais/.fugue/history/governance/FM-M5/APPLICATION-02/`.

## v1.8 — Work-state and tranche lifecycle model (FM-M8) (2026-12-15)

- New §8 subsection "Project Working Artefact Lifecycle (FM-M8)":
  recognition of project working artefacts within existing record classes
  (no new record class, no new archive location); the amended O-1
  Authoritative Ownership Determination (ownership established only by an
  applicable Authority instrument or the owning programme's authoritative
  state-domain records; registry, future-concern register, provenance and
  directory proximity are recommendation-informing only; unresolved
  ownership routes to O-2 — retain without mutation, return for Authority
  determination); work-state transition authority discipline; and the
  ten-stage Work-State Preservation Pattern (controls, not permission).
- Adopted per the ratified FM-M8 directive
  (`.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`)
  under AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01 (issued by
  AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-ISSUE-01). Forward-only:
  no existing rule, record class, lifecycle or mutation discipline is
  modified or weakened; historical records are untouched.

## v1.9 — Production-surface conformance (FM-M9) (2026-12-21)

- New §8 subsection "Production-Surface Conformance (FM-M9)": the standing
  principle that a tranche SHALL NOT claim full delivery solely from passing
  unit/integration/golden/dark/mock/component suites where an authorised
  user would reasonably expect to exercise the capability through a
  production interface; role-appropriate surface selection (not CLI-specific,
  not universal access); the hard no-automatic-exposure prohibition;
  security/governance/platform/downstream-dependency precedence with
  explicit Authority-recorded exceptions; tranche-completion controls
  (TRANCHE-PROD01..PROD16 gates, PC-1..PC-6 classifications with PC-1 as
  the delivered-capability default and PC-5 as Authority-controlled with a
  successor acceptance obligation, TP-D01..TP-D10 deliverables, FM9-01..05
  assessment questions, E1..E9 evidence classifications); and golden/dark
  tests retained as legitimate evidence that do not independently prove
  end-user reachability.
- Adopted per the ratified FM-M9 methodology instrument
  (AUTHORITY-FUGUE-FM-M9-ROLE-APPROPRIATE-PRODUCTION-CONFORMANCE-METHODOLOGY-ADOPTION-01)
  and its promotion addendum
  (AUTHORITY-FUGUE-FM-M9-OFFICIAL-GOVERNANCE-AND-AGENT-SKILL-PROMOTION-ADDENDUM-01).
  Chorais records: `.fugue/history/governance/FM-M9/`.
- Forward-only: additive consultation guidance only — no existing rule,
  record class, lifecycle, mutation discipline, FM-M7 execution model or
  other methodology contract is modified or weakened; application is
  prospective only, with no retrospective reclassification of closed
  workstreams.
