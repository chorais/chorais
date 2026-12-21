# AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-ANCHORED-TOOL-STAGE-EXAMPLES-AND-PRODUCTION-CONFORMANCE-COMMISSION-01

**Corrected Authored Examples, Production CLI Tool Execution, Governance Preservation and FM-M9 Acceptance**

- **Authority:** figurativelycthulhu
- **Executor:** Zed
- **Programme:** Chorais MVP Execution Realisation
- **Tranche:** CHORAIS-MVP-ER-01
- **Classification:** Bounded documentation, fixture and production-conformance commission
- **Execution model:** FM-M7 Fugue-Fast
- **Methodology:** FM-M9
- **Status:** DRAFT FOR AUTHORITY ISSUE

## Governing authority

MVP-PROD Authority Checkpoint. PB-2 Contract Assessment. PB-2 S2 Authority Adjudication. MVP-R1 Acceptance. FM-M9 Methodology Adoption and Promotion.

## 15. Purpose

The Authority commissions correction of misleading authored tool-stage examples and verification of the already accepted production tool-execution pathway.

MVP-R2 SHALL:

- Preserve explicit `: tool` stage anchoring.
- Correct onboarding examples.
- Correct documentation examples.
- Replace unavailable tool names with registered production tools.
- Preserve composite-stage fail-closed behaviour.
- Demonstrate production CLI tool execution.
- Demonstrate typed tool results.
- Demonstrate downstream WS-3 binding.
- Preserve governance admission/refusal.
- Preserve WS-1 golden loudness.
- Reconcile tool-stage journal/replay limitations.
- Return FM-M9 production-conformance evidence.

**No runtime implementation or stage-typing promotion is authorised.**

## 16. Binding S2 Authoring Contract

### Accepted executable form

```
stage Generate: tool {
    tool LlmGenerate(
        provider_id: "provider.default",
        prompt: "hello"
    )
}
```

The exact authored syntax SHALL follow the accepted grammar and registered tool specification.

### Intentionally refused form

```
stage Generate {
    tool LlmGenerate(
        provider_id: "provider.default",
        prompt: "hello"
    )
}
```

Without the explicit anchor, the stage remains custom.

The existing refusal:

```
runtime.stage.invocations_unexecuted
```

SHALL remain binding.

### Additional restrictions

- No automatic custom → tool promotion.
- No inferred stage type.
- No second ToolInvoker.
- No parser/IR changes.
- No provider transport changes.
- No weakening of governance.

## 17. Example Correction Scope

The PB-2 assessment identified:

- Ten ensemble examples.
- Three onboarding examples.
- Unsupported composite-stage tool syntax.
- Unregistered tool names.

### Authorised corrections

Zed MAY:

- Replace composite examples with explicit anchored tool stages.
- Replace unavailable tool targets with registered production tools.
- Correct arguments to match actual tool schemas.
- Preserve the educational purpose of each example.
- Update corresponding documentation explanations.
- Update example-specific expected outputs where necessary.
- Preserve original historical evidence.
- Add production CLI conformance fixtures.

### Tool availability

Use only capabilities confirmed in the actual production registry.

Representative accepted tool IDs include:

- `llm_generate`
- `llm_chat`
- `embed`
- `retrieve`
- `hybrid_search`
- `rerank`
- `chunk`
- `vector_store_query`
- `vector_store_upsert`
- `http_fetch`
- `image_generate`
- `audio_transcribe`
- `calendar_create_event`
- `slack_post_message`
- `github_issue_create`

The Executor SHALL verify tool registration and argument contracts before using any example.

**A registered tool is not automatically authorised for invocation.**

## 18. Example-Correction Acceptance

R2-EX01..EX12

| Gate | Requirement |
| --- | --- |
| EX01 | All affected examples inventoried |
| EX02 | Original educational intent preserved |
| EX03 | Explicit tool anchors used |
| EX04 | Registered tool identities used |
| EX05 | Arguments satisfy tool schemas |
| EX06 | Examples parse and lower correctly |
| EX07 | Tool stages execute through production CLI |
| EX08 | Typed results materialise correctly |
| EX09 | WS-3 downstream binding works |
| EX10 | Governance refusal remains effective |
| EX11 | WS-1 golden loudness remains unchanged |
| EX12 | FM-M9 production-conformance evidence complete |

