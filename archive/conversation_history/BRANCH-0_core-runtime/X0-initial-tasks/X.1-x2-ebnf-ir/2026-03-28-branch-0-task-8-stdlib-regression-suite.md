# Branch 0 - Task 8: Standard Library Regression Suite (Baseline)

Date: March 28, 2026
Status: Baseline created

## Task Purpose
Ensure Tier 1-4 personas and Tier 3 clusters compile, validate, resolve, and load into the Registry.

## First Decision: Standard Library File Structure

### Options Considered

1. Filename version suffix
- Example: `personas/analyst-1.23.2.chord`
- Pros: simple at first glance
- Cons: weak future extensibility for support files, docs, prompts, schemas, fixtures, and metadata per version

2. Versioned directory per artifact (recommended)
- Example: `personas/analyst/1.23.2/persona.chord`
- Pros: future-proof for support files, deterministic discovery, cleaner packaging boundaries
- Cons: one extra directory level

### Decision (Amended)
Use top-level object-type roots and versioned directories per artifact, with file names derived from artifact identity:

- `standard_library/personas/<snake_case_persona_name>/<version>/<snake_case_persona_name>.chord`
- `standard_library/clusters/<snake_case_cluster_name>/<version>/<snake_case_cluster_name>.chord`

This aligns directly with Chord `uses` semantics (`persona` vs `cluster`) and remains future-proof for support files and packaging extensions.

## Baseline Structure

```text
standard_library/
  README.md
  personas/
    .gitkeep
  clusters/
    .gitkeep
```

When adding a persona/cluster version:

```text
standard_library/
  personas/
    analyst/
      1.23.2/
        analyst.chord
        manifest.json
        support/
          ...
  clusters/
    planner/
      3.0.0/
        planner.chord
        manifest.json
        support/
          ...
```

## Naming and Versioning Conventions

1. Names
- Directory names should be lowercase snake_case.
- Example: `data_analyst`, `review_orchestrator`.

2. Versions
- Use SemVer directory names (`MAJOR.MINOR.PATCH`).
- Example: `1.0.0`, `1.23.2`.

3. Canonical chord filename inside version directory
- Filename stem must equal the artifact directory name.
- Persona example: `analyst/1.0.0/analyst.chord`
- Cluster example: `debate_cluster/1.0.0/debate_cluster.chord`

Rationale:
- Artifact-identity filenames improve traceability when browsing or packaging individual files.
- Path and filename can both be validated against declared `name@version` for stronger consistency checks.

## Registry/Loader Implications

Expected loader contract (for upcoming tickets):

1. Discover all paths matching:
- `standard_library/personas/*/*/*.chord`
- `standard_library/clusters/*/*/*.chord`

2. Parse/build/validate/effective-resolve each artifact.

3. Verify path identity matches declaration identity:
- `<artifact_name>/<version>` equals declared `name@version` (same for clusters).

4. Verify filename identity:
- `<file_stem>.chord` must match `<artifact_name>` directory name.

5. Register payload keyed by `name@version`.

## Regression Suite Scope (Task 8)

The regression suite should eventually verify:

1. Compile/build passes for every stdlib artifact.
2. IR validation passes for every stdlib artifact.
3. Effective resolution passes where applicable.
4. Registry load succeeds for all versions.
5. Duplicate/conflicting `name@version` definitions fail with explicit diagnostics.

## Risks and Mitigations

1. Path/declaration mismatch
- Mitigation: strict loader check and failing test case.

2. Path/filename/declaration mismatch
- Mitigation: enforce all three identities (`dir`, `filename`, `declared name`) in loader validation.

3. Version sprawl and ambiguous defaults
- Mitigation: do not infer latest automatically in core loader; require explicit `name@version` unless a separate policy layer is introduced.

4. Future support file growth
- Mitigation: version directory model already reserves room for `support/`, docs, fixtures, and metadata.

## Amendment Note (March 28, 2026)

User-confirmed structural amendments applied:

1. Clusters remain a separate top-level object family under `standard_library/clusters` (not nested under personas).
2. Chord file names are artifact-identity based (`<snake_case_name>.chord`) rather than generic object-type names.

