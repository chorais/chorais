# Branch 0 - Task X: Chorais Rename, Runtime Split, and Introduction of Chorus & Scena (Baseline)

Date: March 29, 2026
Status: Baseline captured; ticket breakdown pending

## Task Purpose
Create an inserted Branch 0 Task X milestone between Task 10 and Task 11, with a structural refactor and language-surface extension plan captured before ticket execution.

## Read-Only Preamble (Verbatim)

```text
Branch 0 — Task X: Chorais Rename, Runtime Split, and Introduction of Chorus & Scena (Preamble)
Date: April 2026
Status: Draft Specification (Pre‑Ticket)

Task purpose
Task X introduces a foundational realignment of the project:
1. 	Rename the application/runtime from  to  to avoid naming conflicts and strengthen the brand.
2. 	Split the language () from the runtime () so that  is a clean, self‑contained language implementation and  is the execution substrate.
3. 	Introduce two new top‑level Chord constructs:
• 	 — the system‑level orchestration definition (above ).
• 	 — the container/substrate definition, describing how a  runs on a Chorais host, including artifact filtering and registry overlays.
This task must be completed before any further Branch 0 work (Tasks 11+) so that all future tickets assume the correct naming, layering, and execution hierarchy.

Rename rationale:  → 
Conflict and clarity
• 	There is an existing AI product named Chorus, which creates naming conflicts, searchability issues, and brand confusion in the AI space.
• 	To avoid this, the application/runtime is being renamed to Chorais:
• 	Distinct, searchable, and free of obvious conflicts.
• 	Linguistically rooted in Lithuanian (“chorais” ≈ “with choruses / by means of choruses”), tying directly to the origin of the system.
• 	Preserves the musical metaphor and keeps Chord as the language name.
Architectural alignment
• 	 remains the language (grammar, parser, IR, emitter).
• 	 becomes the runtime substrate (execution engine, providers, memory, safety, orchestration).
• 	This split clarifies responsibilities and avoids the current blending of language and runtime concerns inside the  package.

Runtime refactor rationale:  vs 
Current state
• 	The  package currently contains:
• 	Language concerns (EBNF, parser, AST, IR, Effective IR, emitter).
• 	Runtime concerns (execution engine, executors, provider abstraction, memory/safety runtime, diagnostics).
This violates the intended separation of concerns and makes it harder to evolve the language and runtime independently.
Target state
• 	 package:
• 	EBNF/spec
• 	Parser and AST
• 	IR and Effective IR
• 	Minor/Major profiles
• 	Expansions
• 	Emitters
• 	Validators
• 	 package:
• 	Execution engine
• 	Persona/cluster/assembly/chorus executors
• 	Execution context
• 	Provider abstraction and registry
• 	Memory runtime
• 	Safety runtime
• 	Diagnostics and runtime error taxonomy
• 	Future concurrency/streaming/tool/pipe runtimes
Goal


New language construct: 
Position in the hierarchy
Current hierarchy:
• 	
• 	
• 	
New hierarchy:
• 	
• 	
• 	
• 	  ← new system‑level construct
Conceptual definition

It is:
• 	The system atlas: a description of the system as a whole.
• 	The orchestration boundary: the unit of system‑level orchestration.
• 	The deployment contract: what a Chorais host must satisfy to run this system.
Responsibilities
A  may define:
• 	Assemblies included in the system.
• 	Entrypoints (named entry assemblies and their input contracts).
• 	Routing rules (e.g., main vs fallback assemblies).
• 	Global provider pools (logical, not physical).
• 	Global memory and safety policies (logical).
• 	Execution flags (timeouts, concurrency hints, etc.).
• 	 references to expansions and other artifacts.
A  does not define:
• 	Physical deployment topology.
• 	Network firewall rules.
• 	Concrete infra details (hostnames, VPCs, etc.).
Those belong to  and the Chorais host.

New language construct: 
Concept and naming

Metaphor:
• 	A chorus performs on a stage.
• 	A chorus runs on a scena.
• 	Chorais is the platform that runs scenos and choruses.
Responsibilities
A  defines:
• 	Resource boundaries:
• 	CPU/memory hints
• 	concurrency limits
• 	timeouts/quotas (logical, not necessarily physical)
• 	Provider configuration:
• 	which providers are available
• 	provider credentials/config (via env/expansions)
• 	local vs remote providers
• 	Memory and safety backends:
• 	memory backend selection
• 	vector store selection
• 	safety provider selection
• 	Ingress/entrypoint exposure:
• 	which  entrypoints are exposed
• 	high‑level access classification (e.g., public/internal/admin)
• 	Artifact filtering and gating:
• 	which personas/clusters/assemblies/choruses are allowed
• 	which are denied (e.g., experimental, debug)
• 	scena‑local overrides and additions
• 	Registry overlay:
• 	scena‑local artifacts and expansions
• 	scena‑local provider/memory/safety defaults
Resolution hierarchy extension
The scena introduces a new layer in the artifact resolution hierarchy:
1. 	
2. 	
3. 	
4. 	 (highest precedence)
This allows:
• 	scena‑specific overrides
• 	scena‑specific expansions
• 	scena‑specific providers/memory/safety
• 	scena‑specific artifacts
Dependency graph and validation
When deploying into a , the system must:
• 	Resolve all dependencies (personas, clusters, assemblies, choruses, expansions).
• 	Enforce scena allow/deny rules.
• 	Detect missing artifacts.
• 	Detect version conflicts.
• 	Detect cycles.
• 	Validate that required providers/memory/safety backends are available.
This makes  the secure container surface and deployment‑time validation boundary.

Zero‑regression requirement (pre‑chorus/scena semantics)
Before any  or  semantics are added:
• 	The rename ( → ) and the runtime split ( vs ) must be completed.
• 	All existing tests that currently pass must continue to pass:
• 	No behavior changes to personas, clusters, assemblies, expansions, Minor/Major profiles, or the existing execution engine.
• 	No regressions in the Task 9 and Task 10 surfaces.
• 	The refactor must be purely structural at first:
• 	package moves
• 	import rewrites
• 	runtime modules relocated from  to 
• 	no semantic changes
Only once the rename and split are stable and green across the full test suite will we:
1. 	Introduce the  construct into the language (EBNF → parser → IR → Effective IR → emitter → validator).
2. 	Introduce the  construct into the language.
3. 	Integrate  and  into the Chorais runtime and execution engine.

Baseline scope for Task X
Task X will be broken into tickets (to be defined next), but at a high level it includes:
1. 	Rename and package split
• 	 →  package rename.
• 	Move runtime modules from  to .
• 	Ensure all imports and tests are updated and green.
2. 	Language extensions
• 	Add  as a new top‑level construct in Chord.
• 	Add  as a new top‑level construct in Chord.
• 	Update EBNF, regenerate grammar, update AST/IR/Effective IR.
• 	Extend emitters and validators.
3. 	Runtime integration
• 	Add  and  handling in the runtime.
• 	Add  and  in .
• 	Integrate with the existing execution engine.
• 	Extend registry and resolution hierarchy to include scena.
4. 	Validation and regression
• 	Ensure zero regressions for existing tests after rename/split.
• 	Add new tests for  and  semantics.
• 	Add scena‑level dependency graph validation and artifact filtering
```

