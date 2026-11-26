# D-REAL-CHO-5 — Identity Migration Design (PC-2)

Commission: AUTHORITY-REAL-CHO-02-COMMISSION-01 · programme REGISTRY-ARCHITECTURE · Track B Chorais
Scope: PC-2 Identity Fail-Closed And De-Aliasing
Doctrine anchors: ADR-0151 (Registry Identity Model), ADR-0154 (admission governance, read for context)
Status: design implemented on the uncommitted working tree carrying PC-1 structural reconciliation (not reverted)

---

## 1. Inventory (behaviour-site survey — first section per mandate)

Survey method: full-estate grep across `chorais/` (package), `sutarti/` (import-canonical app), `cognition/`,
`tests/`, `scripts/`, excluding `chorais/archive/` (retired code) and `__pycache__`. Doctrine read: ADR-0151
D-1 (identity = `{namespace, name, version}`, canonical rendering `namespace/name@version`) and D-5 (silent
defaults are conformance observations; PC-2 implements the version part), ADR-0154 admission governance.

### 1.1 Behaviour class A — silent version defaults

| # | Site | Current behaviour | Consumer path |
|---|------|-------------------|---------------|
| S1 | `chorais/core_identity.py::split_name_and_version` | Absent `@` or empty version → silently returns `"1.0"` | All identity construction (canonical ids, identity contracts, base-registry guards) |
| S2 | `chorais/registry/base_registry.py::register/get/get_entry/get_metadata_extensions/get_capabilities` | Variant aliasing (class C below) plus identity built from name via S1 default | Every category registry registration and lookup |
| S3 | `chorais/registry_entry_boundary_adapter.py::_parse_semver` | Absent/invalid version → `SemanticVersion(1,0,0)`; 2-part aliased to 3-part; invalid swallowed | `construct_registry_entry` → every category `_build_entry` |
| S4 | `chorais/providers/registry.py::_build_entry` (L≈265) | Injects literal `"1.0.0"` into boundary payload | Provider registrations with versionless names |
| S5 | `chorais/memory/registry.py::_build_entry` (L≈255) | Injects literal `"1.0.0"` | Memory registrations with versionless names |
| S6 | `chorais/workspace/registry.py::_build_entry` (L≈167) | `metadata.get("version", "1.0.0")` | Workspace asset registrations |
| S7 | `chorais/cluster/registry.py::_build_entry` (L≈191) | Injects literal `"1.0.0"` | Cluster registrations with versionless names |
| S8 | `chorais/persona/registry.py::_build_entry` (L≈190) | Injects literal `"1.0.0"` | Persona registrations with versionless names |
| S9 | `chorais/safety/registry.py::_build_entry` (L≈205) | Injects literal `"1.0.0"` | Safety registrations with versionless names |
| S10 | `chorais/pipes/registry.py::_build_entry` (L≈252) | Injects literal `"1.0.0"` | Pipe registrations (keys usually bare names) |
| S11 | `chorais/pipes/chains/registry.py::_build_entry` (L≈102) | Injects literal `"1.0.0"` | Pipe-chain registrations (keys usually versioned) |
| S12 | `chorais/scena/registry.py::_build_entry` (L≈470–481) | `adapter.version` with `"1.0.0"` fallback | Scena registrations keyed by run_id |
| S13 | `chorais/scena/registry.py::ScenaConfig.version: str = "1.0.0"` (L≈82) | Dataclass silent default | ~41 construction sites (6 production: `scena/ingestion.py` L74/L152, `scena/persistence.py` L614, `execution/golden_regeneration_runner.py` L428, `execution/discovery.py` L3169 (`_coerce_scena_config`), `execution/replay_engine.py` L1061; remainder tests) |
| S14 | `chorais/execution/discovery.py::_coerce_scena_config` (L≈3163) | `candidate.get("version", "1.0.0")` | Plugin scena payload ingestion |
| S15 | `chorais/execution/discovery.py::_ingest_pipe_chain_manifest` (L≈1560/1571/1580/1658) | `raw.get("version") or "1.0"` (four sites) | Pipe-chain manifest ingestion |
| S16 | `chorais/execution/discovery.py::_ingest_pipe_manifest` (L≈1740, 1750) | `raw.get("version", "1.0")` / `raw.get("version", "1.0.0")` | Pipe manifest ingestion |
| S17 | `chorais/execution/discovery.py::_build_pipe_metadata_extensions` (L≈3075) | `str(version or "1.0").strip() or "1.0"` | Pipe metadata/identity construction for manifest + plugin pipes |
| S18 | `chorais/execution/discovery.py::_resolve_plugin_pipe_payload` (L≈765) | Hardcoded `version="1.0"` for plugin pipes (plugin payload has no way to declare a version today) | Plugin pipe entry-point loading |
| S19 | `chorais/cli/runtime_cli.py` L156/L162; `chorais/cli/exec_scena.py` L71/L74 | CLI registers `memory.register("default", …)`, `safety.register("default", …)`, `providers.register_backend("openai-gpt4"/"google"/"provider.integration", …)` — versionless keys | CLI hub construction; lookups resolve by bare key |
| S20 | `chorais/memory/runtime.py::_resolve_memory_backend` (L≈50–66) | Fabricates `{"name": backend, "version": "1.0.0"}` for validation and evaluates compatibility against literal `"1.0.0"` | Memory backend resolution at runtime |
| S21 | `chorais/memory/governance_surface.py::MemoryRegistryProjection.project` (L≈1232/1243) | Falls back to `"1.0.0"` when entry version missing/unreadable | Governance catalogue projection |
| S22 | `chorais/runtime/context_builder.py::_shadow_validate_registry_boundaries` (L≈331) | Fabricates `"1.0.0"` per registry key | Runtime context shadow validation |
| S23 | `chorais/runtime/assembly_executor.py::_build_persona_ir`/`_build_cluster_ir` (L≈444/473) | Versionless `using` refs default to `"1.0"` | Assembly execution |
| S24 | `chorais/cli/cognition_integration.py` L95 `DEFAULT_PERSONA_REFERENCE = "analyst@1.0.0"`; `chorais/cli/cognition_commands.py` L122 `default="analyst@1.0.0"` | 3-part alias of declared stdlib `Analyst@1.0`; resolvable only through version-candidate aliasing (class B) | CLI cognition delegation default actor |
| S25 | `sutarti/engine/registry/hub.py` L142/L144 (`raw.get("registry_version", "0.0.0")`), L383 (`_choose_winner` sort fallback) | Silent `"0.0.0"` in synced-family claim fabrication | Sutarti registry hub resolution |
| S26 | `sutarti/engine/registry/contracts.py::_precedence_rank` (L≈333) | `entry.get("registry_version", "0.0.0")` before `parse_version` | Precedence ranking |
| S27 | `sutarti/engine/registry/registry_projection.py::_project_entry` (L≈201) | Silent `"1.0.0"` when projected entry lacks a version attribute | Sutarti projection of Chorais hub entries |
| S28 | `sutarti/engine/registry/resolver.py::_check_version` (L≈81) | `entry.get("registry_version", "0.0.0")` before `version_is_compatible` | Sutarti resolution version check |
| S29 | `sutarti/engine/registry/loader.py` L110; `sutarti/engine/registry/sync_adapter.py` L176; `sutarti/engine/registry/registry_projection.py` L384/L407 (`claim.get("version", "0.0.0")` in constraints/sort) | Silent `"0.0.0"` sort/constraint fallbacks | Projection ordering and constraint checks |

