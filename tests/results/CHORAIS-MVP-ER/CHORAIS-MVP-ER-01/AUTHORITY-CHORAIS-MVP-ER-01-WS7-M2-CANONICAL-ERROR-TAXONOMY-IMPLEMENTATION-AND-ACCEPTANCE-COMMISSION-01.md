# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M2-CANONICAL-ERROR-TAXONOMY-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01

Canonical Error Lexicon, Classification Hierarchy, Severity Conversion, X5/SCENA Identity Preservation and Runtime Error Compatibility

- Authority: figurativelycthulhu
- Executor: Zed
- Programme: Chorais MVP Execution Realisation
- Tranche: CHORAIS-MVP-ER-01
- Workstream: WS-7, Governance, Provenance and Execution Evidence
- Milestone: W7-M2, Canonical Error Taxonomy
- Classification: Bounded behavioural implementation commission, taxonomy ratification and mandatory acceptance specification
- Execution model: FM-M7 Fugue-Fast
- Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01
- WS-7 W7-M1 Authority Checkpoint Disposition.
- Applicable XM8, FCQR, standing-pause, governance and replay instruments.

Authoritative evidence:

- WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-REPORT-01.md
- WS7-PRE-IMPLEMENTATION-EVIDENCE-REPORT-01.md
- WS7-M1-IMPLEMENTATION-REPORT-01.md

The accepted design identifies approximately 151 runtime.* codes, six severity vocabularies, dual CanonicalError representations and multiple legacy error families requiring explicit reconciliation.

## 1. Purpose

The Authority commissions W7-M2 to implement the accepted canonical error architecture.

W7-M2 SHALL deliver:

- A consolidated canonical error lexicon.
- Explicit error-family ownership.
- Canonical versus diagnostic identity separation.
- V4/V5 severity compatibility.
- Explicit fatal/critical mapping.
- Runtime/Scena CanonicalError conversion.
- X5 error identity preservation.
- Reconciliation of SCENA_UNKNOWN_ERROR.
- MCP raw-error identity preservation.
- Governance refusal classification.
- Error Registry compatibility.
- EMR and replay compatibility.
- Deterministic taxonomy validation.
- Negative-path conformance.
- WS-LE error-matching prerequisites.

W7-M2 SHALL NOT implement error recovery, retries or new error-routing behaviour.

## 2. Canonical Error Architecture

The Authority establishes three distinct layers.

**Layer A: Canonical execution error** — the authoritative execution-time representation. Primary vocabulary: `runtime.*`. This is the identity used for execution-time classification, termination and attributable runtime evidence.

**Layer B: Subsystem diagnostic identity** — the originating error code or diagnostic classification. Examples: `X5-VAL-001`, `SCENA_UNKNOWN_ERROR`, `X9.E002`, `E-REPLAY-VAL-001`. Diagnostic identities SHALL remain attributable even when mapped into a canonical execution error.

**Layer C: Compatibility and presentation** — the representation consumed by: Authored Scena diagnostics, Chord validation, Runtime execution, Governance, CLI diagnostics, EMR, Replay, Future WS-LE handlers, Binding invariant: Canonicalisation may transform an error's representation, but SHALL NOT silently destroy its original identity, severity, origin or causal evidence.

## 3. Canonical Taxonomy Lexicon

### 3.1 Required taxonomy entry

Every matchable canonical error SHALL have a design-time entry containing:

| Field | Requirement |
|---|---|
| canonical_code | Unique authoritative execution-time code |
| original_code | Originating diagnostic code, where applicable |
| family | Canonical error family |
| category | Functional classification |
| origin_subsystem | Source subsystem |
| severity | V5 execution severity |
| recoverability | Existing classification or explicit unknown |
| terminality | Terminal, non-terminal or undetermined |
| governance_effect | Applicable refusal or admission consequence |
| handler_eligibility | Eligible, ineligible or undetermined |
| legacy_aliases | Explicit compatible aliases |
| evidence_source | Contract or implementation authority |
| schema_version | Taxonomy version |

These are logical taxonomy fields. Zed SHALL use existing accepted carriers where possible. No incompatible public-schema expansion is authorised merely by this table.

## 4. Canonical Error Hierarchy

The Authority adopts the following conceptual hierarchy.

