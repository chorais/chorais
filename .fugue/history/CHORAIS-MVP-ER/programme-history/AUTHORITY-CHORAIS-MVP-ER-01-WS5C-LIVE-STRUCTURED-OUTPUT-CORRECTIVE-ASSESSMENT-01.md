# AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01

Authority Determination: WS5-C Live Structured-Output Corrective Assessment

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS5-C
Classification: Bounded corrective assessment commission
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: Read-only investigation, authorised test execution and evidence recording only

Recorded verbatim as delivered by the Authority, 2026-12-16.

---

## WS5-C Live Execution: Authority Review

My recommendation is Option B: pursue provider-native structured output, with Option A, bounded Markdown-fence extraction, retained as a separately controlled compatibility measure.

The live test results demonstrate two distinct problems. Fixing Markdown fences alone would not resolve the schema-wrapper failure.

### Evidence assessment

| Area | Reported result |
|---|---|
| Live checks | 95 |
| Failures | 22 |
| Governance refusal | 8/8 PASS |
| Provider failure | 8/8 PASS |
| Timeout | 7/7 PASS |
| LIVE-G0 | 16/16 PASS |
| Schema-less fallback | 8/8 PASS |
| LIVE-14 | 5/5 PASS |
| GLOBAL-LIVE-02 | 5/5 PASS |
| Structured scenarios | 3/3 FAILED |

The runtime's fail-closed behaviour should be accepted. The structured-output capability should not.

### 1. D-2: Structured-output decision

I recommend the following Authority determinations.

**D-2A: Bounded fence extraction**

APPROVE FOR DESIGN AND CONFORMANCE ASSESSMENT ONLY.

Zed should investigate the existing strip_fences machinery and demonstrate that any proposed extraction:

- Accepts only a single, unambiguous JSON code fence.
- Rejects surrounding substantive text.
- Preserves the JSON value and types.
- Continues through the existing CIET validator.
- Does not repair malformed JSON.
- Cannot turn a governance refusal into success.

No parser change should occur until the exact correction is separately authorised.

**D-2B: Provider-native structured output**

ADOPT AS THE PREFERRED CORRECTIVE DIRECTION.

The implementation should use an existing provider-native structured-output capability where supported, rather than rely solely on prompt instructions.

Zed should assess:

- Whether the existing Ollama transport supports an appropriate structured-output request.
- Whether the accepted io_schema can be translated without loss.
- Whether the request can remain compatible with frozen provider contracts.
- Whether the existing CIET validator remains authoritative.
- Whether the change requires a new certified-surface exception.
- Whether the live provider can produce the expected schema consistently.

No transport or frozen-contract modification is authorised by this recommendation.

### 2. Preserve the successful negative-path behaviour

The current implementation correctly reports:

- `persona_output_parse_failed` for malformed structured output.
- `persona_output_schema_failed` for schema violations.
- `X9.E002` for governance refusal.

These behaviours must remain regression-protected.

The accepted schema-less `opaque_text` fallback must also remain unchanged.

### 3. Corrective acceptance gates

| Gate | Required outcome |
|---|---|
| SC-C01 | Existing native structured-output capability inventoried |
| SC-C02 | io_schema translation verified |
| SC-C03 | Provider request contains the accepted schema |
| SC-C04 | Frozen provider contracts preserved or separately adjudicated |
| SC-C05 | Existing CIET validation reused |
| SC-C06 | Valid JSON materialises into typed persona content |
| SC-C07 | Schema-wrapper responses rejected or correctly handled under an accepted contract |
| SC-C08 | Fenced JSON behaviour explicitly dispositioned |
| SC-C09 | Governance and provider failures remain fail-closed |
| SC-C10 | Schema-less opaque_text remains unchanged |
| SC-C11 | Actual live-model conformance demonstrated |
| SC-C12 | WS-3 binding and CLI output remain correct |

### 4. XM8 and closure

Do not re-freeze XM8 yet.

The current persona_executor.py change remains attributable under W5C-1, but the structured-output implementation is not stable enough to preserve as the final WS5-C baseline.

The manifest should remain unchanged until:

- The corrective architecture is authorised.
- The selected implementation is completed.
- Live structured-output conformance is rerun.
- The remaining failures are classified.
- Regression evidence is accepted.
- A consolidated re-freeze is separately authorised.

### Recommended next instrument

AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01

This should be a bounded assessment commission, not an unrestricted implementation act.

It should compare provider-native structured output with bounded fence extraction, identify exact protected surfaces and return a decision-ready implementation proposal.

### Final recommended posture

WS5-C LIVE EXECUTION: COMPLETED WITH FAILURES.

NEGATIVE-PATH GOVERNANCE: ACCEPTABLE.

STRUCTURED MATERIALISATION: NOT ACCEPTED.

PROVIDER-NATIVE STRUCTURED OUTPUT: PREFERRED CORRECTIVE DIRECTION.

FENCE EXTRACTION: SECONDARY OPTION, NOT YET AUTHORISED.

XM8 RE-FREEZE: DEFERRED.

WS5-C CLOSURE: NOT AUTHORISED.

WS-6: NOT OPENED.

Authority: figurativelycthulhu

The next step should be a narrow corrective assessment that establishes whether native structured output can be introduced without weakening the existing provider, CIET and frozen-contract boundaries.

End of Authority Commission.