## Next Step
Receive first-cut persona/cluster chord files and place them in the chosen structure, then begin loader + regression test tickets for Task 8.

## Ticket Ledger (Task 8)

### 8.1 - Standard Library Loader
Status: Completed

Business requirement coverage:
- Load all standard personas/clusters from disk.
- Validate and register them.

Implementation summary:
- Added loader package and API:
  - `chord/stdlib/__init__.py`
  - `chord/stdlib/loader.py`
- Added `StandardLibrary.load_all(registry, base_path=None)` using existing parse -> IR build -> IR validate pipeline.
- Added deterministic recursive discovery across `personas/` and `clusters/`.
- Added namespace-qualified registry keys from path structure:
  - persona example: `specialists.Critic@1.0`
  - cluster example: `Arbiter@1.0` (no namespace when directly under root)
- Added duplicate detection and typed error (`DuplicateStdlibError`).

Validation:
- Loader tests pass in `tests/unit/test_stdlib_loader.py`.
- Full unit suite passed after integration.

Notes:
- A parser warning surfaced for cluster `reasoning_modality` fields; tracked separately in deferred concerns backlog.

### 8.2 - Regression Test Suite
Status: Completed

Business requirement coverage:
- Ensure no regressions in parsing, IR, validation, or resolution.

Implementation summary:
- Added `tests/unit/test_stdlib_regression_suite.py`.
- For each stdlib persona/cluster file, tests execute:
  - parse -> IR build -> IR validate -> effective IR build -> registry load
- Added stage-specific failure messages including file identity.
- Added actionable set-diff style diagnostics for registry mismatches:
  - missing keys
  - unexpected keys
  - expected vs actual counts
- Added parity test between manual pipeline results and `StandardLibrary.load_all` output.

Validation:
- New regression suite passed.
- Full unit suite passed (`541` tests at completion point).

### 8.3 - Version and Inheritance Compatibility Tests
Status: Completed

Goal coverage:
- Deterministic inheritance merge semantics across override/extend/remove behaviors.
- Version compatibility behavior and reproducibility checks.
- Security and hardening constraints for disallowed inheritance paths.

Implementation summary:
- Added inheritance resolver module:
  - `chord/ir/inheritance.py`
- Added compatibility and hardening tests:
  - `tests/unit/test_persona_inheritance_compatibility.py`
- Implemented and validated:
  - override behavior (child replaces parent scalar/map values)
  - list extension merge behavior with deterministic de-duplication
  - explicit removal detection (empty list removes field and records `_removed_fields`)
  - inherited field preservation
  - parent/child version bump predictability checks
  - stability (same input -> same effective result)
  - cross-directory behavior consistency (`stdlib`, `plugin`, `workspace`)
  - hardening failures for:
    - missing parent
    - invalid parent type (`cluster`, `assembly`)
    - plugin -> stdlib inheritance disallowed unless explicitly allowed
    - locked namespace inheritance blocked

Validation:
- Inheritance compatibility test suite passed.
- Full unit suite passed (`555` tests at completion point).

### 8.4 - Standard Library Directory Discovery
Status: Completed

Goal coverage:
- Automatically discover personas/clusters from standard library directory conventions.

Implementation summary:
- Added public discovery API in `chord/stdlib/loader.py`:
  - `discover_standard_library(root_path)`
- Discovery contract returns tuples:
  - `(kind, name, version, path)`
- Implemented recursive scan under `personas/` and `clusters/` roots.
- Implemented structural validation for discovery records:
  - snake_case artifact directory
  - semantic version directory (`1.0` and `1.0.0` accepted)
  - snake_case file stem
  - file stem must match artifact directory name
- Added warning-based malformed handling:
  - malformed paths produce `UserWarning`
  - malformed entries are skipped (no crash)

Validation:
- Added discovery coverage in `tests/unit/test_stdlib_loader.py`.
- Stdlib loader test module passed (`41` tests).
- Full unit suite passed (`559` tests at completion point).

### 8.5 - Standard Library Namespace Resolution
Status: Completed

Goal coverage:
- Map directory structure to deterministic persona/cluster namespace keys.

Implementation summary:
- Added explicit namespace resolution API in `chord/stdlib/loader.py`:
  - `resolve_standard_library_namespaces(root_path)`
