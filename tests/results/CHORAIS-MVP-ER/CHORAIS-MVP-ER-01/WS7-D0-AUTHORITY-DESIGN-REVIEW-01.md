# WS-7 D0: Authority Design Review

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01

Recommended disposition: ACCEPT D0 AS PASS WITH CONDITIONS. PROCEED TO ARCHITECTURAL ADJUDICATION BEFORE IMPLEMENTATION.

The completed WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-REPORT-01.md establishes a substantially clearer picture of WS-7's implementation requirements.

The most important finding is that Chorais already has much of the necessary machinery, but several parallel contracts disagree about error identity, routing, severity and evidence ownership.

I would not authorise behavioural implementation until those conflicts are explicitly resolved.

## 1. D0 Acceptance

| Acceptance population | Result |
|---|---|
| WS7-D0-AC01..AC24 | 24/24 PASS |
| WS7-D0-D01..D20 | 20/20 delivered |
| GOV-01..08 | Design evidenced |
| ERR-01..12 | Design evidenced |
| ROUTE-01..10 | Design evidenced |
| PROV-01..08 | Design evidenced |
| REPLAY-01..08 | Design evidenced |
| FCQR-01..07 | Design evidenced |
| PAUSE-01..13 | Design evidenced |
| WSLE-01..06 | Design evidenced |
| XM8 | 405 members, LOCKED |
| Unexplained drift | Zero |

These are design gates, not implementation tests.

D0 DESIGN: ACCEPTABLE WITH CONDITIONS.

## 2. The Four Architectural Decisions I Would Settle First

### AD-1: Canonical Error Taxonomy

Recommendation: SELECT OPTION B.

Use the existing runtime.* canonical error vocabulary as the execution-time authority.

Reasons:

- It is already used extensively in actual runtime construction.
- It reaches execution traces and termination evidence.
- Its defining surfaces are XM8-protected.
- Replacing it wholesale would create unnecessary compatibility risk.

The existing error_registry.py should be reconciled rather than automatically deleted.

Binding direction:

- Runtime canonical errors remain authoritative for execution.
- A consolidated design-time registry should describe the supported vocabulary.
- Legacy error families should be mapped explicitly.
- Unknown errors must remain attributable.
- Recoverability metadata must not be fabricated.

### AD-2: Severity Vocabulary

Recommendation: SELECT OPTION B.

Retain:

- Runtime V5 severity as execution-time authority.
- Scena V4 severity as authored-pipeline output.

Establish a formally defined compatibility mapping.

Critical requirement: `fatal` and `critical` must have an explicit relationship.

The mapping must preserve severity meaning and avoid silent downgrading.

No existing frozen severity value should be reinterpreted without a documented conversion contract.

### AD-3: CanonicalError Representation

Recommendation: SELECT OPTION B.

Preserve the two existing representations:

- Runtime CanonicalError TypedDict.
- Scena CanonicalError frozen dataclass.

Introduce an explicit conversion contract at the Chord/Scena execution boundary.

Mandatory properties:

- Original code preserved.
- Original severity preserved or explicitly mapped.
- Origin preserved.
- Metadata preserved.
- Unsupported conversion fails explicitly.
- No lossy string-only conversion.

This is safer than replacing both existing types.

### AD-4: X5/SCENA Error Identity

Recommendation: SELECT OPTION A.

Preserve X5 error identity through canonicalisation.

The existing collapse to SCENA_UNKNOWN_ERROR is not an acceptable long-term foundation for WS-LE error matching.

Required design:

- Explicit compatibility mapping.
- No silent identity loss.
- Unknown codes remain identifiable.
- Legacy fixtures remain attributable.
- Any compatibility break requires separately authorised implementation.

AD-1..AD-4 can be ratified together as the canonical error-model foundation.

## 3. ON_ERROR: The Most Important Remaining Architectural Decision

The D0 assessment corrected an earlier misunderstanding.

There are two functioning error-routing subsystems:

- Stage/Scena DefaultTransitionRouter.
- Assembly-node ErrorRouter.

The second consumes ErrorRouteIR, but operates in a different execution engine.

This is more significant than an unwired feature.

### AD-5: Routing Ownership

