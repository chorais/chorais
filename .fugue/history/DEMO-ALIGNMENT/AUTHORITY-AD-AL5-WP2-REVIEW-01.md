# AUTHORITY DETERMINATION
## AD-AL5-WP2-REVIEW-01

**Programme:** DEMO-ALIGNMENT

**Tranche:** DEMO-AL:5 Demonstration Validation

**Work Package:** AL5-WP2 Demonstration Readiness Corrections

**Authority Basis:**
- AD-DEMO-AL5-OPEN-01
- AL5-WP1-COMMISSION-01
- AD-AL5-WP1-REVIEW-01
- AL5-WP2-REVIEW-INPUT.md 【1-daac42】
- AL5-WP2-CORRECTIONS.md
- AL5-WP2-EVIDENCE.md
- AL5-WP2-CAPABILITY-LEDGER.md
- AL5-WP2-ACCEPTANCE.md
- AL5-WP2-COMPLETION.md
- DA-P1 Truthfulness
- AL3-P1 .. AL3-P14
- FM-M7 Fugue-Fast Methodology

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Review Summary

The Authority has reviewed the AL5-WP2 completion submission.

The Authority finds that AL5-WP2 remained within its commissioned
scope and did not expand into a new implementation or capability
programme.

The work package remained focused on:

```text
Correction

Verification

Readiness
```

and produced evidence-backed outcomes for every commissioned
correction area. 【1-daac42】

The Authority further finds that:

```text
All four HIGH findings
identified during AL5-WP1

were directly addressed,

verified,

and revalidated.
```

【1-daac42】

---

# 2. Formal Findings Table

| Finding ID | Finding | Determination |
|------------|----------|---------------|
| F-29 | Shutdown journey corrected | SATISFIED |
| F-30 | Runtime shutdown completes | SATISFIED |
| F-31 | Runtime evidence parity restored | SATISFIED |
| F-32 | State-truthfulness defects corrected | SATISFIED |
| F-33 | Narrative corrections aligned | SATISFIED |
| F-34 | Capability non-regression demonstrated | SATISFIED |
| F-35 | Demonstration evidence chain complete | SATISFIED |
| F-36 | Alpha readiness upgraded | SATISFIED |

---

# 3. Review Questions

## Q-1

```text
Was the operator shutdown journey corrected?
```

### Determination

```text
YES
```

The Authority finds that:

```text
sutarti stop
```

now succeeds through the documented operator pathway and returns a
shutdown response without the previous proxy-misroute failure. 【1-daac42】

---

## Q-2

```text
Does the runtime terminate
when shutdown is requested?
```

### Determination

```text
YES
```

Runtime termination was demonstrated across two independent runtime
lifetimes, with process exit and closed service port verified. 【1-daac42】

---

## Q-3

```text
Does runtime-mediated execution
produce persistent evidence?
```

### Determination

```text
YES
```

The Authority finds that runtime execution now produces a persistent:

```text
chord_run_trace
```

artefact which is subsequently visible through provenance surfaces,
restoring the intended execution-to-evidence chain. 【1-daac42】

---

## Q-4

```text
Does the demonstration story
contain a complete evidence chain?
```

### Determination

```text
YES
```

The reviewed journey demonstrates:

```text
Start
→ Authenticate
→ Execute
→ Persist Evidence
→ Observe
→ Registry
→ Stop
```

without undocumented intervention. 【1-daac42】

---

## Q-5

```text
Were truthfulness defects corrected
without capability loss?
```

### Determination

```text
YES
```

The Authority finds no evidence that corrective actions reduced
capability and notes multiple recorded improvements. 【1-daac42】

---

## Q-6

```text
Does the corrected estate satisfy
AL3-P12?
```

### Determination

```text
YES
```

Recorded ledger:

```text
IMPROVED    7

UNCHANGED   3

REDUCED     0
```

with 391 post-correction verification tests passing. 【1-daac42】

---

## Q-7

```text
Can READY WITH RISKS
be upgraded to READY?
```

### Determination

```text
YES
```

The four findings responsible for the previous readiness cap:

```text
R-01
R-02
R-03
R-08
```

have been corrected, verified and evidenced.

No replacement HIGH finding was introduced. 【1-daac42】

---

# 4. Acceptance Review

## AC-1

R-01 corrected.

```text
PASS
```

【1-daac42】

---

## AC-2

R-02 corrected.

```text
PASS
```

【1-daac42】

---

## AC-3

R-03 corrected.

```text
PASS
```

【1-daac42】

---

## AC-4

R-04 through R-10 dispositioned.

```text
PASS
```

【1-daac42】

---

## AC-5

No capability regression introduced.

```text
PASS
```

【1-daac42】

---

## AC-6

Validation evidence captured.

```text
PASS
```

