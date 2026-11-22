# ECOS-F:7:0
# D-7 Inheritance & Activation Assessment (S-7 / A-7)

## Status

Deliverable of ECOS-F:7:0 Tranche Establishment & Planning Validation.
Practical execution implications of IO-1..IO-7 for future :7
implementation work. Planning only — nothing executed.

## DI Obligations (AC-14)

```text
DI-1  Graph separation (context)       Binding context; no :7 trigger.
                                       Preserved by construction: :7
                                       adds artefact classes, does not
                                       merge graphs.

DI-2  Untyped-reference surfaces       Binding context; :7 artefacts
                                       must use typed references per
                                       the register discipline.

DI-3  Multiplicity posture             Binding context; candidate and
                                       determination cardinalities must
                                       respect the established posture.

DI-4  BINDING with live trigger        EXPECTED TO ACTIVATE in :7.
                                       Trigger: modification of
                                       internal/contract/gen OR
                                       internal/store. F-F persistence
                                       (IS-2/EA-2) will almost
                                       certainly touch internal/store
                                       (new artefact types over the
                                       Store seam). Consequence: DIRECT
                                       TESTS ARE MANDATORY for every
                                       affected surface — no indirect
                                       coverage (the rule that the :5
                                       trigger never met will meet its
                                       first live exercise in :7).
                                       Planning: :7:2-class work units
                                       must budget direct-test
                                       deliverables explicitly.
```

## SD-1 Implications (AC-15)

```text
Trigger   store-semantics change (new artefact classes, new fields,
          new ordering surfaces).
Plan      Any :7 work unit touching the Store seam carries an SD-1
          restart discharge: phase battery across fs/sqlite/postgres
          with compare-phase equivalence (21-phase/12-compare
          machinery, certified :6). R-1 precondition applies BEFORE
          any restart/verify run: PostgreSQL availability must be
          confirmed first; postgres verify-disposal runs LAST; sqlite
          requires parent dir. Restart equivalence for NEW artefact
          classes is a CP4-C6 certification requirement, so the SD-1
          discharge belongs inside implementation work units, not
          only at certification.
```

## Trust-Posture Implications (AC-16)

```text
IO-7 / :6 SI-1 verbatim: TRUST-USE-DECISION resolved per call from
B-6 ASSESS; never stored; divergent postures fail closed to None;
TR-EVAL-AT-USE (ADR-0134 D-4).

Execution implications for :7:
1. Assessment paths (B-11) consume trust exactly as discovery/query
   do — per call, no memoisation, no cache-bearing fields.
2. CA-2 binds executable no-cache tests on the NEW surfaces
   (TestTrustNoCache pattern extension).
3. Trust posture must be recorded in proposal/assessment provenance
   (the posture AT USE), which is metadata about consumption — not a
   cached decision.
4. Visibility (D-4) at every read in the evolution pipeline; no-cache
   tests likewise (TestVisibilityAssertionNoCache pattern).
```

## Store-Semantics Impact Planning (S-7 focus)

```text
Expected touch surface    internal/store (artefact registration),
                          possibly internal/contract/gen (if artefact
                          contracts are generated).
Likely activation         DI-4 (mandatory direct tests) — HIGH
                          probability; SD-1 (restart discharge) — HIGH
                          if store semantics change; R-1 — always, as
                          a precondition of SD-1 runs.
Mitigation sequencing     Implement artefact persistence behind the
                          existing Store seam interface; minimise
                          semantic change to EXISTING record paths so
                          CP-3 discovery/query equivalence is
                          untouched (C-7/C-8 preservation).
Ordering                  New artefact classes first, behaviour
                          surfaces second, so certification exercises
                          persistence over stable semantics.
```

## Register Note (E-6 boundary)

Register Revision 11 must NOT be modified by :7 work (E-6). If F-F
artefact persistence requires register-class realisation beyond the
current 42+1, that is a register-authority matter for a separate
Authority decision — flagged here as a planning watch item, not a plan.

## Completion

S-7 executed; AC-14, AC-15, AC-16 satisfied; D-7 complete. ECOS-F:7
remains in planning mode; all thirteen standing pauses remain unlifted.
