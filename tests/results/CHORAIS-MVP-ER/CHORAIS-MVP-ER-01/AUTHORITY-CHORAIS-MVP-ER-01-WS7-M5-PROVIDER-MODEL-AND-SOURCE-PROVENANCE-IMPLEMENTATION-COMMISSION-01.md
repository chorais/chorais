# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01

**Effective Model Attribution, R-29 Conformance, Source-of-Origin Provenance and Post-WS-7 Architectural Handover**

- **Authority:** figurativelycthulhu
- **Executor:** Zed
- **Programme:** Chorais MVP Execution Realisation
- **Tranche:** CHORAIS-MVP-ER-01
- **Workstream:** WS-7, Governance, Provenance and Execution Evidence
- **Milestone:** W7-M5
- **Execution model:** FM-M7 Fugue-Fast
- **Classification:** Bounded behavioural implementation commission
- **Status:** DRAFT FOR AUTHORITY ISSUE

## Governing authority

WS-7 D0 Architectural Determinations. W7-M1 through W7-M4 Authority Acceptance. AD-5 Production Architecture Synthesis Determination. MVP-R1 Acceptance and PB-2 S2 Adjudication. FM-M9 Role-Appropriate Production-Conformance Methodology. Applicable XM8, FCQR and standing-pause instruments.

## 1. Purpose

The Authority commissions W7-M5 to establish evidence-backed attribution of the actual model selected and invoked during production execution.

W7-M5 SHALL implement:

- Authored model-declaration preservation.
- Request-resolved model attribution.
- Effective wire-model attribution.
- Provider-reported model attribution.
- Execution, stage and invocation correlation.
- Source-of-origin provenance.
- Explicit missing-evidence classification.
- Journal integrity.
- Recorded replay compatibility.
- R-29 implementation evidence.
- Production CLI conformance.
- Post-WS-7 routing-convergence design handover.

No provider selection, transport, retry or recovery behaviour may change merely to add attribution.

## 2. W7-M5 Entry Conditions

M5-ENTRY01..ENTRY12

| Gate | Required condition |
| --- | --- |
| ENTRY01 | W7-M4 acceptance recorded |
| ENTRY02 | AD-5 synthesis ratification recorded |
| ENTRY03 | MVP-R1 accepted |
| ENTRY04 | PB-2 S2 disposition recorded |
| ENTRY05 | PB-2 and M5 implementation independence confirmed |
| ENTRY06 | Current HEAD and working tree attributed |
| ENTRY07 | XM8 manifest independently verified |
| ENTRY08 | Fourteen existing WS-7 discrepancies reconciled |
| ENTRY09 | Exact M5 certified surfaces identified |
| ENTRY10 | Pause #6 applicability determined |
| ENTRY11 | R-29 original acceptance requirement verified |
| ENTRY12 | No excluded surface modification required |

12/12 PASS required before behavioural implementation.

An applicable but ungranted Pause #6 exception blocks the affected edit.

## 3. Canonical Model-Attribution Contract

The Authority confirms three distinct identities.

| Identity | Meaning |
| --- | --- |
| Authored model | Model declared by the user or authored source |
| Request-resolved model | Model selected by the accepted runtime binding |
| Provider-reported model | Model identity returned by the provider, where available |

The request-resolved model SHALL remain the primary execution identity.

### Mandatory evidence

Each applicable invocation SHALL preserve:

- Execution ID.
- Stage ID.
- Invocation ID.
- Member/persona identity, where applicable.
- Authored provider/model declaration.
- Resolved provider identity.
- Request-resolved model.
- Effective request model.
- Provider-reported model, if supplied.
- Evidence classification.
- Journal reference.
- Integrity digest.

### Missing evidence

Unavailable provider-reported metadata SHALL be explicitly classified as absent.

An authored "default" declaration SHALL NOT be represented as proof of the actual model used.

## 4. Source-of-Origin Provenance

W7-M5 SHALL extend the accepted WS6-D provenance contract without inventing source evidence.

### Required origin categories

- Authored Chord input.
- Calling-Scena input.
- Prior-stage output.
- Tool output.
- Provider response.
- Member contribution.
- Registry-resolved definition.
- Collective-derived output.
- Recorded replay input.

### Evidence classifications

- observed
- inherited
- unavailable

### Mandatory chain

Where evidenced, provenance SHALL permit tracing:

Source → execution invocation → provider/model response → accepted output → downstream consumption.

The chain SHALL preserve source references, execution identity, transformation evidence and applicable digests.

A Registry definition identity is not automatically the factual origin of generated content.

## 5. Certified-Surface Authority

### 5.1 Primary candidate surfaces

| Surface | Permitted purpose |
| --- | --- |
| `chorais/runtime/stage_executor.py` | Stage/invocation attribution |
| `chorais/runtime/persona_executor.py` | Request-resolved model carriage |
| `chorais/runtime/provider_adapter.py` | Effective request-model evidence |
| `chorais/runtime/runtime_classes.py` | Additive typed provenance |
| `chorais/runtime/accepted_output_journal.py` | Integrity-protected attribution |
| `chorais/runtime/institutional_provenance.py` | Source-origin chain extension |
| `chorais/cli/main.py` | Production CLI evidence integration |