【1-daac42】

---

## AC-7

Affected journeys rerun successfully.

```text
PASS
```

【1-daac42】

---

## AC-8

Confidence posture reassessed.

```text
PASS
```

【1-daac42】

---

# 5. Capability Preservation Review

The Authority specifically reviews AL3-P12.

The Authority determines:

```text
Capability Before
<
Capability After
```

supported by:

```text
7 IMPROVED

3 UNCHANGED

0 REDUCED
```

and therefore finds:

```text
AL3-P12
SATISFIED
```

without escalation. 【1-daac42】

---

# 6. Residual Risk Review

The Authority reviews the residual findings remaining from AL5-WP1.

The Authority determines:

```text
R-11
R-12
R-13
R-14
R-15
R-16
```

remain:

```text
Bounded

Known

Non-blocking
```

for Alpha Demonstration readiness. 【1-daac42】

Special consideration was given to:

```text
R-15
```

the `_error_payload` recursion defect.

The Authority finds:

- the defect remains recorded;
- the defect was not exercised during corrective validation;
- the corrected shutdown pathway no longer depends upon it;
- the defect does not presently invalidate demonstrated readiness. 【1-daac42】

Accordingly:

```text
R-15
=
CARRIED RISK
```

and not a readiness blocker.

---

# 7. Demonstration Readiness Gate

The Authority reviews:

```text
Start

Authenticate

Execute

Observe

Stop
```

and finds all five gate conditions evidenced. 【1-daac42】

Therefore:

```text
Demonstration Readiness Gate
=
PASSED
```

---

# 8. Alpha Readiness Determination

The Authority revisits the earlier determination:

```text
READY WITH RISKS
```

The evidence now demonstrates:

```text
Operator lifecycle complete

Evidence chain complete

Truthfulness preserved

Governance enforced

Shutdown corrected
```

【1-daac42】

Accordingly:

```text
ALPHA READINESS
=
READY
```

---

# 9. Work Package Determination

The Authority accepts:

- the corrections record;
- the evidence bundle;
- the capability ledger;
- the acceptance submission;
- the completion submission.

The Authority therefore determines:

```text
AL5-WP2
=
ACCEPTED
```

and

```text
AL5-WP2
=
CLOSED
```

---

# 10. Tranche Determination

The Authority finds that DEMO-AL:5 has now successfully completed:

```text
Validation

Confidence Assessment

Corrective Execution

Readiness Establishment
```

No remaining tranche objective is outstanding.

Accordingly:

```text
DEMO-AL:5
=
COMPLETE
```

and:

```text
DEMO-AL:5
=
CLOSED
```

---

# 11. Commit Control Determination

The restriction established by:

```text
AD-AL5-WP1-REVIEW-01 §8
```

is hereby lifted.

The Authority determines:

```text
COMMIT AUTHORISED
```

### Commit Scope

Include:

```text
AL5-WP1 estate

AL5-WP2 estate

Corrective code changes

Corrective documentation changes

Proving tests

Session records
```

【1-daac42】

### Build Churn Decision

The Authority determines:

```text
chorais/web/static/
```

shall be:

```text
EXCLUDED
```

from the corrective tranche commit.

Rationale:

```text
The build output was generated during
AL5-WP1 validation,

is not part of the corrective scope,

and would introduce unrelated noise
into the readiness corrective record.
```

【1-daac42】

### Noise Files

The standing exclusion list:

```text
AUDIT_SUMMARY.txt
FINAL_VERIFICATION.txt
_diag_golden.py
activate.sh
artefacts.txt
audit.jsonl
cognition-existing.txt
doc-files.txt
documentation-files.txt
sky_blue.json
uv.lock
vis.json
```

shall remain excluded. 【1-daac42】

---

# 12. Programme Position

The Authority records:

```text
DEMO-AL:3
CLOSED

DEMO-AL:5
CLOSED

ALPHA READINESS
READY
```

The estate is now authorised for Alpha Demonstration activity.

---

# 13. Successor Direction

Future work should proceed under:

```text
ALPHA-DEMO
```

authority rather than further DEMO-ALIGNMENT correction work unless new evidence necessitates reopening alignment review.

---

**DETERMINATION:** APPROVED

**WORK PACKAGE:** ACCEPTED

**WORK PACKAGE:** CLOSED

**TRANCHE:** COMPLETE

**TRANCHE:** CLOSED

**ALPHA READINESS:** READY

**COMMIT STATUS:** AUTHORISED

**NEXT AUTHORITY EVENT:**
ALPHA-DEMO Opening Review

---
END OF DETERMINATION

---

*Filed verbatim 2026-11-25 under AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 RN-1
(ruling issued in-session 2026-11-25; filing gap recorded in
DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §8.1). Commit receipt: b3bdfc2c.*
