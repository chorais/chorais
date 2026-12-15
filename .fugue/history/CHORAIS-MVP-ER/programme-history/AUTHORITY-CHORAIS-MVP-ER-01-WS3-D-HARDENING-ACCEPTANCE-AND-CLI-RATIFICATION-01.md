# AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Authority Disposition: Completion Hardening Acceptance, CLI Output Alignment and Implementation Direction

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D, Memory, Persistence and Composition Output
Parent Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Classification: Authority acceptance, architectural ratification and bounded implementation amendment
Status: DRAFT FOR AUTHORITY ISSUE

## 1. Purpose

The Authority considers the completed WS3-D Completion Hardening Commission and Addenda H1, H2 and H3.

The Authority determines:

Acceptance of the completed hardening evidence.
Ratification of the canonical CLI output-option contract.
Authorisation of narrowly scoped CLI alignment.
Acceptance of integrated execution evidence.
Preservation of the recovery ADR candidate.
Remaining conditions before WS3-D and WS-3 closure.

## 2. Hardening Evidence Acceptance

The Authority ACCEPTS:

H1-D1..D8, Recovery Architecture Investigation.
H2-D1..D8, Integrated Execution Evidence.
H3-D1..D7, CLI Alignment Assessment.
Work Unit C, Documentation Matrix Updates.
D11, Regression and Interim XM8 Assessment.
D12, Completion Recommendation.

The Authority accepts the Executor's recommendation:

HARDENING PACKAGE: PASS WITH RESIDUAL CONCERNS.

### 2.1 Validation

The accepted evidence records:

| Area | Result |
|---|---|
| Full unit regression | 10,525 passed, 12 skipped, zero failed |
| Chord sanity | 141/141 |
| Integrated journey | 18 tests passing |
| Integrated evidence | 14 DIRECT, 2 COMPOSED |
| XM8 | 18 attributed discrepancies, zero unexplained |
| Recovery implementation | None performed |

The Authority accepts the evidence classifications without promoting composed evidence into direct observation.

## 3. CLI Architectural Ratification

The Authority considers the seven decisions in H3-D7-AUTHORITY-DECISION-BRIEFING-01.md.

The following determinations are binding.

### Q1: Canonical CLI output option

RATIFY OPTION C.

The canonical presentation option for execution-equivalent commands SHALL be:

--output text|json|yaml

The initial mandatory surfaces are:

chord run
chorais run

Other diagnostic and inspection commands retain their existing contracts.

### Q2: chorais run implementation

AUTHORISE.

Zed MAY add the per-command --output option to chorais run.

The existing global --output-format option SHALL remain supported.

Precedence SHALL be: Per-command --output. Existing global --output-format. Existing default.

No existing supported invocation may be silently broken.

### Q3: Human-readable output

RATIFY T2.

For chorais run --output text, display: The expanded OUTPUTS block. A concise execution-envelope summary.

The summary SHALL retain: Execution status. Execution identity. Relevant failure information.

The complete structured envelope remains available through JSON and YAML.

Declared outputs SHALL remain visible independently of trace, debug and verbosity settings.

### Q4: Invalid-format behaviour

RATIFY FAIL-EXPLICIT.

An unsupported or unavailable output format SHALL produce an explicit error.

The Executor SHALL eliminate silent substitution of JSON when YAML or another explicitly requested format cannot be produced.

This applies to the relevant formatters identified by H3.

Implementation restriction: The wider formatter population SHALL be enumerated and classified before modification. Any protected or excluded surface outside the permitted schedule requires separate Authority approval.

### Q5: CHORAIS_OUTPUT_FORMAT

REMOVE UNSUPPORTED HELP-TEXT CLAIMS.

The Executor SHALL correct documentation asserting environment-variable precedence that the implementation does not provide.

No new environment-variable behaviour is authorised.

### Q6: Sutarti CLI

DEFER WITH EXPLICIT OWNERSHIP.

sutarti exec remains outside the present CLI alignment implementation.

The Executor SHALL preserve a future concern covering: Remote composition-status propagation. Genuine YAML output. Explicit format failures. Output-option consistency. Exit-code correctness.

The destination SHALL be reconciled with the authoritative Fugue future-concern register.

