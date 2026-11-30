# ECOS-F:10:0 — D-7: M-8 Milestone Definition Proposal

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-7; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligations: evaluate the provisional M-8 candidate frame
> (§5) and the initial acceptance frame M8-1..M8-10 (§6); propose the
> authoritative definition (AC-10-0-7, AC-10-0-8).

## 1. Evaluation of the provisional M-8 candidate frame

Provisional wording (commission §5):

> "A validated capability estate can be safely packaged, configured,
> authenticated, deployed and operated without violating governance,
> boundary, trust or replay doctrine."

**Assessment: the frame is sound and is retained with two refinements.**

Refinement R-a — *distribution is missing.* The frame names packaging
but not distribution; D-1 separates PS-5 from PS-6 because transport
integrity is a distinct failure domain. The proposed wording adds
"distributed".

Refinement R-b — *reproducibility should be explicit.* The strongest
existing guarantee in the estate is byte-reproducibility (REGENERATION
GATE, byte-reproducible CLI behaviour through the F:9 estate). Making
reproducibility explicit gives M-8 an objectively verifiable anchor
rather than a purely qualitative one.

## 2. Proposed authoritative M-8 definition

**M-8 — Platform Operational Readiness**

> A validated capability estate — `ecos/understanding`, `ecos/reeval`,
> `ecos/lifecycle` upon the certified registry architecture — can be
> **reproducibly packaged, distributed, configured, authenticated,
> deployed and operated** in production conditions **without violating
> governance, boundary, trust or replay doctrine**, with every platform
> surface consuming the validated estates rather than redefining them.

This wording is a **proposal** for Authority adoption at
AUTHORITY-ECOS-F-10-0-REVIEW-01; it is not ratified by this work unit.

## 3. Evaluation and refinement of M8-1..M8-10

Each initial acceptance condition (commission §6) is evaluated:
RETAIN / AMEND / RECAST, with the proposed refined form.

| ID | Initial frame | Verdict | Proposed refined form |
|---|---|---|---|
| M8-1 | A deployable platform package exists. | **AMEND** | A deployable, **reproducibly built and verifiably distributable** platform package exists for the validated estate, passing the REGENERATION GATE empty-diff at build time (OC-3, PB-12). |
| M8-2 | Platform configuration is formalised and governed. | **AMEND** | Platform configuration is **schema-formalised, validated, deny-by-default on out-of-schema values, and provenance-recorded** (who/what/when/under which authority record) (PB-8, OC-2). |
| M8-3 | Secrets handling is defined and validated. | **RETAIN** (sharpened evidence) | Secrets handling is defined and validated **with evidenced absence-of-persistence** across lineage, provenance, evidence, replay-digest and configuration records (OC-4). |
| M8-4 | Authentication boundaries are defined and validated. | **RETAIN** (sharpened boundary) | Authentication boundaries are defined and validated as **operator-legitimacy only** — authentication ≠ identity, and no authentication artefact is a trust input (PB-3). |
| M8-5 | Operational controls preserve governance doctrine. | **RETAIN** | Operational controls preserve governance doctrine — **no operator action creates a governance-equivalent record** (OB-1, PB-4). |
| M8-6 | Operational controls preserve trust doctrine. | **RETAIN** | Operational controls preserve trust doctrine — **trust remains use-time only; no secret, credential or configuration value is a trust evaluator** (PB-2). |
| M8-7 | Operational controls preserve replay doctrine. | **RETAIN** | Operational controls preserve replay doctrine — **pinned replay (REQ-9-08) survives packaging, distribution, deployment and restart unchanged** (PB-6). |
| M8-8 | Operational controls preserve lineage and provenance. | **RETAIN** | Operational controls preserve AppendOnlyLineage and provenance — **no operational event appends to or recomputes capability lineage** (PB-6, PB-11). |
| M8-9 | Platform deployment does not require bypassing certified surfaces. | **RETAIN** | Platform deployment does not require bypassing certified surfaces — **every surface need either is satisfied within the certified estate or is routed as a finding** (PB-5, OB-5). |
| M8-10 | Independent validation confirms operational readiness. | **RETAIN** | Independent validation confirms operational readiness (**M7-10-pattern condition — Implemented ≠ Validated until :10:V-01**). |

