# Tranche DECOR — FM-M6-T1

```text
Programme:    FM-M6 — DECOR Model Conformance (methodology programme)
Tranche:      FM-M6-T1 — DECOR Model Conformance
DECOR anchor: DECOR-FM-M6.1 (DECOR Conformance Tranche Activation)
              activated 2026-11-19 by FM-M6-T1 Authority Record
Authority:    FM-M6-T1 Authority Record (user grant, verbatim)
Location:     .fugue/history/governance/FM-M6/FM-M6-T1/
Predecessor:  none (independent methodology tranche; not attached to ECOS-F)
Structure:    five-section per fugue-governance/decor-model.md §3 —
              this DECOR is the first tranche DECOR to conform to the
              model this tranche establishes
```

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| M6-R1 | Five-lens conformance is binding for future tranche DECORs | From the effective date of the fugue-tranche-open v1.9 amendment, all newly opened tranches generate DECORs with explicit Design / Extensions / Constraints / Opportunities / Risks sections per decor-model §3; "no category may be omitted" (§9). |
| M6-R2 | Historical DECORs are not retrofitted | Tranche DECORs predating this ruling (ECOS-A through ECOS-F:1, FM-M5 M5-T1) remain as recorded. They are protected per decor-model §4/§7. Their five-lens status is a recorded observation, not a defect requiring repair. |
| M6-R3 | Active-DECOR remediation is by §7 mutation only | Where an active tranche DECOR predates the amended template, conformance is achieved through a dated, append-only §7 mutation recording what/why/authority/evidence. Existing sections are never rewritten in place. Applied in this tranche to ECOS-F:2. |
| M6-R4 | Identifier disambiguation | `FM-M6` as used by this tranche denotes the DECOR Model Conformance methodology programme per the FM-M6-T1 Authority Record. `FM-M6-CANDIDATE` (project scope / themes future concern) is unaffected and not pursued. |

---

## Design

Intended outcomes of FM-M6-T1:

- Close the structural gap between `fugue-governance/decor-model.md`
  §3/§9 (five mandatory DECOR sections) and the divergent tranche-DECOR
  shape prescribed by `fugue-tranche-open` Phase 5 and its artefact
  template — the root cause of Risks and Opportunities lenses being
  absent from every ECOS tranche DECOR.
- Bring the one active tranche DECOR (ECOS-F:2) into five-lens
  conformance through a lawful §7 mutation.
- Establish a reconciliation surface that can verify five-section
  conformance going forward (`fugue-reconcile` checklist).

### Objectives

- O-1: `fugue-tranche-open` v1.9 emits five-section tranche DECORs.
- O-2: `fugue-reconcile` verifies DECOR five-section conformance.
- O-3: ECOS-F:2 DECOR carries explicit Risks and Opportunities sections
  via dated mutation.

### Success Criteria

- SC-1: All edits applied to `fugue-tranche-open/SKILL.md` (Phase 1 read
  list, Phase 5, Phase 6, artefact template, changelog v1.9) and
  `fugue-reconcile/SKILL.md` (checklist, changelog v1.3) are internally
  consistent with decor-model §3.
- SC-2: The ECOS-F:2 DECOR mutation block is append-only, dated, and
  records what/why/authority/evidence (§7), sourced by citation (charter
  §12; TA-08 D-6).
- SC-3: No historical or protected record is modified.
- SC-4: FM-M6-T1 records form a complete open→implement→reconcile→close
  evidence chain.

### Planned Work Streams

- WS-1: `fugue-tranche-open` amendment (Option 1).
- WS-2: `fugue-reconcile` checklist alignment (Option 1, part 6).
- WS-3: ECOS-F:2 DECOR mutation + working-state mirror + session-log
  entry (Option 2).
- WS-4: FM-M6-T1 reconciliation and closure pass.

## Extensions