R2-EX01..EX12 require 12/12 PASS.

## 19. Executable Production Fixtures

R2-F01..F16

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F01 | Anchored tool stage | Production CLI execution succeeds |
| F02 | Resolved arguments | Correct typed values |
| F03 | WS-3 reference argument | Correct resolution |
| F04 | Tool result materialisation | Typed payload preserved |
| F05 | Downstream consumption | Correct WS-3 binding |
| F06 | Multiple tool rows | Deterministic authored order |
| F07 | Governance-refused tool | Zero tool calls |
| F08 | Unknown tool | Explicit typed failure |
| F09 | Invalid arguments | Fail-closed validation |
| F10 | Tool failure | Canonical error attribution |
| F11 | Tool invocation identity | Existing metadata preserved |
| F12 | Replay capability boundary | Explicit qualification; no false replay claim |
| F13 | Corrected onboarding example | Production CLI success |
| F14 | Legacy provider execution | No regression |
| F15 | Restricted/destructive tool | No unauthorised side effect |
| F16 | End-user production conformance | Observable accepted result |

### Important F11/F12 limitation

The PB-2 assessment established that:

- Tool-stage accepted-output journalling is not yet implemented.
- Tool-stage provider evidence is not included in the CLI envelope's provider-resolution hash.
- Complete tool-stage recorded replay remains unproven.

MVP-R2 SHALL not represent these capabilities as implemented.

F11 SHALL verify the existing invocation identity and replay metadata.

F12 SHALL record the current replay limitation and identify the responsible successor.

A separate implementation commission is required to close the journal/replay gap.

## 20. FM-M9 Production Acceptance

Every corrected example SHALL be classified against its intended user.

### Required evidence

- Actual production CLI command.
- Authored example.
- Tool identity.
- Provider identity.
- Governance disposition.
- Exit status.
- Typed result.
- Error classification.
- Relevant output digest.
- PASS/FAIL.
- Production-conformance classification.

### Acceptance rule

A corrected example SHALL NOT be marked production-conformant solely because it parses or passes a unit test.

Where a tool is intentionally restricted, the correct result may be a governed refusal.

No example may weaken security or governance merely to demonstrate execution.

## 21. Certified-Surface Restrictions

MVP-R2 is restricted to:

- Ensemble examples.
- Onboarding examples.
- Documentation and walkthroughs.
- Example-specific fixtures.
- Production CLI conformance tests.
- Additive evidence and governance records.

### Prohibited product changes

- `chord/ir/builder.py`
- `chorais/runtime/stage_executor.py`
- `chorais/runtime/tool_invoker.py`
- `chord/bootstrap/run_chord.py`
- Provider transports.
- Registry implementations.
- Chord grammar/parser.
- EMR/replay implementation.

Any required product-source modification triggers a stop-and-return.

## 22. Regression and Preservation

Zed SHALL run:

- Corrected onboarding examples.
- Corrected ensemble examples.
- Documentation-gallery tests.
- WS-1 EBC-1A/1F loudness tests.
- Tool-stage runtime tests.
- Governance/refusal tests.
- WS-3 binding.
- WS5-A/B/C compatibility.
- Relevant WS6-C/D compatibility.
- Production CLI end-to-end tests.
- XM8/M7 preservation checks.

### Full suite

No complete unit-suite run is required solely for documentation/example correction.

The full suite remains scheduled for W7-M7.

### Preservation

XM8 remains locked at 405 members.

No re-freeze or M7 re-pin is authorised.

## 23. Required MVP-R2 Deliverables