### Q7: Exit-code semantics

RATIFY WITH QUALIFICATIONS.

For canonical execution commands: Normal terminated status retains exit code 0. Error status retains the existing non-success exit behaviour. Attributable output failures must remain visible in the result payload. A successful process exit must not be presented as proof that every declared output resolved successfully.

The replay-path exit-code discrepancy identified in H3 SHALL be separately assessed and corrected only within authorised surfaces.

These determinations preserve the observed existing exit contract while making its qualifications explicit.

## 4. Bounded CLI Implementation Authority

The Authority commissions Zed to implement the ratified Q1–Q7 decisions.

### Permitted work

Add --output to the chorais run subcommand.
Preserve the existing --output-format alias.
Implement T2 text presentation.
Align explicit invalid-format handling.
Correct inaccurate CLI help text.
Add compatibility and parity tests.
Update Chord fixtures where applicable.
Update documentation designators.
Record interim XM8 digests.

### Mandatory scope check

Before modification, Zed SHALL produce a file-level permitted-surface schedule.

The schedule must distinguish: Existing authorised CLI surfaces. XM8-pinned surfaces. Frozen API contracts. Programmatic formatter surfaces. Excluded transport and diagnostic commands.

No technical requirement creates additional authority.

### Explicit exclusions

No authority is granted to: Change frozen RuntimeResult structures. Introduce a new output resolver. Change Chord output syntax. Change runtime governance. Modify System Probe. Redesign Sutarti transport. Introduce new CLI subcommands. Execute XM8 re-freeze. Push commits remotely.

## 5. CLI Alignment Acceptance Matrix

| ID | Acceptance requirement |
|---|---|
| CLI-A01 | Both canonical run commands accept the ratified --output vocabulary |
| CLI-A02 | Text mode produces genuine human-readable output |
| CLI-A03 | JSON mode produces valid structured JSON |
| CLI-A04 | YAML mode produces valid YAML |
| CLI-A05 | Structured values preserve types |
| CLI-A06 | Existing --output-format invocations remain compatible |
| CLI-A07 | Per-command precedence is correct |
| CLI-A08 | Invalid formats fail explicitly |
| CLI-A09 | Unavailable YAML support fails explicitly |
| CLI-A10 | Declared outputs remain trace-independent |
| CLI-A11 | Governance-refused values are not disclosed |
| CLI-A12 | Output failures remain attributable |
| CLI-A13 | No-output compositions preserve accepted behaviour |
| CLI-A14 | Existing exit-code semantics remain compatible |
| CLI-A15 | Replay-path exit behaviour is assessed and dispositioned |
| CLI-A16 | Help text accurately describes implemented behaviour |
| CLI-A17 | Existing CLI regression tests remain green |
| CLI-A18 | All protected-surface changes are individually ledgered |

### Completion gate

The CLI amendment SHALL NOT be recommended for acceptance until CLI-A01..A18 are individually assessed and all mandatory requirements pass.

## 6. Integrated Evidence Acceptance

The Authority ACCEPTS H2.

The accepted evidence strategy consists of: A repeatable composed conformance suite. An integrated Chord execution journey.

The integrated journey demonstrates: Chord → System Probe → governed persistence → independent-process retrieval → transformation → declared output → CLI presentation.

The Authority preserves the evidence classification: IE-01..IE-11 and IE-14..IE-16: DIRECT. IE-12 and IE-13: COMPOSED.

This distinction is accepted for WS3-D's R4 implementation assessment. No unsupported R5 determination is made.

## 7. Documentation Acceptance

The Authority accepts the additive documentation-matrix updates.

The following remain binding: Existing designator identifiers are preserved. Accepted implementation evidence is linked. Recovery limitations are documented. Integrated-journey walkthrough requirements are represented. No complete tutorial generation is implied. ECOS-J remains the future documentation owner. The future docs-examples skill remains unimplemented.

## 8. Recovery Architecture Disposition

The Authority ACCEPTS the H1 investigation as complete.

The Authority recognises:

CAND-0162

Execution Suspension, Checkpointing, Rehydration and Failure Recovery

as an allocated ADR candidate.

Its status remains: PROPOSED ONLY.

