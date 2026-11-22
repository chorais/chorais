# ECOS-F:7:3
# D-1 Evolution Candidate Runtime Report (S-1)

## Status

Deliverable of ECOS-F:7:3 Evolution Candidates & Mesh Re-Evaluation
Foundations, commissioned under Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act
(Fugue-Fast AF-2, second instance; recorded in-session, AUTHORISED FOR
EXECUTION). Charter scopes IS-4, IS-5 and IS-6 mapped to commission
scopes S-1..S-7; milestone M-5 active; certification target CP-4
active. This report records the re-evaluation foundation runtime: the
executable `foundation` behavioural surface that consumes persisted
FF-EVOLUTION-CANDIDATE records, integrates the certified B-11
assessment runtime, resolves governance linkage and persists
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS trigger-event artefacts.

## Runtime Reality

One new behavioural kind was realised as executable runtime capability
in the additive package `internal/evolution/` (module
`github.com/chorais/lattice`, six source files):

```text
foundation   re-evaluation foundation execution (S-1..S-6)
```

The kind is hosted on the approved invocation estate:

```text
internal/invocation/  KindFoundation ("foundation")
cmd/lattice           foundation dispatch (production CLI)
```

Invocation-reachability is demonstrated by a live CLI smoke execution
during this session (D-7 §Live Invocation Evidence); the surface is
not test-only.

## The Foundation Pipeline (S-1..S-6)

The foundation executor (`FoundationExecutor.Execute`) serves request
documents of the closed grammar:

```text
request:
  id: <identity>
  foundation:
    candidate:  {target_class, identifier}   (persisted FF-EVOLUTION-CANDIDATE)
    trigger:    <register-declared closed trigger enum member>
    record:     {id, recorded_at}
```

Execution stages, all through production runtime paths:

```text
 1  candidate enumeration gate    Stage-1 population check (ADR-0126)
 2  candidate retrieval           + layer-1 revalidation
 3  change-type gate              charter IS-3: StatusEvolution only
 4  subject resolution            register-derived subject-class gate
 5  change-surface gate           Suggested Change completeness +
                                  status-field match
 6  subject retrieval + status    stored surface observed as stored;
    observation                     drift recorded, never failed
 7  evidence retrieval + binding  evidence-subject binding gate
 8  realised view build           subject + evidence, read-only
 9  visibility at access          B-7 where ratified surfaces exist
10  trust at use                  B-6, fail-closed to None
11  B-11 assessment integration   certified assessment surface
                                  executes fresh; outcome echoes
                                  verified, digest carried
12  governance linkage            canonical enumeration; act-proposal
                                  equality; evidence, never a grant
13  FD record persistence         round-trip verified, fail-closed
```

Every gate is register-derived at executor construction and fails
closed: the candidate-class gate is the ratified FF-EVOLUTION-CANDIDATE
class (charter IS-4; ACA-09 D-3); the subject gate is the
register-derived Subject typed targets intersected with the ratified
single-status-surface classes (FA-ASSERTION, ADR-0115 F1-D5;
FA-RELATIONSHIP, ADR-0118 D-8) — the same derivation the certified
:7:2 propose surface applies; the evidence gate is the register-derived
Evidence typed targets; the trigger set is the register-declared
Trigger Class enum of FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS
(ADR-0132 D-4 closed positive set, INV-8 amendment-locked); the
record-class and outcome-class sets are the register-declared enums of
the same FD class. Construction fails closed if any register-derived
gate is empty or absent, or if the register source moves off Register
Revision 11.

## Candidate Consumption (S-1)

The candidate is consumed exclusively through the certified
Enumerate/Retrieve surfaces (B-9 estate, CP-3 certified). A candidate
outside the realised canonical enumeration denies content-free before
any retrieval occurs (ADR-0126 posture). A retrieved candidate is
revalidated against the layer-1 contract; an invalid stored candidate
is an operational inconsistency and fails the execution closed.

## Assessment Integration (S-2)

The foundation integrates the certified :7:1 B-11 assessment surface —
it executes the assessment, never reimplements it. The assessment
request identity is derived deterministically from the foundation
request identity (`<foundation-id>-assessment`); the integrated
assessment executes fresh against the same store and its deterministic
outcome supplies the digest (SHA-256 over `type|subject|detail`
proposal lines — identity-independent by construction), the proposal
count and the trust resolution. The outcome echo is verified field by
field; an assessment outcome that does not echo the executed request
is an operational inconsistency and fails the execution closed. A
visibility denial inside the integrated assessment denies the
foundation execution content-free (ADR-0133 D-9); any other assessment
denial is an operational inconsistency.

A zero-basis evolution assessment (no FF-EVOLUTION-STATE records in
the estate) is lawful: the assessment emits zero proposals with a
digest over the empty proposal set — deterministic and deterministic
to reproduce.

## Governance Doctrine Posture

Every foundation execution evidences:

```text
Schema ≠ Governance                    the FD record is lineage evidence,
                                       never authority
Engines Propose / Governance Decides   the runtime assembles inputs and
                                       records a trigger event; it decides
                                       nothing (INV-2, INV-6)
Assessment Never Grants                no execution path grants authority
Trust Never Cached                     trust resolved at use, per execution
Visibility Evaluated At Access         B-7 consumed at access, per execution
```

## Conclusion

The evolution candidate runtime exists as executable,
invocation-reachable, register-faithful runtime capability. Persisted
candidates are consumed through certified retrieval surfaces, the
certified assessment surface is integrated (not reimplemented),
governance linkage is resolved as recorded history, and a
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS trigger-event record is
persisted with round-trip verification. S-1 is satisfied.
