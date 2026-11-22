# ECOS-F:7:0
# D-3 Governance Boundary Report (S-3 / A-4)

## Status

Deliverable of ECOS-F:7:0 Tranche Establishment & Planning Validation.
Operational interpretation only — clarity, not implementation (S-3);
no runtime behaviour created (C-4).

## Operational Interpretation (AC-5)

### Schema ≠ Governance

```text
Interpretation for :7 execution:
  The record schema (Register Revision 11, 43 classes) can REPRESENT
  status, proposals, assessments and determinations. It cannot DECIDE
  them. An F-F record carrying a proposed status is a fact about a
  proposal; it is not a status change. Governance outcomes enter the
  estate only through authority-recorded determinations.

Execution consequence:
  EA-2 artefact modelling must distinguish schema-represented state
  (proposed/assessed/determined provenance fields) from governance
  outcomes. No code path may write a governance outcome into a record.
  Certification surface: CP4-C4.
```

### Engines Propose, Governance Decides

```text
Interpretation for :7 execution:
  B-11 assessment, status-evolution emission and candidate flows are
  PROPOSING behaviours: they produce proposal/assessment artefacts
  with provenance. Deciding behaviours (accepting, promoting,
  demoting, granting) belong exclusively to governance authority
  acts, outside the runtime.

Execution consequence:
  Every :7 runtime output is classifiable as: read (inherited),
  assessment (new, proposing), or proposal (new, proposing). No :7
  runtime output class is "decision". Certification surface: CP4-C4;
  evidence form: proposal-provenance verification (CA-2).
```

### Assessment Never Grants (D-7 — new doctrine)

```text
Interpretation for :7 execution:
  Assessment surfaces (evolution, maturity, dissonance evaluation)
  never mutate record status, never issue grants, never create
  governance outcomes — they emit assessment artefacts and candidates.
  This extends the certified Discovery Never Grants / Query Never
  Grants posture to the assessment plane.

Execution consequence:
  Grant-path searches must cover assessment/evolution surfaces, not
  just discovery/query. No-cache tests extend to assessment-path
  trust consumption. Certification surface: CP4-C4 with CA-2 forms.
```

## Proposal-versus-Outcome Distinction (AC-7)

```text
PROPOSAL (runtime may produce):
  - assessment artefact  (IA-07/IA-08 output with provenance)
  - evolution candidate  (pipeline entry with provenance)
  - status-evolution proposal (proposed state transition record)
  Each carries: origin (engine), time, inputs, trust posture at use.

OUTCOME (runtime must NEVER produce):
  - status change of any record
  - trust grant, visibility grant, authority grant of any kind
  - determination acceptance/rejection
  - registry-mode surface (§16 remains fail-closed, EX-6)

The distinction is mechanical, and therefore testable: a proposal is
data awaiting governance; an outcome is enforced state. CP4-C4
certifies that no :7 code path produces the latter.
```

## Boundary Verification Against Inherited Posture

```text
Discovery Never Grants (D-5)   unchanged; certified :6 posture.
Query Never Grants (D-6)       unchanged; certified :6 posture.
Assessment Never Grants (D-7)  NEW plane, same pattern — the tranche's
                               central certification objective
                               ("Knowledge May Propose Change while
                               Knowledge Does Not Grant Change").
Trust Never Cached (D-3)       TR-EVAL-AT-USE at every consumption
                               point including assessment paths.
Visibility Evaluated At Access (D-4) at every read including
                               evolution-pipeline consumption.
```

## Completion

S-3 executed; AC-5, AC-6, AC-7 satisfied; D-3 complete. Interpretation
documented; nothing implemented. ECOS-F:7 remains in planning mode; all
thirteen standing pauses remain unlifted.
