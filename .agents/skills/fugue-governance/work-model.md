# Fugue Work Model

Version: 1.3

> **v1.3 (2026-12-15):** Added the Tranche Session Log section (§1, FM-M8)
> — narrative-only session-log scope, path+locator evidence citation,
> governed evidence placement, and the mid-tranche establishment
> procedure. Work-state lifecycle addition only: no Work Unit field,
> state, disposition or closure semantics are altered.

> **v1.2 (2026-10-19):** Added the Canonical Work Item Identifier
> (§1, FM-M2) — globally unique
> `<Programme>-<Tranche>:<WorkUnit>[:<Variant>]` identifiers with friendly
> names for new work; historical identifiers remain valid legacy aliases.
> Methodology enhancement only: no artefact renames, no invalidated
> references.

Purpose:
Defines the Fugue Work Unit governance object.

This document is a reference model.
It is not a workflow.
It is not invoked directly.

Sessions that create, execute, evidence, verify, reconcile,
validate, or close Work Units load and obey this model.

Current consumers:
- work sessions under an active tranche
- fugue-reconcile
- future: fugue-verify
- future: fugue-closure


# 1. Definition
## Work Unit

A Work Unit is the authoritative governance contract for one unit
of executable work within an open tranche.

A Work Unit records:

```
Identity
Authority
Scope
Non-Goals
Constraints
Risks
Expected Outputs
Evidence Requirements
Evidence Recovered
Open Decisions
```

for the work it governs.

A Work Unit answers:

```
What work is authorised?
Under what authority?
Within what constraints?
What outputs are expected?
What evidence must exist?
What remains undecided?
How will reconciliation evaluate it?
```

A Work Unit is authoritative for its declared scope while its
tranche is open and its state permits execution.

All governed execution is interpreted against the active Work Unit
and the DECOR that motivates it.

A Work Unit is declarative.

It records intent, authority, constraints, recognised risk,
expected outputs, and governance-grade evidence.

It does not record implementation detail.

Implementation narrative belongs to the tranche session log.
Implementation itself belongs to the codebase.

Work Unit creation, state transitions, authority changes, reconciliation outcomes, and material governance observations must be recorded in the owning tranche session log.

Implementation detail remains outside the Work Unit and outside the governance record unless required as evidence.

### Tranche Session Log (FM-M8)

Adopted 2026-12-15 per the methodology amendment **FM-M8 — Work-State and
Tranche Lifecycle Model** (ratified directive:
`.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`).
Session-log recording rules only: no Work Unit field, state, disposition,
closure rule or authority semantics are altered.

**Scope.** The tranche session log records the execution and governance
narrative: work-unit creation, implementation transitions, authority
changes, material governance observations, reconciliation outcomes,
evidence references, and acceptance/closure milestones. It SHALL NOT
duplicate the implementation evidence corpus.

**Evidence citation.** Every substantial evidence artefact outside the
session log is cited by exact repository path and a stable evidence
identifier or locator, plus its originating work unit, relevant authority
instrument, validation or acceptance status, and digest where preservation
requires it. Evidence is never duplicated into the session log.

**Evidence placement.** Substantial evidence uses existing governed record
locations (programme records, `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`,
approval-gated `docs/` locations, working state). A new working-artefact
population is not created by default where an existing governed record
location is suitable; a substantial in-flight artefact without a compliant
home requires a narrow Authority working-surface determination.

**Mid-tranche establishment.** Where an open tranche has no session log,
establishment is disclosed, never backfilled: record the tranche identity
anchor, disclose that no opening log exists, and cite the
pre-establishment records that cover the missing period. Historical
content is never retrospectively duplicated or rewritten, and the
active-tranche Working-State record remains authoritative throughout.

## Canonical Work Item Identifier (FM-M2)

Adopted 2026-10-19 per methodology amendment **FM-M2 — Canonical Work
Item Identifiers**. Methodology enhancement only: it renames no
historical artefact and invalidates no prior reference.