The Authority confirms that: The candidate is not ratified. No recovery implementation is authorised. Stage-boundary checkpointing remains the preferred initial approach, not an adopted architecture. The unresolved REC-AD decisions require architectural review. RC-WS3D-1 remains OPEN. A separate candidate-review commission SHALL prepare the ratification decision.

The proposed Runtime Resilience successor destination remains subject to that review.

## 9. XM8 Preservation

The Authority confirms: CONSOLIDATED XM8 RE-FREEZE REMAINS DEFERRED UNTIL WS-3 IMPLEMENTATION AND CLI ALIGNMENT ARE COMPLETE.

The Executor SHALL: Preserve the existing manifest. Maintain the interim drift ledger. Record each authorised protected-file change. Recompute final digests. Reconcile every lockdown discrepancy. Stop on unexplained drift. Prepare the consolidated re-freeze request after CLI acceptance.

No manifest modification is authorised by this disposition.

## 10. WS3-D Completion Posture

The Authority determines:

WS3-D IMPLEMENTATION: ACCEPTED WITH RESIDUAL CONCERNS.
WS3-D HARDENING: ACCEPTED.
CLI ALIGNMENT: RATIFIED, IMPLEMENTATION PENDING.
RC-WS3C-1: ELIGIBLE FOR CLOSURE, AUTHORITY DETERMINATION RESERVED.
WS3-D FINAL CLOSURE: WITHHELD UNTIL CLI ALIGNMENT ACCEPTANCE.
WS-3 FINAL CLOSURE: WITHHELD UNTIL CONSOLIDATED XM8 PRESERVATION.

The Authority does not reopen WS3-A, WS3-B or WS3-C.

## 11. Recording Direction

Zed SHALL: Record this disposition verbatim in programme history. Record H1/H2/H3 acceptance. Record Q1–Q7 determinations. Prepare the bounded CLI implementation schedule. Implement only the authorised CLI amendments. Complete CLI-A01..A18. Update documentation designators additively. Preserve RC-WS3D-1 and CAND-0162. Maintain the interim XM8 ledger. Return the CLI completion evidence for Authority acceptance.

No historical record shall be retrospectively rewritten.

## 12. Final Determination

HARDENING PACKAGE: ACCEPTED.
INTEGRATED EVIDENCE: ACCEPTED.
CLI OPTION C: RATIFIED.
CLI TEXT OPTION T2: RATIFIED.
CLI ALIGNMENT IMPLEMENTATION: AUTHORISED WITHIN THE BOUNDED SCHEDULE.
CAND-0162: PROPOSED, NOT RATIFIED.
RECOVERY IMPLEMENTATION: NOT AUTHORISED.
XM8 RE-FREEZE: DEFERRED.
WS3-D CLOSURE: RESERVED.
WS-5: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT HARDENING AND RATIFY CLI ALIGNMENT
Implementation: BOUNDED CLI CORRECTION
Recovery: ADR CANDIDATE REVIEW REQUIRED

End of Authority Disposition.

---

# ADDENDUM WS3-D-H4
CLI Output Alignment Implementation Checklist and Acceptance Gates

Parent instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D
Classification: Binding implementation checklist and conformance addendum
Status: DRAFT FOR ISSUE
Implementation authority: Limited to the ratified H3 CLI alignment scope

## 1. Purpose

The Authority directs Zed to implement the CLI alignment decisions Q1–Q7.

The implementation SHALL: Establish consistent output options for canonical execution commands. Preserve existing supported invocations. Provide genuine human-readable and structured output. Prevent silent output-format substitution. Preserve governance and failure reporting. Correct inaccurate help text. Validate CLI parity. Preserve XM8 integrity.

No new runtime output architecture is authorised.

## 2. Gate H4-0: Opening and Scope Verification

Before implementation:

Confirm the ratified H3 disposition is recorded.
Record repository HEAD and working-tree state.
Identify current CLI implementations.
Verify existing chord run behaviour.
Verify existing chorais run behaviour.
Identify all affected formatter functions.
Classify pinned, protected and excluded surfaces.
Record existing CLI test baseline.
Reconcile the interim XM8 ledger.
Confirm all thirteen standing pauses remain binding.

### Required output

WS3-D-H4-OPENING-SCOPE-RECORD-01.md

