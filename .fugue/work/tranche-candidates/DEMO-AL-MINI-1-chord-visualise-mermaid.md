# CANDIDATE MINI-TRANCHE — DEMO-AL:M1 "Visualiser Truthfulness"

> **Status:** DRAFT — candidate working artefact (PWA-6). Not opened; not authorised.
> Opening requires an external authority act via `fugue-tranche-open`, or — alternatively —
> admission of W1–W4 as work items into an already-open tranche (DEMO-AL:2 or DEMO-AL:3).
> **Programme:** DEMO-ALIGNMENT
> **Derived from:** surface investigation, 2026-11-24 (evidence below, all reproducible)
> **Admission category (AD-DA-02):** Truthfulness — empty output presented as success on a
> demonstrated developer-journey surface (`chord visualise`).

---

## 1. Discovery Evidence

All commands run from the chorais repo root via the venv interpreter
(`.venv/bin/python -m chord.cli …` — note: no `chord` binary on PATH; invocation
contract recorded in ALPHA-DEMO:3 §6.6):

| Command | Observed output | Exit |
|---|---|---|
| `visualise tests/fixtures/breakthrough/sky_blue.chord` | `graph LR` + `%% Scena Visualization` — **no nodes, no edges** | 0 |
| `… --type ir` | **Identical** to default | 0 |
| `… --type runtime` | **Identical** to default | 0 |

All three variants emit byte-identical, structurally empty Mermaid and report success.
For the programme's headline breakthrough fixture — the exact source whose golden run
(`tests/fixtures/breakthrough/sky_blue.chord.golden.json`) proves `stage_ask_ollama` →
`stage_End` executes for real — the visualiser presents nothing, successfully.

## 2. Root Cause (verified, file:line)

**D1 — Assembly-graph scenas render empty (primary defect).**
`generate_mermaid_from_chord` (`chord/cli_helpers/visualiser.py:182–234`) renders
`EffectiveIRBuilder(...).build_scena_effective_ir(...).stages`. The breakthrough fixture
declares **no inline `stage` blocks**; its stage graph is an assembly graph declared via
`run { chorus: SkyExplanation@1.0 }` and lowered at runtime by
`lower_assembly_stages` (`chord/bootstrap/assembly_lowering.py:396`) — the lowering that
`chord run` uses and the golden proves. The visualiser never applies that lowering, so
`effective stages: []` (verified in a live debug session), `scena_data` gets zero nodes and
zero transitions, and `MermaidDiagramGenerator.generate_from_scena`
(`visualiser.py:26–56`) faithfully renders the emptiness. Exit 0. Silent — violates AP-1
(no fabricated/empty evidence presented as success on a demonstrated path).

**D2 — `--type` silently ignored for `.chord` inputs.**
`_handle_visualise` (`chord/cli.py:559–599`) routes purely on file suffix: `.chord` →
`generate_mermaid_from_chord(path)` with `args.type` never consulted (it is only passed
to `generate_mermaid_from_json` for `.json` inputs). The parser advertises
`--type {scena,ir,runtime,auto}` (`cli.py:186–191`) with no semantics for source files.
This is why all three commands are indistinguishable.

**D3 — (observation, decision point) No mermaid *file* by default.**
Output goes to stdout; a file is produced only with `--output` (help text documents this,
so it is arguably by design). The discovery prompt expected "an appropriate mermaid file".
Whether default-file output (e.g. `<stem>.mmd`) is wanted is an authority decision, not a defect.

**Why this fits DEMO-ALIGNMENT:** the programme's success statement is "the demonstration
no longer depends on explanation". A visualise command that succeeds while showing nothing
is a *show* beat that cannot *prove* — precisely the DEMO-AL:2 audit pattern
(prove · show · explain · defer · remove) applied to the developer-journey surface.

## 3. Mandate (anticipated)

