# ECOS-F:2 — Open Summary

```text
Tranche:        ECOS-F:2 — Persistence Portability & Provider Validation
Opened:         2026-11-19
Authority:      TA-11 (verbatim: TA-11-successor-tranche-opening-authority-determination.md)
DECOR anchor:   DECOR-ECOS.8
Predecessor:    ECOS-F:1 — CLOSED WITH CONDITIONS 2026-11-19 (SUCCESSFUL)
Records:        .fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/
Methodology:    Canonical FM-M2 identifiers — work units ECOS-F:2:N,
                milestones ECOS-F:2:M-N (TA-11 D-6; colon form made
                canonical by the FM-M2 Tranche Identity & Work Unit
                Naming Clarification, 2026-11-19)
```

## Objective (TA-11 D-2)

Prove that Filesystem, SQLite and PostgreSQL all satisfy:

```text
Canonical Contract Register
↓
Generated Types
↓
Generated Validators
↓
Generated Fixtures
↓
Certification Framework
```

without provider-specific interpretation — establishing that Lattice has a
persistence architecture, not merely a filesystem implementation.

## Scope (TA-11 D-5)

Included: SQLite provider; PostgreSQL provider; cross-provider
certification; provider equivalence (behaviour, validation, certification);
operational evidence (results capture, verification discipline,
certification output). CA-1 restart/re-read validation carried in (D-4).

Excluded unless separately authorised: Discovery, Understanding,
Collections, Relationships, Governance Runtime, Mesh, Federation.

## Inheritance (TA-11 D-3/D-4)

IC-1 CCR-STAGE-1..42 · IC-2 CC-4 naming flags · IC-3 CC-5 (C-R7, OC-5) ·
IC-4 AQ-2 envelope evolution · IC-5 results-capture discipline · CA-1
restart/re-read validation — all OPEN, TRACKED, EXPLICIT; never silently
lapsed.

## Opening Preconditions

8/9 MET. **P9 PENDING**: no charter-of-record yet — TA-11 D-7 defers
charter assembly and work-unit definition to the ECOS-F-2 planning
activity. No work-unit execution is authorised until ECOS-F-2:1+ are
defined by that planning activity.

## Success Criteria (interim — pending charter)

See `DECOR.md` §Exit Expectations (INTERIM): work units executed with
records + tests + results artefacts; cross-provider certification with
provider/validator verdict agreement; CA-1 evidenced; inherited items
discharged or explicitly routed; complete record set.

## Standing Pauses

Inherited programme pauses carried unlifted (see session log §5). TA-R3
exclusion pauses retired (TA-10 D-4); excluded domains out of scope via
TA-11 D-5. No pause was lifted by this opening.

## Transition Confidence

```text
Score: 60 (MEDIUM-HIGH)
+15 closure evidence · +15 inheritance explicit · +10 methodology ·
+10 continuity · +10 scope coherence · -10 charter pending (P9)
Decoupling: no pause blocks opening; execution awaits ECOS-F-2 planning.
```