Tranche-local identifiers (`WU-1`, `WU-2`, `WU-3D`, `RET-1`) collide
across a programme corpus and become progressively harder to search,
reference, and reason about as completed tranches accumulate. Every Work
Unit therefore carries a canonical work-item identifier:

```
<Programme>-<Tranche>:<WorkUnit>[:<Variant>]
```

- `<Programme>-<Tranche>` — the recorded programme and tranche
  identifiers joined by a hyphen (for example `ECOS-A`). Identifiers may
  themselves contain hyphens; the colon is the authoritative separator.
- `<WorkUnit>` — the work-unit segment (`1`, `2`, `R1`).
- `[:<Variant>]` — optional variant segment (`ECOS-A:3:D`).

Examples:

```
ECOS-A:1
ECOS-A:2
ECOS-A:3:D
ECOS-A:8
ECOS-A:9
ECOS-A:10
ECOS-A:R1
```

Usage rules:

- Every new Work Unit carries a **Canonical ID** and a **Friendly
  Name**:

  ```
  ECOS-A:3:D   Convergence Implementation
  ECOS-A:R1    Retirement Implementation
  ```

- For new work, the canonical identifier is authoritative and a
  historical-style label is optional.
- References may include both forms where helpful:
  `ECOS-A:3:D (WU-3D)`.
- Where a historical work item already has a widely used identifier
  (for example `WU-3D`, `WU-8`, `RET-1`), that identifier remains a
  valid **legacy alias** for its canonical identifier. Legacy aliases
  are never rewritten out of historical records.
- The record filename convention (§2) is unchanged; the canonical ID is
  recorded inside the Work Unit, not minted as a rename.

The backwards-compatibility guarantee binding all Fugue skills is
recorded in the Governance Core (§9, Canonical Work Item Identifiers).

---

# 2. Work Unit Ownership

Every Work Unit belongs to exactly one authoritative scope.

The active authoritative scope should be discoverable from the project's governance records and may be projected into .fugue/state/active-scope.md for operational use.

The working-state projection is evidence of the active scope, not the source of governance authority. 

A Work Unit lives at:

```
history root/<BRANCH_NAME>/<TRANCHE_ID>/work-units/<UNIT-ID>-work-unit.md
```

The UNIT-ID is the charter work-unit identifier
(for example N2), not a session identifier.

The Work Unit record also carries its canonical work-item
identifier (§1, FM-M2). The file-naming convention is unchanged;
historical files are not renamed.

A Work Unit must never belong ambiguously to multiple tranches.

Cross-tranche references are citations only.

Superseded working-state projections and staging mirrors are
retired after preservation is verified. The authoritative record
lives in programme records.

# 3. Work Unit Structure — The Five Links

Every Work Unit must make the following chain explicit and cited:

```
Charter
   ↓
DECOR
   ↓
Work Unit
   ↓
Evidence
   ↓
Reconciliation
```

- Charter — the charter section that authorises the work, plus the
  verbatim authority grants (A1/A2/A3 where applicable) that bear on it.
- DECOR — the DECOR anchor plus the Design / Extension / Constraint /
  Opportunity / Risk items that motivate the unit (DECOR model §10).
- Work Unit — this document: scope, non-goals, constraints, risks,
  expected outputs.
- Evidence — recorded evidence artefacts with verified locators.
- Reconciliation — the disposition assigned at reconcile time.
  Empty until reconciled; never pre-filled.

A Work Unit that cannot cite its Charter and DECOR links
must not govern execution.

# 4. Required Fields

Every Work Unit records:

