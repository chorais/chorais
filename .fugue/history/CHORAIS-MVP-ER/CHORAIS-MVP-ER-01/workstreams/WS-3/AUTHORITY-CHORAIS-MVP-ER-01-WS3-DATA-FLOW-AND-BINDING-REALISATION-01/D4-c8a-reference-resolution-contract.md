# D4 — C-8a Reference Resolution Contract

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D4 (§13) — resolves WS3-A (C-8a invocation reference resolution)
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input. Gates WS3-A (commission §4.3). No implementation authorised.

## 1. The verified C-8a mechanism (why silence happens today)

A `${...}` or `{{...}}` token authored in a scena stage argument is extracted by regex into `InterpolatedStringIR` (`builder.py:2970`), **never resolved** on the scena pathway (`effective_builder.py:3167-3362` deep-copies without resolving), and at materialisation is serialised deterministically to its authored `${...}` string form **with no diagnostic** (`scena/ast.py:57-97`, WS-1-ratified EBC-1A for the HITL-2.0 query pathway). A second silent serialisation surface exists at `runtime/hydration.py:97-120`. At runtime, three further silence points exist: unknown binding `source` returned verbatim (`stage_executor.py:1114`), missing path → empty (`_lookup_path`), missing prompt-template field → empty string (`_render_prompt`, `:1671-1674`). The token reaches the tool as literal text [A §1-3; B §2].

## 2. The contract

### 2.1 Reference classification (authoring-side)

A string containing `${...}` or `{{...}}` tokens is classified at lowering into **reference-bearing** and **literal** content. The `${...}`/`{{...}}` forms remain the single reference syntax (they are already the same IR construct — no semantic distinction to create, [A §1]); the documented canonical form is plain `{{ref}}` / filter chains `${ref | filter(args)}` with `${ref:format}` deprecated via `DEP-INTERP-001` (`builder.py:3022-3024`; `docs/design/chord/interpolation.md`).

### 2.2 Resolution timing and environment

References resolve **at runtime, at invocation-argument assembly**, through the one binding model (D3): the reference lowers to a binding spec consumed by the existing resolver (`_resolve_binding`, `stage_executor.py:1081-1114`). The binding environment is the five-root vocabulary of D2 §1 (`inputs.`, `stages.`, `joins.`, `memory.`, `error.`), each mapping onto one verified runtime source. Compile-time resolution does **not** run for scena stages (the assembly-scope resolver stays scoped to assemblies — no scope expansion).

### 2.3 Resolution outcomes (the loudness rule)

| Outcome | Behaviour |
|---|---|
| Reference resolves | Actual typed value consumed (C8A-01, C8A-09); type pinned per D2 R7 |
| Unknown root (`${bogus.x}`) | **Explicit failure before the dependent invocation executes**; diagnostic names the root, full path, and consuming stage/tool (C8A-02, C8A-10) |
| Known root, missing path | Explicit failure with the same attribution (C8A-10); never an empty value |
| Ambiguous binding | Cannot arise: root is always named (C8A-04 dissolved by construction, D3 §2) |
| Intentional literal | A string classified as literal (no reference markers) is preserved unchanged (C8A-03); **a reference-marker-bearing string that fails resolution is never demoted to a literal** |
| Typed argument | Resolution preserves the resolved value's type through to the invocation (C8A-05); end-to-end proof at the System Probe boundary (D8) |
| Optional absence | Only where a declared-optional contract exists (proposed as a future, Authority-gated syntax decision — D11); **default is loud** (C8A-07) |
| Prohibited reference | Any governance refusal of a value crossing (D11 GOV-1) is attributed per the EBC-1.6 pattern (C8A-08) |
| Replay | Every resolution records binding provenance (§5 below): root, path, producing origin, consuming stage (C8A-06) |

### 2.4 Precedence (recorded, not invented)

The **existing implemented precedence** is adopted verbatim as the contract's precedence rule: resolved bindings override authored arguments (`stage_executor.py:435-437`, comment recorded at EBC-1B). Under the qualified-reference model this rule becomes near-vacuous in practice — authored arguments *are* lowered bindings once references exist — but it is documented as the authoritative statement, satisfying the WS3-COMMISSIONING-INPUTS §2 requirement that precedence be identified from implementation evidence rather than invented.

### 2.5 Literal-vs-reference boundary (the hard design problem, stated honestly)

The compiler currently cannot distinguish "authored literal containing `${`" from "authored reference that failed to resolve" — classification is structural (markers present ⇒ reference-bearing). The contract therefore requires:

