WS-7 MVP-PROD: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01

Disposition: ACCEPT AUDIT. TWO PRIORITY-A BLOCKERS CONFIRMED. AUTHORISE SURGICAL REMEDIATION PREPARATION. HOLD W7-M5.

The completed MVP-PRODUCTION-CONFORMANCE-AUDIT-REPORT-01.md establishes that Chorais has a functioning production MVP core, including real provider execution through the Chord CLI.

However, it also establishes that accepted implementation capability and end-user capability are not yet equivalent. Two important pathways remain unavailable through the production CLI.

I recommend correcting those gaps before proceeding with W7-M5.

1. Audit Acceptance
Population	Result	Disposition
MVP-PROD01..PROD16	16/16 evidenced	ACCEPT
MVP-E2E01..E2E12	All exercised	ACCEPT AUDIT EVIDENCE
Production Chord execution	Demonstrated	ACCEPT
Live provider invocation	Demonstrated	ACCEPT
Priority-A blockers	2	CONFIRMED
Behavioural modifications	Zero	ACCEPT
Unexplained XM8 drift	Zero	ACCEPT

Important: Acceptance of the audit does not mean every end-user fixture passed.

The blocked, failed and partial scenarios remain recorded as such.

2. PB-1: CLI Replay Disconnect
Determination: PRIORITY-A BLOCKER CONFIRMED

Remediation required before final MVP end-user acceptance.

The Authority accepts the three demonstrated failures:

Map-form provider hydration raises an unhandled ProviderHydrationError.
Block-form Ollama replay fails because the replay hub does not register the backend.
CLI-generated envelopes lack seventeen required replay metadata keys.

These demonstrate a contract disconnect between new execution and recorded replay.

Authority direction

AUTHORISE PREPARATION OF A NARROW CLI REPLAY REMEDIATION COMMISSION.

The remediation SHALL:

Preserve the existing replay eligibility contract.
Preserve all seventeen required metadata obligations.
Reconcile provider hydration with accepted new-mode provider declarations.
Preserve governance revalidation.
Preserve execution identity.
Preserve replay integrity.
Make zero provider/tool calls during historical replay.
Make zero Registry/CSP rediscovery calls.
Reject missing or tampered evidence.
Preserve legacy replay compatibility.
Critical restriction

Do not fabricate the missing metadata merely to pass replay eligibility.

Each field must be derived from actual accepted execution evidence.

Where the new execution path cannot supply a required field, Zed SHALL return the specific contract gap for Authority determination.

Durable replay distinction

The remediation must distinguish:

CLI envelope replay.
In-memory EMR journal replay.
Durable cross-process restart.

The third remains outside this authority.

A CLI replay fix must not silently introduce persistence or recovery machinery.

Pause #6

The remediation commission SHALL explicitly assess whether the provider-resolution parity shim requires a narrow Pause #6 exception.

No exception is granted by this disposition.

3. PB-2: Authored Tool Invocation
Determination: PRIORITY-A BLOCKER CONFIRMED. RETAIN IN MVP SCOPE PENDING CONTRACT RECONCILIATION.

I do not recommend deferring this capability to WS-LE.

The audit demonstrates that:

Tool invocation was an accepted MVP capability.
ToolInvoker is wired into production.
Authored tool-stage invocations are nevertheless refused.
The refusal is correctly fail-closed.
The capability cannot currently be exercised through the tested production CLI.
Authority position

Authored tool execution is an execution-realisation obligation, not inherently a language-evolution feature.

WS-LE should not become a destination for unfinished MVP runtime functionality merely because Chord syntax is involved.

Direction

AUTHORISE A BOUNDED TOOL-STAGE EXECUTION CONTRACT ASSESSMENT.

The assessment SHALL establish:

Exact accepted authored tool syntax.
Existing IR invocation carriage.
Whether the required invocation identity is already present.
Existing ToolInvoker admission contract.
Provider/tool distinction.
Tool result materialisation.
WS-3 downstream binding.
Governance refusal.
Journal identity and replay.
Minimal stage-executor modification.
XM8 and certified-surface implications.
Production CLI acceptance fixtures.
Preferred implementation

Reuse the existing ToolInvoker.

Do not create a second tool-execution subsystem.

Mandatory safeguard

No tool execution may proceed if:

Its authored invocation is invalid.
Its provider/tool identity cannot be resolved.
Governance refuses admission.
Required arguments are unresolved.
The tool is unavailable.
Its output cannot satisfy the accepted materialisation contract.
Implementation authority

Not yet granted.

The contract assessment must establish whether this can be corrected without changing frozen IR semantics.

4. Raw-Spec Scena CLI
Determination: RETAIN GOVERNANCE BLOCK. REQUIRE AN EXPLICIT ENTRY CONTRACT.

The X7G01 refusal is correct under the existing contract.

An empty governance_contract must not be treated as authorisation.

However, a production CLI that exposes exec-scena without a usable authorised ingestion path presents a genuine product usability gap.

Direction

Zed SHALL assess:

Registry-subject ingestion.
Existing CLI command coverage.
Authored Scena identity.
Governance-contract construction.
Admission and refusal.
Whether a safe production entry path already exists but is not exposed.

No automatic raw-spec admission is authorised.

This remains Priority-B pending the entry-contract assessment.

5. Additional Production Conformance Gaps

The Authority retains the following as Priority-B evidence obligations.

Item	Required treatment
Onboarding examples	Reconcile invocations_unexecuted after PB-2
Blueprint templates	Update stale grammar only under separate authority
WS6-C CLI fixture	Establish deterministic production alias/agreement evidence
WS6-D CLI modes	Demonstrate cce_only and both through production CLI
Governance analyze	Investigate violated-versus-successful execution inconsistency
Sutarti --provider	Determine whether the flag should be consumed or removed
Raw-spec Scena	Establish authorised ingestion posture
WS6-C/D qualification

The existing WS6-D live conformance remains accepted.

However, the MVP-PROD audit shows that the ordinary CLI fixtures do not independently demonstrate all accepted capabilities.

The distinction between a specialised live harness and an end-user CLI must remain visible.

No historical WS-6 acceptance record is rewritten.

6. Corrected Assembly Determination

The Authority accepts the audit's correction.

Chord-authored assembly execution is production-reachable through E-S lowering.

The accepted route is:

Chord assembly → assembly_lowering.py → stage execution

The separate AssemblyExecutor remains test-only.

This distinction SHALL supersede the earlier broad claim that assembly execution itself was test-only.

The modified AD-5 architecture remains unchanged:

E-S: Production stage execution.
E-N: Production Scena DAG execution.
E-A: Test-only assembly executor.
E-G: Dormant graph execution.

No physical engine consolidation is authorised.

7. Required Remediation Sequence

I recommend three bounded increments.

MVP-R1: CLI Replay

Priority: FIRST

Deliver:

Compatible CLI envelope metadata.
Provider-resolution parity.
Recorded replay.
Negative-path integrity tests.
End-user CLI replay acceptance.
MVP-R2: Authored Tool Execution

Priority: SECOND

First complete the contract assessment.

If compatible with accepted IR, return a narrow implementation commission for:

Authored tool invocation.
Governance.
Materialisation.
Journalling.
Replay.
CLI conformance.
MVP-R3: Production Evidence Completion

Priority: THIRD

Address the remaining Priority-B evidence gaps without expanding the MVP feature set.

This should include the WS6-C and WS6-D CLI conformance gaps.

Programme restriction

These increments are proposed remediation milestones, not blanket implementation authority.

Each requires its own certified-surface grant.

8. W7-M5 Disposition

W7-M5: HOLD.

The existing conditional W7-M5 draft remains unissued.

Release conditions

Before W7-M5 implementation:

PB-1 must be remediated and accepted.
PB-2 must have an accepted implementation or explicit scope disposition.
Any overlapping certified-surface changes must be reconciled.
XM8 drift must remain fully attributed.
Any required Pause #6 exception must be separately granted.
The R-29 acceptance contract must remain intact.

This avoids introducing new provider/model provenance fields while the production replay envelope is known to be incompatible.

9. Preservation and Governance

The Authority confirms:

XM8 SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The fourteen existing WS-7 discrepancies remain attributed.

All thirteen standing pauses remain binding.

FCQR remains unchanged:

R-17: OPEN
R-27: OPEN
R-28: CLOSED
R-29: OPEN
R-30: OPEN

No re-freeze, M7 re-pin, concern mutation or remote push is authorised.

10. Final Authority Determinations

D-1: MVP-PROD audit ACCEPTED.

D-2: Production MVP core CONFIRMED.

D-3: PB-1 CLI replay disconnect CONFIRMED AS PRIORITY-A.

D-4: PB-1 surgical remediation commission preparation AUTHORISED.

D-5: PB-2 authored tool invocation RETAINED AS AN MVP OBLIGATION PENDING CONTRACT RECONCILIATION.

D-6: PB-2 bounded contract assessment AUTHORISED.

D-7: Raw-spec Scena governance refusal RETAINED.

D-8: Priority-B production evidence gaps RETAINED.

D-9: Chord assembly production lowering ACCEPTED AS VERIFIED.

D-10: No dormant engine promotion or physical consolidation is authorised.

D-11: W7-M5 remains HELD.

D-12: XM8 remains 405 MEMBERS, LOCKED.

D-13: All thirteen standing pauses remain binding.

D-14: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT MVP PRODUCTION AUDIT; DIRECT CLI REPLAY REMEDIATION PREPARATION AND TOOL-STAGE CONTRACT ASSESSMENT; HOLD W7-M5

MVP core: PRODUCTION-CONFORMANT
PB-1: REMEDIATION REQUIRED
PB-2: MVP SCOPE RETAINED, ASSESSMENT REQUIRED
W7-M5: HELD
XM8: 405 MEMBERS, LOCKED
WS-LE: UNIFIED, POST-WS-7
Remote push: NOT AUTHORISED

End of MVP-PROD Authority Checkpoint.
