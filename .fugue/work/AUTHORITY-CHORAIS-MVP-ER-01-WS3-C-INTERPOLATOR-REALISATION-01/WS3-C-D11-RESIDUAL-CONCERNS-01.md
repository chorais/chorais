# WS3-C D11 — Residual Concerns and WS3-D Dependencies

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
Date: 2026-12-14

Per commission §19, this report records residual concerns for Authority
disposition. **The Executor does not close, route or prioritise these concerns;
it records them.** Existing authoritative identifiers are preserved; no new
identifier is invented where an authoritative one exists. The MVP
residual-concerns register
(`.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`) should be
updated additively once the Authority accepts these entries.

## RC-WS3C-1 — Deferred interpolator vocabulary (`default`, `exists`)

- **Title:** `default` and `exists` filters are declared in the Chord filter
  vocabulary but are not runtime-consumed under WS3-C.
- **Origin:** WS3-C0 opening record §3.4 (vocabulary decision); FilterRegistry
  declarations exist without a WS3-C runtime pathway.
- **Status:** OPEN, deferred.
- **Owner/Destination:** WS-3 data-flow line — natural successor is the WS3-D
  commission (absence semantics interact with memory-root value carriage) or a
  narrow follow-on if WS3-D does not cover it.
- **Dependency:** none blocking WS3-C acceptance; any Chord source using these
  filters fails explicitly (no silent fallback), per commission §5.4.
- **Acceptance criteria:** both filters consume resolved values through the
  WS3-C chain machinery with explicit failure for invalid input; fixtures and
  SP-level evidence per the WS3-C pattern.

## RC-WS3C-2 — Quoted filter arguments not authorable in Chord string literals

- **Title:** Filter arguments containing quoted strings (e.g.
  `${in:name | replace("a","b")}`) cannot be authored in Chord string-literal
  markers; an embedded `"` terminates the string literal at parse time.
- **Origin:** WS3-C implementation disclosure (D3); confirmed during fixture
  authoring (fc06 header note).
- **Status:** OPEN, deferred — language-authoring limitation, not a runtime
  defect.
- **Realisation nuance:** renderers are provenance-correct for chains that ARE
  authored (byte-mirrored AST↔hydration rendering, AD-2), but chains with quoted
  arguments are not round-trippable from Chord source.
- **Owner/Destination:** Chord language evolution (same owner as RC-WS4-1 /
  Chorais language evolution routing); potential overlap with any future
  authoring-ergonomics phase (cf. RC-WS3A-1 deferred component).
- **Acceptance criteria:** an accepted authoring contract for string arguments
  in filter chains, with parser, lowering, and runtime consumption evidence, OR
  a recorded Authority decision that quoted arguments remain unsupported with
  explicit diagnostics.
- **Constraint:** no grammar/parser change was made under WS3-C (commission
  §15); resolving this concern WILL require a separately authorised language
  change.

## RC-WS3C-3 — Non-unit legacy test red population (accepted as drift)

- **Title:** 39 failures + 1 error in the broader (non-unit) test sweep are
  outside the WS3-C remit and are accepted as drift pending a later, explicit,
  separate commission.
- **Origin:** Executor decision recorded 2026-12-14 with the user/Authority
  (accepted-as-drift decision). Evidence: `chord-test-all-failures.json` at the
  repository root (untracked evidence artifact), produced with
  `chord-test-all` (`FASTLANE_SLA_SEC=4`, `TEST_TIMEOUT_SEC=60`).
- **Composition of the population (summary):** HITL-3 legacy failures
  (~`RegistryIdentityVersionError` — dead interpolation registry code),
  stdlib-scope registry gaps (e.g. `core/analyst@1.0.0`), and
  environment-dependent admission/integration/safety tests.
- **Status:** OPEN, explicitly deferred — NOT a WS3-C regression; the binding
  unit-regression population is 10,398/12/0 (D10 §1).
- **Proposed destination:** a narrow post-WS-3 triage commission.
- **Routing rationale (recorded, for Authority determination):**
  - Registry-identity substance is already owned by **RC-I11-1 / RC-P4-1**,
    routed to **ECOS-J (Plugin Formalisation)**; per the register rule "no
    identifier shall be invented where an authoritative identifier already
    exists", the triage work should ride under those concerns rather than a new
    one.
  - **WS-2 (Plugin and Tool Execution Realisation, uncommissioned)** is the
    natural tranche home for the implementation-side of the triage.
  - **HITL-3** is a dead-code retirement decision, not a fix: the legacy
    interpolation registry code paths require an Authority retire-or-revive
    determination.
- **Acceptance criteria:** a commissioned triage that dispositions each failing
  test as fix / re-target / retire, with the unit-suite population remaining
  green throughout and no test weakened merely to pass.

## Authority-reserved dead code (flags, not concerns)

The Executor flags the following for Authority awareness; no action was taken
under WS3-C:

- `chord/ir/filter_evaluator.py` — legacy filter evaluation namespace, unused by
  the WS3-C pathway (WS3-C uses the canonical `FilterRegistry` builtins in the
  stage executor).
- `chord/ir/interpolation_validator.py` — legacy validation namespace whose
  vocabulary contradicts the ratified AD-1 five-root reference model.

Both are candidate retirement items for the same Authority act that disposes of
HITL-3. The Executor did not adopt these namespaces or the PipeRegistry bridge
concept (Authority-reserved).

## WS3-D dependencies carried forward

- The `memory.` root remains vocabulary-only; it is subject to WS3-D
  implementation and governance. WS3-C did not activate memory access (D3).
- When WS3-D realises memory values, the WS3-C transformation model applies to
  them unchanged: resolve first (WS3-A contract), then transform (ordered
  FilterRegistry chain), with explicit failure for absent values. `default` and
  `exists` (RC-WS3C-1) are the natural absence-semantics companions for
  memory-root references and may be best resolved together with WS3-D.
- The memory governance contract must compose with the existing
  binding-root governance before any memory value reaches an interpolator.

## Carry-in concerns reconfirmed unchanged

- RC-WS3A-1 (authoring-ergonomics component) — DEFERRED to declared-binding
  design phase (WS3-B disposition §4.2); WS3-C made no change to stage-identity
  mapping.
- RC-WS3A-2 — OPEN under MVP-GOV1-01; WS3-C consumed existing enforcement only.