Make `chord visualise` truthful and semantically honest for every grammar-valid scena
shape: assembly-lowered scenas render their real stage graph; unsupported/empty renders
fail loudly; `--type` either means something for `.chord` sources or is refused loudly.

## 4. Work Items

| # | Item | Root cause | Files (expected) |
|---|---|---|---|
| W1 | **Render the canonical execution plan.** Default `.chord` view = the lowered canonical stage graph — the plan `chord run` would execute. Consume the full frozen chain (`canonical_scena_from_file_ir`) and apply BOTH runtime synthesis paths: `lower_assembly_stages` (assembly graphs) AND `_synthesize_default_stages` (host-style scenas; `run_chord.py:558–609`) — a plan built from lowering alone lies by omission for host-style scenas. Label synthesised stages (origin `expansion`/`bootstrap_default`) as lowered, never authored (AP-1). No execution, no export intermediate. | D1 | `chord/cli_helpers/visualiser.py` |
| W2 | **Honour or refuse `--type` for `.chord` inputs.** Recommended semantics (design decision recorded 2026-11-24): **execution plan is the default** — one invariant contract, "every .chord renders the graph that would execute" (truthfulness-first: the golden proves the lowered graph is what runs; source-level views of assembly scenas would show a structure that never executes as drawn). `--type scena` = parse → effective IR only, NO validation gate (authoring/debugging aid — files that cannot run still show declared structure + the reason); `--type ir` = file-IR view or loud rejection if out of scope; `--type runtime` = default plan view, explicit. The validation gate therefore narrows only the default view, not visualise itself (the 6 measured newly-strict files lose the default view, not the command). Minimum acceptable alternative: reject `--type` on `.chord` inputs with an explicit error. **Decision point for authority at opening.** | D2 | `chord/cli.py`, `chord/cli_helpers/visualiser.py` |
| W3 | **Fail loud on empty renders.** If the composed diagram contains zero nodes, emit `[error]` + exit 1 naming the scena and the reason — never a header-only diagram (mirrors the ALPHA-DEMO:2 ingestion-failure discipline). | D1 | `chord/cli_helpers/visualiser.py`, `chord/cli.py` |
| W4 | **Pinned regression tests.** Golden Mermaid test for `tests/fixtures/breakthrough/sky_blue.chord` (non-empty, contains `stage_ask_ollama` and `stage_End`); test per `--type` value for `.chord` input; keep existing HITL-1 Batch A visualiser pins loud per XM8 freeze (B5). | D1, D2 | `tests/` (visualiser suite) |

**Out of scope (non-goals):** any change to `chord run`/runtime lowering semantics; JSON
artifact visualisation; new diagram syntaxes beyond the existing scena renderer; provider
expansion (DP-7); consensus/arbitration wiring (O-R10).

## 5. Constraints carried

- AP-6 additive discipline; AP-1 truthfulness; XM8 freeze (B5); O-R10; DP-7 — all in force,
  none require lifting.
- Existing pinned visualiser tests (HITL-1 Batch A) must keep passing or break loudly with
  authority-owned re-freeze.
- No new dependencies.

## 6. DECOR sketch (to be formalised at opening)

- **Design:** the default `.chord` view is the canonical execution plan (W1 as amended
  2026-11-24) — the same plan `chord run` builds, both synthesis paths included. The
  visualiser becomes a consumer of plan construction, not a second lowering implementation
  (no divergence risk). Source-level views survive as explicit `--type scena`/`--type ir`
  opt-ins without the validation gate, preserving the authoring use-case. Future deepening
  (out of mini-tranche scope): adopt `ExecutablePlanBuilder` (`run_chord.py:541`) directly
  as the shared plan authority once its runtime-context coupling is seam-isolated.
- **Extensions:** `--type` semantics may later generalise to `chord graph` (currently also
  shows empty for this fixture — same root cause family, noted for DEMO-AL:4 or a follow-up).
