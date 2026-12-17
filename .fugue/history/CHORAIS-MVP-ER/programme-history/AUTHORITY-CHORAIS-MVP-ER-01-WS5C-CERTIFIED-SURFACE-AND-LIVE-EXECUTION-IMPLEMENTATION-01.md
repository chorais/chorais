AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01
Authority Implementation Commission: Narrow Persona io_schema Carriage, Structured Cognition Conformance and Conditional Live Ollama Execution

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-C, Persona Response Materialisation and Structured Cognition Output Fidelity
Classification: Bounded certified-surface implementation and conditionally-authorised live-provider conformance commission
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-AND-LIVE-LLM-READINESS-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-IMPLEMENTATION-READINESS-ACCEPTANCE-01

1. Purpose

The Authority issues this commission pursuant to the implementation-readiness acceptance, which accepted IR-D1..IR-D6 as READY WITH CONDITIONS and directed the issuance of this instrument.

The commission authorises:

The narrow certified-surface modification of chorais/runtime/persona_executor.py.
Provider-facing io_schema carriage and prompt-side output-format instruction.
The WS5-C mock conformance battery.
Conditionally-authorised live Ollama execution under mandatory LIVE-G0.
WS5-C0..C11 acceptance evidence and XM8 reconciliation.

2. Certified-Surface Authorisation

The Authority AUTHORISES modifications only within:

chorais/runtime/persona_executor.py

Accepted starting SHA-256:

f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66

Permitted changes:

Extract io_schema from _persona_fields(persona_ir).
Convert its ValueIR representation using the accepted WS5-A normalisation semantics (the existing value_ir_to_python helper; no second conversion mechanism).
Carry the schema through _normalize_request.
Add an appropriate output-format instruction in _to_provider_request, prompt-side.
Preserve the schema in metadata["io_schema"].

The existing ProviderRequest and ProviderSignal shapes remain unchanged. The existing Ollama wire payload shape remains unchanged. The existing ProviderRequest.parameters remain unchanged.

The modification is purpose-limited to io_schema carriage. Unrelated modifications within persona_executor.py are NOT authorised.

3. Preservation Requirements

The implementation SHALL NOT:

Modify chorais/providers/models.py.
Change frozen request structures.
Modify CIET IOValidator or any cognition surface.
Introduce new grammar or parser change.
Enable permissive Markdown-fence parsing; strict JSON parsing is RETAINED (D-3).
Change schema-less opaque_text behaviour (D-4).
Introduce another materialisation engine, resolver or result envelope.
Modify the XM8 manifest.

Governance admission (X9.E002) SHALL remain before request construction and before any provider invocation. Schema-less personas SHALL produce no output-format instruction and no io_schema metadata key. No default structured projection is authorised.

4. XM8 Preservation

The accepted WS5-B manifest remains the starting baseline:

SHA-256: 73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255
Membership: 398.

The Executor SHALL:

Record the pre-modification digest of persona_executor.py and verify it against the manifest.
Open an interim XM8 drift ledger for WS5-C covering the single permitted surface.
Run XM8 lockdown at relevant integration gates.
Classify the persona_executor.py drift as AUTHORISED, PENDING CONSOLIDATED WS5-C RE-FREEZE, citing this commission.
Stop on any unexplained drift.
Prepare a consolidated re-freeze request requiring separate Authority before any manifest change.

No automatic re-pin and no membership change is authorised.

5. Mock Conformance Battery

The Executor SHALL produce deterministic mock/injectable-provider evidence for:

WS5-C1..C5, C7..C9 — authored schema carriage, provider-facing instruction capture, strict parsing and CIET validation, persona-specific schemas, canonical result comparison, WS-3 binding and CLI publication, negative paths.
SC-01..SC-10 — persona-specific schema conformance, including different required and optional fields, type validation, missing-field rejection, additional-field policy, schema identity attribution, typed WS-3 binding and CLI JSON integrity.
E2E-C2..C4 — two independent persona schemas, invalid-response failure, governance refusal before execution.

Mandatory negative evidence:

A Markdown-fenced response SHALL continue to fail explicitly (D-3).
A malformed response SHALL fail with the existing parse-failure classification.
A schema-invalid response SHALL fail with the existing validation classification without producing a successful materialisation.
Governance refusal SHALL prevent provider execution.

Evidence classifications SHALL remain distinguishable: deterministic mock evidence is identified as such and can never satisfy WS5-C6.

6. Live Ollama Testing

