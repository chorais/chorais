# AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01

> **Recording provenance (2026-12-15).** Recorded verbatim by the Executor (Zed) under disposition §9 on issue. Recorded from the Authority instrument as received. No historical evidence rewritten.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01
Authority Disposition: CLI Alignment Acceptance, Residual Preservation and WS3-D Closure Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D, Memory, Persistence and Composition Output
Parent instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Implementation addendum: WS3-D-H4-CLI-ALIGNMENT-IMPLEMENTATION-CHECKLIST-01
Classification: Authority implementation acceptance and residual-concern disposition
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed H4 CLI alignment implementation and its supporting evidence.

This disposition determines:

Acceptance of the ratified CLI alignment implementation.
Treatment of the remaining acceptance qualification.
Preservation of existing output, governance and compatibility contracts.
WS3-D completion readiness.
Remaining preservation and closure obligations.
2. Implementation Acceptance

The Authority ACCEPTS H4 AS PASS WITH RESIDUAL CONCERNS.

The Executor reports:

CLI-A01..A18 assessed.
Seventeen criteria PASS.
One criterion PASS WITH RESIDUALS.
CLI implementation committed locally as 5fbb080a.
No remote push performed.

The Authority accepts the implementation within the ratified Option C and T2 architectural scope, subject to the residual verification in §6.

Accepted capabilities

The accepted CLI contract includes:

Per-command --output text|json|yaml.
Preservation of existing --output-format compatibility.
Human-readable OUTPUTS presentation.
Structured JSON and YAML presentation.
Explicit invalid-format failures.
Trace-independent declared outputs.
Preservation of canonical result and governance contracts.

The H3 recommendation establishes the underlying option, compatibility and presentation requirements.

3. Ratified CLI Contract Confirmation

The Authority confirms the existing Q1–Q7 determinations.

Decision	Accepted contract
Q1	Per-command --output text|json|yaml
Q2	Bounded chorais run alignment
Q3	T2: OUTPUTS block and concise envelope summary
Q4	Unsupported formats fail explicitly
Q5	Unsupported environment-variable help claims removed
Q6	Sutarti CLI alignment deferred
Q7	Existing normal-termination exit semantics preserved with attributable failures

These decisions remain binding.

No broader CLI normalisation is authorised.

4. Compatibility and Output Integrity

The Authority confirms that:

Declared outputs remain independent of trace and verbosity.
Human-readable output remains distinguishable from structured output.
Structured values retain their accepted types.
Governance-refused values are not disclosed.
Missing outputs are not represented as successful values.
Existing supported CLI invocations remain compatible.
Frozen RuntimeResult contracts remain unchanged.
CLI presentation does not introduce another output resolver.

No change to these contracts is authorised by this disposition.

5. System Probe and Regression Evidence

The Authority accepts the completed H4 implementation evidence as reported by the Executor.

The H4 acceptance package SHALL remain linked to:

CLI parity tests.
System Probe execution evidence.
Output-format negative tests.
Compatibility tests.
Chord fixture validation.
Full unit regression.
Interim XM8 reconciliation.

The evidence record SHALL preserve the distinction between directly executed CLI tests and structural or component-level verification.

6. Outstanding H4 Residual

The Authority recognises that one CLI-A acceptance criterion remains classified:

PASS WITH RESIDUALS.

The exact criterion and its technical limitation SHALL be taken from the authoritative H4 completion report.

Required recording

Zed SHALL record:

The exact CLI-A identifier.
The observed limitation.
Its effect on users.
Whether the behaviour is accepted or requires correction.
Its owner.
Its future destination, if deferred.
The test required for final resolution.
Acceptance boundary

The residual SHALL NOT be silently promoted to PASS.

If it affects:

Output correctness;
Governance refusal;
Type preservation;
CLI compatibility; or
Exit-code integrity;

Zed SHALL return the finding for an additional Authority decision before final WS-3 closure.

Otherwise, it may be carried as a bounded, explicitly owned concern.

7. XM8 Preservation

The Authority confirms:

CONSOLIDATED XM8 RE-FREEZE REMAINS OUTSTANDING.

The Executor SHALL:

Preserve the existing manifest.
Maintain the interim drift ledger.
Recompute affected digests.
Reconcile every discrepancy by exact path and digest.
Preserve the H4 modification chain.
Stop on unexplained drift.

No re-freeze is authorised by this disposition.

8. WS3-D Completion Posture

The Authority determines:

H4 CLI IMPLEMENTATION: ACCEPTED WITH RESIDUAL CONCERNS.

CLI ARCHITECTURE: RATIFIED AND IMPLEMENTED WITHIN THE ACCEPTED SCOPE.

WS3-D HARDENING: ACCEPTED.

WS3-D FINAL CLOSURE: RESERVED.

WS-3 CONSOLIDATED PRESERVATION: OUTSTANDING.

WS-5: NOT OPENED.

9. Recording Direction

Zed SHALL:

Record this disposition verbatim in programme history.
Mark H4 implementation ACCEPTED WITH RESIDUAL CONCERNS.
Preserve H4-D1..D12.
Identify and register the exact remaining CLI-A residual.
Update the MVP residual-concerns register additively.
Preserve the accepted CLI compatibility contract.
Maintain interim XM8 evidence.
Prepare the final WS3-D acceptance and preservation assessment.
Leave WS-5 unopened.

No historical evidence SHALL be rewritten.

10. Final Determination

H4: ACCEPTED WITH RESIDUAL CONCERNS.

OPTION C: IMPLEMENTED AND ACCEPTED.

T2: IMPLEMENTED AND ACCEPTED.

ONE CLI-A QUALIFICATION: PRESERVED PENDING EXACT DISPOSITION.

XM8 RE-FREEZE: NOT YET AUTHORISED.

WS3-D CLOSURE: RESERVED.

WS-5: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT H4 WITH RECORDED QUALIFICATION

End of Authority Disposition.