I favour Option A as the target architecture, with Option B permitted only as a transitional compatibility boundary.

Target: lower graph-level error routes into the canonical transition representation.

Use one authoritative runtime selection contract.

Transitional safeguard — until the integration is accepted:

- Stage and node routing domains remain explicitly separated.
- No execution may silently mix both routing models.
- Existing node-engine behaviour remains preserved.
- No implicit migration occurs.

The graph-to-stage identity translation and node-specific features must be designed before integration.

### AD-6: Transition Precedence

I recommend authored-order precedence, not lexicographic target-stage ordering.

The current behaviour allows a target stage's name to influence which error handler wins.

That is deterministic but semantically undesirable.

Recommended contract:

- Preserve authored source order.
- Preserve explicit priority where already supported.
- Define a closed precedence rule.
- Reject ambiguous declarations where necessary.
- Preserve governance refusal precedence.
- Journal the selected transition.
- Replay the recorded choice.

Multiple on_error transitions: I would require Zed to establish whether multiple matching routes are:

- Explicitly ordered.
- Explicitly prioritised.
- Rejected as ambiguous.

Do not silently select the first route until the compatibility consequences are established.

### AD-7: Dead Branch

Recommendation: REMOVE under authorised implementation.

The dormant `getattr(transition, "on_error")` branch refers to a field absent from the actual executable transition contract.

Removing it should be a narrowly scoped correction with direct regression evidence.

No removal is authorised merely by D0 acceptance.

## 4. Retry Governance

### AD-8: Adopt the Four-Surface Inventory

The D0 assessment found:

| Mechanism | Recommended treatment |
|---|---|
| Stage max_retries | Reconcile |
| ProviderInvocationEngine | Reconcile |
| X.4.6.3 execute_with_retry | Reconcile and restrict |
| Governance backoff gate | Retain |

The finding that backoff is computed but not slept must remain visible.

I would not implement new retry behaviour in WS-7.

Instead, WS-7 should establish the canonical classification and evidence requirements that Runtime Resilience will eventually consume.

The X.4.6.3 mechanism deserves the highest scrutiny, because it relies on message-text matching and can return errors rather than raise them.

## 5. Provider and Model Provenance

### AD-9: SELECT REQUEST-RESOLVED MODEL AS PRIMARY

The D0 report confirms that the authored model declaration does not reliably establish the model actually selected at runtime.

I recommend:

- Record the request-resolved model as the primary execution identity.
- Record the provider-reported model separately where available.
- Preserve the authored declaration independently.
- Never fabricate missing wire evidence.
- Journal the effective model attribution.
- Preserve it through replay.

This should become a mandatory WS-7 implementation acceptance gate.

## 6. FCQR and Standing Pauses

### AD-10: R-29

Recommendation: RECONCILE IN WS-7.

R-29's original requirement concerns actual selected-model attribution in stage provenance.

That aligns directly with WS-7.

However, its status remains OPEN until an authorised implementation and acceptance process satisfies its closure requirements.

Other concerns:

| Concern | Status | Treatment |
|---|---|---|
| R-17 | OPEN | Retained ownership |
| R-27 | OPEN | Dependency only |
| R-28 | CLOSED | Preserve |
| R-30 | OPEN | Provider-binding successor |

No concern status should change during architectural acceptance.

### AD-12: Standing pauses

All thirteen remain binding.

- Pause #6 may require a narrow provider-path exception.
- Pause #12 remains binding for recovery and restart.
- Pause #3 governs future XM8 re-freeze.
- Pause #11 requires particular care around Governance Runtime surfaces.

No exception should be granted until the exact implementation surface is known.

## 7. Replay and Provenance

I support the proposed direction to establish digest-protected error and termination evidence.

The current gap is significant:

- Journalled collective outcomes have integrity protection.
- Error trace events do not have equivalent protection.
- Termination evidence is not independently journalled.
- Transition replay is partly declarative rather than fully reconstructed.

Recommended design principle: every accepted execution error or termination SHALL preserve its originating identity, causal chain, governance disposition, transition selection and integrity evidence.

Historical replay must reconstruct those recorded decisions without initiating new execution.

This is within WS-7's original scope.

Durable restart remains outside it.

