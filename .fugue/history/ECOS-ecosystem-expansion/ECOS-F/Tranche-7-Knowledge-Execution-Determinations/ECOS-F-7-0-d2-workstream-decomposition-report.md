# ECOS-F:7:0
# D-2 Workstream Decomposition Report (S-2 / A-2)

## Status

Deliverable of ECOS-F:7:0 Tranche Establishment & Planning Validation.
Decomposition into workstream and work-unit CANDIDATES only — no
candidate work unit is commissioned (S-2 constraint); commissioning is
an Authority act.

## Workstreams (AC-3, AC-4)

```text
WS-1  B-11 Assessment Runtime
      Decomposes IS-1/EA-1: evolution, maturity and dissonance
      assessment behaviour over realised records (IA-07/IA-08),
      consuming certified read paths and B-6 trust machinery.

WS-2  Determination Artefacts & Persistence
      Decomposes IS-2/EA-2: F-F determination/proposal/assessment
      artefact types; persistence via the certified Store seam;
      register integration WITHOUT modifying Register Revision 11
      (E-6) — new artefact realisation follows the :3-class register
      process if any schema change is required, which is an Authority
      matter.

WS-3  Record Status Evolution Proposals
      Decomposes IS-3/EA-3: status-evolution proposal emission and
      governed state progression representation — proposals only,
      never grants.

WS-4  Evolution Candidate Flows
      Decomposes IS-4/EA-4: candidate generation, assessment,
      re-evaluation, persistence through the ordinary pipeline;
      candidate lifecycle record ownership (CA-3).

WS-5  B-2 Residual & Mesh Foundations
      Decomposes IS-5 + IS-6 / EA-5 + EA-6: evolution-pipeline
      consumption of ladder outcomes; mesh re-evaluation foundations.

WS-6  Corpus, Traceability & CP-4 Preparation
      Certification-corpus expansion, IA-07/IA-08 traceability, CP4
      evidence consolidation (mirrors the 6:4 pattern).

WS-7  CP-4 Certification & Validation
      Certification execution + independent validation (mirrors
      6:5/6:V-01 pattern) — separate future commissions.
```

## Work-Unit Candidates (RECOMMENDATIONS ONLY — not commissioned)

Following the settled serial pattern (establishment → infrastructure →
behaviour → corpus/cert-prep → certification → validation):

```text
:7:1  Knowledge Execution Infrastructure & Assessment Runtime (WS-1)
      Candidate content: B-11 runtime realisation, IA-07/IA-08
      execution, trust/visibility consumption on assessment paths,
      EBR/FBR coverage, invocation reachability.
      Depends on: baseline only (all certified).

:7:2  Determination Artefacts, Persistence & Status Evolution
      (WS-2 + WS-3)
      Candidate content: F-F artefact model; Store-seam persistence;
      status-evolution proposal behaviour; DI-4 direct tests
      MANDATORY (internal/store touched); SD-1 restart discharge;
      provider equivalence maintenance.
      Depends on: :7:1 (assessment artefacts feed determination
      model); G-3 DISCHARGED (CA-1) — authority-cleared.

:7:3  Evolution Candidates & Mesh Foundations (WS-4 + WS-5)
      Candidate content: candidate generation/assessment/re-evaluation/
      persistence; candidate lifecycle records; B-2 residual
      consumption; R-6 foundations.
      Depends on: :7:2 (artefact persistence seam live).

:7:4  Corpus Expansion, Conformance & CP-4 Preparation (WS-6)
      Candidate content: discovery/query-regression corpus retention
      plus new :7 fixture classes; IA-07/IA-08 traceability; dark-path
      coverage; CP4-C1..C8 evidence consolidation.
      Depends on: :7:1..:7:3.

:7:5  CP-4 Certification & Closing Truth Inspection (WS-7)
      Candidate content: CP4-C1..C8 execution; M-5 verification;
      closure-readiness assessment. Certification-authority act
      required.
      Depends on: :7:4.

:7:V-01  Independent Validation Review
      Candidate content: adversarial challenge of CP-4/M-5 claims
      (mirrors 6:V-01). Commissioned only after :7:5.
```

## Dependencies (AC-4)

```text
:7:1 -> baseline (no blocking dependency; floors certified)
:7:2 -> :7:1; DI-4/SD-1/R-1 activate
:7:3 -> :7:2
:7:4 -> :7:1..:7:3
:7:5 -> :7:4 (certification authority act)
:7:V-01 -> :7:5
External: none — no :8/:9/:10/:11 dependency (R-01 RR-8 verified)
```

## Certification / Validation Gates

```text
Gate G-WS1  EBR/FBR + repository truth for all new behaviour (CP-2
            floor discipline) before any :7 work unit closes.
Gate G-WS2  SD-1 restart equivalence re-demonstrated after any store
            change (before :7:2 closes).
Gate G-WS3  Grant-path search + no-cache evidence per CA-2 forms on
            every behaviour work unit.
Gate G-WS4  CP-1/CP-2/CP-3 revalidation (CP4-C5) at certification.
```

## Completion

S-2 executed; AC-3 and AC-4 satisfied; D-2 complete. All work-unit
content above is recommendation for authority consideration — nothing
is commissioned. ECOS-F:7 remains in planning mode; all thirteen
standing pauses remain unlifted.
