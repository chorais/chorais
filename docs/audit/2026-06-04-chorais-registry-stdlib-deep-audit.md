# Chorais Registry + Standard Library Deep Audit

Date: 2026-06-04
Scope: Chorais registry and standard library structure with emphasis on namespace model, stdlib protection, resolver semantics, Chord compiler integration points, and CLI syntax alignment.
Mode: Analysis only (no code changes).

## Executive Summary

The codebase currently has two partially overlapping resolution planes:

1. A strong, typed Chorais runtime registry plane with protection, identity, and precedence machinery.
2. A separate path/JSON-centric cognition CLI plane that does not consume the Chorais resolver model.

This split is the main source of behavioral mismatch. The runtime registry model can represent protected stdlib identities and layered precedence, but cognition CLI currently accepts file paths only and immediately JSON-loads them, which fails for .chord artifacts.

---

## A) Canonical Namespace Model (Current State)

### Runtime registry identity model

- Canonical entry identity is normalized as category:name@version via core identity utilities.
- Missing explicit version defaults to 1.0 at split time.
- Protected core IDs are modeled as canonical identities (for selected providers/memory/personas/clusters/pipes).

Evidence:
- chorais/core_identity.py
- chorais/registry/base_registry.py

### Registry categories and canonicalization

- Runtime hub exposes canonical category aliases (provider/providers, persona/personas, cluster/clusters, etc.) then resolves by exact key in category registry.
- Persona/cluster lookups are exact-key operations; no first-class parse/expand of reference schemes (workspace:, path:, namespace-only shorthand) at hub accessor level.

Evidence:
- chorais/execution/hub.py

### Standard library namespace derivation

- Standard library loader derives namespace from folder segments between collection root and name/version pair.
- Qualified keys follow namespace.Name@version (or Name@version when no namespace).
- Path-declared identity is enforced against declared artifact identity.

Evidence:
- chord/stdlib/loader.py

---

## B) Stdlib Protection and Shadowing Prevention (Current State)

### Protection in base category registry

- Namespace impersonation guard blocks namespace=stdlib registration unless source is trusted stdlib source kinds.
- Protected core overwrite is blocked when an existing entry is protected_core.
- Protected core version gazumping is blocked for same base name with different version.

Evidence:
- chorais/registry/base_registry.py
- chorais/core_identity.py

### Protection in standard library loader (layered model)

- Plugin/workspace loading is explicitly ordered after stdlib.
- Plugin/workspace cannot use protected stdlib namespaces.
- Plugin/workspace cannot shadow existing stdlib persona/cluster keys.
- StandardLibraryOverrideError is raised on attempted stdlib override.
- Expansion namespace locking and reserved category enforcement are present.

Evidence:
- chord/stdlib/loader.py

### Important nuance

There are two protection systems in play:

1. BaseCategoryRegistry protection contracts (runtime registry path).
2. chord.stdlib.loader layering and namespace-lock policies (stdlib ingestion path).

They are directionally aligned, but not yet a single unified resolver contract across all user-facing entry points.

---

## C) Resolver Behavior for References (analyst@1.0, workspace:..., path:...)

### What is currently implemented

- Runtime hub resolves exact names from already-populated registries (get_persona, get_cluster).
- Runtime builder APIs support ingestion flows from stdlib/workspace/plugin manifests and workspace asset manifests.
- Standard library loader resolves namespace keys from filesystem layout and registers them.

Evidence:
- chorais/execution/hub.py
- chorais/execution/discovery.py
- chord/stdlib/loader.py

### What is not currently implemented in cognition CLI

- cognition CLI --persona and --cluster are documented and implemented as JSON file paths.
- CLI loads each persona/cluster argument via JSON parser directly.
- No reference parser for:
  - analyst@1.0
  - core/analyst@1.0.0
  - workspace:foo@0.1
  - path:.../persona.chord

This explains the observed failure when passing a .chord path to cognition CLI.

Evidence:
- cognition/cli/main.py

---

## D) Chord Compiler Path to Effective IR and PersonaDefinition Integration

### Active bootstrap path