## First Contact Design Ideas (Initial)

These are non-binding early design notes for ticket breakdown and sequencing.

1. Phase 1 should be strict structural refactor only:
- rename runtime package surface (`chorus` -> `chorais`) and split language/runtime responsibilities without semantic drift.
- freeze behavior by running full Task 9 + Task 10 regression sets at each move milestone.

2. Introduce temporary compatibility shims to reduce blast radius:
- short-lived import aliases for old module paths.
- explicit deprecation markers and kill-switch plan to remove shims after Task X stabilization.

3. Decompose top-level language additions into parser-safe increments:
- add `chorus` construct end-to-end first (spec/grammar/parser/IR/effective IR/emitter/validator/tests).
- add `scena` construct second, then wire overlay precedence and artifact gating.

4. Make overlay precedence and dependency validation first-class:
- encode deterministic precedence rules as unit-tested helpers.
- provide conflict diagnostics that include origin layer and winning artifact.

5. Keep zero-regression gate explicit per sub-ticket:
- each ticket should list protected surfaces and required green suites.

## Ticket Ledger (Task X)

Use one section per ticket as it arrives.

### X.1.1 - Package Rename and Import Path Migration (chorus -> chorais)
Status: Completed

Goal coverage:
- Renamed runtime package directory from `chorus/` to `chorais/`.
- Updated runtime import paths from `chorus.*` to `chorais.*` across runtime, compatibility shims, and tests.
- Preserved runtime behavior with structural-only changes.