### 4.1 Execution-time root: CanonicalExecutionError

- **Family A: Validation and authoring** — Chord syntax; Scena validation; Canonicalisation; Schema validation; Invalid configuration.
- **Family B: Binding and resolution** — Missing reference; Invalid reference; Type mismatch; Candidate resolution; Invalid Registry-object identity.
- **Family C: Governance and admission** — Policy refusal; Governance blocking; Admission failure; Resource ceiling; Safety prohibition.
- **Family D: Provider and tool** — Provider unavailable; Provider timeout; Provider rate limit; Invalid provider request; Tool invocation failure; Tool capability refusal.
- **Family E: Execution and orchestration** — Stage failure; Invocation failure; Transition failure; Coordination failure; Execution termination.
- **Family F: Integrity and replay** — Journal conflict; Missing record; Identity mismatch; Digest mismatch; Replay validation failure; Evidence tampering.
- **Family G: Determinism and compatibility** — Non-deterministic evaluation; Contract mismatch; Unsupported representation; Incompatible schema version.

**Important restriction**: These families are classification groups, not permission to invent new canonical error codes. Zed SHALL map existing codes into the hierarchy. Any genuinely new canonical code requires explicit justification and Authority approval.

## 5. Error-Family Ownership (TAX-OWN01..OWN10)

| Family | Authoritative source |
|---|---|
| OWN01 | runtime.* execution records |
| OWN02 | Scena validation and canonicalisation |
| OWN03 | Chord ingestion and lowering |
| OWN04 | Governance and admission |
| OWN05 | Provider/model invocation |
| OWN06 | Tool/MCP invocation |
| OWN07 | Stage and orchestration |
| OWN08 | Journal and replay |
| OWN09 | Error Registry recoverability metadata |
| OWN10 | Legacy diagnostic compatibility |

Required rules:

- One canonical owner per matchable execution error.
- Multiple diagnostic aliases may map to one canonical code.
- The original diagnostic code remains preserved.
- Aliases SHALL NOT create independent canonical identities.
- Unsupported mappings fail explicitly.
- Legacy records remain readable.
- Unknown errors remain attributable.
- Governance refusals remain handler-ineligible where required.

## 6. Severity Hierarchy

The accepted execution-time severity vocabulary is V5.

| V5 severity | Meaning | V4 equivalent |
|---|---|---|
| info | Informational | info |
| warning | Non-fatal warning | warning |
| error | Execution or validation error | error |
| critical | Highest execution severity | fatal |

Mandatory rules:

- critical and fatal are explicitly mapped top-tier equivalents.
- Severity conversion is deterministic.
- Original severity is preserved where required.
- Unsupported severity fails explicitly.
- No silent downgrade to error.
- No implicit severity escalation.
- No unsupported new severity values.

Round-trip acceptance: `V5 → V4 → V5` and `V4 → V5 → V4` SHALL hold for all supported values.

## 7. Dual CanonicalError Conversion

The accepted representations remain: Runtime — `chorais/runtime/runtime_classes.py`, Runtime CanonicalError TypedDict. Scena — `chorais/scena/canonical.py`, frozen CanonicalError dataclass.

### 7.1 Conversion requirements

The implementation SHALL preserve: Error code; Original code; Message; Severity; Origin; Metadata/details; Available causal reference; Governance classification; Evidence reference.

Mandatory absence semantics: unavailable optional fields SHALL be omitted or explicitly classified as absent. No fabricated origin or policy metadata is permitted.

### 7.2 Conversion failure

Unsupported representations SHALL produce explicit typed failures. No conversion may silently fall back to `SCENA_UNKNOWN_ERROR` merely because the originating code is not recognised by a narrow registry.

## 8. X5 and SCENA Identity Preservation

The D0 assessment established that X5 validation codes can lose their identity during canonicalisation. W7-M2 SHALL implement the accepted AD-4 identity-preservation contract.

### 8.1 Required X5 population

The implementation SHALL explicitly cover: `X5-VAL-001`, `X5-VAL-002`, `X5-VAL-003`, `X5-VAL-004`, `X5-VAL-010`, `X5-REF-001`, `X5-REF-002`, `X5-REF-003`. These are the eight identified X5 validation/reference codes in the pre-implementation evidence.