- Resolution rules implemented:
  - folder path segments -> namespace segments
  - file/artifact name -> terminal namespace segment
  - version directory -> key version suffix
- Added typed collision error:
  - `NamespaceCollisionError`
- Exported new API and error via `chord/stdlib/__init__.py`.
- Added mapping tests for canonical examples:
  - `core/researcher/1.0/researcher.chord` -> `core.researcher@1.0`
  - `specialists/linguist/1.0/linguist.chord` -> `specialists.linguist@1.0`
- Added collision tests to ensure clear diagnostics when two paths resolve to the same namespace key.

Validation:
- Extended `tests/unit/test_stdlib_loader.py` with namespace-resolution and collision tests.
- Stdlib loader test module passed (`41` tests).
- Full unit suite passed (`562` tests at completion point).

### 8.6 - Standard Library Import Graph Validation
Status: Completed

Goal coverage:
- Validate inter-artifact dependency references among stdlib personas/clusters.
- Validate version constraints.
- Detect circular dependencies with clear diagnostics.

Implementation summary:
- Added import graph module:
  - `chord/stdlib/import_graph.py`
- Added graph builder and validator APIs:
  - `build_standard_library_import_graph(root_path)`
  - `validate_standard_library_import_graph(root_path)`
- Added graph structures and diagnostics:
  - `ImportGraph`, `ImportGraphEdge`, `ImportGraphIssue`, `ImportGraphValidationError`
- Implemented dependency spec parsing from dependency-focused fields (`inherits`, `uses`, `imports`, `depends_on`) including `inheritance_rules` / `dependencies` containers.
- Implemented version-constraint handling:
  - exact (`1.0`, `1.0.0`)
  - caret range (`^1.0`)
  - tilde range (`~1.2`)
- Implemented cycle detection over resolved directed dependency edges.
- Exported import-graph APIs from `chord/stdlib/__init__.py`.

Validation:
- Added `tests/unit/test_stdlib_import_graph.py` covering:
  - current stdlib passes validation
  - unresolved reference diagnostics
  - invalid version constraint diagnostics
  - cycle diagnostics
  - highest compatible version resolution behavior
- Import-graph test module passed (`5` tests).
- Full unit suite passed (`567` tests at completion point).

### 8.7 - Standard Library Relative Path Support
Status: Completed

Goal coverage:
- Allow stdlib dependency references to be expressed with relative paths while preserving absolute namespace references.

Implementation summary:
- Extended stdlib import reference parsing/resolution in `chord/stdlib/import_graph.py`.
- Added relative resolver behavior:
  - Supports path-form references like `../core/researcher@1.0`.
  - Resolves relative paths against the source artifact namespace path.
- Preserved absolute behavior:
  - Existing namespace form `core.researcher@1.0` remains valid.
- Integrated relative-resolution output into existing version-constraint and cycle-validation flow.

Validation:
- Extended `tests/unit/test_stdlib_import_graph.py` with:
  - `test_relative_reference_resolves_against_source_namespace`
  - `test_absolute_reference_still_resolves`
- Import-graph test module passed (`7` tests after extension).
- Full unit suite passed (`569` tests at completion point).

### 8.8 - Standard Library Loader Integration Tests
Status: Completed

Goal coverage:
- Verify end-to-end loading of the entire stdlib with registry population and effective IR generation stability.

Implementation summary:
- Added dedicated integration test module:
  - `tests/unit/test_stdlib_loader_integration.py`
- Added end-to-end assertions:
  - full stdlib loads via `StandardLibrary.load_all(...)` with discovered persona/cluster counts matching registry counts
  - effective IR successfully builds for every loaded persona/cluster
  - effective IR fields are reproducible across repeated builds for each loaded artifact

Validation:
- Loader integration test module passed (`3` tests).
- Full unit suite passed (`572` tests at completion point).

### 8.9 - Plugin Directory Support
Status: Completed

Goal coverage:
- Support user-created plugin personas/clusters from a dedicated `plugins/` directory loaded after standard library.
- Prevent plugin namespace abuse and stdlib shadowing.