Live execution is CONDITIONALLY AUTHORISED under this commission, subject to LIVE-G0.

Approved environment:

Provider: Remote Ollama (existing transport only).
Mandatory baseline model: gemma4:12b.
Additional models: Permitted as supplementary tests under AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01; the minimum set is the existing model set.
Endpoint: CHORAIS_OLLAMA_ENDPOINT.
Fallback: No silent model or mock substitution is permitted (FAT-2 remains binding).

LIVE-G0 is a MANDATORY PRE-INVOCATION GATE. Before any live LLM request, Zed SHALL complete every LIVE-G0 item per the opening disposition §8, including: recorded Authority determination; DP-7 permission; CHORAIS_OLLAMA_ENDPOINT explicitly configured and reachable; exact model selection with no fallback; live transport enabled only for the authorised test; provider admission; no unauthorised credentials; no sensitive test inputs; redaction-compliant logging; defined timeout, cancellation, request-count, resource and retry behaviour; recorded repository HEAD and configuration digests; no standing pause prohibiting invocation. Any failed or unknown item blocks the live test.

Live population: LIVE-01..LIVE-15 and E2E-C1, E2E-C6 per the opening disposition §9, with the required evidence record (fixture, provider and model identifiers, request instruction, invocation status, response classification, parsing, validation, materialised result, WS-3 binding result, CLI output, provenance; no secrets or endpoint values in evidence).

7. Regression and Acceptance

The Executor SHALL run:

Targeted cognition, provider, schema, materialisation and WS-3 binding tests during implementation.
Chord sanity, WS5-A/B compatibility populations and XM8 lockdown at integration gates.
One complete unit regression at final WS5-C closure review against the final implementation baseline, with exact command, environment, HEAD, counts, baseline comparison and failure attribution.

Acceptance requires WS5-C1..C11, SC-01..SC-10, LIVE-01..LIVE-15 and E2E-C1..C6 evidence, with WS5-C6 satisfied only by actual live-provider invocation. Mock-only evidence SHALL NOT satisfy LIVE-04 or LIVE-05.

8. Stop Conditions

Zed SHALL stop and return if:

A frozen request contract must change.
CIET validation requires modification.
A second materialisation mechanism becomes necessary.
Governance admission cannot be preserved.
Invalid responses could become successful outputs.
Live provider identity cannot be verified, or an unauthorised model or endpoint would be used.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the activity.
Cluster cognition or WS-6 functionality becomes implicated.

No workaround or implicit authority expansion is permitted.

9. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Update the active-tranche Working State additively.
Append the implementation-opening milestone to the tranche session log.
Open the interim XM8 drift ledger before editing persona_executor.py.
Preserve IR-D1..IR-D6 and C-D1..C-D12.
Return the implementation evidence package and, separately, the live-provider evidence.
Prepare the consolidated WS5-C re-freeze request after implementation stabilises.
Preserve all carried concerns (R-17 original Level-S tool-work scope OPEN; RC-WS5A-P-1..4; RC-WS5A-TOOL-BINDING-01/R-27; literal-None qualification; DOC-WT-006/DOC-TUT-009 EVIDENCE-PENDING).
Leave WS-6 unopened.
Make no remote Git push.

10. Final Determination

WS5-C CERTIFIED-SURFACE IMPLEMENTATION: AUTHORISED (single file, purpose-limited).

IO_SCHEMA CARRIAGE: AUTHORISED.

PROMPT-SIDE OUTPUT-FORMAT INSTRUCTION: AUTHORISED.

FROZEN CONTRACTS AND CIET: PRESERVED.

STRICT JSON PARSING: RETAINED.

OPAQUE_TEXT: RETAINED.

XM8: LEDGERED DRIFT, SEPARATE RE-FREEZE.

LIVE OLLAMA TESTING: CONDITIONALLY AUTHORISED, LIVE-G0 MANDATORY.

MANDATORY BASELINE MODEL: gemma4:12b.

WS-6: NOT OPENED.

REMOTE PUSH: NOT AUTHORISED.

Sign-off

Authority: figurativelycthulhu
Disposition: AUTHORISE NARROW IMPLEMENTATION AND CONDITIONAL LIVE EXECUTION
Certified surface: persona_executor.py ONLY (f0588c91… starting pin)
Live target: REMOTE OLLAMA / gemma4:12b mandatory baseline
Live invocation: GATED ON LIVE-G0
XM8 manifest: UNTOUCHED pending separate re-freeze
Remote push: NOT AUTHORISED

End of Authority Implementation Commission.