Required result: every recognised X5 code SHALL retain its original identity through: Validation; Canonicalisation; Serialisation; Diagnostic output; Applicable runtime conversion.

Compatibility: existing validation-pass alias mappings SHALL be reused where authoritative. No duplicate alias system is authorised.

### 8.2 Unknown codes

A genuinely unknown code SHALL: remain identifiable as unknown; preserve its original raw identifier; fail explicitly where canonical matching requires a known code; never be silently misrepresented as a recognised X5 or SCENA code.

## 9. SCENA_UNKNOWN_ERROR Reconciliation

The Authority authorises a narrow correction to the accepted lossy sink behaviour.

Current problem: known X5 codes may be collapsed into `SCENA_UNKNOWN_ERROR`.

Required correction — Zed SHALL:

- Preserve recognised X5 identity.
- Preserve the original code in an accepted sidecar or compatible field.
- Preserve original severity.
- Preserve origin.
- Distinguish known-but-unmapped from genuinely unknown.
- Preserve existing canonical output structure where possible.
- Identify any changed golden fingerprints.
- Attribute all authorised drift.

Restriction: No blanket replacement of existing SCENA error codes is authorised.

## 10. MCP Raw-Error Preservation

The existing MCP mapping may combine multiple raw errors into one canonical runtime classification.

Required contract: preserve both `canonical_code` and `raw_error_code`. For example, a timeout and connection error may share an authorised canonical category while retaining distinct raw identities.

Mandatory rules: No fabricated raw code. No silent raw-code loss. No change to provider retry behaviour. No change to provider transport. No change to governance admission. No change to execution termination. Digest implications explicitly attributed.

If preserving raw identity requires changing a frozen hash contract, Zed SHALL stop for Authority adjudication.

## 11. Governance Refusal Classification

W7-M2 SHALL preserve the existing governance-refusal boundary.

Required classifications: `runtime.policy.*`; `runtime.governance.*`; X9 admission diagnostics; GovernanceBlockedError; existing GovernanceValidationError classes; governance-fatal resource ceilings.

Mandatory invariants: a refusal cannot become handler-eligible through conversion; a refusal cannot become retryable through taxonomy mapping; governance-fatal severity cannot be downgraded; X9 diagnostic identity remains attributable; existing admission and refusal outcomes remain unchanged; existing W7-M1 governance evidence remains compatible.

Important distinction: handler eligibility is a governed classification, not merely a function of severity. A non-critical error may still be handler-ineligible.

## 12. Error Registry Disposition

The existing `chorais/runtime/error_registry.py` SHALL be retained during W7-M2.

Permitted changes: additive taxonomy metadata; explicit compatibility mapping; recoverability classification reconciliation; validation of registered codes; versioned taxonomy evidence.

Prohibited: deleting the Registry; introducing a competing runtime error authority; reclassifying errors as retryable without governance; making recoverability metadata executable recovery policy; changing error-routing behaviour.

The final Registry retention/retirement question remains reserved.

## 13. Certified-Surface Authority

W7-M2 implementation SHALL be restricted to the following primary surfaces, subject to exact pre-edit digest verification.

| Surface | Permitted change |
|---|---|
| chorais/runtime/error_registry.py | Taxonomy and recoverability metadata |
| chorais/runtime/orchestration_surface.py | Error classification compatibility |
| chorais/scena/canonicalisation/passes/error_normalisation.py | X5 identity preservation and severity mapping |
| chorais/scena/canonicalisation/serialisation.py | Original-code sidecar preservation |
| chorais/scena/canonical.py | Explicit conversion support |
| chorais/scena/errors.py | Legacy diagnostic compatibility |
| chorais/runtime/mcp/unified_error_mapping.py | Raw-code preservation |
| chorais/runtime/mcp/errors.py | MCP diagnostic compatibility |
| chorais/providers/models.py | Provider error classification metadata |

Conditional surface: `chorais/runtime/runtime_classes.py` may require conversion integration. It is XM8-protected and already contains authorised W7-M1 changes. Any modification to it SHALL be explicitly justified and reconciled before editing.

Excluded: provider transports; retry engines; `transition_router.py`; `stage_executor.py` except separately authorised compatibility changes; replay harness; Registry stewardship APIs; Chord grammar/parser; recovery infrastructure.

No blanket source-edit authority is granted.

