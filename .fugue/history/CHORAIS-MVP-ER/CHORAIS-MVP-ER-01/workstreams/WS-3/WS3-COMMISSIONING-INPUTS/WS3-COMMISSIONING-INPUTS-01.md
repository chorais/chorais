# WS3-COMMISSIONING-INPUTS-01

Commissioning inputs for the future **WS-3: Data Flow, Interpolation and Memory** commission.

Prepared: 2026-12-14. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

Status: PREPARATION ONLY. This document grants **no implementation authority**. WS-3 remains unopened; its
implementation requires a separate Authority commission (AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01
§7.3). WS-5 remains unopened and subsequent.

## 1. Governing instruments

| Instrument | Effect on WS-3 |
|---|---|
| AUTHORITY-CHORAIS-MVP-ER-01-WORKSTREAM-SEQUENCING-REALIGNMENT-01 | WS-3 is the next implementation priority, before WS-5; WS-5 must consume the accepted WS-3 result-binding contract and SHALL NOT introduce an independent binding/interpolation mechanism |
| AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01 §6–§7 | C-8a and C-8b assigned to WS-3 as explicit design and acceptance obligations (not optional enhancements); WS3-C8A-01..06 and WS3-C8B-01..10 acceptance populations |
| AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 §7 | Confirms sequencing; mandates C-8a/C-8b consumption; adds the §7.2 design question; requires incorporation of the interim XM8 controls |
| AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 §8.1 | RC-FCP-1A accepted as R4 RUNTIME-REALISED WITH RECORDED LIMITATIONS; final preservation reconciled at the consolidated post-WS-3 re-freeze |

## 2. Mandatory concern C-8a: Invocation Reference Resolution

**Finding (inherited):** authored references such as `{{name}}` in tool invocation arguments (and declared
input references such as `{{inputs.greeting}}`) that resolve against nothing are carried into runtime as
literal text (`${name}` observed literally at runtime) with no diagnostic. Intentional literal-string
behaviour must remain available.

**WS-3 SHALL establish:**

- The distinction between literal strings and references requiring resolution.
- The authoritative invocation-binding environment.
- Resolution precedence (existing precedence is to be identified from implementation evidence first; no new
  precedence rule may be invented silently — a new precedence rule requires explicit Authority approval, ST-10 inheritance).
- Missing-reference behaviour: a reference requiring resolution SHALL NOT silently become a literal argument
  merely because no binding was found (C7A commission §6.1 required principle).
- Type preservation.
- Error attribution.
- Provenance and replay semantics.

**Acceptance population (verbatim from C7A commission §7):**

| ID | Concern | Required behaviour |
|---|---|---|
| WS3-C8A-01 | Valid declared input | Resolves to the intended value |
| WS3-C8A-02 | Unknown reference | Explicit failure |
| WS3-C8A-03 | Intentional literal | Preserved without unintended interpolation |
| WS3-C8A-04 | Conflicting binding sources | Documented precedence or explicit ambiguity |
| WS3-C8A-05 | Typed argument | Type preserved |
| WS3-C8A-06 | Replay | Binding source attributable |

## 3. Mandatory concern C-8b: Participant Result Accessibility

**Finding (inherited):** participant results are retained in `RuntimeState.accumulated_outputs` under
stage-qualified keys (`stage:<id>`) but Chord exposes no supported authoring mechanism for accessing them
from an aggregate body or downstream stages.

**WS-3 SHALL establish:**

- A canonical result-binding contract.
- Participant-qualified result access.
- Selected aggregate-result access.
- Result eligibility following ANY, FIRST and QUORUM decisions.
- Failed and refused participant treatment.
- Late-result exclusion.
- Binding ambiguity handling (multiple participants producing the same-named value: D8 established that the
  current runtime's collision behaviour must be made explicit — silent arbitrary selection or overwrite is a
  correctness concern).
- Deterministic result identity and provenance.
- Cross-stage data propagation.
- Downstream consumption and governance.

**Required principle (C7A commission §6.2):** a downstream stage SHALL consume only results admitted by the
completed join decision, through explicit and attributable bindings.

**Acceptance population (verbatim from C7A commission §7):**