1. **Marker-bearing strings are references** and must resolve or fail loudly (C8A-02/03 enforced structurally).
2. **Authors who want literal `${...}` text** need a defined escape. The minimal proposal is an escape form (e.g. `$${...}` → literal `${...}`) — **this is new interpolation syntax and requires separate Authority approval**; until then, literal-marker text is unauthorable, and the diagnostic must say so explicitly ("literal carriage of `${...}` requires the escape form; see commissioning decision").
3. **The WS-1-ratified serialisation is re-dispositioned:** the EBC-1A rationale (HITL-2.0 query-parameter pathway legitimately carries unresolved interpolations, `ast.py:59-72`) is superseded by this contract — once `inputs.query` is a bindable root (D2 Input row; dropped `query` kwarg GAP-A10 becomes a hosted-input channel), that pathway's references *resolve*, and the silent serialisation fallback must become loud (or an explicitly-deprecated, diagnostic-emitting carriage). Both serialisation surfaces (`scena/ast.py:57-97`, `runtime/hydration.py:97-120`) must receive the same disposition or the second becomes a silent bypass of the first [A §1].
4. **Prompt-template `{field}` rendering** (`_render_prompt`, silent empty-string today) is dispositioned under the same rule: a missing template field is a missing reference → loud, or explicitly-optional with a declared contract (C8A-07 analog). The three-surface brace ambiguity (GAP-A4) is closed by assigning each surface its own documented contract rather than one syntax meaning three things.

## 3. Diagnostics

Attributable, deterministic, following existing conventions (`runtime.join.*` / `runtime.stage.*` precedent):

- `binding.reference.unknown_root` — root not in vocabulary; metadata: root, path, stage_id, tool/target.
- `binding.reference.unresolved_path` — root known, path missing; metadata: root, path, stage_id, target, producing-origin-known (yes/no).
- `binding.literal.marker_escape_required` — marker text in a literal context without an authorised escape (future).
- Governance refusals ride existing governance evidence (no new code family).

All failures occur **before** the dependent execution (invocation row dispatch, body execution, prompt rendering), mirroring the C-7a refusal posture (`runtime_loop.py:1266-1332` precedent).

## 4. Binding-provenance surface (closes B-G-5; required by C8A-06/C8B-12)

Every resolved binding emits provenance riding the existing event-metadata house style (the join-evidence pattern, `parallel_coordinator.py:1039-1094`): `{binding_key, source_root, path, origin: {kind: stage|join|tool|input|memory, producer_id}, resolved_type, consuming_stage, invocation_index}`. Trace vocabulary extension is required (no binding event kinds exist today — frozen vocabulary, `runtime_classes.py:29-49`); the XM8 cost is recorded in D12. No new event *mechanism* is proposed — reuse `memory_operation_*`-style structured events or `stage_end` metadata blocks.

## 5. Acceptance mapping

| Test | Contract element |
|---|---|
| C8A-01 | §2.3 resolve outcome; D2 Input row |
| C8A-02 | §2.3 unknown-root loud; §3 diagnostics |
| C8A-03 | §2.5(1) structural classification; §2.5(2) escape decision |
| C8A-04 | §2.3 ambiguity-impossible; D3 §2 |
| C8A-05 | §2.3 typed; D2 R7; D8 SP-X2 |
| C8A-06 | §4 provenance surface |
| C8A-07 | §2.3 optional-absence; §2.5(4) prompt fields |
| C8A-08 | §2.3 governance refusal; D11 GOV-1 |
| C8A-09 | §2.3 resolve; argument assembly via existing rows path (`stage_executor.py:399-437`) |
| C8A-10 | §2.3 missing-path loud; §3 diagnostics |

**Gate WS3-A** is satisfiable through this contract with **no grammar change** (class A): new producer sites emit binding specs; the serialisation surfaces become diagnostic surfaces; the resolver's silent outcomes (`:1114`, `_lookup_path`) become attributable failures.

## 6. Authority decisions required from this deliverable

1. Approve the five-root vocabulary (ST-10 binding-namespace determination).
2. Approve the marker-bearing-strings-are-references rule and the re-disposition of WS-1 EBC-1A serialisation (supersedes the AB-09 pin's silent carriage).
3. Decide the literal-escape form (new interpolation syntax; may be deferred to a follow-up with the diagnostic interim).
4. Decide optional-absence syntax (may be deferred; default loud).