Implementation summary:
- Moved package directory: `chorus/` -> `chorais/`.
- Rewrote Python module paths:
	- `from chorus...` -> `from chorais...`
	- `import chorus...` -> `import chorais...`
	- `chorus.execution` -> `chorais.execution`
- Updated compatibility shim references in `chord/execution/*` to point at `chorais.execution`.
- Updated top-level runtime package docstring in `chorais/__init__.py` to reflect renamed package.
- Packaging metadata files (`pyproject.toml`, `setup.cfg`, `setup.py`) were not present in this workspace, so no metadata-path edits were required for this ticket.

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 808 tests`, `OK`).
- Post-migration import search found no remaining `chorus` runtime import paths in code/tests.

Notes:
- This ticket intentionally excluded semantic/runtime logic modifications.
- Legacy conversation-history text still references the old namespace for historical accuracy.

### X.1.1a - Remove chord.execution Compatibility Shims
Status: Completed

Goal coverage:
- Removed remaining runtime/execution shim surface from the `chord` package for a clean first-release boundary.
- Enforced `chorais.execution` as the only active runtime namespace.

Implementation summary:
- Deleted compatibility shim package directory: `chord/execution/`.
- Verified no active code/test/script imports reference `chord.execution`.
- Preserved runtime behavior by making no semantic runtime changes.

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 808 tests`, `OK`).
- Dependency scan for `chord.execution` in `chord`, `tests`, and `scripts` returned no active references.

Notes:
- Historical references to `chord.execution` remain in conversation-history artifacts only.

### X.1.1a (Extension) - Remove Remaining Non-Language Packages from chord
Status: Completed

Goal coverage:
- Ensured `chord` retains only language/parser-oriented packages.
- Moved remaining runtime/provider packages from `chord` into `chorais`.
- Left no shim-like folders in `chord` for moved modules.

Implementation summary:
- Moved package directories:
	- `chord/runtime/` -> `chorais/runtime/`
	- `chord/providers/` -> `chorais/providers/`
- Rewrote imports across code/tests/scripts from:
	- `chord.runtime` -> `chorais.runtime`
	- `chord.providers` -> `chorais.providers`
- Verified `chord/` no longer contains `runtime`, `providers`, or `execution` folders.

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 808 tests`, `OK`).
- Residual reference scans for `chord.runtime` and `chord.providers` in active Python code/tests/scripts returned none.

Notes:
- This extension is structural only; no runtime semantics were changed.

### X.1.1b - Remove Remaining chord -> chorais Runtime Coupling
Status: Completed

Goal coverage:
- Eliminated the remaining direct dependency from `chord` into `chorais`.
- Preserved clear directional boundary: runtime (`chorais`) may depend on language (`chord`), but language does not depend on runtime.

Implementation summary:
- Moved pipe registry implementation:
	- `chorais/execution/pipe_registry.py` -> `chord/ir/pipe_registry.py`
- Updated imports across code and tests to use `chord.ir.pipe_registry`.
- Updated runtime execution modules to consume pipe registry from `chord.ir.pipe_registry`.
- Removed old runtime module location so no duplicate/runtime copy remains.

Validation:
- Boundary scan: `rg -n "from chorais\\.|import chorais\\." chord --glob "*.py"` -> no matches.
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 808 tests`, `OK`).