Gate: PASS required before behavioural modification.

## 3. Gate H4-1: Canonical Output Options

The ratified convention is: --output text|json|yaml

Checklist:
- chord run accepts the canonical option.
- chorais run accepts the canonical option.
- Options are available at the relevant subcommand position.
- Existing supported defaults remain unchanged.
- No unrelated CLI command is modified.
- Invalid format choices fail explicitly.

Acceptance: CLI-A01, CLI-A08 and CLI-A15: PASS.

## 4. Gate H4-2: Backwards Compatibility

The existing --output-format option SHALL remain supported.

Checklist:
- Existing global --output-format remains functional.
- Per-command --output takes precedence when supplied.
- Global option applies when no local option is supplied.
- Existing default applies when neither is supplied.
- Existing command invocations remain valid.
- No flag is silently ignored.
- Conflicting options follow the ratified precedence rule.

### Required precedence

Per-command --output. Global --output-format. Existing default.

Acceptance: CLI-A06 and CLI-A07: PASS.

## 5. Gate H4-3: Human-Readable Output

The Authority ratified T2: OUTPUTS block plus concise envelope summary.

Checklist:
- chorais run --output text produces genuine text.
- Declared outputs appear in an expanded OUTPUTS block.
- Output names retain authored order.
- Structured values are rendered intelligibly.
- Execution status remains visible.
- Execution identity remains visible.
- Failure information remains attributable.
- Full envelope remains available through structured modes.
- Trace and verbosity settings do not suppress outputs.

Acceptance: CLI-A02 and CLI-A10: PASS.

## 6. Gate H4-4: Structured Output

JSON:
- Valid JSON produced.
- Declared outputs included.
- Native types preserved.
- Failure information retained.
- No diagnostic text contaminates stdout.

YAML:
- Valid YAML produced.
- Declared outputs included.
- Native types preserved.
- No JSON substituted for YAML.
- Unavailable YAML support produces an explicit error.

Acceptance: CLI-A03, CLI-A04, CLI-A05 and CLI-A09: PASS.

## 7. Gate H4-5: Fail-Explicit Formatting

The Executor SHALL inspect the formatters identified by H3.

Checklist:
- Unsupported format names are rejected.
- Missing formatter dependencies fail explicitly.
- No silent fallback to JSON.
- No unsupported format is presented as successful.
- Existing valid formatting behaviour remains unchanged.
- Each modified formatter has negative-path tests.

### Scope restriction

Any formatter outside the ratified permitted-surface schedule SHALL be returned for Authority clarification before modification.

Gate: Fail-explicit behaviour demonstrated without scope expansion.

## 8. Gate H4-6: Help Text and Documentation

Checklist:
- chord run --help accurately describes --output.
- chorais run --help accurately describes --output.
- Supported formats are listed correctly.
- Alias behaviour is documented.
- Precedence is documented.
- Unsupported CHORAIS_OUTPUT_FORMAT claims are removed.
- Existing unrelated help text remains unchanged.
- Documentation designators updated additively.

Acceptance: CLI-A16: PASS.

## 9. Gate H4-7: Exit-Code and Failure Integrity

Checklist:
- Normal terminated status retains exit code 0.
- Runtime error status retains the existing non-success exit behaviour.
- Declared-output failures remain attributable.
- Governance refusals do not disclose restricted values.
- Missing outputs are not represented as successful values.
- Replay-path exit behaviour is assessed.
- Any replay-path inconsistency is corrected within authorised scope or returned for disposition.
- Existing automation compatibility is preserved.

Acceptance: CLI-A11, CLI-A12, CLI-A13 and CLI-A14: PASS.

## 10. Gate H4-8: CLI Parity Tests

The Executor SHALL execute the following matrix against both canonical commands.

| ID | Scenario | Required result |
|---|---|---|
| CP-01 | Text output | Equivalent declared values |
| CP-02 | JSON output | Equivalent typed values |
| CP-03 | YAML output | Equivalent typed values |
| CP-04 | Multiple outputs | Authored ordering preserved |
| CP-05 | Structured output | No lossy conversion |
| CP-06 | Governance refusal | Equivalent refusal semantics |
| CP-07 | Missing output | Explicit attributable failure |
| CP-08 | No declared outputs | Existing behaviour preserved |
| CP-09 | Local and global flags | Correct precedence |
| CP-10 | Invalid format | Explicit rejection |
| CP-11 | Trace disabled | Declared outputs still visible |
| CP-12 | Replay execution | Exit and result semantics assessed |

