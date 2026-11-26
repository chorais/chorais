# REGISTRY-ARCHITECTURE — Programme Open Report

> Working State (Governance Core §8). Created by `programme-open` Phase 10
> on 2026-11-25. Phase 7 was approved with amendments by
> AD-REGISTRY-ARCHITECTURE-A1; all six amendments are applied to the
> programme estate (A1 disposition §8 Required File Updates: programme
> charter, completion model, debt register, programme map, this report).

---

## 1. Authority and Evidence Sources

| Source | Locator |
|---|---|
| Opening determination AD-REGISTRY-ARCHITECTURE-OPEN-01 (verbatim receipt) | `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md` |
| Amendment disposition AD-REGISTRY-ARCHITECTURE-A1 (verbatim receipt, incl. REVISED COMPLETION MODEL, TRANCHE DESIGNATORS, TRANCHE ARTEFACTS, PROGRAMME GUIDING STATEMENT) | `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md` |
| FCQR register (readiness, ownership model, successor rule) | `.fugue/future/fcqr/INDEX.md` |
| FCQR cycle close (ratified readiness) | `.fugue/future/fcqr/AUTHORITY-AD-FCQR-CYCLE-CLOSE-01.md`; INDEX §FCQR Opening Cycle Record |
| Standing-constraint family B1–B9 | `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B; `.fugue/future/fcqr/INDEX.md` Stream E |
| Programme registry | `.fugue/programmes/INDEX.md` |
| Repository context | `.fugue/codebase-guide.md` · `.fugue/repository-map.md` · `.fugue/fugue-config.yaml` |
| Governance Core v1.7 | `.agents/skills/fugue-governance/SKILL.md` |

## 2. Historical Discovery Summary

Full detail: `programme-inputs.md`. Headlines:

- **Inherited debt:** none routed to this programme. FCQR concerns remain
  FCQR concerns (Amendment A6 recorded in the debt register §1).
- **Inherited constraints:** B1–B9 standing-constraint family in force
  (B7 protected areas and B9 additive baseline directly bind programme
  records); RA-P1..P5 principles and §8 non-goals from the determination.
- **Inherited pauses:** none against this programme. ECOS and ADR-GOV
  remain OPEN · DORMANT (adjacent; not obligations of this programme).
- **Inherited expectations:** FCQR readiness READY (ratified
  AD-FCQR-CYCLE-CLOSE-01) — this opening is the recorded next authority
  event; governing design objective (§5 of the determination); RA-CORE:1
  corpus-review deliverable; no-second-deep-dive success condition.
- **Successor inputs:** SAC-1..SAC-5 corpora (locations catalogued in
  `programme-inputs.md` §5).
- **Contradictions:** none detected. Naming note: FCQR's event label
  `REGISTRY-ARCHITECTURE-01` corresponds to the issued act
  `AD-REGISTRY-ARCHITECTURE-OPEN-01` (same opening event).

## 3. Interview Summary

Phase 4 interview content was supplied authoritatively by the opening
determination and confirmed (with amendments) at Phase 7 by
AD-REGISTRY-ARCHITECTURE-A1:

- **Identity:** programme REGISTRY-ARCHITECTURE; architecture specification
  programme (no implementation); state OPEN · INTER-TRANCHE.
- **Purpose:** recover, extract, formalise, specify the canonical registry
  architecture — Model, Taxonomy, Contracts, Relationships, Federation
  Rules, Compliance Rules — independent of language, runtime, platform,
  implementation.
- **Intended outcomes:** twelve versioned specification artefacts across
  five tranches (RA-CORE:1..RA-FED:5) plus the corpus review.
- **Major constraints:** RA-P1..P5; explicit non-goals; B-family standing
  constraints; protected areas approval-gated.
- **Successor expectation (A4):** outputs expected to become authoritative
  inputs to ECOS-F, Registry Fabric, Lattice Runtime, Multi-Lattice, future
  registry implementations; commissioning any successor is a separate
  authority act.

## 4. Completion Model

CC-1..CC-7 per the Authority's REVISED COMPLETION MODEL — reproduced
verbatim in `programme-completion-model.md`; all UNSATISFIED at opening.
Amendment provenance: CC-3 (A1), CC-6 (A2), CC-7 (A3); CC-6 note records
that A2's cross-family relationship rules are subsumed by "Related" and
carried into RA-TAX:2/RA-REL:3 chartering.

## 5. Generated Artefacts

| Artefact | Class | Path |
|---|---|---|
| Opening determination receipt | Programme record | `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md` |
| Amendment disposition receipt | Programme record | `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md` |
| Programme charter | Programme record | `.fugue/history/REGISTRY-ARCHITECTURE/programme-charter.md` |
| Programme completion model | Programme record | `.fugue/history/REGISTRY-ARCHITECTURE/programme-completion-model.md` |
| Programme debt register | Programme record | `.fugue/history/REGISTRY-ARCHITECTURE/programme-debt-register.md` |
| Programme map | Programme record | `.fugue/history/REGISTRY-ARCHITECTURE/programme-map.md` |
| Programme inputs (discovery) | Working state | `.fugue/state/REGISTRY-ARCHITECTURE/programme-inputs.md` |
| Tranche map | Working state | `.fugue/state/REGISTRY-ARCHITECTURE/tranche-map.md` |
| Programme open report (this file) | Working state | `.fugue/state/REGISTRY-ARCHITECTURE/programme-open-report.md` |
| Registry row (refresh 47) | Derived registry | `.fugue/programmes/INDEX.md` OPEN · INTER-TRANCHE |

## 6. Confidence Assessment

```text
Confidence Score: 93
Confidence Level: HIGH
```

Positive signals: explicit verbatim authority acts (opening + amendments);
ratified FCQR readiness with no governance blocker; no mutation conflict
(no pre-existing state domain or history directory); standing-constraint
corpus located with citations; amendment application verified against the
A1 Required File Updates list.

## 7. Uncertainties and Assumptions

- **Assumption:** programme id `REGISTRY-ARCHITECTURE` (determination
  header); FCQR's `REGISTRY-ARCHITECTURE-01` is treated as the act/event
  label, not the programme id.
- **Assumption:** the B1–B9 family is treated as corpus-level standing
  constraints (recorded in force), not DEMO-ALIGNMENT-specific; per-item
  applicability to tranche work is determined at tranche open.
- **Assumption:** the A1 disposition's REVISED COMPLETION MODEL supersedes
  the opening-draft CC set; CC-6's "Related" is read as subsuming A2's
  cross-family relationship rules (recorded as a note, not a silent merge).
- **Unknown:** none material to programme opening.

## 8. Mutation Statement

No protected area was modified. `archive/` untouched. No tranche opened; no
implementation authorised. Working-state files created only within
`.fugue/state/REGISTRY-ARCHITECTURE/`; programme records created only within
`.fugue/history/REGISTRY-ARCHITECTURE/`; registry row added by the open act
itself (R-2).

*End of open report.*