### 1.2 Behaviour class B — semver aliasing / non-exact version matching

| # | Site | Current behaviour |
|---|------|-------------------|
| B1 | `chorais/registry/base_registry.py::_normalize_semver` (L≈121) | Normalises `1.0` → `1.0.0` (at-rest aliasing helper) |
| B2 | `chorais/registry/base_registry.py::_get_version_variants` (L≈144) + variant registration in `register()` (L≈282) + variant lookups in `get/get_entry/get_metadata_extensions/get_capabilities` (L≈315/343/370/391) | Registering `researcher@1.0` also answers `researcher@1.0.0` and vice versa (bidirectional alias keys in all four maps) |
| B3 | `chorais/registry_entry_boundary_adapter.py::_parse_semver` | 2-part → 3-part aliasing; invalid → `1.0.0` |
| B4 | `cognition/registry/resolve.py::_version_candidates` (L≈41) | Reference resolution expands `1.0.0` → also tries `1.0` (3-part → 2-part alias candidates). This is how CLI default `analyst@1.0.0` resolves stdlib `Analyst@1.0` |
| B5 | `cognition/registry/resolve.py::parse_reference` | Uses S1's defaulting `split_name_and_version`; versionless refs are rejected explicitly here, but the S1 default is on the call path |

**Not aliasing (recorded, unchanged):** chord stdlib directory naming `1.0.0/` vs declared `@1.0`
(`chord/stdlib/loader.py` derives the declared version from chord source; directory name is layout, not
identity); `StandardLibrary._major_minor_version` (layout addressing); compatibility-gate semver parsing
(`SemanticVersionTuple.parse` accepting `1.0` in `chorais/compatibility_gate.py`,
`chorais/execution/canonical_registry_contract.py`, sutarti `version_is_compatible`) — declared
*compatibility policy*, not identity matching; `cognition/registry/resolve.py` Pascal/snake *name*-form
candidates (name addressing, not version aliasing — addressability is an excluded concern).

