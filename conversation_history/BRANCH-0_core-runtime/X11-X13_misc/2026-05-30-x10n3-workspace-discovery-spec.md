# X.10.N-3 Workspace Discovery Specification

Date: 2026-05-30
Ticket: X.10.N-3 Workspace Discovery and Multi-Location Alignment

## 1. Final Workspace Model

The workspace model is represented by a deterministic manifest file discovered at either:
- chorais.workspace.json
- .chorais/workspace.json

Supported workspace asset sections:
- personas (persona_id)
- providers (provider_id)
- pipes (name)
- scena_templates (template_id)
- assemblies (assembly_id)

Loader surface:
- ensemble/workspace/loader.py

Deterministic guarantees:
- manifest paths are sorted
- asset IDs are normalized and sorted
- duplicate IDs across discovered manifests are rejected

## 2. Unified Discovery Order

The aligned ingestion order is:
1. static/manual runtime registrations
2. stdlib manifests
3. plugin bundles via ensemble loaders
4. workspace assets and overlays
5. runtime entry-point discovery (optional discover call)
6. runtime hub build materialization

Builder APIs used for alignment:
- with_ensemble_ecosystem_loaders(...)
- with_plugin_bundles(...)
- with_workspace_assets(...)
- with_workspace_overlays(...)

## 3. Precedence Layering

No governance/precedence engine behavior was modified.

New metadata entries introduced in builder:
- precedence_metadata["ensemble_loader"] -> workspace_overlay layer
- precedence_metadata["workspace_assets"] -> workspace_overlay layer

Overlay semantics:
- workspace assets are ingested as workspace registry entries
- workspace pipes can materialize into runtime pipe registry when module/factory are resolvable
- workspace providers may provide capability metadata and optionally adapters

## 4. Governance Boundary Preservation

X.10.N-3 did not modify:
- chorais/runtime/*
- governance, precedence, provenance, security, compatibility, lifecycle contract logic
- execution hub logic

All aligned assets still pass through runtime registry boundaries and hub materialization path via discovery builder and workspace registry envelopes.

## 5. Loader to Hub Flow

Flow summary:
1. Ensemble loaders parse plugin and workspace metadata.
2. Discovery builder ingests payloads through with_ensemble_ecosystem_loaders and with_workspace_assets.
3. Workspace entries are registered through WorkspaceRegistry with category metadata.
4. Builder build() materializes eligible workspace categories into runtime registries:
   - pipes
   - personas
   - clusters
   - providers (runtime-capable adapters only)
5. Hub exposes resulting categories and workspace registry snapshot/listing views.

## 6. LSP Integration

LSP snapshot source:
- ensemble/lsp/hub_snapshot.py

Workspace-aware changes:
- snapshot now carries workspace_personas/providers/pipes/templates/assemblies
- workspace symbols now include:
  - workspace-provider:<id>
  - workspace-persona:<id>
  - workspace-pipe:<name>
  - workspace-template:<id>
  - workspace-assembly:<id>
- completions merge workspace persona/provider/template IDs with ecosystem IDs

## 7. CLI Integration

Core CLI (chorais/cli/main.py) adds:
- workspace-list
- workspace-validate
- workspace-overlays

Ecosystem CLI (ensemble/cli/main.py) adds:
- workspace --workspace-root <path> [--onboard]

Purpose:
- inspect workspace manifests
- validate workspace assets
- inspect runtime overlay visibility from hub workspace registry snapshot

## 8. Plugin/Workspace/Ensemble Alignment

Alignment model:
- Ensemble loaders provide permissive metadata loading for plugin/workspace surfaces.
- Discovery builder unifies ingestion into runtime-bound registries.
- Workspace registry acts as cross-layer envelope for workspace and metadata-only assets.
- Runtime hub remains authoritative for access and enforcement behavior.

## 9. X.11 Preparation Notes

X.10.N-3 completion establishes:
- stable workspace manifest contract
- deterministic multi-location ingestion
- builder APIs for explicit layer composition
- workspace-aware LSP and CLI surfaces
- test coverage for loader, LSP, CLI, and discovery alignment