Notes:
- This ticket maintains structural and import-path changes only; runtime semantics remain unchanged.

### X.1.2 - Move Runtime Modules Out of chord Into chorais (Sanity Alignment)
Status: Completed

Goal coverage:
- Confirmed runtime/provider relocation from `chord` to `chorais` is complete.
- Confirmed `chord` contains no runtime package surfaces.
- Confirmed import graph aligns with clean language/runtime separation.

Implementation summary:
- No additional runtime module moves were required beyond X.1.1a/X.1.1b.
- Verified `chord` top-level packages are language-oriented only: emitter, expansion, grammar, ir, parser, stdlib, upgrade, validation.
- Verified runtime destinations exist under `chorais`:
	- `chorais/runtime/*` (including memory/safety/diagnostics/execution_engine)
	- `chorais/providers/*`
- Verified no active imports remain for `chord.runtime`, `chord.providers`, or `chord.execution`.
- Verified no `chord` module imports `chorais` directly (clean dependency direction).

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 808 tests`, `OK`).
- Boundary scans show no missing-import/circular-import regressions introduced by relocation.

Notes:
- Ticket path examples such as `chord/memory`, `chord/safety`, `chord/diagnostics`, and `chord/execution_engine.py` were not present as standalone top-level modules in this repository; equivalent runtime concerns are already housed in `chorais/runtime/` modules.

### X.1.3 - Introduce chorais Runtime Namespace Structure
Status: Completed

Goal coverage:
- Established canonical runtime namespace structure under `chorais`.
- Added future-facing placeholders for chorus/scena runtime constructs.
- Updated package exports and imports to align with the new structure without behavior changes.

Implementation summary:
- Canonical runtime package remains under `chorais/runtime/` with:
	- `persona_executor.py`, `cluster_executor.py`, `assembly_executor.py`, `context.py`, `errors.py`, `diagnostics.py`, `execution_engine.py`
- Added placeholder runtime modules:
	- `chorais/runtime/chorus_executor.py`
	- `chorais/runtime/scena_runtime.py`
- Introduced namespace packages:
	- `chorais/memory/runtime.py` (moved from `chorais/runtime/memory.py`)
	- `chorais/safety/runtime.py` (moved from `chorais/runtime/safety.py`)
	- `chorais/memory/__init__.py`
	- `chorais/safety/__init__.py`
- Updated imports to new memory/safety namespaces in runtime and tests.
- Updated `__init__.py` exports:
	- `chorais/runtime/__init__.py` now exports `ChorusExecutor` and `ScenaRuntime`, and re-exports memory/safety symbols from `chorais.memory.runtime` and `chorais.safety.runtime`.
	- `chorais/__init__.py` now exposes top-level package namespace exports.

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 808 tests`, `OK`).
- Stale import scans for `chorais.runtime.memory` and `chorais.runtime.safety` returned none.

Notes:
- This ticket is structural and organizational; no runtime semantics were changed.

### X.1.4 - Update Resolution Hierarchy to Prepare for Scena Layer
Status: Completed

Goal coverage:
- Added scena as a recognized (but disabled) resolution layer.
- Added placeholder scena directory scanning logic without enabling load/validation.
- Added explicit X.3 TODO markers for future scena integration.

Implementation summary:
- Added `ResolutionLayer` model and deterministic layer-order helper:
	- `standard_library` (enabled)
	- `plugins` (enabled)
	- `workspace` (enabled)
	- `scena` (recognized, disabled)
- Added `StandardLibrary.scan_scena_placeholder(...)`:
	- detects `scena/` folder presence
	- intentionally performs no loading/parsing/validation
	- includes TODO markers for X.3 integration.
