# ECOS-F:7:C-01
# D-5 Doctrine Assessment (CE-5)

## Status

Deliverable of ECOS-F:7:C-01 Charter Evaluation. Evaluation only (C-8):
determine whether D-1..D-7 are executable, testable and evidence-
producing rather than merely declarative.

## D-1..D-7 Review (AC-5)

```text
D-1  Schema != Governance
     EXECUTABLE. Precedent: 6:5 CP3-C4 live-runtime verification;
     6:V-01 VV-5 adversarial search (0 grant paths). For :7 the
     schema boundary is exercised the moment status-evolution
     proposals touch F-F records: schema records proposals;
     governance decides outcomes.

D-2  Engines Propose, Governance Decides
     EXECUTABLE. The charter itself operationalises it: IS-3 says
     "proposals", IS-4 routes candidates "through the ordinary
     execution pipeline"; EX-8/EX-9 prohibit the grant side.
     Evidence form: proposal-artefact provenance checks +
     zero-grant-path searches (6:3/6:5 precedent).

D-3  Trust Never Cached
     EXECUTABLE NOW. Verified in lattice:
     internal/behaviour/trust_test.go — TestTrustNoCache (no-cache
     verification T-3); TR-EVAL-AT-USE (ADR-0134 D-4). :7 extends
     the same test obligation to assessment-path trust consumption.

D-4  Visibility Evaluated At Access
     EXECUTABLE NOW. Verified in lattice:
     internal/behaviour/visibility_test.go —
     TestVisibilityAssertionNoCache (no-cache verification T-7);
     VIS-EVAL-AT-ACCESS (ADR-0133 D-3). Extends unchanged.

D-5  Discovery Never Grants
     EXECUTABLE — certified at :6 (CP3-C7; Discovery Never Grants).

D-6  Query Never Grants
     EXECUTABLE — certified at :6 (CP3-C7; Query Never Grants).

D-7  Assessment Never Grants   [NEW doctrine introduced by this draft]
     EXECUTABLE-BY-EXTENSION, NOT YET EVIDENCED. No prior
     certification surface exists (verified: the phrase appears only
     in this draft and its R-01 antecedent). It is the correct
     doctrine for :7 — it is the knowledge-model analogue of D-5/D-6
     and the precise runtime statement of "Knowledge Does Not Grant
     Change". To become evidence-producing, the charter should carry:
     (a) grant-path searches extended to assessment/evolution
         surfaces (precedent 6:3/6:5);
     (b) no-cache tests for assessment-path trust consumption
         (precedent TestTrustNoCache);
     (c) proposal-vs-outcome distinction tests for IS-3/IS-4 paths.
     This is condition C-2's business; recommended strengthening in
     D-8.
```

## Executability Summary

```text
Already evidenced    D-3, D-4, D-5, D-6 (certified test + search
                     precedent).
Evidenced pattern    D-1, D-2 (live-runtime verification precedent;
                     :7 re-executes it on new surfaces).
New obligation       D-7 — doctrine-correct, executable-by-extension,
                     requires explicit charter evidence obligations
                     to avoid being merely declarative.
```

## Declarative-Only Risk

The only doctrine at risk of declarative-only status is D-7, because it
has no existing certification estate. The draft does not yet name the
executable evidence form for any of D-1..D-7 (it states obligations,
not tests). This is exactly readiness condition C-2; the evaluation
recommends acceptance **with strengthening** (see D-8): the charter
should bind the evidence forms — grant-path searches, no-cache tests,
proposal-provenance checks — as charter-level certification requirements,
mirroring how the :6 charter carried executable no-cache/search
obligations into 6:3/6:5.

## Determination

**D-1..D-7: doctrine obligations are executable, testable and evidence-
producing in principle, with D-7 requiring explicit evidence-form
binding** (recommendation to the C-2 condition disposition). No doctrine
is unsound; no doctrine conflicts with a standing doctrine.

## Completion

CE-5 executed; D-5 complete. ECOS-F:7 remains NOT OPENED; no charter
approved; all thirteen standing pauses remain unlifted.
