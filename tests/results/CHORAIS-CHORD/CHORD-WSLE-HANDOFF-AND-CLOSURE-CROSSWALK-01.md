# CHORD-WSLE-HANDOFF-AND-CLOSURE-CROSSWALK-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D7)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Crosswalk and handover map — **NOT a closure declaration; WS-LE closure remains RESERVED**
Baseline: HEAD `38945003`
Date: 2026-12-22

**Status preamble.** This document maps the future language concern onto the completed and outstanding WS-LE scope, and states exactly what must be complete before WS-LE can be declared closed. **It does not declare closure** — closure is an Authority decision, and this document has no authority to make or imply it. The future concern is recorded at the **CHORD programme level** (`tests/results/CHORAIS-CHORD/`) with cross-references; this is a forward handover, not a retroactive change of WS-LE scope, and no `.fugue/` record has been modified by this commission.

---

## 1. WS-LE accepted scope (verified state at this baseline)

The future concern builds on — and must not silently supersede — the following accepted WS-LE state, verified against the governance records this session:

| Milestone | State | Accepted instruments |
|---|---|---|
| LE-M0 | Accepted (opening + iteration contract; error-handling scope addendum) | WSLE-M0 acceptance/ratification instrument |
| LE-M1 | **Accepted GREEN** — computed indexing; parser regeneration | M1 final acceptance + M2 progression disposition |
| LE-M2 | **Accepted GREEN** — immutable `define` publication | M2 final acceptance + M3 progression disposition |
| LE-M3 | **Accepted GREEN** — bounded `for each`; persona-scoped `with`; pre-M4 documentation matrix accepted | M3 + pre-M4 documentation final acceptance |
| LE-M4 | **Accepted GREEN** — Model A′ authored ERROR-stage reachability; **normative on_error contract** (final governed error-disposition boundary; failed-but-complete terminal classification); certified-surface addendum (`stage_validation.py` + `"error"`); parser graduation 117 → 118; R-31 accepted OPEN/DEFERRED | M4 final acceptance + M5 progression disposition (with Authority §10 SHA correction appended) |
| LE-M5 | **Verification COMPLETE — AC01..AC28 28/28, GREEN / REQUEST: CLOSE**; full-unit sweep once (11,913 passed / 3 attributed preservation failures / 12 skipped / 400 subtests); fixture corpus (G18/D16/I10) + fixture manifest addenda executed | LE-M5 commission + two addenda; `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md` |
| WS-7 | Closed with successor handover; governance/error/provenance/replay contracts binding and inherited by every WS-LE milestone | WS-7 Final Workstream Closure and Successor Handover |

**Precision on LE-M5 status (recorded honestly):** the LE-M5 verification report exists and returned GREEN / REQUEST: CLOSE, but **no LE-M5 acceptance instrument exists** — an observation already recorded explicitly during the BLOCK-SCOPE assessment ("no LE-M5 acceptance instrument exists — observation recorded, not inferred") and still true at this baseline. LE-M5 therefore remains *verification-complete, acceptance-pending*.

## 2. Outstanding WS-LE closure tasks (exact sequence)

Before WS-LE can be declared closed, the following must complete, in this order — each is a separate act:

1. **LE-M5 acceptance.** The Authority accepts (or returns) the LE-M5 evidence package (report D01..D16 + CF/CFM deliverables, full-unit sweep, drift attribution). No acceptance instrument exists yet.
2. **Pre-closure preservation commission.** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01` — **mandatory, RESERVED, unexecuted**. Reconciles the final baseline against the pre-M1 rollback anchor (`46c7172a`); may reuse the LE-M5 full-unit sweep only if the source baseline is unchanged and evidence is sufficient.
3. **Authority WS-LE closure decision.** A separate Authority determination closing the workstream. **Not automatic at any earlier step.**

Nothing in this commission, and nothing in the future-concern package, substitutes for any of the three steps above.

## 3. Mapping the future concern onto WS-LE accepted scope

| WS-LE accepted contract | Future-concern relationship | Protection rule |
|---|---|---|
| Typed scalar expressions (WS6-D D2) | Extended by typed ExpressionIR (D3 §1) — a carriage layer beneath, not a redefinition | ExpressionIR must reproduce WS6-D expression semantics exactly; `PredicateIR.expression` compatibility window (D3 §1.2) |
| Immutable `let` (WS6-D D2) | Class-A computational state (D4 §6.2); never weakened by any mutability proposal | ND-6 binds: no `let mut` adoption without separate assessment |
| Immutable `define` publication (LE-M2) | Atomic-publication precedent for function returns (D3 §8.1) | Publication discipline inherited, not reinvented |
| Bounded `for each` (LE-M3) | Unchanged; collection constructors are expression-position only in Phase 1 (D5) | No unbounded iteration, ever |
| Persona-scoped `with` (LE-M3) | Unchanged; persona execution is an execution-capability under the future capability abstraction (D3 §7 layering) | Persona admission stays governance-gated |
| Authored ERROR stage (LE-M4, Model A′) | Unchanged; the effect system (`invoke` class, D3 §4) formalises existing stage-kind semantics, never widens body admissibility | ERROR-stage body restrictions binding; R-31 linked, status unchanged |
| **Normative on_error contract (LE-M4)** | on_error remains the final governed error-disposition boundary; language-level typed errors (D3 §8.2) map onto **WS-7**, and `try/catch/finally` remains the reserved DX/RC finer-grained complement — exactly as LE-M4 accepted | LE-M4 compatibility rule binding: existing valid on_error Chord files SHALL remain executable without rewriting |
| Governance refusal precedence | Reaffirmed as G3 in the three-gate model (D3 §7) — gates ordered, independent, never collapsed | No gate may fold governance into capability negotiation |
| Journal / zero-call recorded replay (WS-7 M6) | The anchor of the four-lifecycle model (D4 §2) — replay keeps its exact current meaning | I-3/I-4 inviolable; replay never laundered into restart |
| Failed-but-complete (LE-M4) | Distinguished from restartability in D4 §2 (restart is a separate, not-yet-existing lifecycle) | COMPLETED_FAILED classification untouched |
| R-31 (branch-body goto/when/on_error exclusion) | **Linked, status unchanged OPEN/DEFERRED**; the future concern does not compete for ownership | No silent FCQR mutation (commission §7) |
| R-32 (block/primitive admissibility + scope consistency) | Feeds Phases 0-2 (P0-3 sequencing decision; blueprint regeneration P0-2) | R-32 ratification is its own Authority act |

## 4. Programme-level recording placement (per commission §7)

- The future concern and this package are recorded at the **CHORD programme level**: `tests/results/CHORAIS-CHORD/` (this package, D1-D8).
- **No `.fugue/` record has been created or modified** by this commission (restriction honoured). Placement of the future concern into `.fugue/future/fcqr/` or successor registers — i.e. whether it becomes a tracked future concern alongside R-31/R-32 — is referred to the Authority for direction (ratification request ND-2/ND-9 adjacency).
- Cross-references, not retroactive scope changes: WS-LE instruments are referenced as-is; nothing in this package rewrites, re-scopes or reinterprets them.

## 5. Exact closure dependency statement

> **WS-LE can be declared closed when and only when:** (1) LE-M5 evidence is accepted by a separate Authority instrument; (2) the mandatory pre-closure preservation commission has been executed and its assessment accepted, reconciling the final baseline against the pre-M1 rollback anchor; and (3) the Authority has issued a separate WS-LE closure determination. The existence of this future-concern package is not evidence for any of the three and must not be cited as such.

The future concern (D1-D8) is the *successor* direction that WS-LE closure hands over to — not a precondition of closure and not a product of closure. Either may proceed independently; neither implies the other.

## 6. Open-programme confirmation (R5, 2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01)

Confirmed: the future-language programme, once ratified, is an **open programme** — `CHORD-FUTURE-LANGUAGE-EVOLUTION` per the charter (`CHORD-FUTURE-LANGUAGE-EVOLUTION-PROGRAMME-CHARTER-01.md`) — in state OPEN / DESIGNED / RATIFIED / NOT STARTED, and it **can remain open indefinitely while WS-LE closes separately**. The §2 three-step closure sequence is unchanged and untouched by the refinement: (1) LE-M5 evidence acceptance; (2) mandatory pre-closure preservation reconciliation against rollback anchor `46c7172a`; (3) separate Authority closure determination. Neither direction ratification nor programme activation is evidence for any closure step; WS-LE closure is not required for the programme to be ratified or for any of its slices to be commissioned elsewhere. §5's dependency statement stands verbatim.

**STOP at Authority review.**

---

End of D7.

CHORD-WSLE-HANDOFF-AND-CLOSURE-CROSSWALK-01