## 14. Pre-Implementation Checklist (W7-M2-IMP01..IMP16)

| Gate | Requirement |
|---|---|
| IMP01 | W7-M1 acceptance recorded |
| IMP02 | Current HEAD and working tree attributed |
| IMP03 | XM8 baseline verified |
| IMP04 | Six existing M1 drift entries reconciled |
| IMP05 | Eight M7 pin surfaces verified |
| IMP06 | Exact M2 certified-surface digests verified |
| IMP07 | Existing taxonomy vocabulary baselined |
| IMP08 | V4/V5 severity mapping specified |
| IMP09 | Dual CanonicalError conversion specified |
| IMP10 | X5 alias mappings inventoried |
| IMP11 | SCENA_UNKNOWN_ERROR collapse paths identified |
| IMP12 | MCP raw-code digest implications assessed |
| IMP13 | Governance refusal classification baselined |
| IMP14 | Legacy diagnostic fixtures baselined |
| IMP15 | Targeted regression baseline recorded |
| IMP16 | No excluded surface requires modification |

W7-M2-IMP01..IMP16 SHALL PASS before behavioural edits.

## 15. Mandatory Acceptance Gates (W7-M2-AC01..AC24)

| Gate | Required result |
|---|---|
| AC01 | Canonical taxonomy inventory complete |
| AC02 | One authoritative execution-time owner per code |
| AC03 | Existing runtime codes preserved |
| AC04 | Legacy diagnostic aliases explicit |
| AC05 | V5 severity authority preserved |
| AC06 | V4/V5 conversion round-trips |
| AC07 | fatal/critical mapping correct |
| AC08 | Unsupported severity fails explicitly |
| AC09 | Dual CanonicalError conversion works |
| AC10 | Original code preserved |
| AC11 | Origin and metadata preserved |
| AC12 | Unsupported conversion fails explicitly |
| AC13 | All eight identified X5 codes preserved |
| AC14 | Known X5 codes do not collapse silently |
| AC15 | Genuinely unknown errors classified explicitly |
| AC16 | SCENA serialisation compatibility preserved |
| AC17 | MCP raw-error identity preserved |
| AC18 | MCP canonical classification remains compatible |
| AC19 | Governance refusal remains handler-ineligible |
| AC20 | Governance refusal remains non-retryable |
| AC21 | W7-M1 governance evidence remains compatible |
| AC22 | EMR and replay compatibility preserved |
| AC23 | Legacy Scena/Chord diagnostics pass |
| AC24 | Targeted regression and XM8 drift attribution pass |

W7-M2-AC01..AC24 require 24/24 PASS.

## 16. Executable Acceptance Fixtures (W7-M2-F01..F36)

**A. Canonical taxonomy**

| Fixture | Scenario | Expected result |
|---|---|---|
| F01 | Existing runtime canonical code | Identity preserved |
| F02 | Legacy diagnostic code mapped | Canonical + original identity |
| F03 | Two aliases for one canonical code | One canonical owner |
| F04 | Unknown canonical code | Explicit unknown classification |
| F05 | Error Registry recoverability lookup | Metadata only, no recovery action |
| F06 | Duplicate conflicting taxonomy entry | Explicit validation failure |

**B. Severity**

| Fixture | Scenario | Expected result |
|---|---|---|
| F07 | V5 info → V4 → V5 | info |
| F08 | V5 warning → V4 → V5 | warning |
| F09 | V5 error → V4 → V5 | error |
| F10 | V5 critical → V4 → V5 | critical |
| F11 | V4 fatal → V5 → V4 | fatal |
| F12 | Unsupported severity | Typed failure |

**C. CanonicalError conversion**

| Fixture | Scenario | Expected result |
|---|---|---|
| F13 | Runtime → Scena conversion | Code/severity/origin preserved |
| F14 | Scena → Runtime conversion | Code/severity/details preserved |
| F15 | Missing optional origin | Explicit absence, no fabrication |
| F16 | Metadata-bearing error | Metadata preserved |
| F17 | Unsupported representation | Typed conversion failure |
| F18 | Conversion round-trip | No identity loss |

**D. X5 and SCENA**

