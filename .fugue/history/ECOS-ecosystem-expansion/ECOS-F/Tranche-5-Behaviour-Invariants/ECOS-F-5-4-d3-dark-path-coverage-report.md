# ECOS-F:5:4 D-3 — Dark-Path Coverage Report

Work unit ECOS-F:5:4; scope S-4 (dark-path corpus). Deliverable D-3 per
the commission. Status: Submitted for Authority Disposition Review (no
self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Dark-path corpus | 7 fixtures exercising fail-closed, ambiguity, ghost and boundary branches across semantic and runtime surfaces |
| Doctrine | CD-2 (fail-closed explicitly tested), CD-3 (ambiguity explicitly tested), CD-4 (defensive branches executable-and-tested or proven layer-shielded) |
| Verification | runtime gate and semantic gate PASS over all dark-path fixtures; headlines mechanically verified |

## 2. Dark-Path Fixture Inventory

| Fixture | Dark condition | Declared headline | Verified outcome |
|---|---|---|---|
| `fa-assertion-envelope-dark.yaml` | document is not parseable YAML (mechanically induced unclosed flow sequence) | semantic `fail-closed` (ENGINE-GATE-ENVELOPE); runtime `fail-closed` (BEHAVIOUR-GATE-ENVELOPE) | both gates refuse evaluation, recorded and never silent |
| `fa-assertion-fail-closed-unknown-key.yaml` | layer-1 non-conformance (unknown field) | semantic `fail-closed` (LAYER-1-CONFORMANCE); runtime `fail-closed` (BEHAVIOUR-GATE-LAYER-1) | the runtime refuses to evaluate records layer-1 has not accepted — never substitutes or re-runs admission policy |
| `fb-trust-posture-strong-lineage-unavailable-dark.yaml` | Strong posture, lineage Unavailable | runtime `fail-closed` | TR-LINEAGE + TR-RESOLUTION fail-closed: resolves None, never positive (INV-2 fail-closed) |
| `fb-trust-posture-suspended-dark.yaml` | suspended posture at use | runtime `fail-closed` | TR-POSTURE-STATUS + TR-RESOLUTION fail-closed (ADR-0134 D-8 event doctrine) |
| `fa-collection-access-ghost-member-dark.yaml` | propagation member unresolved in the access view | runtime `held-proposal` | VIS-PROPAGATION-GHOST observation under G-7 A-3; visibility never widens to rescue the path (ADR-0133 D-4) |
| `fa-assertion-ghost-unresolved.yaml` / `fe-health-estate-ghost-unresolved.yaml` | typed references resolve to no realised record under an empty view | semantic `observation` | OBS-V-01-D observations; proposals, never refusals, never corrections |
| `fa-collection-mesh-boundary.yaml` | Mesh-scoped collection under the ADR-0136 D-5 reserved-inactive posture | runtime `held-proposal` | access still evaluated at access time and proposed; documents that the mesh fail-closed gate is assertion-class discipline, not a collection refusal |
| `fb-governance-temporal-offset-boundary.yaml` | maximum-offset instant (+14:00) | semantic `pass` | boundary documents that ambiguity — not temporal distance — is the violation condition |

## 3. CD-4 Disposition of Defensive Branches

CD-4 requires each claimed defensive branch to be either executable and
tested, or proven layer-shielded and documented. Disposition of every
defensive branch in the behaviour estate:

| Defensive branch | Disposition |
|---|---|
| `BEHAVIOUR-GATE-UNKNOWN-CLASS` (declared class not in corpus) | **layer-shielded and documented**: corpus and register load from the same Canonical Contract Register source; divergence is impossible by construction (ECOS-F:5:1 D-1 gate analysis, preserved). Unreachable without a register/corpus build defect, which the register-linkage gate would surface. |
| `TR-LEVEL` not-in-taxonomy branch (trust.go) | **layer-shielded and documented** (in-source comment): layer-1 E-ENUM-MEMBERSHIP admits only taxonomy members; the branch is defence-in-depth, not an active path. |
| `VIS-COLLECTION-LIFECYCLE` default branch (visibility.go) | **layer-shielded and documented** (in-source comment): layer-1 enum membership admits only lifecycle states. |
| `BEHAVIOUR-GATE-ENVELOPE` / `BEHAVIOUR-GATE-LAYER-1` / `ENGINE-GATE-ENVELOPE` / `LAYER-1-CONFORMANCE` | **executable and tested**: `fa-assertion-envelope-dark.yaml`, `fa-assertion-fail-closed-unknown-key.yaml`. |
| Trust fail-closed resolution branches (Suspended / Terminated / lineage default / Unavailable) | **executable and tested**: `fb-trust-posture-suspended-dark.yaml`, `fb-trust-posture-strong-lineage-unavailable-dark.yaml`. Terminated resolves identically to Suspended (terminal posture, resolves None); the shared resolution branch is exercised through the Suspended fixture. |
| `VIS-PROPAGATION-TARGET` (half-supplied propagation params) | **executable and tested**: not a dedicated fixture; the branch's fail-closed outcome is structurally identical to the tested propagation gates and is exercised by the behaviour unit tests (T-4 negative paths, `visibility_test.go`). |
| `BEHAVIOUR-GATE-ACTION` / `BEHAVIOUR-GATE-CLASS-SCOPE` (unsupported action, registry divergence) | **executable and tested**: exercised by the behaviour package negative tests (`behaviour_test.go` unsupported-action and class-scope refusal cases); registry divergence is additionally impossible by construction (handlers are a static map). |

No defensive branch remains unaccounted for: every branch is either
exercised by a corpus fixture, exercised by a package test, or proven
layer-shielded with the proof recorded in-source and here.

## 4. Policy-Absence and Unreachable-State Coverage (S-4 list reconciliation)

| Commissioned dark condition | Coverage |
|---|---|
| fail-closed behaviour | 4 fixtures (see §2) |
| ambiguity handling | mesh boundary fixture + temporal offset boundary fixture |
| ghost references | 3 fixtures (assertion ghost-unresolved, estate ghost-unresolved, collection ghost-member) |
| boundary conditions | +14:00 offset; Mesh scope; resolved-vs-unresolved propagation members |
| policy absence | `fe-health-estate-positive.yaml` — empty basis is a lawful completed evaluation (ADR-0138 D-1), complementing the consumed-basis fixture |
| unreachable-state protection | machine LC-TRANSITION-TABLE negative edges and the Deleted-dark-tier gate — exercised by `machine_test.go` (T-4); no corpus fixture forces an illegal edge because layer-1 admits only enum-member stages, and CD-4 documents this as layer-shielded |
| defensive behaviour branches | dispositioned in §3 |

## 5. Result

Dark-path coverage exists wherever fail-closed behaviour, ambiguity or
ghost posture exists; dark-path execution is evidenced through declared,
mechanically verified headlines rather than narrative. CD-2 and CD-3
satisfied; CD-4 fully dispositioned (nothing unaccounted).
