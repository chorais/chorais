# ADDENDUM WS5-C-LIVE-GENERATION-ROBUSTNESS-01

Authority Addendum: LLM Temperature, Input Perturbation, Response Corruption and Structured-Output Robustness

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS5-C
Classification: Binding diagnostic investigation and corrective-assessment extension
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: Read-only investigation, authorised test execution and evidence recording only

Recorded verbatim as delivered by the Authority, 2026-12-16.

---

## 1. Purpose

The Authority directs Zed to investigate whether WS5-C's structured-output failures are influenced by:

- LLM generation temperature.
- Provider sampling defaults.
- Model-specific generation behaviour.
- Prompt and input variability.
- Markdown-wrapped responses.
- Malformed or corrupted JSON.
- Schema-wrapper mirroring.
- Retry and recovery behaviour.

The investigation SHALL distinguish generation variability from response-format and schema-contract failures.

No runtime correction is authorised by this addendum.

## 2. Existing Evidence

The Authority recognises the reported live-test results:

| Area | Result |
|---|---|
| Live checks | 95 |
| Failures | 22 |
| Structured scenarios | 3 failed |
| Governance refusal | 8/8 PASS |
| Provider failure | 8/8 PASS |
| Timeout | 7/7 PASS |
| Schema-less fallback | 8/8 PASS |

Two distinct structured-output failure classes were observed:

- Markdown-fenced JSON: gemma4:12b and qwen2.5-coder:14b.
- Schema-wrapper mirroring: llama3.1:8b.

The investigation SHALL preserve these observations as the baseline.

## 3. Temperature and Sampling Audit

Before running new tests, Zed SHALL determine:

- Whether temperature is explicitly supplied to the provider.
- Whether the existing request uses a default temperature.
- Whether temperature is forwarded unchanged to Ollama.
- Whether a value of 0 is supported.
- Whether other sampling parameters affect generation.
- Whether provider defaults differ between models.
- Whether seed or equivalent reproducibility controls exist.
- Whether generation settings appear in provenance.

Required finding: Zed SHALL identify the actual effective generation settings, not merely the values declared by the caller.

No sampling parameter may be assumed from its absence.

## 4. Temperature-Zero Baseline

Determination: DIAGNOSTIC BASELINE

Where supported by the existing provider contract, Zed SHALL execute structured-output tests with:

temperature = 0

The purpose is to establish whether the reported failures persist under the lowest supported temperature setting.

Required evidence — for each authorised model:

- Record the effective temperature.
- Use the same authored persona.
- Use the same io_schema.
- Use the same input.
- Repeat the generation under controlled conditions.
- Record response classification.
- Compare parsing and validation outcomes.

Mandatory qualification: Temperature 0 SHALL NOT be represented as a guarantee of deterministic or schema-conformant output.

## 5. Controlled Temperature Comparison

Subject to existing provider support, Zed SHALL compare:

- Temperature 0.
- The currently accepted default temperature.
- One bounded non-zero temperature.

The non-zero value SHALL be selected from the existing supported configuration and recorded before testing.

No arbitrary model-parameter change is authorised.

Required analysis — determine whether temperature affects:

- JSON syntax validity.
- Markdown-fence frequency.
- Schema compliance.
- Field-type correctness.
- Missing required fields.
- Response consistency.
- Provider failure rates.

The Executor SHALL report observed results without extrapolating beyond the tested population.

## 6. Input Perturbation Assessment

Purpose: determine whether minor changes to otherwise equivalent inputs influence structured-output compliance.

Permitted perturbations:

- Whitespace changes.
- Equivalent wording.
- Field-order changes where semantically valid.
- Harmless input-value substitutions.
- Reordering independent instructions.
- Repeated identical requests.

The original schema and intended task SHALL remain unchanged.

Required distinction — Zed SHALL separately classify:

- Identical-input variability.
- Semantically equivalent input variability.
- Prompt-instruction sensitivity.
- Model-specific output-format behaviour.

Input perturbation is a diagnostic technique, not an authorised automatic recovery mechanism.

## 7. Corrupted and Unreadable Responses

The Authority requires explicit investigation of:

| Condition | Required treatment |
|---|---|
| Invalid JSON | Parsing failure |
| Truncated JSON | Parsing failure |
| Markdown-fenced JSON | Existing strict rejection preserved |
| Valid JSON, wrong schema | Schema-validation failure |
| Missing required field | Explicit validation failure |
| Incorrect field type | Explicit validation failure |
| Schema-wrapper mirroring | Contract mismatch |
| Empty response | Explicit failure |
| Provider timeout | Existing timeout handling |
| Transport failure | Existing provider-failure handling |

Zed SHALL determine whether each failure originates in: provider generation, request construction, transport, parsing, schema validation, or materialisation.

No corrupted response may be silently converted into successful output.

## 8. Retry and Recovery Assessment

Zed SHALL investigate whether retrying failed structured-output generation would be appropriate.

The assessment SHALL distinguish:

- A. Identical retry — repeat the same request without changing its parameters.
- B. Controlled regeneration — repeat with an explicitly authorised generation setting.
- C. Input perturbation — modify the prompt or input within a documented, bounded experiment.
- D. Response repair — modify the returned response before validation.