- **Constraints:** stdout-vs-file output contract unchanged unless authority decides D3.
- **Opportunities:** a truthful visualiser is a rehearsal asset for DEMO-AL:5
  (Demonstration Validation) — the developer journey can show the real graph it runs.
- **Risks:** W2 semantics choice affects CLI contract; loud-failure (W3) changes exit codes
  for previously "successful" empty renders — intentional, truthfulness-prioritised.
- **W1 side-effect analysis (measured, 2026-11-24):** `lower_assembly_stages` itself is pure
  (returns new object via `replace()`; no execution, no I/O) but raises `ChordIRError` loudly
  on unsupported assembly constructs and on metadata-key clobber
  (`assembly_lowering.py:407–408,491–495`). Consuming it requires the full canonicalisation
  chain (`chord_to_scena.py:187–270`), making `visualise` as strict as `chord run` minus
  execution: **6 of 91 repo `.chord` files that visualise today would fail loudly**
  (5× `ChordScenaValidationError`, 1× `ChordIRError`; mostly deliberately-invalid fixtures —
  list and per-file reasons recorded in discovery session). Pinned visualiser tests touching
  those paths break loudly per XM8 and need authority-owned re-pinning. Lowering also
  synthesises `stage_Start`/`stage_End` (origin `expansion/assembly_lowering`) — the renderer
  MUST label these as lowered/synthetic or the diagram fabricates authored stages (AP-1).
  W4 goldens become permanently coupled to lowering v1 evolution (loud breaks = intended
  divergence detection). Fixture verified: full chain succeeds for `sky_blue.chord`, producing
  `stage_Start → stage_ask_ollama → stage_End`.

## 7. Acceptance Criteria / Exit Condition

- AC-1: `visualise tests/fixtures/breakthrough/sky_blue.chord` renders a non-empty Mermaid
  graph containing the lowered runtime stage names proven by the golden (W1, W4).
- AC-2: every `--type` value on `.chord` input either produces a distinct, documented view
  or fails loudly; silent equivalence impossible (W2, W4).
- AC-3: no command path can emit a zero-node diagram with exit 0 (W3, W4).
- AC-4: existing visualiser/CLI test suites pass; any intentional pin breakage is recorded
  per XM8 (W4).
- **Exit:** all four ACs demonstrated by test output recorded under
  `tests/results/DEMO-ALIGNMENT/` + reconcile clean.

## 8. Sequencing recommendation

Execute **before DEMO-AL:5** (Demonstration Validation rehearsals) so rehearsal evidence
includes truthful developer-surface diagrams. Two execution routes for authority:

1. **Open as mini-tranche DEMO-AL:M1** (this document) — via `fugue-tranche-open` with this
   candidate as charter provenance; or
2. **Admit W1–W4 into the open DEMO-AL:2** (Narrative Alignment) as dispositioned audit
   items ("prove" for the visualise beat) — smaller ceremony, uses FM-M7 compression
   precedent (AD-DEMO-AL1-CLOSURE-01 §7).

Estimated size: one session; four files touched; no dependency or contract changes beyond
the CLI's own.

## 9. Provenance

- Discovery: live execution 2026-11-24, commands and outputs recorded in §1; root cause
  verified by direct parse-chain debug (effective stages `[]` for `SkyRun@1.0.0`).
- Code references at 2026-11-24 baseline: `chord/cli_helpers/visualiser.py:26–56,182–234`;
  `chord/cli.py:186–191,559–599`; `chord/bootstrap/assembly_lowering.py:396–420`;
  fixture `tests/fixtures/breakthrough/sky_blue.chord` + golden.
- Governance references: DEMO-ALIGNMENT charter/AD-DA-02 admission categories;
  tranche map (`.fugue/state/DEMO-ALIGNMENT/tranche-map.md`); ALPHA-DEMO:2 §9.12
  (prior visualise path-correction precedent); ALPHA-DEMO:3 §6.6 (developer-journey
  verification contract).

*End of candidate.*