Implementation summary:
- Extended `StandardLibrary` loader in `chord/stdlib/loader.py` with plugin support:
  - `StandardLibrary.load_plugins(registry, plugins_path=None, stdlib_path=None)`
  - default plugin root resolution (`plugins/`)
- Added plugin safety and policy errors:
  - `PluginLoadOrderError`
  - `PluginNamespaceProtectedError`
  - `PluginShadowingError`
- Added namespace protection policy:
  - plugin artifacts cannot use root namespaces reserved by stdlib (e.g. `core`, `specialists`, `adversarial`)
- Added shadowing protection policy:
  - plugin artifacts cannot register keys that already exist in registry from stdlib (or prior plugin loads)
- Exported plugin error types via `chord/stdlib/__init__.py`.

Validation:
- Added plugin integration tests in `tests/unit/test_stdlib_plugin_loader.py`:
  - non-conflicting plugins load and are registry-addressable
  - plugin attempts to use protected stdlib namespace fail
  - plugin attempts to shadow stdlib items fail
  - plugin loading before stdlib fails
  - duplicate plugin key attempts fail
- Plugin test module passed (`5` tests).
- Full unit suite passed (`577` tests at completion point).

### 8.10 - Namespace Locking for Standard Library
Status: Completed

Goal coverage:
- Any namespace present in stdlib is locked.
- No plugin or workspace file may define persona/cluster in those namespaces.

Implementation summary:
- Extended loader namespace lock policy in `chord/stdlib/loader.py` to apply to both external sources:
  - plugin source (existing flow)
  - workspace source (new flow)
- Added workspace loading support:
  - `StandardLibrary.load_workspace(registry, workspace_path=None, stdlib_path=None)`
- Added workspace-specific policy and diagnostics:
  - `WorkspaceLoadOrderError`
  - `WorkspaceNamespaceProtectedError`
  - `WorkspaceShadowingError`
- Retained plugin protections and enforced lock parity across plugin/workspace.
- Exported new workspace errors via `chord/stdlib/__init__.py`.

Validation:
- Extended `tests/unit/test_stdlib_plugin_loader.py` with workspace lock tests:
  - workspace cannot use protected stdlib namespace
  - workspace cannot shadow stdlib keys
  - workspace load order requires stdlib pre-load
- Plugin/workspace test module passed (`8` tests after extension).
- Full unit suite passed (`580` tests at completion point).

### 8.11 - Namespace Collision Detection
Status: Completed

Goal coverage:
- Detect and reject namespace collisions and stdlib shadow/override attempts from plugin/workspace sources.

Implementation summary:
- Strengthened namespace protection model in `chord/stdlib/loader.py`:
  - locked namespace IDs are now derived at full artifact identity level (e.g. `core.researcher`, `arbiter`)
  - plugin/workspace namespace checks reject external definitions in any locked stdlib namespace ID
- Added explicit stdlib override diagnostic type:
  - `StandardLibraryOverrideError`
- Added source-aware override detection against stdlib-origin keys when collision reaches key-override path.
- Updated validation messages to match required diagnostics:
  - `Namespace 'core.researcher' is reserved by the Standard Library.`
  - `Cannot override Standard Library persona.`
- Exported `StandardLibraryOverrideError` via `chord/stdlib/__init__.py`.

Validation:
- Extended `tests/unit/test_stdlib_plugin_loader.py` with collision matrix coverage:
  - same name, different version in locked namespace -> rejected
  - same name, same version in locked namespace -> rejected
  - same namespace, different persona -> rejected
  - exact required reserved-namespace message assertion
  - exact required stdlib persona override message assertion
- Plugin/workspace collision test module passed (`12` tests after extension).
- Full unit suite passed (`584` tests at completion point).

### 8.12 - Standard Library Category Enforcement
Status: Completed

Goal coverage:
- Enforce directory-category integrity across stdlib/plugins/workspace roots:
  - personas only under `<location_ref>/personas/`
  - clusters only under `<location_ref>/clusters/`
- Reject misplaced files with explicit validation errors.

Implementation summary:
- Added `CategoryEnforcementError` in `chord/stdlib/loader.py`.
- Added category enforcement checks to all loader paths:
  - stdlib: `_load_persona_file`, `_load_cluster_file`
  - plugins: `_load_plugin_persona_file`, `_load_plugin_cluster_file`
  - workspace: `_load_workspace_persona_file`, `_load_workspace_cluster_file`