```
Identity          canonical work-item ID (FM-M2) and friendly name,
                  unit ID (legacy alias where inherited), owning
                  tranche, DECOR anchor, model version, status,
                  record location, results location
Authority         verbatim authority grants that bear on the unit,
                  charter provenance tier, sequencing decisions with
                  dates, conditions attached to acceptance
Traceability      the five-link table (§3)
Scope             what the unit delivers
Non-Goals         what the unit must not do
Constraints       binding constraints, each cited to its source
Risks             recognised risks with status
                  (OPEN / RESOLVED / CARRIED FORWARD), each cited
Expected Outputs  outputs the unit must produce, each verifiable
Evidence          where evidence must be recorded (results path,
Requirements      fixtures path) and what form it must take
Evidence          evidence recovered so far, each item cited as
Recovered         <artefact path> <locator> and verified against source
Open Decisions    unresolved decisions, each with options and the
                  decision authority
```

Evidence-link media-span completeness (guidance): the Evidence
link should consider connecting its full media span — code
citations, validation transcripts, evidence JSON, and contract
records.

Every determination in a Work Unit is labelled:

```
KNOWN      supported by direct, cited evidence
INFERRED   supported by reasoning from cited evidence;
           the reasoning is stated
UNKNOWN    not established; recorded as Unknown
```

# 5. Work Unit States

### Status Authority

The authoritative Work Unit status shall be recorded
within the Work Unit mutation history.

Status references appearing elsewhere within the
Work Unit (headers, summaries, identity tables,
or projections) are informative projections.

Where disagreement exists:

Mutation History
    >
Projected Status

The mutation-history record is authoritative.

---

A Work Unit progresses through the following states.

## Draft

Unit defined.

Not authorised.

No execution force.

A Draft unit must not drive implementation.

## Authorised

Authority captured (verbatim where required).

The unit may govern execution.

## Active

Currently governs ongoing work.

All evidence produced belongs to it.

## Complete

All expected outputs exist and their evidence is recorded.

Awaiting reconciliation.

## Reconciled

Every declared item has received a reconciliation disposition.

No unresolved item remains.

# 6. Work Unit Lifecycle

Draft ↓ Authorised ↓ Active ↓ Complete ↓ Reconciled

State transitions require evidence.

No state may be skipped.

A Complete unit found lacking evidence at reconciliation
returns to Active; the finding is recorded in the
reconciliation evidence.

On tranche ratification the Work Unit becomes protected
as a programme record (record-class model); amendment only
with explicit user approval.

# 7. Work Unit Authorisation

Authorisation occurs through recorded authority.

For tranche work units:

- the tranche charter authorises the unit's existence;
- A-grants captured at tranche opening authorise the unit's
  precondition-bearing work;
- sequencing and posture decisions are captured as
  user statements with dates.

Authorisation authority is recorded in the Work Unit and in
programme records (the tranche session log).

After authorisation:

```
the Work Unit may govern execution.
```

Unit-scoped standing-pause lifts bind through their own exclusion
clauses. The Work Unit quotes and applies those exclusions
verbatim as scope boundaries.

# 8. Work Unit Mutation

An Active Work Unit may evolve while its tranche remains open.

Allowed changes:

```
Additional evidence recovered
Additional risks recognised
Additional open decisions
Scope adjustments authorised by recorded authority
```

Prohibited:

```
Silent changes
Retrospective edits
Scope growth without authority
History rewriting
```

Every mutation records:

```
What changed
Why
Authority
Evidence
```

Executor sessions may add evidence, risks, and open decisions,
disclosed in the tranche session log.

Scope and authority changes require tech-lead authority.

Authority-consumption calculus for design forks: baseline-separable
forks resolve by evidence within standing grants; authority-gated
forks require recorded authority; non-gating forks may ride through
completion OPEN with options and a decision authority (consistent
with §4 Open Decisions).

# 9. Evidence Discipline

Every claim cites `<artefact path> <locator>`.

Uncited claims are invalid.

Locators must be verified against the source at point of use.

Locators recovered from prior artefacts, handoffs, or session
summaries are treated as unverified until re-checked.

Resumption discipline — claims extension: handoff claims,
especially negative claims, require direct-read falsification at
resumption.