**Proposed additions** (grounded in the D-1..D-6 analysis; offered for
Authority adoption):

| ID | Proposed addition | Rationale |
|---|---|---|
| M8-11 | **Zero grant propagation on the platform plane** — no surface, configuration or operator action produces `executed=true`, `grants=true` or any authority mutation (PB-9). | REQ-9-05 doctrine must demonstrably extend to the platform plane, or the zero-grant guarantee has an unguarded flank. |
| M8-12 | **Class-X dark-test estate passes** — all X-1..X-9 prohibited interactions (D-3 §4) fail closed under adversarial test. | The F:9 pattern (T-DARK-1..T-DARK-5) showed negative verification is the load-bearing evidence class; F:10 needs its own. |

## 4. Achievement conditions → evidence requirements

| Milestone condition | Evidence class required | Producer work |
|---|---|---|
| M8-1 | Packaging reproducibility records; gate results | :10:2+ realisation |
| M8-2 | Configuration schema + provenance records + validation corpus | :10:2+ realisation |
| M8-3 | Absence-of-persistence corpus (X-3 dark) | :10:2+ realisation |
| M8-4 | Authentication boundary corpus (X-7 dark) | :10:2+ realisation |
| M8-5 | Governance-preservation corpus (X-4 dark; action-catalogue conformance) | :10:2+ realisation |
| M8-6 | Trust-preservation corpus (X-7 dark; T-DARK-4 posture carried) | :10:2+ realisation |
| M8-7 | Replay-through-platform corpus (package → distribute → deploy → replay digest match) | :10:2+ realisation |
| M8-8 | Lineage-preservation corpus (X-1/X-6 dark) | :10:2+ realisation |
| M8-9 | Certified-surface conformance record (X-9 dark) | :10:2+ realisation |
| M8-10 | Independent validation determination | :10:V-01 |
| M8-11 | Platform-plane zero-grant corpus (X-1 dark) | :10:2+ realisation |
| M8-12 | Full X-1..X-9 dark corpus | :10:2+ realisation |

## 5. Validation requirements

Following the accepted F:8/F:9 pattern (validation estates assembled at
certification, exercised by :V-01):

1. **Validator target matrix** proposed for M-8: VT-10-1 zero grant
   propagation on platform surfaces (M8-11); VT-10-2 replay
   through-platform equivalence (M8-7); VT-10-3 secrets/trust separation
   (M8-3, M8-6); VT-10-4 governance-preservation under operator
   action (M8-5); VT-10-5 packaging reproducibility and
   certified-state equivalence (M8-1); VT-10-6 authentication/identity
   boundary (M8-4); VT-10-7 lineage/provenance preservation (M8-8).
2. **Implemented vs Validated distinction** carried from F:9 (AD-6
   precedent): all M8 conditions other than M8-10 are satisfiable at
   implementation grade; M-8 as a whole remains UNACHIEVED until
   independent validation (M8-10) succeeds.
3. **Adversarial posture** carried: validators favour disproof,
   counter-example and constraint violation (F:9 V-01 posture).

## 6. Adoption recommendation

The Authority is asked to adopt: the refined M-8 wording (§2), the
refined M8-1..M8-10 forms plus proposed M8-11/M8-12 (§3), the
evidence-requirement map (§4) and the validator-target frame (§5) —
all as proposals for determination at AUTHORITY-ECOS-F-10-0-REVIEW-01.
Nothing in this deliverable ratifies; the initial commission frames
remain provisional until the Authority disposes.

*End of D-7.*