| Fixture | Scenario | Expected result |
|---|---|---|
| F19 | X5-VAL-001..004 | Four identities preserved |
| F20 | X5-VAL-010 | Identity preserved |
| F21 | X5-REF-001..003 | Three identities preserved |
| F22 | Known X5 canonicalisation | No silent unknown collapse |
| F23 | Genuinely unknown code | Original identifier retained |
| F24 | SCENA serialisation | Compatible output plus attribution |

**E. MCP**

| Fixture | Scenario | Expected result |
|---|---|---|
| F25 | MCP timeout | Raw timeout identity preserved |
| F26 | MCP connection error | Raw connection identity preserved |
| F27 | MCP unreachable | Raw unreachable identity preserved |
| F28 | Unknown MCP error | Explicit canonical fallback and raw identity |
| F29 | MCP mapping digest | Deterministic, attributable |
| F30 | MCP error without raw identifier | Explicit absence |

**F. Governance, replay and compatibility**

| Fixture | Scenario | Expected result |
|---|---|---|
| F31 | Governance refusal conversion | Remains handler-ineligible |
| F32 | Governance refusal classification | Remains non-retryable |
| F33 | W7-M1 governance evidence | Byte-compatible accepted fields |
| F34 | Recorded error replay | Original identity preserved |
| F35 | Legacy Scena/Chord diagnostics | Existing compatible behaviour |
| F36 | WS6-C/D and EMR regression | No new functional regression |

All 36 fixtures SHALL contain executable assertions. Where a fixture covers several codes, each code SHALL be asserted individually.

## 17. Mandatory Negative-Path Evidence

In addition to the fixture matrix, Zed SHALL explicitly demonstrate: unsupported severity; unknown canonical code; ambiguous alias mapping; duplicate conflicting taxonomy entry; missing original diagnostic code; unsupported conversion type; known X5 code previously collapsed; unknown X5 code; governance refusal converted across representations; governance-fatal severity downgrade attempt; MCP raw-code absence; MCP metadata tampering; replay identity mismatch; legacy record without new taxonomy fields.

Negative-path tests SHALL fail with explicit machine-readable classifications. No silent fallback to generic success or unknown-error substitution is authorised.

## 18. Regression Policy

W7-M2 is a normal behavioural milestone.

Mandatory targeted populations: W7-M2 taxonomy tests; W7-M1 governance evidence; Scena canonicalisation; Scena serialisation; Chord ingestion and validation; runtime typed errors; governance and admission; MCP error mapping; provider error classification; EMR journal/replay; WS-3 binding; relevant WS5/WS6 compatibility; XM8 lockdown and M7 pins.

Full suite: do not run the complete unit suite solely because M2 completes. The next mandatory full suite remains W7-M7, unless an authorised parser-regeneration cycle occurs.

Preservation: the existing six M1 XM8 discrepancies remain attributed. New M2 drift SHALL be recorded separately. No manifest re-freeze is authorised.

## 19. Risk and Rollback Checklist (W7-M2-R01..R12)

| Risk | Control |
|---|---|
| R01 | Canonical code changes unexpectedly: identity-diff tests |
| R02 | Severity downgrade: round-trip and top-tier tests |
| R03 | X5 identity loss: exhaustive code fixtures |
| R04 | SCENA output incompatibility: golden tests |
| R05 | MCP mapping changes retry eligibility: governance tests |
| R06 | Dual CanonicalError conversion loses metadata: round-trip tests |
| R07 | Unknown errors fabricated: explicit absence tests |
| R08 | Journal digest changes: deterministic integrity checks |
| R09 | Legacy replay incompatibility: versioned fixtures |
| R10 | XM8 drift: interim ledger |
| R11 | Frozen surface change: certified-surface compliance |
| R12 | Scope expansion into recovery: immediate stop |

Rollback: if implementation cannot be safely remediated — stop; preserve failure evidence; preserve the changed-surface diff; restore only authorised M2 implementation changes to the verified M1 baseline; preserve additive governance records; recompute protected digests; run M1 and legacy diagnostic regression; return for Authority. No destructive reset or historical rewrite is authorised.

## 20. Required Deliverables

