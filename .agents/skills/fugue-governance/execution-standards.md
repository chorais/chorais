# Fugue Execution Standards

Version: 1.0

Purpose:

Define the minimum implementation standards
for authorised work.

The Execution Model defines how work proceeds.

Execution Standards define what constitutes
an acceptable implementation outcome.

This document is language-agnostic.

It applies equally to:

- Python
- C#
- Java
- C++
- Rust
- Bash
- PowerShell
- TypeScript

and any future execution environment.

Execution Standards supplement:

- work-model.md
- execution-model.md

They do not replace them.

---

# Fundamental Principle

Validation does not determine
implementation completeness.

Validation only determines whether
the tested behaviour matches the
implemented behaviour.

A passing test suite may therefore
validate:

- a real implementation
- a partial implementation
- a simulated implementation
- a placeholder implementation

The implementation itself must
therefore be evaluated.

---

# 1. Real Behaviour Principle

Prefer:

Real behaviour

over

Simulated behaviour.

Prefer:

Implemented capability

over

Represented capability.

A system should perform the thing
it claims to perform.

Where this is impossible,
the limitation must be explicit.

---

# 2. No Placeholder Completion

Work must not be considered complete
when critical execution paths contain:

- NotImplemented
- TODO execution branches
- temporary return values
- placeholder handlers
- unreachable implementation stubs
- fake success responses

unless these were explicitly authorised.

Placeholders are implementation evidence.

They are not implementation completion.

## Authorised Placeholders

### Placeholder Lifetime

Any placeholder explicitly authorised
to exist must carry a recorded removal
expectation.

At minimum, the placeholder record must
identify one of:

- removal within the current work unit
- removal later in the current tranche
- removal by a specifically identified
  successor tranche
- removal by a specifically identified
  future programme stream

Unbounded placeholders are prohibited.

A placeholder without a recorded
retirement path is considered an
undispositioned implementation liability.

### In-Tranche Placeholders

A placeholder scheduled for removal
within the current tranche must be:

- recorded in tranche state
- linked to a work unit, authority
  decision, or implementation stream
- reviewed during reconciliation

No in-tranche placeholder may survive
tranche closure.

If reconciliation identifies an
unfinished in-tranche placeholder,
the placeholder becomes a reconciliation
finding and must receive one of:

- implementation before tranche closure
- explicit authority reclassification
- successor routing

A placeholder may not silently cross
the tranche boundary.

### Future-Scheduled Placeholders

A placeholder intentionally scheduled
outside the current tranche must be
recorded within:

.fugue/future-scheduling/

using a destination file associated with
the future programme stream.

Examples:

.fugue/future-scheduling/ECOS.md

.fugue/future-scheduling/GOV.md

.fugue/future-scheduling/RC.md

Future scheduling does not require
work-unit-level precision.

The destination may be:

- initiative-level
- megatranche-level
- programme-stream-level

provided the future owner and intended
implementation domain are identifiable.

The purpose of future scheduling is
coordination and visibility.

It is not an implementation commitment.

### Reconciliation Rule

Reconciliation must review every
recorded placeholder.

For each placeholder determine:

- implemented
- legitimately deferred
- incorrectly deferred
- unresolved

No placeholder may disappear silently.

Every placeholder must have either:

- implementation evidence
- successor routing
- a recorded authority decision
- 
---

# 3. Loud Failure Principle

Unsupported behaviour must fail loudly.

Acceptable:

- explicit rejection
- explicit refusal
- explicit unsupported-operation error
- explicit governance refusal

Unacceptable:

- silent success
- silent degradation
- fabricated outputs
- hidden fallback behaviour

Loud failure is preferable to
simulated success.

---

# 4. Mock Discipline

Mocks exist to support:

- testing
- isolation
- validation
- experimentation

Production capabilities must not rely
upon mocks unless explicitly authorised.

A test validating mock behaviour is
evidence only of the mock.

It is not evidence of a real capability.

---

# 5. Stub Discipline

Stubs may exist:

- during implementation
- during experimentation
- during staged delivery

Stubs must be identified as stubs.

Stubs must not be described as
implemented capability.

Where stubs remain:

their scope
their limitation
and their intended replacement

must be recorded.

---

# 6. Authority Boundary Discipline

The existence of authority does not
require consumption of authority.

If a capability can be delivered
without crossing an authority
boundary, the authority should
remain unused.

Authority should be exercised only
when required.

Unused authority is a valid outcome.

---

# 7. Implementation Honesty

The implementation description must
match the implementation reality.

Claims must not exceed evidence.

Examples:

Implemented:
    may be claimed as implemented.

Partially implemented:
    must be claimed as partial.

Planned:
    must be claimed as planned.

Unknown:
    must remain unknown.

---

# 8. Deterministic Surface Principle

Where a surface claims deterministic
behaviour:

the deterministic property must be
validated and evidenced.

Deterministic behaviour must not be
assumed.

---

# 9. Capability Boundary Principle

Implementation must not claim capability that does not exist.

Examples:

A routing layer is not a distributed system.

A placeholder execution path is not execution capability.

A provider stub is not provider support.

A mocked service is not operational integration.

Capability claims MUST match the implemented boundary.

---

# 10. Validation Interpretation Rule

Validation evidence answers:

"Did the implementation behave as implemented?"

Validation does not answer:

"Was the implementation sufficient?"

Capability Assessment and Reconciliation answer that question.

---

# 11. Future Capability Rule

Capability gaps discovered during implementation, validation, or assessment must be:

- resolved
- deferred
- recorded

They must never disappear silently.

A recorded gap is acceptable.

An undisclosed gap is not.

---

# Success Definition

A work item satisfies the Execution Standards when:

- behaviour is real rather than simulated
- unsupported behaviour fails loudly
- capability claims match implementation
- tests validate real behaviour where practical
- placeholders remain visible
- authority boundaries remain respected
- limitations remain disclosed

The objective is not perfect implementation.

The objective is honest implementation.