Authorised growth beyond inherited scope. This tranche has no inherited
scope (independent methodology tranche); all work streams are extensions
authorised by the FM-M6-T1 Authority Record:

| ID | Extension | Source | Authority |
|---|---|---|---|
| E-1 | Modify `chorais/.agents/skills/fugue-tranche-open/SKILL.md` (v1.8 → v1.9) | Authorised | FM-M6-T1 Authority Record, Option 1 |
| E-2 | Modify `chorais/.agents/skills/fugue-reconcile/SKILL.md` (v1.2 → v1.3) | Authorised | FM-M6-T1 Authority Record, Option 1 |
| E-3 | Append dated mutation to ECOS-F:2 DECOR.md + working mirror + ECOS-F:2 session log | Authorised | FM-M6-T1 Authority Record, Option 2 |
| E-4 | Create FM-M6 programme domain, state domain, and registry row | Authorised | FM-M6-T1 Authority Record, Programme Placement |

## Constraints

Binding limitations:

- Standing pauses carried unlifted (ECOS corpus): ADR-RX-01, cluster
  authority, xm8 digest
  `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`,
  HITL-3, O-R10, certified-surface rule, byte-identity, six-peer shape,
  protected-area rules.
- Historical/protected records are immutable; all ECOS-F:2 and prior
  tranche records are modified only where Option 2 explicitly authorises
  (append-only mutation + append-only session-log entry).
- ECOS-F:2 contract authority (ADR-0140 chain, Canonical Contract
  Register, charter) is not touched; E2-R1..E2-R4 remain PROPOSED pending
  implementation commissioning; ECOS-F:2:1 remains uncommissioned.
- Skill changes are project-local (`chorais/.agents/skills/`); the
  global `~/.agents/skills/` corpus is untouched (RC-F4 remains a
  separate authority decision).
- Registry writes occur only at R-2 write points (FM-M6 open and close).
- Lattice repository is untouched.

## Opportunities

Recognised but non-mandatory work (never closure obligations):

- O-OP-1: A future five-lens conformance sweep over the ECOS-F:1
  reconciliation/inheritance evidence could re-express closed items in
  DECOR-model vocabulary for cross-tranche analytics. Source: observed
  during this tranche's investigation. Not scheduled; no destination
  committed.
- O-OP-2: `work-model.md` §3 already binds work units to the five lenses
  via DECOR model §10; once tranche DECORs conform, work-item traceability
  could be audited end-to-end in a future methodology tranche. Source:
  `fugue-governance/work-model.md` L190-191. Not scheduled.

## Risks

Recognised uncertainty:

- R-1: Template-driven change means tranches opened after v1.9 will not
  be shape-comparable with pre-v1.9 historical DECORs. Mitigation: M6-R2
  records historical DECORs as observations, not defects; the lens
  mapping pattern introduced by the ECOS-F:2 mutation (Option 2) is the
  documented bridge for reading legacy shapes.
- R-2: The ECOS-F:2 mutation could be misread as authorising ECOS-F:2
  implementation work. Mitigation: the mutation block itself records the
  boundary (governance-shape change only; no work unit commissioned;
  charter authority unchanged), and the ECOS-F:2 session-log entry
  repeats it.
- R-3: Identifier collision with FM-M6-CANDIDATE could cause a future
  reader to conflate the two. Mitigation: disambiguation ruling M6-R4 +
  Authority Record surfaced-tension section.

---

## DECOR Lifecycle

```text
Activated:  2026-11-19 (FM-M6-T1 Authority Record)
Active:     2026-11-19 — governed WS-1..WS-4 execution
Reconciled: 2026-11-19 (FM-M6-T1-RECONCILIATION-REPORT.md)
Ratified:   2026-11-19 (FM-M6-T1-CLOSURE-01.md)
Archived:   protected on tranche closure (FM-M6-T1-CLOSURE-01.md)
```

## End Of Tranche DECOR — FM-M6-T1
