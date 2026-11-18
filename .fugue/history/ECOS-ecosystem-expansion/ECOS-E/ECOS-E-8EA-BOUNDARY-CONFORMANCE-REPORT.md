# ECOS-E:8EA — Boundary Conformance Report

Work Unit: ECOS-E:8EA
Status: Executed — awaiting authority disposition

## Conformance question

Has the ratified Execution → Memory Boundary → Provider separation actually
been achieved?

## Answer

**Architecturally adopted; not implementation-realised.**

| Conformance plane | Status | Basis |
|---|---|---|
| Design plane (ADR-0110/0113 assignment) | **CONFORMANT** | Every Boundary responsibility has a ratified owner and a realisation path in `ECOS-E-8E-MEMORY-IMPLEMENTATION-ROADMAP.md` P0–P5; no ADR reassignment is implied by any audit finding |
| Structural plane (two families) | **CONFORMANT** | Family A in `chorais/runtime/`, Family B in `chorais/memory/`; the FC-005 code-location disposition holds; the families are genuinely distinct code surfaces |
| Membrane plane (provider context-freedom) | **CONFORMANT** | Zero context-concern references across all five backends and the entire `chorais/memory/` tree (Provider Family Assessment P1) |
| Implementation plane (Boundary exists and owns) | **NOT CONFORMANT** | No boundary component exists; seven uncoordinated crossing paths; promotion/restoration/replay/identity/lifecycle absent; translation fragmented |

## Exit-criterion evaluation

> "No responsibility assigned to the Boundary remains improperly owned by
> either Execution Memory or Provider Memory."

**Not satisfied at code level** — persistence orchestration is improperly
owned by the execution family (seven crossing paths). However, the
**character** of the non-conformance is the critical finding:

1. The improper ownership is **incidental and uncoordinated** — no execution
   component presents itself as a boundary; no provider claims orchestration.
2. It is **fully enumerated** — every crossing path is inventoried with
   file:line evidence (Responsibility Mapping Report §2). No unknown leakage
   remains beyond INV-8EA-1 (new) and INV-8EA-2 (augmentation).
3. It is **already routed** — every instance maps onto ratified roadmap
   phases P0–P5 without restructuring.
4. The **preferred-family outcomes hold where they can hold pre-implementation**:
   Provider context-freedom is real (not merely declared), and Execution
   privacy holds with governance-first ordering.

## What would flip this report to full conformance

Realisation of roadmap Phase 1 (boundary component + F-8A-1/payload repair),
with Phases 2–5 completing deletion, namespace, retention, and
persistence/replay. Until a successor implementation commission executes
those phases, the honest answer to the audit's primary question remains:
**the separation is ratified, membrane-clean, and not yet realised.**

## ADR impact

None. The audit is non-ADR by scope; no finding implies ADR modification,
clarification, or supersession. ADR-0107–0113 remain normative and accurate
descriptions of the design and of the target state.