### 1.3 Behaviour class C — identity construction vs the ADR-0151 triple

Identity today is constructed from `category` + `name` where `name` may or may not carry `@version`; when it
does not, the version is silently defaulted (class A). There is no explicit version parameter anywhere in
`build_identity_contract`/`canonical_entry_identity`; the boundary adapter stores a normalised
`SemanticVersion` object rather than the declared string. Declared versions exist but are stranded in
category-specific metadata (`pipe_contract.version`, `chain_version`, `ScenaConfig.version`) and are not
threaded into the identity seam — for a pipe manifest declaring version `2.0`, the committed identity
contract says `pipes:<name>@1.0` (silent default) while the metadata identity contract says `@2.0`; the
registry's rebuilt contract overwrites the correct one. This is the core defect PC-2 closes.

Key-format facts established by the survey:
- Stdlib personas/clusters keys always carry declared versions (`namespace.Name@version`, from
  `chord/stdlib/loader.py`; chord source declarations are authoritative over `1.0.0/` directory names).
- Pipe/chain manifest keys: pipes bare `name` (version in `pipe_contract.version` metadata); chains
  versioned `name@chain_version`.
- Scena entries are keyed by `run_id` (versionless execution keys) with version carried by `ScenaConfig.version`.
- CLI/runtime manual registrations (S19–S23) use bare keys with no declared version anywhere.

### 1.4 Sites observed but NOT modified (with disposition)

| Site | Disposition |
|------|-------------|
| `sutarti/registry/distributed.py` L181/L219 `"unknown"` defaults | Replication substrate — EXCLUDED concern (replication). Unchanged. |
| `chorais/runtime/orchestration_surface.py` L≈23387 metadata projection `"1.0"` | Informational metadata projection, not identity construction. Unchanged. |
| `chorais/execution/hub.py` L≈2798 and `execution/discovery.py` L≈2830–2926 diagnostic `construct_registry_entry({"name": …, "version": "1.0.0"})` | Explicit literal versions in *diagnostic* entry constructions (validation of entries, not committed identity); the version is supplied, not defaulted-on-absent. Unchanged; recorded. |
| `chorais/execution/discovery.py` L554–565 `gate_payload["version"]` (`getattr(ep, "version", "1.0.0")`) | Security-gate / admission-gate payload for entry-point scanning — trust/admission surface (trust is an excluded concern); not committed identity. Unchanged; recorded. |
| `chorais/execution/discovery.py` L≈2660 etc. `version_contract: {"schema_version": "1.0.0"}` | `version_contract.schema_version` is its own version space (schema contracts), not registry identity. Unchanged. |
| `chorais/runtime/replay_contract.py` `_parse_semver` | Replay schema semver-compatibility policy (REPLAY_SCHEMA_VERSION space). Unchanged. |
| `chorais/execution/compat/provider_registry_shim.py` L306 `{"name": "coerce_runtime_registry_hub", "version": "1.0.0"}` | Shim self-describing diagnostic entry; explicit version. Unchanged. |
| `tool_version` / `replay_metadata_version` / `service.version` / release-manifest / envelope versions | Own version spaces, not registry identity. Unchanged. |
| `_coerce_namespace` unknown → `"workspace"` (boundary adapter L≈442) and `namespace="workspace"` parameter defaults | **Doctrine ambiguity — ROUTED TO AUTHORITY** (§5). Unchanged in this commission. |
| `cognition/registry/resolve.py` Pascal/snake name-form key candidates | Name addressing (excluded concern), not version aliasing. Unchanged. |