- Enforcement behavior:
  - persona declarations found while loading from `clusters/` -> error
  - cluster declarations found while loading from `personas/` -> error
- Exported `CategoryEnforcementError` via `chord/stdlib/__init__.py`.

Validation:
- Extended `tests/unit/test_stdlib_plugin_loader.py` with category mismatch tests for all location refs:
  - stdlib mismatch scenarios
  - plugin mismatch scenario
  - workspace mismatch scenario
- Plugin/workspace/category test module passed (`16` tests after extension).
- Full unit suite passed (`588` tests at completion point).

### 8.13 - Future-Category Reservation
Status: Completed

Goal coverage:
- Reserve top-level categories for future platform expansion:
  - `assemblies/`, `pipes/`, `tools/`, `memory/`, `templates/`
- Prevent plugin category/name hijacking of reserved future features.

Implementation summary:
- Added reserved category policy in `chord/stdlib/loader.py`:
  - `_RESERVED_FUTURE_CATEGORIES` set
  - top-level plugin root check via `_enforce_reserved_plugin_categories(...)`
  - plugin namespace-segment check in `_enforce_plugin_namespace_policy(...)`
- Added dedicated error type:
  - `ReservedCategoryError`
- Exported `ReservedCategoryError` via `chord/stdlib/__init__.py`.

Validation:
- Extended `tests/unit/test_stdlib_plugin_loader.py` with reserved-category tests:
  - plugin top-level reserved category directory is rejected
  - plugin namespace segment using reserved category is rejected
- Plugin/workspace/category/protection test module passed (`18` tests after extension).
- Full unit suite passed (`590` tests at completion point).

### 8.14 - Standard Library Directory Structure Validation
Status: Completed

Goal coverage:
- Validate canonical standard library layout and reject non-canonical structure.

Implementation summary:
- Added structure validation types in `chord/stdlib/loader.py`:
  - `StandardLibraryStructureIssue`
  - `StandardLibraryStructureError`
  - `validate_standard_library_structure(root_path)`
- Integrated structure validation into stdlib load flow:
  - `StandardLibrary.load_all(...)` now validates directory structure before artifact loading.
- Enforced canonical top-level categories:
  - allowed: `personas/`, `clusters/`, `assemblies/`, `pipes/`, `tools/`, `memory/`, `templates/`
- Added explicit rejection rules for known bad structures:
  - `standard_library/personas/clusters/`
  - `standard_library/clusters/core/`
  - unknown top-level directories
- Exported structure validation symbols via `chord/stdlib/__init__.py`.

Validation:
- Added dedicated test module: `tests/unit/test_stdlib_structure_validation.py`.
- New tests cover:
  - reject `personas/clusters`
  - reject `clusters/core`
  - reject unknown top-level category
  - accept canonical layout with reserved categories present
- Structure validation test module passed (`4` tests).
- Full unit suite passed (`594` tests at completion point).

### 8.15 - Declared Identity Enforcement
Status: Completed

Goal coverage:
- Enforce path/declaration identity parity for personas and clusters.
- Support snake_case directory/file identity with PascalCase declaration identity.
- Preserve SemVer directory usage while allowing canonical declared runtime version (`MAJOR.MINOR`).

Implementation summary:
- Added declaration/path mismatch error in `chord/stdlib/loader.py`:
  - `DeclaredIdentityMismatchError`
- Added identity helpers and enforcement:
  - `_snake_to_pascal(...)`
  - `_major_minor_version(...)`
  - `_expected_declared_identity_from_path(...)`
  - `_enforce_declared_identity(...)`
- Applied enforcement to all load paths:
  - stdlib (`_load_persona_file`, `_load_cluster_file`)
  - plugins (`_load_plugin_persona_file`, `_load_plugin_cluster_file`)
  - workspace (`_load_workspace_persona_file`, `_load_workspace_cluster_file`)
- Exported `DeclaredIdentityMismatchError` from `chord/stdlib/__init__.py`.

Validation:
- Extended `tests/unit/test_stdlib_loader.py` with declared identity tests:
  - snake_case path requires matching PascalCase declaration name
  - `1.0.0` directory correctly maps to declaration `@1.0`
  - declared version mismatches are rejected
