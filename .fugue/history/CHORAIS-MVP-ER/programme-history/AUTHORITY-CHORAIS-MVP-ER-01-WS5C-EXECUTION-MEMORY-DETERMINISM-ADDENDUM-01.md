# ADDENDUM WS5-C-EXECUTION-MEMORY-DETERMINISM-01

Authority Clarification: Generative Nondeterminism, Accepted Outputs and Deterministic Downstream Consumption

Parent: WS5-C-LIVE-GENERATION-ROBUSTNESS-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Binding architectural clarification
Status: DRAFT FOR ISSUE

Recorded verbatim as delivered by the Authority, 2026-12-16.

---

## 1. Primary determination

The Authority determines:

LLM generation need not be deterministic. Once an LLM response is successfully admitted, parsed, validated and accepted, its resulting execution value SHALL be preserved and reused according to the existing execution-memory and replay contracts.

## 2. Generation controls

- Temperature 0 SHALL NOT be mandatory for ordinary cognition execution.
- Temperature and sampling parameters SHALL remain attributable where available.
- Input perturbation SHALL remain a diagnostic technique.
- No automatic regeneration or retry is authorised by this addendum.

## 3. Accepted-output preservation

Zed SHALL investigate and demonstrate:

- Accepted persona outputs are captured in the execution record.
- Their typed values remain intact.
- Persona and provider identities remain attributable.
- Downstream stages consume the accepted recorded values.
- Replay does not unnecessarily regenerate accepted LLM outputs.
- Repeated execution is distinguishable from replay.
- Recovery semantics remain reserved to ADR-0162.

## 4. Failed-output treatment

- Malformed JSON is not accepted as successful output.
- Schema-invalid responses are not published downstream.
- Failed generation attempts remain attributable.
- Any retry is recorded as a distinct attempt.
- A successful later attempt does not erase earlier failure evidence.
- No response repair or retry mechanism is introduced without Authority.

## 5. Additional acceptance gates

| ID | Requirement |
|---|---|
| EMD-01 | Successful output captured |
| EMD-02 | Typed result preserved |
| EMD-03 | Downstream consumption uses accepted value |
| EMD-04 | Replay reuses recorded result |
| EMD-05 | No unnecessary live-provider reinvocation during replay |
| EMD-06 | Generation settings attributable |
| EMD-07 | Failed output excluded from successful bindings |
| EMD-08 | Retry attempts separately attributable |
| EMD-09 | Recovery remains distinct from replay |
| EMD-10 | No new execution-memory or recovery architecture introduced |

## 6. Implementation boundary

This addendum does not authorise:

- New checkpointing.
- Recovery implementation.
- Changes to frozen execution-memory contracts.
- Automatic retries.
- Response repair.
- New provider transports.
- XM8 manifest modification.

Where the existing runtime does not yet support a proposed guarantee, Zed SHALL report the gap rather than implement a competing mechanism.

## 7. Final determination

GENERATION NONDETERMINISM: PERMITTED.

ACCEPTED OUTPUTS: PRESERVED.

DOWNSTREAM CONSUMPTION: DETERMINISTIC FROM RECORDED VALUES.

REPLAY: RECORDED OUTPUT REUSE REQUIRED WHERE SUPPORTED.

RECOVERY: ADR-0162, IMPLEMENTATION PENDING.

TEMPERATURE 0: DIAGNOSTIC ONLY.

AUTOMATIC RETRY: NOT AUTHORISED.

Authority: figurativelycthulhu

End of Addendum.

---

## Executor incorporation note (recorded per the Authority's closing recommendation)

The Authority's closing recommendation directs: "This should be incorporated into the WS5-C corrective assessment before Zed performs the temperature experiments. The real objective is not to force an LLM to generate the same answer twice. It is to ensure Chorais never needs to ask it twice to reproduce an already accepted execution result. That is the stronger architectural guarantee."

Accordingly, the EMD-01..EMD-10 accepted-output preservation and replay-reuse investigation is performed as a component of the combined WS5-C corrective assessment, preceding and alongside the GR-01..GR-20 generation-robustness investigation, and both inform the single combined corrective recommendation returned to the Authority.