---

## 2. Design decisions

### D1. `RegistryEntry.version` becomes the declared version string

`RegistryEntry.version: SemanticVersion` → `RegistryEntry.version: str` (exact declared version, non-empty,
no normalisation). The estate's declared version grammar is exact strings and predominantly 2-part
(`Arbiter@1.0`, `Analyst@1.0`, `pipes:extract@1.0`); forcing 3-part normalisation would contradict the
declared-grammar doctrine reading and break the protected-core catalog. Consequences:

- `chorais/scena/execution_envelope.py` `_compute_registry_hash`/`_entry_hash` render
  `f"{entry.version.major}.{entry.version.minor}.{entry.version.patch}"` → `str(entry.version)`. Scena
  envelope hashes change for entries whose declared version is not 3-part — a golden-regeneration
  implication recorded in D-REAL-CHO-8.
- `sutarti/engine/registry/registry_projection.py::_project_entry` keeps its duck-typed
  `major/minor/patch` branch (test stubs) and gains an exact-string branch for real entries; the silent
  `"1.0.0"` fallback becomes a projection failure (S27).
- `memory/governance_surface.py` string branch already primary; the `SemanticVersion` branch becomes dead
  for real entries and is retained for duck-typed stubs.

### D2. New typed error — `RegistryIdentityVersionError`

Added to `chorais/registry_errors.py` (the module whose `RegistryError` base `core_identity.py` and the
registry seam already belong to; the separate `chorais/execution/registry_errors.py` serves
Governor/Ingress categories and is untouched):

```python
class RegistryIdentityVersionError(RegistryError):
    """Raised when an identity reference does not declare a usable version (fail-closed versioning)."""
```

Raised on: absent `@` in an identity reference where a version is required; empty base name or empty
version in a `name@version` reference; inconsistent double declaration (name-carried version ≠ explicitly
resolved identity version); absent version at `construct_registry_entry` when neither context nor payload
declares one.

### D3. Strict `split_name_and_version`

`chorais/core_identity.py::split_name_and_version` raises `RegistryIdentityVersionError` when the reference
lacks `@`, or the base name or version part is empty. The `"1.0"` default is removed (S1). Consumers
updated: `cognition/registry/resolve.py::parse_reference` now checks `"@" not in target` **before** calling
the split so versionless references keep raising the resolver's own `InvalidReferenceError`; base-registry
guards no longer split names for versions (D6).

### D4. Explicit version in the identity seam (identity contract transition)

- `canonical_entry_identity(*, category, name, version=None)`: version resolves from the explicit
  parameter or the name's `@version` (strict); unresolvable → `RegistryIdentityVersionError`.
- `build_identity_contract(*, category, name, namespace, adapter, metadata_extensions, version=None)`:
  same resolution; the payload gains an explicit `"version"` field (previously implicit only inside
  `canonical_id`); schema string `x13.core.identity.v1` → `x13.core.identity.v2` (verified: no consumers
  of the schema string outside `core_identity.py`). Every committed identity-contract hash changes — this
  is the documented identity contract transition.