- Exported `ResolutionLayer` in `chord.stdlib` package surface.
- Added unit tests validating disabled-scena behavior and non-loading placeholder scan.

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 810 tests`, `OK`).

Notes:
- No behavior changes: scena artifacts are not loaded and not validated in X.1.4.

### X.1.5 - Update Build, CI, and Test Infrastructure
Status: Completed

Goal coverage:
- Updated build/test/dev tooling to reflect the runtime split and renamed namespaces.
- Added CI-style local checks for stale namespace regressions and dependency-direction guardrails.
- Added editor/tooling defaults for reliable local execution.

Implementation summary:
- Added VS Code workspace settings for interpreter and unittest discovery:
	- `.vscode/settings.json`
- Added coverage configuration with split-aware source paths:
	- `.coveragerc` (sources: `chord`, `chorais`)
- Added lint path configuration for split package roots:
	- `ruff.toml` (`src` includes `chord`, `chorais`, `tests`, `scripts`)
- Added local CI helper scripts:
	- `scripts/check_namespace_integrity.sh`
		- fails on stale namespace imports (`chorus.*`, `chord.runtime`, `chord.providers`, `chord.execution`)
		- enforces language/runtime dependency direction (`chord` must not import `chorais`)
	- `scripts/run_ci_checks.sh`
		- runs namespace integrity check
		- runs execution regression suite
		- runs full unittest discovery suite
- Updated documentation reference wording:
	- `chord/stdlib/__init__.py` docstring
	- `standard_library/README.md` package-boundary note

Validation:
- `bash scripts/check_namespace_integrity.sh` -> passed.
- `bash scripts/run_ci_checks.sh` -> passed.
- Includes regression and full tests under CI helper:
	- runtime execution regression (`112 tests`, `OK`)
	- full unittest discovery (`810 tests`, `OK`)

Notes:
- No functional runtime behavior changes were introduced.
- Remaining non-namespace occurrences of the word `chorus` are intentional (e.g., grammar comments/generated file headers, placeholder class naming, and test string literals).

### X.1.6 - Zero-Regression Validation
Status: Completed

Goal coverage:
- Executed full zero-regression validation before introducing chorus/scena semantics.
- Confirmed Task 9, Task 10, expansion, emitter, upgrade, and runtime test surfaces remain green.
- Added forward CI/regression tracking note and enforced X.1 gate rule for future tickets.

Implementation summary:
- Ran runtime execution regression suite.
- Ran expansion regression suite.
- Ran focused equivalence matrix for:
	- canonical emitter behavior
	- Minor to Major upgrade behavior
	- minor profile semantics
	- stdlib regression behavior
	- runtime diagnostics/error surfaces
	- runtime execution surfaces
	- execution persona/cluster/assembly/engine regression behavior
- Ran full repository unittest discovery suite.
- Added cross-task concerns file:
	- `conversation_history/ci_regression_forward_concerns.md`
- Added explicit X.1 guard script and integrated into CI helper:
	- `scripts/check_x1_green_gate.sh`
	- `scripts/run_ci_checks.sh` now invokes X.1 gate first.

Validation:
- `bash scripts/run_execution_regression_suite.sh` -> passed (`Ran 112 tests`, `OK`).
- `bash scripts/run_expansion_regression_suite.sh` -> passed (`Ran 72 tests`, `OK`).
- Focused X.1.6 matrix run -> passed (`Ran 85 tests`, `OK`).
- `.venv/bin/python -m unittest discover -s tests -p "test_*.py"` -> passed (`Ran 810 tests`, `OK`).
- `bash scripts/check_x1_green_gate.sh` -> passed.
- `bash scripts/run_ci_checks.sh` -> passed.

Notes:
- Parser diagnostic strings asserted in tests remain unchanged (existing mismatch-input diagnostics are expected in negative-path fixtures).
- X.1 gate rule established: no Task X.2+ completion without green X.1 gate.

## Baseline Risks to Track
- Rename and split causing hidden import/runtime breakage.
- Semantic drift introduced during package moves.
- Parser/IR churn from adding two top-level constructs simultaneously.
- Overlay precedence ambiguity across base, org, team, and scena layers.
- Dependency graph validation complexity and performance.
- Test suite fragmentation between language and runtime packages.

## Final Comparison Template (for End-of-Task Recommendations)
- What matched baseline assumptions:
- What diverged intentionally:
- What diverged unexpectedly:
- Residual gaps by severity:
- Recommendations:

## Session Log

### 2026-03-29 - Session Start (Task X Initialization)
- Created Task X conversation-history baseline artifact.
- Recorded preamble verbatim as read-only baseline context.
- Added initial first-contact design ideas for sequencing and risk containment.
- Prepared ticket ledger and session log scaffolding for upcoming Task X tickets.

### 2026-03-30 - Session Update (X.1.1 Complete)
- Completed structural runtime rename from `chorus` to `chorais`.
- Updated runtime/test imports and compatibility shims to `chorais.execution`.
- Verified zero-regression on execution suite and full test suite.

### 2026-03-30 - Session Update (X.1.1a Complete)
- Removed `chord/execution` compatibility shims entirely.
- Confirmed `chorais.execution` is the sole active runtime import surface.
- Re-ran execution regression suite and full test suite with zero regressions.

### 2026-03-30 - Session Update (X.1.1a Extension Complete)
- Moved `chord/runtime` and `chord/providers` to `chorais/runtime` and `chorais/providers`.
- Removed remaining non-language package surfaces from `chord` with no shim remnants.
- Re-ran execution regression suite and full test suite with zero regressions.

### 2026-03-30 - Session Update (X.1.1b Complete)
- Moved `pipe_registry` from runtime package space into `chord` language IR package.
- Removed the final `chord` -> `chorais` import dependency.
- Re-ran execution regression suite and full test suite with zero regressions.

### 2026-03-30 - Session Update (X.1.2 Complete)
- Performed X.1.2 sanity alignment audit of package boundaries and import graph.
- Confirmed no remaining runtime modules or shim-style runtime surfaces in `chord`.
- Re-ran execution regression suite and full test suite with zero regressions.

### 2026-03-30 - Session Update (X.1.3 Complete)
- Introduced canonical `chorais` runtime namespace structure including `memory` and `safety` packages.
- Added `chorus_executor.py` and `scena_runtime.py` placeholders for future tasks.
- Updated exports/imports and validated zero regressions across regression and full test suites.

### 2026-03-30 - Session Update (X.1.4 Complete)
- Added disabled scena layer recognition in resolution hierarchy scaffolding.
- Added placeholder scena scan logic with explicit X.3 TODO markers and no loading behavior.
- Added tests and validated zero regressions across regression and full test suites.

### 2026-03-30 - Session Update (X.1.5 Complete)
- Added tooling/config updates for split-aware local and CI-style checks (`.vscode`, coverage, lint, namespace guard scripts).
- Verified no stale namespace imports and correct package dependency direction.
- Ran CI helper workflow and confirmed full green results.

### 2026-03-30 - Session Update (X.1.6 Complete)
- Executed full zero-regression validation matrix and full suite with all green results.
- Added cross-task CI/regression tracking file for forward ticket concerns.
- Added enforced X.1 gate rule script and wired it into CI helper workflow for all future tickets.

### 2026-03-30 - Session Update (X.2 Baseline Linked)
- Added dedicated Task X.2 conversation history baseline for `chorus` language-construct integration.
- Kept the master Task X ledger in sync so X.2 ticket execution can proceed from a linked baseline.

### 2026-03-30 - Session Update (X.2.1 Complete)
- Added `chorus` to the canonical Chord EBNF top-level declaration set and regenerated grammar/parser artifacts through the scripted path.
- Introduced parser-safe placeholder AST handling for `chorus` so the new declaration can be recognized without pulling runtime semantics or later IR work into X.2.1.
- Validated focused parser and builder regressions remained green after regeneration.

### 2026-03-30 - Session Update (X.2.2 Complete)
- Added dedicated `chorus` parser AST dataclasses and block-specific visitor helpers in the parser layer.
- Reworked `visitChorusDecl` to build a structured `ChorusDecl` node and serialize it back into the existing file-level AST shape.
- Added minimal and full `chorus` AST regression tests and confirmed adjacent parser-builder checks stayed green.
