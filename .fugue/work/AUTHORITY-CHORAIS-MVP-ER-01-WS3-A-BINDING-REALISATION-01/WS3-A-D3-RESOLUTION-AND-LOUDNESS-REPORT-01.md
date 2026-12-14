# WS3-A D3: Reference Resolution and Loudness Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

## 1. Resolution contract as implemented

`chorais/runtime/stage_executor.py::_ws3a_resolve_reference` implements the canonical
pathway in the ratified order (WS-3 ratification §7.1, adjusted to WS3-A scope — no
filters in scope):

1. Parse the authored marker (`${...}` / `{{...}}`) into a qualified reference string.
2. Validate the root against `WS3A_BINDING_ROOTS` → else
   `binding.reference.unknown_root`.
3. Refuse reserved keys (B-G-1) **before** governance and lookup →
   `runtime.policy.binding_reserved_key` (plus `policy_violation` + `error_raised`).
4. MVP-GOV1-01: check `binding_root_permissions` from effective governance metadata
   (existing governance locus) → prohibited root yields
   `runtime.policy.binding_reference_prohibited` (plus `policy_violation` +
   `error_raised`); malformed/non-bool permission values **fail closed**.
5. Refuse filter-suffixed references (`${name:fmt}`) →
   `binding.reference.filter_deferred` — WS3-C boundary, no silent literal fall-through.
6. Resolve the path against the root's value store; missing path →
   `binding.reference.unresolved_path`; unknown binding source →
   `binding.source.unknown`.
7. Emit `binding_resolved` (or `binding_refused`) trace event; return the resolved
   value with **type preserved** — no string coercion.

## 2. Loudness (AD-2) — surfaces corrected

| Surface | Treatment | Authorisation |
|---|---|---|
| `chorais/runtime/stage_executor.py` | All three dependent-operation boundaries (model prompt, tool args, participant args) resolve or refuse **before** execution; refusals prevent the dependent operation | Row 10 |
| `chorais/runtime/hydration.py` | Renders `ReferenceIR`/`InterpolatedStringIR` as canonical marker text (mirror of ast.py) — no silent re-serialisation divergence | Unpinned |
| `chord/bootstrap/run_chord.py` | Hosted inputs + governance propagation; no silent reinterpretation | Row 12 |
| `chorais/scena/ast.py` | **Deliberately untouched** — WS-1/AB-09 serialisation pins preserved | Commission §5 exclusion |

The WS-1 silent-carriage disposition (EBC-1A) is superseded **only** on the authorised
WS3-A resolution pathway, per ratification §4.3. Both identified serialisation surfaces
receive consistent treatment: `ast.py` already renders the canonical marker form; the
corrected second surface is `hydration.py` (mirrored rendering). The resolution-side
correction is the stage-executor locus.

## 3. `{{...}}` ambiguity — scope disclosure

`{{...}}` is treated as a reference marker **on the executor resolution surfaces only**
(tool/participant invocation arguments and prompt-stage model prompts). It is not
reinterpreted globally across unrelated interpolation contexts (assembly compile-time
interpolation etc. remain untouched), per commission AD-2 "no general change to
unrelated interpolation contexts is authorised".

## 4. Error codes emitted

| Code | Condition |
|---|---|
| `binding.reference.unresolved_path` | Root known, path missing |
| `binding.reference.unknown_root` | Root outside the five-root vocabulary |
| `binding.reference.filter_deferred` | Filter suffix present (WS3-C boundary) |
| `binding.source.unknown` | Authored binding declares no documented source |
| `runtime.policy.binding_reserved_key` | Reserved key access (B-G-1) |
| `runtime.policy.binding_reference_prohibited` | Root prohibited by governance |

All failures are loud, pre-execution, and attributable (see D6).

## 5. Precedence (C8A-04)

Resolved bindings override authored literal arguments — the pre-existing x1b invocation
precedence pin is preserved and now documented behaviour. Where two binding sources
could supply one value, the documented precedence applies; no silent collision.

## 6. Evidence

`tests/unit/test_ws3a_binding_realisation.py`: 27 passed, including
unknown-root, vocabulary-only-root refusal, filter-deferral, loudness
(`binding.source.unknown`), prompt-stage resolution/refusal/typed-whole-marker,
and every C8A and GOV1 requirement (D7 matrix).