- Chord source path:
  - parse_chord_text -> IRBuilder.build_file_ir -> EffectiveIRBuilder.build_scena_effective_ir
  - ScenaAST.from_effective_ir -> validate_scena -> expand_scena -> canonicalise
  - canonical scena -> runtime context -> executable plan -> runtime loop

Evidence:
- chord/bootstrap/chord_to_scena.py
- chord/bootstrap/run_chord.py

### Pipeline-v2 path (parallel compiler path)

- Scena IR v2 lowering and projection into EffectiveScenaIRv2 exist.
- This path validates persona/capability/determinism requirements in projection.

Evidence:
- chord/pipeline_v2/pipeline.py
- chord/pipeline_v2/projection.py

### Integration observation

- Chord compilation and stdlib loading are mature enough to produce canonical and effective artifacts.
- cognition CLI does not delegate persona/cluster resolution through Chord stdlib loader or runtime registry hub, so PersonaDefinition-level references in .chord artifacts are not part of cognition CLI argument resolution today.

---

## E) Recommended Canonical --persona / --cluster Syntax

## Proposed canonical reference grammar

Persona and cluster flags should accept a single reference grammar with explicit schemes and deterministic fallback:

- ref form: name@version
- namespaced form: namespace/name@version
- workspace form: workspace:name@version
- plugin form: plugin:name@version
- stdlib explicit form: stdlib:namespace/name@version
- path form: path:relative/or/absolute/file.chord

### Resolution order (recommended)

1. If scheme is path: load file and compile/ingest according to extension (.chord via Chord path; .json via manifest adapter).
2. If scheme is workspace: resolve from workspace overlay registry.
3. If scheme is plugin: resolve from plugin layer.
4. If scheme is stdlib: resolve from stdlib layer only.
5. If unschemed name@version:
   - runtime hub
   - workspace overlay
   - plugin
   - stdlib
6. Enforce protected_core and namespace impersonation rules at registration/resolution boundaries.

### Canonical examples

- --persona analyst@1.0
- --persona core/analyst@1.0.0
- --persona workspace:team_analyst@0.1
- --persona path:standard_library/personas/core/analyst/1.0.0/analyst.chord
- --cluster arbiter@1.0
- --cluster path:standard_library/clusters/arbiter/1.0.0/arbiter.chord

### Current reality (gap statement)

Today, cognition CLI supports only JSON file-path semantics for --persona and --cluster, and does not implement the canonical resolver grammar above.

Evidence:
- cognition/cli/main.py

---

## Structural Findings Specific to Repository Layout

1. chorais/x10/personas/bundles exists and is used by default cognition CLI persona fallback.
2. chorais/x10/clusters/bundles does not exist in this repository.
3. cognition/registry package does not exist; registry mechanics reside under chorais/registry and chorais/execution.

Evidence:
- cognition/cli/main.py
- workspace directory structure

---

## Risk Register

1. Interface drift risk: user-facing CLI contract implies registry-style selection intent, but implementation is path+JSON-only.
2. Safety drift risk: protection/precedence controls are strongest in runtime registry/stdlib loader and are bypassed by direct JSON adaptation in cognition CLI.
3. Duplication risk: parallel ingestion/resolution paths (stdlib loader, runtime builder manifests, cognition CLI adapters) can diverge in edge semantics.

---

## Recommended Next Integration Moves (No Code in this Audit)

1. Introduce a single reference parser used by cognition CLI and runtime entrypoints.
2. Route cognition CLI persona/cluster resolution through RuntimeRegistryHub (or a thin shared resolver facade) instead of direct _load_json adaptation.
3. Add explicit acceptance tests for all canonical ref forms and precedence/protection outcomes.
4. Define and publish one canonical CLI contract document in docs/ that binds syntax to layer resolution and error taxonomy.

---

## Conclusion

The Chorais registry and stdlib internals already encode robust identity, layering, and protection semantics. The principal gap is not missing enforcement logic, but missing unification of user-facing resolution semantics, especially in cognition CLI. Bridging cognition CLI to the canonical resolver model is the highest-leverage step to align syntax, behavior, and safety guarantees.