## 8. WS-LE Prerequisites

### AD-13: ACCEPT THE PROPOSED CONTRACT

The six prerequisites are appropriate:

1. Canonical error vocabulary.
2. Error matching and handler eligibility.
3. ON_ERROR transition semantics.
4. Handler scope and continuation.
5. Governance/retry/recovery boundaries.
6. Replay and provenance obligations.

WS-LE remains unified and scheduled after WS-7.

## 9. Implementation Milestones

### AD-14: ACCEPT THE PROPOSED W7-M1..M7 STRUCTURE

| Milestone | Responsibility |
|---|---|
| W7-M1 | Governance and execution evidence |
| W7-M2 | Error taxonomy |
| W7-M3 | Error propagation and termination |
| W7-M4 | ON_ERROR reconciliation |
| W7-M5 | Provider/model and source provenance |
| W7-M6 | Evidence integrity and replay |
| W7-M7 | Live conformance, regression and preservation |

Regression:

- Use the accepted WS6-D discipline: tight blast-radius regression at normal milestones.
- Full unit suite only at final M7.
- Mandatory full suite if an authorised parser-regeneration cycle occurs.
- Milestone-end Authority checkpoints.

## 10. One Decision I Would Not Rush

### RQ-5: Legacy CollectiveResultRecord replay

Zed recommends retiring the aspiration to wire collective-result replay and treating collective-outcome replay as the sole historical collective replay pathway.

That is plausible, but I would not ratify it solely from the D0 report.

Before retirement, Zed should establish:

- Whether any accepted WS6-C caller depends on collective-result replay.
- Whether CollectiveResultRecord has independent historical value.
- Whether the newer collective-outcome pathway covers all relevant use cases.
- Whether retirement changes any frozen replay promise.
- Whether the distinction can remain documented without implementation.

Recommendation: retain RQ-5 as an open qualification pending a narrow compatibility assessment.

Do not silently remove or implement the legacy pathway.

## 11. Recommended Authority Decisions

| Decision | Recommendation |
|---|---|
| AD-1 | Runtime canonical vocabulary |
| AD-2 | V5 execution severity, V4 authored severity, explicit mapping |
| AD-3 | Dual CanonicalError representations with conversion |
| AD-4 | Preserve X5 identity |
| AD-5 | One routing consumer as target; temporary domain separation |
| AD-6 | Authored-order precedence; ambiguity rules required |
| AD-7 | Remove dead branch during implementation |
| AD-8 | Adopt four retry-surface inventory; no new retry |
| AD-9 | Request-resolved model primary; wire echo secondary |
| AD-10 | R-29 reconciled in WS-7 |
| AD-11 | Certified surfaces approved by milestone |
| AD-12 | No pause exceptions yet |
| AD-13 | WS-LE prerequisites accepted |
| AD-14 | W7-M1..M7 accepted; RQ-5 retained pending assessment |

## 12. Recommended Next Authority Instrument

I recommend issuing:

AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01

It should:

- Accept D0 PASS WITH CONDITIONS.
- Ratify AD-1..AD-4.
- Establish the target ON_ERROR architecture.
- Ratify authored-order transition precedence subject to compatibility evidence.
- Adopt the retry-governance boundaries.
- Ratify model-attribution requirements.
- Confirm R-29's WS-7 destination.
- Preserve all thirteen standing pauses.
- Accept the WS-LE prerequisites.
- Accept the W7-M1..M7 milestone structure.
- Require the RQ-5 compatibility assessment.
- Reserve behavioural implementation for a separate commission.

## Final Authority Recommendation

WS-7 D0: ACCEPT WITH CONDITIONS.

The architecture is sufficiently understood to proceed, but the implementation commission should not be issued until the principal ownership and compatibility decisions are recorded.

The most important determinations are:

1. One authoritative execution-time error vocabulary.
2. Explicit severity and CanonicalError conversion.
3. No lossy X5 error identity collapse.
4. One target error-routing architecture.
5. Authored-order transition precedence.
6. Governance-preserving error handling.
7. Request-resolved model attribution.

These decisions will give WS-7 a coherent foundation and provide WS-LE with the stable error and transition contracts it needs.

Authority: figurativelycthulhu