| ID | Concern | Required behaviour |
|---|---|---|
| WS3-C8B-01 | One participant output | Addressable through accepted contract |
| WS3-C8B-02 | Two participant outputs | Distinct identities preserved |
| WS3-C8B-03 | ANY join | Only eligible selected result exposed |
| WS3-C8B-04 | QUORUM join | Selected result population exposed |
| WS3-C8B-05 | Failed participant | Failure not silently treated as success |
| WS3-C8B-06 | Late participant | Cannot mutate completed bindings |
| WS3-C8B-07 | Missing participant result | Explicit failure or defined absence |
| WS3-C8B-08 | Aggregate-to-tool hand-off | Actual value consumed by downstream tool |
| WS3-C8B-09 | Canonical Chord execution | Source-to-runtime-to-result evidence |
| WS3-C8B-10 | Governance | Result access respects applicable restrictions |

## 4. Additional WS-3 design question (disposition §7.2)

WS-3 SHALL determine the appropriate contract for **aggregate result → subsequent tool-stage execution**:

- Whether existing aggregate-body invocation can be made operational through bounded wiring; or
- The canonical pattern remains aggregate → result → subsequent `: tool` stage.

**Authority preference:** the second (canonical downstream tool-stage pathway), unless evidence demonstrates
a compelling architectural reason otherwise. The Authority prefers avoiding unnecessary execution-model
complexity. No binding or execution architecture is pre-selected by this input document.

## 5. Mandatory incorporation: interim XM8 preservation controls

The WS-3 commission SHALL explicitly incorporate the interim controls established in disposition §6 and
recorded at `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`:

- The XM8 lockdown suite remains active throughout WS-3; the manifest (`c29c6aeb…`, 397 entries) is not
  modified during WS-3.
- The interim drift population (9 authorised rows + 3 unpinned changed surfaces) is reconciled by exact
  path-and-digest at every WS-3 implementation gate; subtest-failure counts are never a substitute.
- Any mismatch without a ledger row is a blocking integrity failure: stop and return to the Authority.
- The consolidated post-WS-3 re-freeze (disposition §9) is a separate Authority act.

## 6. Boundary constraints inherited from prior commissions

- No new interpolation syntax is pre-selected; the language and runtime contract for reference resolution
  requires WS-3 design approval before implementation.
- No new binding namespace or precedence rule without explicit Authority approval (ST-10 inheritance from the
  aggregate-strategy commission).
- Existing intentional literal-string behaviour must remain available (C-8a principle).
- WS-3 SHALL NOT introduce an independent result-binding mechanism for WS-5 personas to bypass (sequencing
  determination §6).
- D3 §4 NAMED wait semantics and the accepted ALL/FIRST/ANY/quorum_n aggregate strategies remain unchanged
  unless a separately authorised instrument says otherwise.

## 7. Orientation evidence for commissioning (from completed commissions)

The following verified facts from D8/D10 (aggregate binding assessment) and D7 (scope integrity) should
inform WS-3 scoping:

- Participant outputs land in `RuntimeState.accumulated_outputs` under `stage:<id>` keys; ownership,
  creation time and mutability were inventoried in D8 §8.2.
- `${name}` reaching runtime literally without diagnostic is the AB-09 pin (C-8a inherited, WS-1 finding 2a).
- Join decisions distinguish selected vs excluded participants; ANY/FIRST/QUORUM eligibility populations are
  observable in coordinator evidence (AG-03..AG-06).
- Aggregate bodies currently cannot carry tool invocations (`runtime.stage.invocations_unexecuted`); the
  corpus pattern is aggregate → goto → separate `: tool` stage (residual concern 7 of D16; §7.2 design
  question above addresses this).
- Late participants cannot mutate completed bindings (AB-08 evidence).

## 8. Recommended commissioning sequence for the WS-3 commission

1. Opening baseline and interim-ledger reconciliation (per §5 above).
2. Execution-object and binding-environment inventory refresh (D8 §8.2 baseline, updated for current HEAD).
3. C-8a contract design and approval gate, then implementation against WS3-C8A-01..06.
4. C-8b contract design and approval gate, then implementation against WS3-C8B-01..10.
5. §7.2 design determination (aggregate result → downstream tool stage) with evidence.
6. Full regression: WS3 acceptance, aggregate-strategy conformance, golden/dark-pipeline, chord sanity,
   `pytest tests/unit -q` (canonical; note `freezegun` collection caveat in `tests/cognition` — do not
   sweep `tests/` wholesale).
7. Consolidated XM8 preservation package preparation and return for the separate Authority re-freeze act.