- `is_protected_core_entry(*, category, name, version=None)`: returns `False` (does **not** raise) when no
  version is resolvable — required because scena run_ids (versionless execution keys) flow through
  `protection_class_for_entry`. A versionless name can never match the protected-core catalog.
- `protection_class_for_entry(*, category, name, version=None, metadata_extensions=None)`: threads the
  resolved identity version where known.

### D5. Identity-version resolution at registration (`BaseCategoryRegistry.register`)

`register()` (and `ProviderRegistry.register_backend`, a direct alias) gains `identity_version: str | None
= None`, and the base class gains an overridable hook:

```python
def _declared_identity_version(self, *, name, adapter, metadata_extensions) -> str | None:
    return None  # default: version must be declared in the name or via identity_version
```

Resolution order in `register()`:
1. `identity_version` kwarg (explicit declaration by the caller);
2. version carried in `name` (`name@version`, strict split);
3. category hook result (declared version from category-specific declaration content);
4. otherwise → `RegistryIdentityVersionError` (fail closed).

Consistency rule: when the name carries a version AND the kwarg/hook supplies one and they differ →
`RegistryIdentityVersionError` (no aliasing, no silent precedence).

Category hook overrides:
- `ScenaRegistry`: returns `adapter.version` (required non-empty — S13 makes `ScenaConfig.version`
  mandatory); scena run_ids stay versionless keys (see §5 ambiguity A1).
- `PipeRegistry`: returns `metadata_extensions["pipe_contract"]["version"]` when present (declared manifest
  version; `register_pipes_pack_v1` registers versioned names consistent with its `1.0` contract).