W7-M2-D01: Opening and Certified-Surface Compliance.
W7-M2-D02: Canonical Taxonomy Lexicon.
W7-M2-D03: Error-Family Ownership Register.
W7-M2-D04: Severity Mapping Contract.
W7-M2-D05: Dual CanonicalError Conversion.
W7-M2-D06: X5/SCENA Identity Preservation.
W7-M2-D07: MCP Raw-Error Attribution.
W7-M2-D08: Governance Refusal Classification.
W7-M2-D09: Error Registry Compatibility.
W7-M2-D10: W7-M2-AC01..AC24 Matrix.
W7-M2-D11: W7-M2-F01..F36 Fixture Evidence.
W7-M2-D12: Negative-Path Evidence.
W7-M2-D13: Legacy Compatibility and Replay.
W7-M2-D14: Targeted Regression and XM8 Drift.
W7-M2-D15: Risk, Rollback and Residual Qualifications.
W7-M2-D16: Final Milestone Recommendation.

## 21. Milestone-End Authority Checkpoint

At M2 completion, Zed SHALL: complete W7-M2-IMP01..IMP16; complete W7-M2-AC01..AC24; execute W7-M2-F01..F36; produce W7-M2-D01..D16; run tight blast-radius regression; reconcile XM8/M7 drift; preserve existing retry and routing behaviour; record the milestone additively; return GREEN / AMBER / RED; request CONTINUE / HOLD / RETURN / STOP; STOP before W7-M3. No silent progression is authorised.

## 22. Stop Conditions

Zed SHALL stop if: a canonical error identity must be silently changed; a severity cannot be converted without information loss; X5 identity cannot be preserved within authorised surfaces; a frozen public contract requires incompatible modification; a provider transport change becomes necessary; retry behaviour changes; governance refusal becomes handler-eligible; an excluded certified surface requires modification; replay integrity is weakened; an unexplained XM8 discrepancy appears; a standing pause prohibits the work; historical evidence would require rewriting. Return the smallest corrective Authority decision input.

## 23. Recording Direction

Zed SHALL: record this commission verbatim; verify the starting baseline; implement only the authorised M2 scope; execute the mandatory acceptance fixtures; run targeted regression; maintain the interim drift ledger; produce W7-M2-D01..D16; append the milestone to the session log; update Working State additively; preserve all thirteen standing pauses; preserve FCQR statuses; make no remote push; STOP before M3. No new `.fugue/work/` population or historical rewriting is authorised.

## 24. Final Authority Determinations

- D-1: W7-M2 canonical error-taxonomy implementation is COMMISSIONED.
- D-2: runtime.* remains the authoritative execution-time vocabulary.
- D-3: The taxonomy lexicon and hierarchy in §§3–5 are mandatory.
- D-4: V5/V4 severity conversion is mandatory.
- D-5: X5 identity preservation is mandatory.
- D-6: Dual CanonicalError conversion is mandatory.
- D-7: MCP raw-error identity preservation is mandatory.
- D-8: Governance refusal classification SHALL remain unchanged in effect.
- D-9: W7-M2-IMP01..IMP16, AC01..AC24 and F01..F36 are mandatory.
- D-10: Tight blast-radius regression applies.
- D-11: XM8 re-freeze remains separately authorised.
- D-12: W7-M3 commencement requires separate Authority direction.
- D-13: All thirteen standing pauses remain binding.
- D-14: No remote push or publication authority is granted.

## Authority Sign-off

- Authority: figurativelycthulhu
- Disposition: AUTHORISE W7-M2 CANONICAL ERROR TAXONOMY, LEXICON AND HIERARCHY IMPLEMENTATION WITH MANDATORY ACCEPTANCE
- W7-M2: AUTHORISED
- W7-M3: NOT RELEASED
- Canonical error authority: runtime.*
- Severity: V5/V4 EXPLICIT MAPPING
- X5 identity: PRESERVED
- MCP raw identity: PRESERVED
- Regression: TARGETED
- XM8: 405 MEMBERS, LOCKED
- Remote push: NOT AUTHORISED

End of Authority Commission.

---

Drafting rationale: the commission establishes a canonical taxonomy lexicon and hierarchy while preserving the existing execution-time error vocabulary. The 36 fixtures test the highest-risk boundaries: severity loss, dual representation conversion, X5 identity collapse, MCP raw-code loss and governance refusal reclassification. This gives WS-7 a stable error identity foundation for W7-M3 propagation, W7-M4 ON_ERROR reconciliation and, ultimately, WS-LE's governed error-handling language.
