# ECOS-F:7:3
# D-2 Candidate Consumption Report (S-1)

## Status

Deliverable of ECOS-F:7:3 (Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act).
This report records how persisted FF-EVOLUTION-CANDIDATE records are
consumed: the certified surfaces used, the gate sequence applied to
every candidate, and the fail-closed posture at every consumption
path.

## Certified Surfaces Only

Candidate consumption rides the CP-3-certified discovery estate. No
new retrieval mechanism was introduced:

```text
st.Enumerate(FF-EVOLUTION-CANDIDATE)   canonical enumeration (Stage 1)
st.Retrieve(FF-EVOLUTION-CANDIDATE/…)  record retrieval (Stage 2)
```

Both surfaces are the B-9 enumeration/retrieval estate accepted and
certified through ECOS-F:6 and revalidated at CP-3. The foundation
never reads record content through any side channel.

## The Consumption Gate Sequence

Every candidate passes the following gates in order; any failure is
terminal for the execution and never partial:

```text
G-1  population gate         the requested candidate must appear in the
                             canonical enumeration; an unenumerated
                             candidate denies content-free
                             (denialCandidateNotRealised; ADR-0126)
G-2  layer-1 revalidation    a stored candidate that fails contract
                             validation is an operational
                             inconsistency (fail closed, ET-class error)
G-3  change-type gate        Suggested Change field: the foundation
                             consumes StatusEvolution candidates only
                             (charter IS-3; recorded-not-enumerated
                             surface — see the disclosure below)
G-4  subject-class gate      the candidate Subject class must be in the
                             register-derived subject set (Subject typed
                             targets ∩ ratified status surfaces)
                             (E-REF-TYPING)
G-5  change-surface gate     the Suggested Change mapping must be
                             complete (to/direction present) and its
                             field must name the subject class's
                             register-declared status surface
                             (E-STATUS-FIELD-MISMATCH; fail-closed
                             parse otherwise)
G-6  evidence-class gate     the candidate Evidence class must be in
                             the register-derived Evidence typed-target
                             set (E-REF-TYPING; see the disclosure
                             below)
G-7  evidence-subject gate   the realised evidence record's Subject
                             surface must equal the candidate's subject
                             (E-EVIDENCE-SUBJECT-MISMATCH)
```

## Change-Type Gate Disclosure (charter-scoped)

The Change Type surface of the FF-EVOLUTION-CANDIDATE class is
recorded-not-enumerated in the register (IA-07 §9.3). The
ECOS-F:7 charter (IS-3) scopes the foundation to StatusEvolution
candidates — the surface ECOS-F:7:2 commissions. The gate is
therefore a charter-scoped implementation gate (the constant
`StatusEvolution`), never presented as a register enumeration. A
candidate carrying any other recorded change type fails closed with
E-CHANGE-TYPE-UNSUPPORTED.

## Evidence-Class Gate Disclosure (defence in depth)

The Stage-7 evidence-class gate sits behind the Store seam: the
layer-1 admission policy (IR-4 typed references) already rejects a
candidate whose Evidence typed target is outside the register-derived
set at Persist time. The gate is therefore unreachable via persisted
records — it is defence-in-depth for a hypothetical admission-policy
change, and the executable test exercises the store-admission
rejection directly. This is disclosed rather than silently claimed:
no test asserts an unreachable in-executor path as reachable.

## What Consumption Never Does

```text
no mutation        the candidate record is never written or advanced
no interpretation  Suggested Change values are observed verbatim; no
                   ladder arithmetic or rank comparison is performed
no grant           consumption produces evidence and a trigger-event
                   record; it grants nothing (INV-6)
no lifecycle       the RE-EVALUATE stage is not executed; the record
                   carries re_evaluation_executed: false verbatim
                   (E-10; lifecycle machinery remains ECOS-F:9 under
                   the ratified WI-6 WHAT/HOW separation)
```

## Denial Posture

Denied executions produce content-free denial outcomes: the request
echo, the governance provenance block and the denial reason — never
partial results, never denied content. Nothing persists for a denied
execution. Denial reasons are fixed constants
(candidate-not-realised / subject-not-realised /
evidence-not-realised / visibility-denied), never interpolated record
content.

## Conclusion

Candidate consumption is realised over the certified discovery estate
with a seven-gate fail-closed sequence, a disclosed charter-scoped
change-type gate and a disclosed defence-in-depth evidence gate. S-1
is satisfied.