Authority boundary: A, B and C are permitted as controlled diagnostic experiments only. D is NOT AUTHORISED.

No automatic retry, prompt rewriting or response repair may be introduced into the runtime. Any future retry policy requires separate Authority consideration.

## 9. Acceptance Checklist

| ID | Requirement |
|---|---|
| GR-01 | Effective temperature identified |
| GR-02 | Provider sampling defaults identified |
| GR-03 | Temperature 0 tested where supported |
| GR-04 | Identical-input repeatability assessed |
| GR-05 | Non-zero temperature comparison completed |
| GR-06 | Input perturbation assessed |
| GR-07 | Markdown-fence behaviour classified |
| GR-08 | Schema-wrapper mirroring investigated |
| GR-09 | Malformed JSON failures preserved |
| GR-10 | Schema-validation failures preserved |
| GR-11 | Provider and transport failures distinguished |
| GR-12 | No false successful materialisation |
| GR-13 | Generation parameters attributable |
| GR-14 | Model-specific findings recorded |
| GR-15 | Retry options compared |
| GR-16 | No automatic retry or repair implemented |
| GR-17 | Existing CIET validation preserved |
| GR-18 | No unauthorised certified-surface modification |
| GR-19 | XM8 integrity preserved |
| GR-20 | Corrective recommendation returned |

All twenty requirements SHALL be assessed individually.

## 10. Live-Test Safeguards

Before each experimental batch:

- LIVE-G0 remains satisfied.
- The selected model is authorised.
- The endpoint is verified.
- Temperature and sampling settings are recorded.
- Test inputs are synthetic and non-sensitive.
- Request count is bounded.
- Timeout limits are explicit.
- No silent model substitution occurs.
- Raw responses are handled under existing redaction rules.
- No automatic retry is enabled.
- Existing governance admission remains active.
- No prohibited provider transport is used.

If the existing live-execution authority does not cover a proposed experimental model or invocation, Zed SHALL obtain separate approval before testing.

## 11. Required Deliverables

- GR-D1: Generation Parameter and Temperature Audit.
- GR-D2: Temperature-Zero Baseline Report.
- GR-D3: Controlled Temperature Comparison.
- GR-D4: Input Perturbation and Repeatability Assessment.
- GR-D5: Malformed and Corrupted Response Classification.
- GR-D6: Model-Specific Structured-Output Comparison.
- GR-D7: Retry and Regeneration Options Assessment.
- GR-D8: Existing Parser and CIET Compatibility Report.
- GR-D9: GR-01..GR-20 Acceptance Matrix.
- GR-D10: Authority Corrective Recommendation.

## 12. Relationship to WS5-C Corrective Options

The results SHALL inform the existing corrective decision:

- Option A: Bounded Markdown-fence extraction.
- Option B: Provider-native structured output.
- Option C: Accept the strict-parser limitation.

Zed SHALL determine whether temperature and input perturbation materially change the evidence supporting these options.

Mandatory principle: a generation setting that improves compliance does not replace schema validation.

## 13. Stop Conditions

Zed SHALL stop if:

- An unauthorised provider or model is required.
- Generation parameters require frozen-contract modification.
- The experiment requires changing accepted parsing semantics.
- CIET validation must be modified.
- A prohibited retry or repair mechanism becomes necessary.
- Governance admission cannot be preserved.
- Test data exceeds authorised handling boundaries.
- An unexplained XM8 discrepancy appears.
- A standing pause prohibits the work.
- Live-test resource limits are exceeded.

## 14. Recording Direction

Zed SHALL:

- Record this addendum verbatim under the WS5-C Authority instruments.
- Append the investigation milestone to the tranche session log.
- Record the experiment configuration and model identities.
- Preserve response classifications and validation outcomes.
- Produce GR-D1..GR-D10.
- Preserve the existing W5C-1 drift ledger.
- Make no runtime or manifest modification.
- Return the combined corrective-assessment recommendation.
- Leave WS-6 unopened.
- Make no remote Git push.

## 15. Final Authority Direction

GENERATION TEMPERATURE: MANDATORY INVESTIGATION.

TEMPERATURE 0: INITIAL DIAGNOSTIC BASELINE.

INPUT PERTURBATION: CONTROLLED EXPERIMENT ONLY.

CORRUPTED RESPONSES: FAIL EXPLICITLY.

AUTOMATIC RETRY: NOT AUTHORISED.

RESPONSE REPAIR: NOT AUTHORISED.

CIET VALIDATION: PRESERVED.

STRUCTURED-OUTPUT CORRECTION: AUTHORITY-RESERVED.

XM8 RE-FREEZE: DEFERRED.

WS5-C CLOSURE: NOT AUTHORISED.

Sign-off

Authority: figurativelycthulhu
Addendum: WS5-C-LIVE-GENERATION-ROBUSTNESS-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01
Classification: BOUNDED LIVE-GENERATION DIAGNOSTIC ASSESSMENT
Implementation authority: NONE
Remote push: NOT AUTHORISED

End of Authority Addendum.
