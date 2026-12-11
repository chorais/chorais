# SDK-D5 — SDK Suitability Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§2 SDK-3/SDK-4, §6 design principles) · ADDENDUM-01 (§2 SDK-X1..X6 checklist, §10 intentional exposure)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)
> This document assesses; it realises nothing (act §3, §7 exclusions).

## 1. SDK-X checklist applied to the OUTCOME-B candidates

The ADDENDUM-01 §2 checklist (X1 Stewardship, X2 Runtime Location, X3 Traceability, X4 Stability, X5 External Usefulness, X6 Protection) applied to each of the ten SDK-M1 OUTCOME-B capability rows. Legend: ✓ = satisfied · ⚠ = satisfied only under stated condition.

| M1 row | Candidate | X1 | X2 | X3 | X4 | X5 | X6 | Conditions |
|---|---|---|---|---|---|---|---|---|
| #1 | Knowledge query (dual form) | ✓ Lattice | ✓ `internal/query` + CLI (`cmd/lattice/main.go:49,137`) | ✓ ECOS-F:6:3; WSG-C1 §4 verified | ✓ replay-stable | ✓ named ADDENDUM-01 §3 example | ✓ read-only | — |
| #2 | Knowledge inspection | ✓ Lattice | ✓ `internal/addressing`/inspection reads + CLI family | ✓ IA-01/F14-2-D2 | ✓ deterministic reads | ✓ repeated workflow | ✓ read-only | — |
| #3 | Knowledge import | ✓ Lattice | ✓ `internal/store/admission` + `lattice import`, family import | ✓ ADDENDUM-05 accepted evidence | ✓ admission pipeline stable | ✓ named example | ⚠ must be admission-wrapped — raw import exposure forbidden | facade required |
| #4 | Knowledge export | ✓ Lattice | ✓ export materialisation + CLI | ✓ paired with #3 evidence | ✓ deterministic materialisation | ✓ pairs with import in tooling | ✓ read-side | — |
| #5 | Understanding execution | ✓ Synthesis | ✓ `internal/generation`/`lens` + `lattice understand` | ✓ WSG-C3 digest stability | ✓ replay-stable twins | ✓ lens teaching asset (EX-LENS-101) | ⚠ CF-WSG-5 invocation triangle must be preserved in the seam shape | formation facade |
| #6 | Executor pattern (discovery/assess/propose/determine/foundation) | ✓ Pathfinder · Synthesis | ✓ executor ctors (`query.go:118`, `discovery.go:71`, `assessment.go:135`, `determination.go:158/239`, `evolution.go:149`) | ✓ ECOS-F:6:2, 7:1–7:3 | ✓ deterministic seam | ✓ tool-integration workflow | ✓ read-side flows | Runtime seam |
| #7 | Record persist | ✓ Lattice | ✓ `internal/store` + `lattice persist` | ✓ IA-01 | ✓ deterministic | ✓ programmatic ingestion | ⚠ certified admission facade only (SDK-X6) | facade-bound |
| #8 | Exchange export | ✓ Lattice | ✓ `internal/exchange/exchange.go:168` | ✓ OUV-4 accepted | ✓ write-once semantics in code | ✓ cross-team workflow | ✓ read/materialise | — |
| #9 | Exchange import | ✓ Lattice | ✓ `internal/exchange/import.go:100` | ✓ OUV-4 + WSG-C2 §6 | ✓ governance-gated | ✓ cross-fabric workflow | ⚠ governance gate + agreement remain server-side trust decisions | B→C transition |
| #10 | Registry read-side | ✓ RegistryHub | ✓ `internal/registry` reads + `cmd/lattice/registry.go:82-96` | ✓ ECOS-F:14:1 | ✓ deterministic reads | ✓ meaning-plane tooling | ✓ read-only | — |

Supporting vocabulary facades (M1 #25/#26/#27) pass X1–X6 by construction: generated (`registergen -verify`), closed 50-family registry, deterministic resolution.

**Checklist result: 10/10 candidates carry accepted evidence (AC-SDK-11); 4 require explicit facade conditions (rows #3, #5, #7, #9); 0 unjustified proposals (TD-SDK-7).**

## 2. SDK-3 — Which capabilities must remain internal implementation details?

The complete internal-only set is SDK-D2 §2 (22 packages). Named by mechanism class:

- **Replay mechanisms:** `internal/journal`, `internal/stimulus`, generation `Replay*` twins, `internal/restart`.
- **Conditioning mechanisms:** `internal/lens` conditioning/conflict core; CF-WSG-5 binds the public shape, not the internals.
- **Governance mechanisms:** `internal/store/admission`, `internal/authoritytrust`, `internal/provenance`.
- **Evidence-lineage machinery:** `internal/repository`, `internal/understandingevent`, `internal/descriptor`.
- **Programme instruments:** `registergen`, `behaviourgen`, `harness`, `certify`, `fidelity`, `absence`, `semantic`, `behaviour` — plus `internal/identity` (WS-S future ownership) and `internal/platform`.
- **Demonstration instruments:** `cmd/lifecycle`, `cmd/understanding` (CLI-published, internally classified — SDK-D1 §5).
- **Vacant:** `internal/record` (flagged, not absorbed).

Rationale: each class is a mechanism the ADDENDUM-01 §10 failure mode ("everything becomes public → nothing can change") would freeze. Exposure is withheld so the mechanisms remain free to evolve under governance.

## 3. SDK-4 — Can a stable SDK exist without undermining replay, governance, traceability or stewardship boundaries?

**Yes — with conditions.** The evidence:

1. **Determinism already exists at the seam.** Executors run deterministically through `invocation.Runtime` (`internal/invocation/invocation.go:80`); understanding execution is digest-stable (WSG-C3 §5–§7). An SDK formalising this seam changes hosting, not behaviour.
2. **Governance stays out of the seam by construction.** All SDK write paths are admission-wrapped or withheld (`SDK-D5 §1` conditions on rows #3/#7/#9); authority-trust and provenance are unreachable (SDK-D2 §2).
3. **Traceability survives** because SDK results carry the same evidence lineage the CLI surfaces carry — the facades wrap existing machinery, not parallel implementations.
4. **Stewardship boundaries survive** because surface naming follows capability, not domain (CF-WSG-4), and the invocation triangle is a design constraint on the seam shape (CF-WSG-5).

Conditions of record (any future realisation commission inherits these):

- SDK-C1: deterministic executors only; no exposure of journal, stimulus, conditioning, or governance internals (SDK-D2 §2 set).
- SDK-C2: all write paths admission-wrapped; import retains governance gate + agreement semantics.
- SDK-C3: public error/behaviour semantics must respect ET-1/ET-2 error families as the contract vocabulary.
- SDK-C4: contract vocabulary is generated and gate-verified (`registergen -verify`); never hand-edited.
- SDK-C5: CF-WSG-5 invocation triangle preserved in every formation-shaped surface.
- SDK-C6: driver types (pgx, modernc) never appear in any public signature; provider names + `Capabilities` only.

## 4. Suitability verdict

An SDK **is appropriate but narrow**: the ten candidates of §1, wrapped through the facades of SDK-D2 §3, with the vocabulary of SDK-D2 §4. That is **Intentional Exposure** (ADDENDUM-01 §10): a clear SDK boundary alongside clear CLI, service-API, and internal boundaries — maximum usefulness at minimum contract surface.

**Confidence Score: 86 · Level: HIGH** — every candidate passes a six-point checklist with cited evidence; every condition of record traces to a protection criterion (SDK-X6) or an active carry-forward constraint (CF-WSG-4/5).
