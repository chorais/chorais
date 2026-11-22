# ECOS-F:7:0
# D-8 Execution Roadmap & Recommendations (S-8 / A-8 / AC-17)

## Status

Deliverable of ECOS-F:7:0 Tranche Establishment & Planning Validation.
Recommendation for authority consideration — no work unit commissioned;
no authority self-granted.

## Recommended Execution Model (S-8)

```text
RECOMMENDED WORK UNITS (serial; candidates only):

:7:1  Knowledge Execution Infrastructure & Assessment Runtime
      WS-1. B-11 runtime (IA-07/IA-08 evolution/maturity/dissonance)
      over realised records; trust/visibility consumption on
      assessment paths; EBR/FBR + direct-test budget; invocation
      reachability via INV-1. NO persistence dependency.
      Gates: G-WS1, G-WS3.

:7:2  Determination Artefacts, Persistence & Status Evolution
      WS-2 + WS-3. F-F artefact model over the Store seam;
      status-evolution proposal behaviour; DI-4 direct tests
      MANDATORY; SD-1 restart discharge; provider equivalence.
      Depends: :7:1. Gates: G-WS1..G-WS3 + SD-1.

:7:3  Evolution Candidates & Mesh Foundations
      WS-4 + WS-5. Candidate flows (generation/assessment/re-
      evaluation/persistence/re-entry); candidate lifecycle records
      (WI-6/CA-3 ownership); B-2 residual consumption; R-6
      foundations. Depends: :7:2. Gates: G-WS1..G-WS3.

:7:4  Corpus Expansion, Conformance & CP-4 Preparation
      WS-6. :7 fixture classes; IA-07/IA-08 traceability; dark-path
      coverage; CP4-C1..C8 evidence consolidation; floors preserved.
      Depends: :7:1..:7:3.

:7:5  CP-4 Certification & Closing Truth Inspection
      WS-7. CP4-C1..C8 execution; M-5 verification; closure-readiness
      assessment. Requires certification-authority commissioning act.
      Depends: :7:4.

:7:V-01  Independent Validation Review
      Adversarial challenge of CP-4/M-5 (6:V-01 pattern). Depends:
      :7:5.

DEPENDENCIES: serial as above; zero external tranche dependency
(R-01 RR-8). CERTIFICATION GATES: G-WS1..G-WS4 (D-2). VALIDATION
GATES: per-work-unit disposition reviews; :7:5 certification;
:7:V-01 validation. RESTART OBLIGATIONS: SD-1 inside :7:2 (and any
subsequent store-touching unit); R-1 precondition standing.
```

## Execution-Readiness Recommendation (AC-17)

**ECOS-F:7 is EXECUTION-READY.**

Basis:

1. Charter approved; CP-4 ratified; conditions CA-1..CA-6 CLOSED
   (including G-3 DISCHARGED — persistence authority-cleared).
2. Baseline verified fresh this session: build PASS, vet PASS,
   18/18 packages ok (-count=1), registergen/behaviourgen -verify
   PASS @ `8f65060` — CP-1/CP-2/CP-3 floors hold, M-4 preserved.
3. Execution model complete: six execution areas (D-1), seven
   workstreams with six candidate work units and four gate classes
   (D-2), governance interpretation settled (D-3), determination
   lifecycle mapped (D-4), WI-6 operationalised (D-5), CP-4 evidence
   destinations planned (D-6), inheritance activation planned — DI-4
   expected to live-fire, SD-1/R-1 sequenced (D-7).
4. Zero external dependency; zero blocking risk; all planning
   exclusions (E-1..E-10) held.

Residual planning watch items (non-blocking):

```text
W-1  Register Revision 11 boundary: if F-F realisation needs register
     change beyond 42+1, a separate Authority decision is required
     (E-6 forbids :7 self-service).
W-2  DI-4 first live activation: budget direct tests in :7:2
     explicitly.
W-3  R-6 "foundations" wording must not drift toward distributed
     execution (EX-3/:9).
```

## Acceptance Criteria Coverage

AC-1..AC-4 (D-1, D-2); AC-5..AC-7 (D-3); AC-8..AC-10 (D-4, D-5);
AC-11..AC-13 (D-6); AC-14..AC-16 (D-7); AC-17 (this document).
AC-18: completion statement demonstrably true — see execution record.

## Completion

S-8 executed; D-8 complete. ECOS-F:7 remains in planning mode; no work
unit commissioned; all thirteen standing pauses remain unlifted.