- Stdlib loader test module passed (`44` tests).
- Full unit suite passed (`597` tests at completion point).

## Session Log (Task 8)

### 2026-03-28 - Task 8 Baseline and Structure Decision
- Created Task 8 history artifact and initial stdlib baseline.
- Established versioned directory model for standard library artifacts.
- Applied amendment: separate top-level `clusters/` and artifact-identity filenames (`<snake_case_name>.chord`).

### 2026-03-28 - Ticket 8.1 Execution
- Implemented first `StandardLibrary` loader with recursive discovery, validation, and registration.
- Added namespace key derivation and duplicate detection.
- Corrected cluster declaration headers from `persona > cognition` to `cluster > cognition` in stdlib cluster files.
- Added loader-focused tests and validated full unit suite.

### 2026-03-28 - Deferred Concern Captured
- Identified grammar/data mismatch: `reasoning_modality` present in cluster files but not accepted by cluster grammar field list.
- Captured as deferred follow-on in:
  - `conversation_history/detected_concerns_todo.md` (DC-1)

### 2026-03-28 - Ticket 8.2 Execution
- Added regression suite ensuring end-to-end pipeline checks per stdlib artifact.
- Added actionable mismatch diagnostics for expected/actual registry keys.
- Confirmed parity between manual pipeline outputs and `StandardLibrary.load_all`.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.3 Execution
- Added dedicated inheritance compatibility resolver and tests for deterministic behavior and version stability.
- Added hardening tests for plugin/namespace restrictions and invalid parent types.
- Verified expected effective fixture output and reproducibility.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.4 Execution
- Added `discover_standard_library(root_path)` as explicit directory discovery API.
- Implemented recursive artifact discovery with structural validation and warning-based malformed handling.
- Added sanity tests confirming:
  - full current tree discovery
  - tuple shape contract
  - malformed directory warnings without crashes
  - missing root warning behavior
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.5 Execution
- Added `resolve_standard_library_namespaces(root_path)` for deterministic namespace key mapping.
- Added `NamespaceCollisionError` with clear path-aware collision diagnostics.
- Added tests for business examples (`core.researcher@1.0`, `specialists.linguist@1.0`) and collision behavior.
- Extended version folder handling to accept both `MAJOR.MINOR` and `MAJOR.MINOR.PATCH` conventions.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.6 Execution
- Added stdlib import graph builder and validator for dependency integrity checks.
- Implemented dependency reference resolution with version constraint support and deterministic target selection.
- Implemented directed cycle detection with explicit cycle diagnostics.
- Added regression tests for unresolved refs, invalid constraints, cycles, and compatibility resolution behavior.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.7 Execution
- Added relative import-path support for stdlib dependency references (`../...@version`) in import graph resolution.
- Integrated relative resolution with existing namespace and version-constraint validation flow.
- Confirmed absolute namespace imports still resolve correctly.
- Added targeted regression tests for both relative and absolute import forms.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.8 Execution
- Added end-to-end stdlib loader integration tests to validate load, registration, effective IR generation, and reproducibility.
- Confirmed the whole standard library loads without errors via `StandardLibrary.load_all(...)`.
- Confirmed effective IR can be built for every loaded persona and cluster.
- Confirmed effective IR output stability by repeated build comparisons per artifact.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.9 Execution
- Added plugin directory loading support (`plugins/`) with explicit load-order requirement after stdlib.
- Implemented protected namespace policy preventing plugins from using reserved stdlib namespaces.
- Implemented shadowing protections preventing plugins from impersonating existing stdlib keys.
- Added dedicated plugin loader tests for success, protected namespace rejection, shadowing rejection, load-order enforcement, and duplicate plugin key behavior.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.10 Execution
- Generalized namespace locking policy to ensure stdlib namespaces are locked for both plugin and workspace sources.
- Added workspace loader integration with the same namespace lock and shadowing rules applied to plugins.
- Added explicit workspace diagnostics for locked namespace usage, shadow attempts, and invalid load order.
- Added regression tests confirming locked namespace enforcement outside stdlib for both plugin and workspace files.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.11 Execution
- Added stricter namespace-collision detection to reject external declarations in any stdlib namespace identity.
- Added explicit stdlib override diagnostics and ensured clear messages for reserved namespaces and stdlib persona override attempts.
- Expanded plugin/workspace protection tests to cover same-name/same-version, same-name/different-version, and same-namespace/different-persona rejection cases.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.12 Execution
- Added strict category enforcement so declarations must match their root category directory (`personas/` vs `clusters/`) for stdlib, plugins, and workspace.
- Added dedicated `CategoryEnforcementError` for misplaced artifact declarations.
- Added regression tests proving misplaced persona-in-clusters and cluster-in-personas cases fail across supported location refs.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.13 Execution
- Added reserved future-category protections for plugin loading (`assemblies`, `pipes`, `tools`, `memory`, `templates`).
- Enforced both top-level and namespace-segment reservation checks to prevent future-feature namespace hijacking.
- Added explicit `ReservedCategoryError` diagnostics and test coverage for reserved-category violations.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.14 Execution
- Added canonical standard library structure validation with typed issue reporting.
- Integrated structure validation into stdlib loading path prior to parsing/IR build.
- Added explicit rejection coverage for `personas/clusters`, `clusters/core`, and unknown top-level categories.
- Added dedicated structure-validation regression tests.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.15 Execution
- Added strict declared identity enforcement to guarantee path/declaration alignment.
- Enforced snake_case to PascalCase identity mapping (e.g. `safety_officer` -> `SafetyOfficer`).
- Enforced version alignment from directory SemVer to declaration major/minor (`1.0.0` -> `1.0`).
- Added regression tests for mismatch rejection and valid canonical mapping acceptance.
- Full unit suite passed post-integration.