- R2-D01: Example and Documentation Inventory.
- R2-D02: Corrected Anchored-Tool Examples.
- R2-D03: Registered Tool Identity Verification.
- R2-D04: Production CLI Execution Evidence.
- R2-D05: Typed Materialisation and WS-3 Binding.
- R2-D06: Governance and Refusal Conformance.
- R2-D07: WS-1 Golden Loudness Preservation.
- R2-D08: R2-EX01..EX12 Acceptance Matrix.
- R2-D09: R2-F01..F16 Fixture Evidence.
- R2-D10: FM-M9 Production-Conformance Register.
- R2-D11: Journal/Replay Successor Dependency.
- R2-D12: Targeted Regression and XM8 Preservation.
- R2-D13: Final Milestone Recommendation.

## 24. MVP-R2 Stop Conditions

Zed SHALL stop if:

- An example requires changing the accepted grammar.
- A tool is not registered.
- A tool requires unapproved privileges.
- Governance admission would be weakened.
- A composite custom stage must become executable.
- A frozen golden assertion requires rewriting.
- Product-source modification becomes necessary.
- An unexplained XM8 discrepancy appears.
- Historical evidence would require rewriting.
- A standing pause prohibits the proposed activity.

A deliberately refused example may remain as a labelled negative-path demonstration.

## 25. Milestone-End Direction

Zed SHALL:

- Record this commission verbatim.
- Verify the starting baseline.
- Correct the authorised examples.
- Execute R2-F01..F16.
- Complete R2-EX01..EX12.
- Produce R2-D01..D13.
- Run targeted regression.
- Preserve WS-1 golden loudness.
- Record FM-M9 classifications.
- Maintain XM8 integrity.
- Append the milestone additively.
- Return GREEN / AMBER / RED.
- Request CONTINUE / HOLD / RETURN / STOP.
- STOP before any additional MVP remediation.

## MVP-R2 Authority Determinations

- D-1: MVP-R2 example and documentation remediation is COMMISSIONED.
- D-2: S2 explicit tool anchoring remains binding.
- D-3: No automatic stage-typing promotion is authorised.
- D-4: Production CLI conformance is mandatory.
- D-5: WS-1 golden loudness SHALL remain unchanged.
- D-6: Governance and security remain fail-closed.
- D-7: Tool-stage journal/replay limitations remain successor-owned.
- D-8: R2-EX01..EX12 and R2-F01..F16 are mandatory.
- D-9: No product-source change, XM8 re-freeze or remote push is authorised.

## Authority Sign-off

- **Authority:** figurativelycthulhu
- **Disposition:** AUTHORISE MVP-R2 ANCHORED TOOL-STAGE EXAMPLES, DOCUMENTATION CORRECTION AND PRODUCTION CLI CONFORMANCE

- MVP-R2: AUTHORISED
- S2: BINDING
- Tool execution: EXISTING PRODUCTION PATH
- Golden loudness: PRESERVED
- FM-M9: MANDATORY
- Journal/replay: RECORDED SUCCESSOR LIMITATION
- XM8: 405 MEMBERS, LOCKED
- Remote push: NOT AUTHORISED

**End of Instrument 2.**

## Recommended Execution Sequence

The two commissions are independent.

| Step | Direction |
| --- | --- |
| 1 | Record both commissions |
| 2 | Verify XM8, certified surfaces and standing pauses |
| 3 | Execute W7-M5 within its authorised provider-path boundary |
| 4 | Execute MVP-R2 documentation and production-conformance work independently |
| 5 | Return separate milestone reports |
| 6 | Preserve the respective M5/M6 and R2 successor checkpoints |

No automatic progression is authorised between milestones.

## Drafting rationale

W7-M5 addresses a genuine production-provenance deficiency: the actual selected model must be attributable through execution, journalling and replay, not inferred from authored configuration.

MVP-R2 addresses a different problem: the documentation teaches a form that the accepted runtime intentionally refuses. Correcting examples and proving the anchored form through the CLI avoids weakening WS-1 contracts or reopening the parser.

Together, these commissions advance WS-7 and FM-M9 production conformance without conflating architectural remediation, documentation correction and provider-path authority.