These are candidate modification surfaces, not unrestricted permissions.

Before editing each surface, Zed SHALL verify its exact digest, XM8 membership, M7 status, frozen contracts and applicable pause restrictions.

### 5.2 Pause #6

A provider-facing change requires a narrow Pause #6 exception where the governing restriction applies.

The exception request SHALL specify:

- Exact file and function.
- Existing SHA-256.
- Minimum proposed change.
- Why attribution cannot be achieved elsewhere.
- Provider/governance implications.
- Required live acceptance.
- Rollback plan.
- Exception expiry.

**No Pause #6 exception is granted by this commission.**

If the necessary attribution cannot be implemented without a restricted provider-path edit, Zed SHALL stop that portion and return for Authority.

## 6. R-29 Acceptance Contract

R29-AC01..AC12

| Gate | Required evidence |
| --- | --- |
| AC01 | Actual selected model recorded in stage provenance |
| AC02 | Authored declaration preserved separately |
| AC03 | Request-resolved identity preserved |
| AC04 | Effective request model matches actual wire payload |
| AC05 | Provider-reported identity independently preserved |
| AC06 | "default" is not misrepresented as the actual model |
| AC07 | Missing provider-reported identity explicitly classified |
| AC08 | Execution/stage/invocation correlation correct |
| AC09 | Governance admission and refusal unchanged |
| AC10 | Journal and replay preserve attribution |
| AC11 | No unauthorised provider substitution |
| AC12 | Live and deterministic acceptance evidence complete |

R29-AC01..AC12 require 12/12 PASS.

R-29 SHALL remain OPEN until a separate Authority concern-closure determination.

## 7. Executable R-29 Fixtures

R29-F01..F16

| Fixture | Scenario | Expected result |
| --- | --- | --- |
| F01 | Explicit authored model | Declaration preserved |
| F02 | Authored "default" | Resolved model separately recorded |
| F03 | Runtime model resolution | Correct resolved identity |
| F04 | Effective wire request | Exact model attribution |
| F05 | Provider reports model | Independent reported identity |
| F06 | Provider omits model | Explicit absence |
| F07 | Provider reports unexpected model | Attributable mismatch |
| F08 | Multiple stage invocations | No identity cross-contamination |
| F09 | Parallel members | Correct per-member attribution |
| F10 | Governance refusal | Zero provider calls |
| F11 | Unauthorised model | Explicit rejection |
| F12 | Transport failure | Requested identity retained |
| F13 | Journalled invocation | Digest-valid model evidence |
| F14 | Recorded replay | Identical evidence, zero provider calls |
| F15 | Legacy record without model metadata | Compatible absence handling |
| F16 | Governed live production invocation | Actual wire-model evidence |

### Mandatory evidence

Each fixture SHALL record:

- Exact test function.
- Evidence class.
- Expected and actual result.
- Model identities.
- Provider identity.
- Execution/stage/invocation references.
- Governance disposition.
- Journal digest.
- Provider-call count.
- PASS/FAIL.

**F16 must exercise an authorised live provider through the production pathway. Mock evidence alone cannot satisfy F16.**

## 8. W7-M5 Acceptance Gates

M5-AC01..AC20

| Gate | Requirement |
| --- | --- |
| AC01 | Opening baseline verified |
| AC02 | Certified surfaces authorised |
| AC03 | Authored model identity preserved |
| AC04 | Request-resolved model recorded |
| AC05 | Effective wire-model attributable |
| AC06 | Provider-reported model preserved |
| AC07 | Missing identity explicitly classified |
| AC08 | Execution/stage/invocation correlation correct |
| AC09 | Governance and refusal preserved |
| AC10 | Model mismatch classified |
| AC11 | Source-of-origin references preserved |
| AC12 | Provenance classifications correct |
| AC13 | Journal integrity preserved |
| AC14 | Recorded replay compatible |
| AC15 | Zero provider/Registry rediscovery during replay |
| AC16 | R29-AC01..AC12 PASS |
| AC17 | R29-F01..F16 PASS |
| AC18 | Legacy WS5/WS6 compatibility |
| AC19 | Targeted regression passes |
| AC20 | XM8/M7 drift attributed |

M5-AC01..AC20 require 20/20 PASS.

## 9. Live Acceptance Safeguards

LIVE-G0 SHALL apply before authorised live testing.

The accepted baseline model remains:

**gemma4:12b**

Live evidence SHALL include:

- Authorised provider/model.
- Redacted endpoint configuration.
- Governance admission.
- Synthetic inputs.
- Invocation and timeout ceilings.
- No silent retry.
- No response repair.
- No mock fallback.
- Actual wire attribution.
- Provider-reported identity where available.
- Explicit failure classification.