### 2026-03-28 - Ticket 8.16 Execution (DC-1 Closure)
- Updated canonical grammar spec in `spec/chord.ebnf` and mirrored changes in `scripts/generate_chord_g4_from_spec.py`.
- Regenerated `chord/grammar/Chord.g4` and parser bindings in `chord/parser/generated/` via `scripts/rebuild_chord_parser.sh`.
- Added cluster grammar support for `reasoning_modality` and aligned cluster field allowlist with currently used stdlib cluster cognition fields.
- Added regression assertion in `tests/unit/test_stdlib_loader.py` proving `Arbiter@1.0` retains `reasoning_modality` in `ClusterIR.cognition`.
- Parser-focused unit suites passed; full unit suite passed (`598` tests).

### 2026-03-28 - Ticket 8.17 Execution (IR/EIR Retention Assurance)
- Added explicit parse -> IR assertions for cluster cognition field retention in `tests/unit/test_stdlib_loader_integration.py`.
- Added explicit effective IR assertions proving retained cluster cognition fields survive into effective field maps.
- Retention assertions cover key cluster cognition fields introduced/affected by grammar alignment:
  - `reasoning_modality`, `cognitive_priorities`, `weighting_preferences`, `temperament`,
    `signature_hierarchy`, `composability`, `inheritance_rules`, `governance_boundaries`, `interaction_rights`.
- Validation:
  - `tests.unit.test_stdlib_loader_integration` + `tests.unit.test_stdlib_regression_suite` passed.
  - full unit suite passed (`600` tests).

## Current Task 8 Status

Completed tickets:
- 8.1 - Standard Library Loader
- 8.2 - Regression Test Suite
- 8.3 - Version and Inheritance Compatibility Tests
- 8.4 - Standard Library Directory Discovery
- 8.5 - Standard Library Namespace Resolution
- 8.6 - Standard Library Import Graph Validation
- 8.7 - Standard Library Relative Path Support
- 8.8 - Standard Library Loader Integration Tests
- 8.9 - Plugin Directory Support
- 8.10 - Namespace Locking for Standard Library
- 8.11 - Namespace Collision Detection
- 8.12 - Standard Library Category Enforcement
- 8.13 - Future-Category Reservation
- 8.14 - Standard Library Directory Structure Validation
- 8.15 - Declared Identity Enforcement
- 8.16 - Cluster Grammar Alignment and Parser Regeneration (DC-1)
- 8.17 - IR/Effective IR Retention Assurance

Open/deferred:
- None.