- `PipeChainRegistry`: returns `metadata_extensions["chain_version"]` when present.
- `WorkspaceRegistry`: returns the first non-empty of `metadata_extensions["version"]`,
  `metadata_extensions["pipe_contract"]["version"]`, `metadata_extensions["chain_version"]` (workspace
  assets are heterogeneous; the declared-version sources are the asset families' own declarations).

The resolved identity version is threaded into `_build_entry(..., identity_version=…)` (signature change
across all 9 category registries + test mock registries), `build_identity_contract(version=…)`, and the
registration guards.

`ScenaConfig.version` becomes required: the field keeps dataclass field-order compatibility but defaults to
`""` and `__post_init__` raises `ScenaMetadataError` on empty/absent version (a silent default is no longer
possible; the ~41 construction sites must declare a version — updates authorised).

### D6. Guards use stored identity versions

`_enforce_registration_guards` takes the resolved identity version; the protected-core gazump check compares
the incoming identity version against the **stored** `entry.version` of existing entries (base names
compared by tolerant key partition, since keys are storage keys, not identity). This also makes the gazump
check exact-version (no re-split defaulting).

### D7. Boundary adapter strictness

`construct_registry_entry` requires a version: `context.version` or the payload's `version`, non-empty;
otherwise `RegistryIdentityVersionError`. `_parse_semver` and its `SemanticVersion` aliasing are removed
from identity construction (`SemanticVersion` remains defined for backward-compat imports but is no longer
used by `RegistryEntry`). Call sites that fabricate diagnostic-only entries continue to work (they pass
explicit versions); sites S20/S22 are re-pointed at declared versions (below).

### D8. Removal of registry semver aliasing (exact-match lookups)

`_normalize_semver` and `_get_version_variants` are deleted; variant registration in `register()` is
removed; `get`/`get_entry`/`get_metadata_extensions`/`get_capabilities` become exact dict lookups. Versions
are matched EXACTLY — no normalisation, no alias resolution, no variant keys.

### D9. Resolver de-aliasing

`cognition/registry/resolve.py::_version_candidates` is removed: actor references resolve against the
EXACT declared version only (the Pascal/snake *name*-form candidates are retained — name addressing is an
excluded concern). Consequently the CLI default persona reference changes from `analyst@1.0.0` to
`Analyst@1.0` (S24) in both `cognition_integration.py` and `cognition_commands.py`; the old default is no
longer resolvable without aliasing.

### D10. Runtime/CLI fail-closed re-pointing

- S19: CLI registrations declare `identity_version="1.0"` explicitly (keys preserved so lookup paths are
  unchanged; the version is declared, not defaulted).
- S20: `_resolve_memory_backend` resolves the backend through the hub first and uses the **stored**
  `entry.version` for the shadow validation and the compatibility evaluation; an unregistered backend
  fails closed via the existing lookup error. Hub absent → `None` before any fabricated validation.
- S21: governance projection falls back to `"unknown"` only as a *labelled* unknown — no fabricated
  version string enters descriptors; when the entry exists its declared version is used.
- S22 (REVISED during implementation): `_shadow_validate_registry_boundaries` probes keys carrying
  `@` through strict `split_name_and_version`; versionless keys (scena invocation targets) are **skipped**
  (no probe, no fabrication, no hard gate). Rationale: the probe is construct-only — its
  `validate_registry_entry` result is discarded — and the Chord DSL grammar (`Chord.g4 scenaInvocationStmt`)
  cannot express `Name@Version`, so versionless invocation targets are a grammar-level fact (addressability
  is an excluded concern). See ambiguity A4.
- S19a: `register_ollama_production_provider` gained a required `identity_version: str` keyword (fail-closed);
  the CLI transport caller (`chorais/cli/provider_transport.py`) declares `"1.0"`. Previously the provider
  silently registered under the registry's internal default.
- S23: versionless `using` refs in assembly execution raise (`AssemblyReferenceError`-style loud failure
  per the `cluster_executor._parse_persona_ref` estate convention: "expected Name@Version").
- S14/S15/S16/S17: manifest payloads must declare versions — absent versions produce the estate's
  manifest-ingestion error diagnostics (pipes/chains) or `ValueError` (scena coercion, matching the
  existing "Scena payload requires assembly_id" convention).
- S18: plugin pipe payloads must declare an explicit `version`; loader-hardcoded `"1.0"` removed; missing
  version fails the plugin load through the existing X7B98 diagnostic path.

### D11. Sutarti fail-closed alignment

- S25: `_lookup_synced_family_claim` skips raw entries without a non-empty `registry_version` (a versionless
  claim is not a valid candidate); `_choose_winner` sort fallbacks use `""` instead of the phantom `"0.0.0"`.
- S26: `_precedence_rank` passes `str(entry.get("registry_version") or "")` → `parse_version` raises the
  existing typed `E-SUT-REG-VERSION`.
- S28: `_check_version` uses `str(entry.get("registry_version") or "")` → `version_is_compatible` raises
  `E-SUT-REG-VERSION` for absent versions (fail closed with the existing error).
- S27: projection of an entry with no resolvable version routes through the estate's existing
  `_projection_failure` path (strict mode raises `RegistryVerificationError`; delegation mode records and
  excludes) — no fabricated version.
- S29: sort/constraint fallback literals `"0.0.0"` → `""` (validated entries always carry versions;
  `canonicalize_entry` already fails closed at admission).

### D12. Scena envelope version rendering

`scena/execution_envelope.py` renders `entry.version` directly (declared string). Envelope hashes change
wherever the declared version is not `major.minor.patch` — expected golden impact recorded in D-REAL-CHO-8.

### D13. Entry-point discovery fail-closed (generalises A3)

`RegistryExtensionLoader._load_entry_point` now requires a non-empty `ep.version` for **all** discovery
categories (providers, memory, safety, pipes, scenas); versionless entry points fail closed as collected
`RegistryDiscoveryError` load errors (discovery never raises out of `scan`). The declared `ep_version` is
recorded in a new `_entry_point_versions` map (exposed as `entry_point_versions`), threaded into the
provider/memory/safety version maps, used in the security-gate payload, and passed to `construct_and_attach`
— replacing the removed `getattr(ep, "version", "1.0.0") or "1.0.0"` silent fallback and the hardcoded
`"version": "1.0.0"` at the construct site. This supersedes the plugin-pipe-only reading in A3: the whole
entry-point discovery surface is fail-closed, so A3's remaining question is only whether pack-level
implied versions should exist as declared defaults (doctrine determination for authority).

### D14. Ensemble/workspace bundle version propagation

- Provider bundles: `ProviderMetadata.version` is schema-validated non-empty; the ensemble loader passes it
  as `identity_version` for both the provider registration and the `provider_bundle:<id>` workspace entry.
- Scena library templates/macros: these sub-assets carry no version of their own; the loader records the
  enclosing library's schema-validated declared `version` (`template_identity_version`/
  `macro_identity_version` accessors) and the loader propagates it to the `scena_template:<id>` /
  `scena_macro:<id>` workspace entries. This is propagation of a declared version, not a fabricated default.