Canonical work-item identifiers (FM-M2) are globally unique across
the programme corpus; new work items are cited by canonical ID
(both forms may be shown where helpful, for example
`ECOS-A:3:D (WU-3D)`).

Legacy aliases (for example `WU-3D`, `WU-8`, `RET-1`) are
tranche-local: a bare alias is never cited alone; the cited row or
section disambiguates it.

Evidence locations are fixed by the tranche ruling
(test results under `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`;
fixtures under `tests/fixtures/<purpose>/`).

Any change that alters runtime behaviour on certified surfaces
requires an authority decision before implementation
(the behavioural-effect boundary).

Acceptance-oracle precedence: where a unit ports or replays a
recorded methodology, the accepted recorded corpus or derivation
is the acceptance oracle. Hand-written fixtures that contradict
it are corrected (surfaced, never absorbed). Machine-readable
oracles are replayed directly, without transcription.
Shared-construction call sites assert per-row parity.

Derivation-provenance rule: a recorded derivation is replayed
read-only via its recorded executable implementation
(cite `<script> <locator>`); re-implementation requires disclosed
divergence plus an oracle check.

Evidence-artefact anti-transcription: counts are generated from
recorded execution outputs (scripts, transcripts), never
hand-typed.

Derived-locator hazard: single-line locators are never derived
from search-tool block ranges; derive-then-verify is not
verification.

# 10. Work Unit Reconciliation

Reconciliation evaluates every declared item of the Work Unit.

No declared item may be ignored.

Each item receives one work-item disposition.

## Work Unit Dispositions

Allowed dispositions:

```
RECORDED
PARTIAL-RECORDED
UNRECORDED
UNDECLARED
DEFERRED
```

A reconciliation record must cite evidence.

Deferred items are routed only to destinations evidenced by
recorded rulings or user statement.

# 11. Work Unit Closure Rule

A Work Unit cannot be considered reconciled until:

```
Every Expected Output has evidence.

Every Open Decision is resolved by recorded authority.

Every Risk is resolved, carried forward, or deferred,
with citation.

Every Constraint is confirmed, lifted, or carried forward.

The Reconciliation link is filled.
```

No category may be omitted.

# 12. Work Unit Relationship To DECOR

Work Units do not define DECOR.

DECOR governs Work Units.

Every Work Unit references the DECOR items that motivated
its existence.

Work produces evidence.

Evidence updates DECOR disposition at reconciliation.

# 13. Work Unit Relationship To Authority

Authority may:

```
Authorise Work Units
Mutate Work Units
Resolve Open Decisions
Reconcile Work Units
```

Authority does not bypass DECOR or the tranche charter.

Authority grants are never merged, normalised, or summarised
into broader permission than recorded.

Authorised changes must still be recorded.

# 14. Anti-Hallucination Rules

Work Units record only:

```
Evidence
Authorised decisions
Declared scope
```

Never:

```
Invent Expected Outputs
Invent Evidence
Invent Authority
Invent Open Decisions
Invent Reconciliation outcomes
Upgrade an unmet precondition silently
```

Unknown is valid.

Unrecorded is valid.

Fabricated completeness is prohibited.

# 15. Worked Example — W-1 (N2 Governance Ingress Writer)

The first Work Unit executed under this model is the HITL-3
Batch N unit realising charter work unit N2 — Governance
Metadata Materialisation.

```
history root/HITL-3/Batch-N/work-units/N2-work-unit.md
```

It demonstrates the five links:

```
Charter       N2 deliverables; A3 "Governance ingress writer
              APPROVED"; sequencing accepted 2026-10-06
DECOR         DECOR-X.9.1 routed item (R5/CR-08/D2/E5);
              rulings N-R2, N-R5, N-R7
Work Unit     N2-work-unit.md
Evidence      code sites and Batch M reconciliation rows,
              cited and source-verified
Reconciliation pending (assigned by fugue-reconcile)
```

Observation recorded from the worked example: the Required
Fields (§4) and Evidence Discipline (§9) encode the information
the first execution repeatedly required.