### Evidence requirement

At least one test SHALL execute an actual .chord fixture through each CLI.

Direct formatter unit tests alone are insufficient.

## 11. Gate H4-9: System Probe End-to-End Evidence

Use the existing System Probe distribution.

- SP-H4-01: Simple output — system_name → declared output → both CLI commands.
- SP-H4-02: Transformed output — greet → transformed result → text/JSON/YAML.
- SP-H4-03: Join output — delayed_echo participants → QUORUM → declared selected results.
- SP-H4-04: Governance refusal — Prohibited value → refusal → no disclosure.
- SP-H4-05: Missing output — Unresolved reference → explicit failure.

No System Probe modification is authorised.

## 12. Gate H4-10: Regression and XM8 Preservation

### Mandatory validation

CLI-specific tests pass.
CP-01..CP-12 pass.
Existing WS3-D output tests pass.
System Probe tests pass.
scripts/chord-sanity-all passes.
Full unit regression passes.
XM8 lockdown executed.
Every drift entry reconciled by exact path and digest.
No unexplained drift.
Lockdown manifest unchanged.
No frozen RuntimeResult modification.
No remote push.

### Preservation

The consolidated XM8 re-freeze remains deferred until the final WS-3 preservation act.

## 13. Required Deliverables

| ID | Deliverable |
|---|---|
| H4-D1 | Opening Scope and Baseline Record |
| H4-D2 | CLI Option Implementation Report |
| H4-D3 | Compatibility and Precedence Matrix |
| H4-D4 | Text/JSON/YAML Conformance Report |
| H4-D5 | Fail-Explicit Formatter Assessment |
| H4-D6 | Help-Text Correction Record |
| H4-D7 | Exit-Code and Replay Assessment |
| H4-D8 | CLI Parity Test Results |
| H4-D9 | System Probe End-to-End Evidence |
| H4-D10 | Regression and XM8 Reconciliation |
| H4-D11 | Documentation Designator Updates |
| H4-D12 | Authority Completion Recommendation |

## 14. Stop Conditions

Implementation SHALL stop if:

A frozen runtime result contract requires modification.
A second output resolver becomes necessary.
Existing CLI invocations regress.
A requested format silently degrades.
A restricted value becomes visible.
Existing exit-code semantics change unexpectedly.
An excluded formatter requires modification.
An unapproved parser or grammar change becomes necessary.
System Probe requires modification.
Unexplained XM8 drift appears.
A standing pause prohibits the proposed work.

Any stop condition SHALL be recorded with the smallest proposed corrective disposition.

## 15. Completion Determination

The Executor SHALL recommend one of: PASS. PASS WITH RESIDUAL CONCERNS. RETURN FOR CORRECTION. BLOCKED.

The report SHALL identify: Ratified CLI option coverage. Compatibility status. Text/JSON/YAML status. Governance and failure integrity. Replay-path status. System Probe evidence. Documentation updates. XM8 preservation status. Remaining Authority decisions.

The Executor SHALL NOT self-certify CLI acceptance or WS3-D closure.

## 16. Final Authority Direction

The Authority directs Zed to implement the ratified CLI alignment within the approved scope.

CANONICAL OPTION: --output text|json|yaml

TEXT PRESENTATION: OUTPUTS BLOCK + ENVELOPE SUMMARY

BACKWARDS COMPATIBILITY: REQUIRED

INVALID FORMATS: FAIL EXPLICITLY

DECLARED OUTPUTS: ALWAYS VISIBLE

GOVERNANCE: PRESERVED

XM8 RE-FREEZE: DEFERRED

WS3-D CLOSURE: RESERVED

Sign-off

Authority: figurativelycthulhu
Addendum: WS3-D-H4-CLI-ALIGNMENT-IMPLEMENTATION-CHECKLIST-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Classification: BINDING IMPLEMENTATION AND ACCEPTANCE CONTROL
Additional architectural authority: NONE

End of Addendum.