- Workspace manifests (`chorais.workspace.json`): `with_workspace_assets` reads each asset's declared
  `version` field and passes it as `identity_version`; absent versions reach the workspace registry
  unversioned and fail closed at registration (workspace pipe manifests surface as X7B93 diagnostics).
- Pipe-chain manifests registering workspace-category pipes pass the manifest item's declared version;
  absent versions fail closed through the same registration error → X7B93 path.

### D15. Core hash spec generator alignment (identity-contract tooling)

`scripts/regenerate_core_hashes.py` wrote `sha256 = canonical_hash(identity)` while every enforcement
surface (the wrapper `scripts/generate_core_artefact_hashes.py`, `tests/fastlane/test_x13_core_fastlane.py`
tamper-detection, `tests/fastlane/test_x13_3_pipes_fastlane.py` spec-drift) uses
`compute_identity_hash` (= sha256 of `serialize_identity`). The committed spec was always a
`compute_identity_hash` artifact — the HEAD spec's declared hashes match `compute_identity_hash`, not
`canonical_hash`, so the generator's write path was a pre-existing latent inconsistency (its own
`_validate_spec` could never have passed against the committed spec). Fixed by aligning the generator's
write and validation to `compute_identity_hash`. After regeneration the spec file is byte-identical to the
committed HEAD spec (identity payloads unchanged; `generated_at` preserved), so no spec content change is
required — only the tooling. Recorded as the identity-contract hash-function alignment under mandate item 5.

---

## 3. Fail-closed error mapping

| Condition | Error |
|-----------|-------|
| Identity reference without `@` where a version is required | `RegistryIdentityVersionError` (new) |
| Empty base or empty version in `name@version` | `RegistryIdentityVersionError` (new) |
| Registration with no resolvable identity version (name, kwarg, hook) | `RegistryIdentityVersionError` (new) |
| Name-carried version ≠ explicitly declared identity version | `RegistryIdentityVersionError` (new) |
| `construct_registry_entry` with no context/payload version | `RegistryIdentityVersionError` (new) |
| ScenaConfig constructed without version | `ScenaMetadataError` (existing, via `__post_init__`) |
| Scena payload without version (plugin/discovery coercion) | `ValueError` (existing convention, "Scena payload requires version") |
| Pipe/chain manifest item without version | existing manifest-ingestion error diagnostic (X7B9x path) |
| Plugin pipe payload without version | existing plugin load-failure path (X7B98) |
| Versionless `using` ref in assembly execution | loud error per `cluster_executor` "expected Name@Version" convention |
| Sutarti entry without `registry_version` at precedence/resolution/projection | existing typed `E-SUT-REG-VERSION` / `RegistryVerificationError` paths |
| Actor reference with undeclared version | existing `InvalidReferenceError` (parse_reference) |

---

## 4. Compatibility posture (summary; full detail in D-REAL-CHO-7)

Meaning-changing by mandate. Previously-succeeding inputs that now fail: versionless registrations without
a hook-resolvable declared version; variant lookups (`x@1.0` ↔ `x@1.0.0` cross-matching); `analyst@1.0.0`
CLI default; versionless `using` refs; manifests/payloads without versions; scena configs without versions;
sutarti entries lacking `registry_version` at precedence/resolution. Stored identity contracts change shape
(`version` field added, schema v2) — every identity hash changes. Rendered identity strings
(`category:name@version`) are unchanged (ADR-0151 rendering alignment is a separate recorded conformance
observation, not authorised here).

