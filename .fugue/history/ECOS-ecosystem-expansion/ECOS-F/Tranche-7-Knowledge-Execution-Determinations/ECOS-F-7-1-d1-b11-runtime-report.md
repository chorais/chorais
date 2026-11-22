# ECOS-F:7:1
# D-1 B-11 Runtime Report (S-1, S-2, S-6, S-7)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime, commissioned under the
approved ECOS-F:7 charter (IS-1; M-5 active; CP-4 active target).
Implementation authority: assessment runtime only (E-1..E-10 held
throughout; Register Revision 11 unchanged; DI-4 not triggered — no
`internal/store` change was made).

## Runtime Realisation

B-11 Assessment Runtime exists as executable, invocation-reachable runtime
behaviour in `lattice/internal/assessment/`:

```text
assessment.go   Executor; register-derived subject gates; Execute
                pipeline (stages 0–8); posture enumeration; trust
                resolution at use (query-certified posture).
request.go      B-11 request document parsing: closed key sets
                (id/assessment/subject; target_class/identifier),
                node-faithful duplicate-key detection, closed assessment
                enum, register-derived subject-class gate, ET-1
                structural violations on channel "assessment-request".
assess.go       Basis model (enumeration tallies, subject-matched
                records, verbatim basis extraction) and the three
                assessment surfaces (evolution / maturity / dissonance).
outcome.go      Deterministic outcome model, proposal rendering,
                assessment digest, content-free denial outcomes,
                envelope decoding and RecordReference subject extraction.
assessment_test.go    In-package tests, filesystem provider (T-1..T-12).
provider_test.go      Black-box provider equivalence (T-13..T-16).
```

Integration with the approved invocation estate (S-7):

```text
internal/invocation/invocation.go   KindAssess ("assess") added to the
                                    behavioural-kind const block.
cmd/lattice/main.go                 "assess" dispatch in run(); assess
                                    executor registration in
                                    behaviourCommand; usage line
                                    "lattice assess ... (B-11, ECOS-F:7:1)".
```

A live CLI invocation (`go run ./cmd/lattice assess -provider filesystem
-location … -file request.yaml`) was executed during the session and
returned a deterministic assessment outcome: the surface is
invocation-reachable through the production command, not test-only (AC-5;
T-evidence in D-7).

## Register-Derived Subject Gates (S-1)

The per-kind subject-class gate is derived from register authority at
executor construction — never hardcoded, never widened runtime-side:

```text
evolution   Subject typed targets of FF-EVOLUTION-STATE
            → FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM
maturity    Subject typed targets of FF-MATURITY-EVIDENCE → FA-ENGRAM
dissonance  Subject typed targets of FF-DISSONANCE-EVIDENCE → FA-ENGRAM
```

A request subject class outside the ratified set fails closed with ET-1
`E-REF-TYPING` (e.g. maturity against FA-ASSERTION). A register amendment
re-derives the gate at construction.

## Basis Classes (canonical enumeration order)

```text
evolution   FF-EVOLUTION-STATE
maturity    FF-EVOLUTION-EVIDENCE, then FF-MATURITY-EVIDENCE
            (alphabetical — deterministic, provider-independent)
dissonance  FF-DISSONANCE-EVIDENCE
```

## Assessment Surfaces (presence-based, never numeric)

- **evolution** — FF-EVOLUTION-STATE records realised against the subject
  propose `EVOLUTION-ASSESSMENT-PROPOSAL`; the observable basis carries
  each state's Usage Count / Unique Users / Challenge Count / Corroboration
  Count verbatim (IA-07 §5.3 example-grade Magnitude fields are free
  scalars; the runtime never grades them).
- **maturity** — FF-MATURITY-EVIDENCE and FF-EVOLUTION-EVIDENCE records
  realised against an FA-ENGRAM subject propose
  `MATURITY-ASSESSMENT-PROPOSAL` (IA-08 §4.2, §7.2 — maturity evaluators
  consume evaluation evidence, not direct observation). The maturity axis
  remains governance-configured; the runtime records the basis verbatim
  and never grades (IA-08 §4.4, §7.4).
- **dissonance** — FF-DISSONANCE-EVIDENCE records propose
  `DISSONANCE-ASSESSMENT-PROPOSAL` (IA-08 §5.2, §5.3), explicitly
  independent from maturity (IA-08 §5.5).

A surface with no realised basis proposes nothing: a zero-proposal
assessment is a lawful completed outcome, never a failure.

## Dead-Behaviour Posture (S-1)

No dead runtime behaviour, no test-only behaviour, no unreachable
assessment path: the executor is registered on the production invocation
surface, all three assessment kinds execute through production runtime
paths, and the maturity/dissonance subjects (FA-ENGRAM) execute with their
access posture recorded as governance-configured — never resolved
runtime-side — so they are live, not dead (visibility gate applies exactly
where the ratified B-7 ACCESS handlers exist: FA-ASSERTION, FA-COLLECTION).

## Exclusions Held

No determination persistence (E-1), no F-F persistence (E-2), no
record-status mutation or advancement (E-3/E-4), no governance grant paths
(E-5/E-6), no evolution-candidate persistence (E-7), no registry mode
(E-8), no repository operations (E-9), Register Revision 11 unchanged
(E-10). Production code contains zero `Persist` calls (grep-verified);
execution is read-only over the store.
