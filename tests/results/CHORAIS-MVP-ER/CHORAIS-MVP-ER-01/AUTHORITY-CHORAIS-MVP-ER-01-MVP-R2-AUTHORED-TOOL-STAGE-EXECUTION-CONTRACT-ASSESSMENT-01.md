# Instrument 1: PB-2 Contract Assessment Commission

AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-AUTHORED-TOOL-STAGE-EXECUTION-CONTRACT-ASSESSMENT-01

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Evidence-only contract assessment and implementation-readiness commission
Execution model: FM-M7 Fugue-Fast
Status: DRAFT FOR AUTHORITY ISSUE

## 1. Purpose

The Authority commissions a bounded investigation of PB-2, the absence of CLI-executable authored tool-stage invocations.

The accepted MVP production audit demonstrated that ToolInvoker is wired into E-S, but authored tool-stage invocations are refused with runtime.stage.invocations_unexecuted. This is correct fail-closed behaviour but leaves an accepted MVP capability unavailable through the tested user-facing route.

PB-2 remains an MVP execution-realisation obligation. It SHALL NOT be silently deferred to WS-LE.

## 2. Mandatory contract assessment

Zed SHALL establish:

| Gate | Required determination |
|---|---|
| PB2-C01 | Accepted authored tool syntax and examples identified |
| PB2-C02 | Parser, AST and IR invocation carriage verified |
| PB2-C03 | Existing ToolInvoker interface and production wiring verified |
| PB2-C04 | Tool identity and version resolution specified |
| PB2-C05 | Argument evaluation and WS-3 reference resolution specified |
| PB2-C06 | Governance admission and refusal boundary established |
| PB2-C07 | Tool execution ordering and side-effect rules specified |
| PB2-C08 | Typed result materialisation specified |
| PB2-C09 | Downstream WS-3 binding specified |
| PB2-C10 | Journal identity and recorded replay obligations specified |
| PB2-C11 | Exact certified surfaces, XM8 impact and rollback identified |
| PB2-C12 | Production CLI acceptance and negative-path fixtures prepared |

PB2-C01..C12: 12/12 evidenced assessments required.

A gate may pass by establishing a genuine contract limitation. It does not imply implementation acceptance.

## 3. Required architectural boundaries

The proposed implementation SHALL:

- Reuse the existing ToolInvoker.
- Preserve canonical governance admission.
- Preserve fail-closed refusal.
- Avoid a second tool-execution subsystem.
- Preserve deterministic execution ordering.
- Preserve accepted provider/tool identity distinctions.
- Preserve typed result materialisation.
- Preserve journal and replay integrity.
- Avoid executing unauthorised side effects.

The assessment SHALL explicitly distinguish ordinary tool execution from privileged, destructive or externally consequential tool actions.

No general permission to execute arbitrary authored tools is granted.

## 4. Surgical implementation candidates

Zed SHALL inspect:

| Surface | Assessment purpose |
|---|---|
| chorais/runtime/stage_executor.py | Current refusal and invocation-execution seam |
| chorais/runtime/tool_invoker.py | Existing governed tool dispatch |
| chord/ir/builder.py | Authored invocation carriage |
| chord/bootstrap/run_chord.py | Existing ToolInvoker wiring |
| Existing journal/replay contracts | Invocation evidence and historical reuse |

For every proposed modification, record the exact path, current SHA-256, XM8/M7 status, intended edit, governance impact and required tests.

No product-source modification is authorised by this assessment.

## 5. Proposed implementation acceptance tests

The eventual remediation commission SHALL include at least:

| Fixture | Scenario | Required outcome |
|---|---|---|
| PB2-F01 | Valid authored tool invocation | Executes through production CLI |
| PB2-F02 | Tool with resolved arguments | Correct typed arguments |
| PB2-F03 | WS-3 reference in tool argument | Correct binding |
| PB2-F04 | Typed tool result | Correct materialisation |
| PB2-F05 | Tool output consumed downstream | Correct WS-3 result |
| PB2-F06 | Multiple declared invocations | Deterministic ordering |
| PB2-F07 | Governance-refused tool | Zero tool calls |
| PB2-F08 | Unknown tool | Explicit failure |
| PB2-F09 | Invalid arguments | Explicit validation failure |
| PB2-F10 | Tool execution failure | Canonical error and provenance |
| PB2-F11 | Journalled tool invocation | Stable identity and digest |
| PB2-F12 | Recorded replay | Zero tool reinvocation |
| PB2-F13 | Existing onboarding example | Accepted execution or explicit justified limitation |
| PB2-F14 | Legacy provider execution | No regression |
| PB2-F15 | Restricted/destructive tool | No unauthorised side effects |
| PB2-F16 | End-user CLI integration | Observable accepted result |

These are future executable acceptance requirements, not tests already passed.

## 6. Required deliverables

- PB2-D01: Authored Tool Contract Inventory.
- PB2-D02: IR and Runtime Compatibility.
- PB2-D03: Governance and Side-Effect Contract.
- PB2-D04: Materialisation and WS-3 Binding.
- PB2-D05: Journal and Replay Contract.
- PB2-D06: Certified-Surface and Preservation Schedule.
- PB2-D07: PB2-C01..C12 Matrix.
- PB2-D08: PB2-F01..F16 Fixture Specification.
- PB2-D09: Implementation Risk and Rollback.
- PB2-D10: Final Scope and Implementation Recommendation.

## 7. Stop conditions

Zed SHALL stop if:

- Accepted IR cannot represent the required invocation.
- A second tool executor becomes necessary.
- Governance admission would be weakened.
- Tool side effects cannot be bounded or attributed.
- Replay would require tool reinvocation.
- An excluded certified surface requires modification during assessment.
- Unexplained XM8 drift appears.
- Historical evidence would require rewriting.

## 8. Authority return

Zed SHALL return one of:

- READY FOR SURGICAL IMPLEMENTATION
- READY WITH CONDITIONS
- ARCHITECTURAL ADJUDICATION REQUIRED
- BLOCKED

The return SHALL recommend whether PB-2 implementation can proceed independently of W7-M5.

STOP before behavioural implementation.

## Authority determinations

- PB2-D-1: PB-2 contract assessment is COMMISSIONED.
- PB2-D-2: PB-2 remains within MVP execution-realisation scope.
- PB2-D-3: Existing ToolInvoker reuse is mandatory.
- PB2-D-4: Sixteen future acceptance fixtures are required.
- PB2-D-5: No behavioural implementation is authorised.
- PB2-D-6: W7-M5 remains subject to its release conditions.
- PB2-D-7: No remote push or publication is authorised.

Disposition: AUTHORISE PB-2 CONTRACT ASSESSMENT; RESERVE IMPLEMENTATION FOR SEPARATE AUTHORITY.