---

## 5. Doctrine ambiguities — ROUTED TO AUTHORITY

**A1 — Scena run_id versioning.** Scena entries are keyed by `run_id` (versionless execution keys,
ADR-0058 §1). PC-2 keeps run_ids versionless and takes the identity version from the now-required
`ScenaConfig.version`; identity contracts for scena entries are therefore `scenas:<run_id>@<declared
version>`. The question of whether run_ids themselves should become versioned identity keys (implicating
replay/promotion/warm-cold-store keying) is **routed to authority**: it touches the ADR-0058 key doctrine
and rippled storage contracts; PC-2 implements the conservative reading (version from the declared config,
key unchanged).

**A2 — Absent namespace behaviour.** `_coerce_namespace` maps unknown namespace values to `"workspace"`,
and `register(namespace="workspace")` is a parameter default. ADR-0151 D-5 records the namespace silent
default as a conformance observation alongside the version default. PC-2's mandate covers the version part
only; changing namespace defaulting would cascade through boundary admission, precedence layers, and the
stdlib loader within one commission and is not unambiguously authorised. Namespace defaulting is left
unchanged and **routed to authority** for the successor commission.

**A3 — Plugin pipe version declaration surface.** Plugin pipe payloads previously had no way to declare a
version (loader hardcoded `1.0`). PC-2 requires the payload to declare one and fails the load otherwise
(D10). During implementation this was generalised: the **entire entry-point discovery surface** now fails
closed on absent versions for all categories (D13), implemented locally under the conservative reading.
What remains routed to authority is only the doctrine question: whether packs/entry points should carry an
implied pack-level version as a *declared* default (recorded per-pack) rather than requiring per-entry-point
declaration.

**A4 — Versionless scena invocation targets vs the fail-closed identity probe.**
`context_builder._shadow_validate_registry_boundaries` probes that registry boundaries can be constructed
for keys referenced by a scena invocation. Scena invocation targets are plain names in the Chord DSL: the
grammar (`Chord.g4`, `scenaInvocationStmt`) cannot express `Name@Version`, so invocation keys are inherently
versionless — and addressability is an EXCLUDED concern for this commission. The original S22 reading
(hard-fail versionless keys) would have blocked every scena invocation boundary probe, contradicting the
grammar and the exclusion. Additionally the probe is construct-only — its `validate_registry_entry` result
is discarded — so there is no version-sensitive enforcement to fail closed. Implemented local reading: keys
carrying `@` are probed via strict `split_name_and_version`; versionless keys are skipped (no probe, no
fabrication, no gate). ROUTED TO AUTHORITY: whether invocation targets should become versioned identity
references (a grammar + addressability change) or whether the boundary probe should gain a
version-resolved target lookup once addressability doctrine lands.

---

## 6. Design details within the mandate (not ambiguities)

- Exact-string declared versions (2-part `1.0` remains valid where declared) — the estate grammar, not
  3-part normalisation.
- Removal of alias expansion in the resolver while retaining name-form candidates.
- Re-use of existing error classes/conventions wherever present (ScenaMetadataError, manifest diagnostics,
  E-SUT-REG-VERSION, InvalidReferenceError, "expected Name@Version" convention).
- Identity hash instability (payload gains `version`, schema v2) — direct consequence of making the version
  an explicit identity component; documented as the identity contract transition.
- Recorded follow-up observation (NOT changed under PC-2): `chord/stdlib/loader.py::_build_entry` still
  fabricates `{"version": "1.0.0"}` for stdlib entries (~L736, plus similar literals at ~L1231/L1276/L1337
  and `payload.get("version", "1.0.0")` at ~L1436). This is outside the inventoried S-site inventory, has no
  failing test, and altering it would change stdlib identity keys beyond the inventoried scope. `construct_registry_entry`
  accepts the declared payload version without cross-checking a name-carried `@version`, so the mismatch is
  latent rather than test-visible. Flagged for a successor commission / authority disposition (mandate item 1
  residue in the chord stdlib surface).