No unauthorised provider substitution is permitted.

## 10. Post-WS-7 Routing-Convergence Handover

W7-M5 SHALL produce a design-only successor handover reflecting the ratified modified AD-5 Option A.

### Required contents

- Production E-S/E-N execution boundaries.
- Shared admission seam.
- S-1..S-10 surgical convergence register.
- Pure evaluator plus immutable versioned configuration.
- Governance-refusal precedence.
- Canonical error identity.
- Deterministic execution identity.
- Journal and evidence integration.
- Replay requirements.
- Dormant E-A/E-G retention.
- Certified-surface schedule.
- Regression and rollback requirements.

### Preferred future sequence

Identity → taxonomy → policy evaluation → journal → replay → domain adoption.

This is a successor design deliverable.

**No routing-convergence implementation is authorised under W7-M5.**

## 11. Regression and Preservation

### Targeted regression

Zed SHALL run:

- W7-M1 governance evidence.
- W7-M2 taxonomy.
- W7-M3 error termination.
- W7-M4 routing.
- WS5-A/B/C provider/model materialisation.
- WS6-C/D collective execution.
- WS-3 binding.
- EMR journal/replay.
- Governance/refusal.
- Relevant CLI production tests.
- XM8 lockdown and M7 pins.

### Full suite

The complete unit suite remains scheduled for W7-M7 unless a separately authorised parser-regeneration cycle requires it earlier.

### XM8

Starting SHA-256:

`43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`

Membership: 405
Status: X.M.8 LOCKED

The fourteen previously attributed discrepancies remain recorded.

New M5 drift SHALL be separately attributed.

No re-freeze is authorised.

## 12. Risks and Stop Conditions

Zed SHALL stop if:

- A required Pause #6 exception is unavailable.
- Actual model identity cannot be established.
- Provider selection behaviour changes.
- Governance admission changes.
- Retry behaviour changes.
- A frozen contract requires incompatible modification.
- Replay requires provider reinvocation.
- Source-origin evidence would be fabricated.
- An excluded certified surface requires modification.
- Unexplained XM8 drift appears.
- Historical evidence would require rewriting.
- An unapproved routing-convergence change becomes necessary.

## 13. Required Deliverables

- M5-D01: Opening and Certified-Surface Compliance.
- M5-D02: Model Attribution Contract.
- M5-D03: Request-Resolved Model Evidence.
- M5-D04: Effective Wire-Model Attribution.
- M5-D05: Provider-Reported Identity.
- M5-D06: R-29 Acceptance Matrix.
- M5-D07: R-29 Fixture Evidence.
- M5-D08: Source-of-Origin Provenance.
- M5-D09: Governance and Refusal.
- M5-D10: Journal and Replay.
- M5-D11: Targeted Regression and XM8 Drift.
- M5-D12: Pause #6 Compliance.
- M5-D13: Post-WS-7 Convergence Handover.
- M5-D14: Residual Qualifications.
- M5-D15: Final Milestone Recommendation.

## 14. Milestone-End Direction

Zed SHALL:

- Record this commission verbatim.
- Verify M5-ENTRY01..ENTRY12.
- Implement only authorised surfaces.
- Execute R29-F01..F16.
- Complete R29-AC01..AC12.
- Complete M5-AC01..AC20.
- Run targeted regression.
- Reconcile XM8/M7 drift.
- Produce M5-D01..D15.
- Record the milestone additively.
- Return GREEN / AMBER / RED.
- Request CONTINUE / HOLD / RETURN / STOP.
- STOP before W7-M6.

## W7-M5 Authority Determinations

- D-1: W7-M5 is COMMISSIONED SUBJECT TO ENTRY CONDITIONS.
- D-2: Actual selected-model attribution is mandatory.
- D-3: R29-AC01..AC12 and R29-F01..F16 are mandatory.
- D-4: Source-of-origin provenance must remain evidence-grounded.
- D-5: Pause #6 remains separately approval-gated.
- D-6: Post-WS-7 convergence handover is mandatory.
- D-7: No routing-convergence implementation is authorised.
- D-8: R-29 remains OPEN pending separate closure.
- D-9: W7-M6 requires separate Authority approval.
- D-10: No XM8 re-freeze, standing-pause release or remote push is authorised.

## Authority Sign-off

- **Authority:** figurativelycthulhu
- **Disposition:** AUTHORISE CONTROLLED W7-M5 PROVIDER/MODEL AND SOURCE-PROVENANCE IMPLEMENTATION

- W7-M5: AUTHORISED SUBJECT TO ENTRY GATES
- R-29: ACCEPTANCE EVIDENCE REQUIRED
- Pause #6: SEPARATELY GATED
- Convergence: DESIGN HANDOVER ONLY
- W7-M6: NOT RELEASED
- XM8: 405 MEMBERS, LOCKED
- Remote push: NOT AUTHORISED

**End of Instrument 1.**
