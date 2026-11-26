# D-REAL-CHO-9 — Identity Exceptions Disposition Package (PC-2 Follow-On)

Commission: AUTHORITY-REAL-CHO-02-COMMISSION-01 · Authority determination: AD-REAL-CHO-02-SUBMISSION-01 §9 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais

Status: ANALYSIS-ONLY SUBMISSION — awaiting Identity Exceptions Disposition Review. This document proposes dispositions with full analysis; it decides nothing. No code, test, fixture, or golden was changed in producing it.

---

## 1. Mandate and Method

### 1.1 Mandate

AD-REAL-CHO-02-SUBMISSION-01 §9 directs a limited follow-on disposition package covering exactly three identity-surface exceptions that remained OPEN after PC-2 (Identity Fail-Closed And De-Aliasing) was conditionally accepted:

1. **A2 — Workspace Namespace Default**: an implicit `"workspace"` namespace assignment where namespace is absent, instead of failing closed.
2. **A3 — Pack-Level Implied Versions**: the entry-point version declaration surface and the question of pack/bundle-level version implication for members.
3. **Stdlib Loader Version Fabrication**: fabrication of version literals during chord stdlib loading (previously located around `chord/stdlib/loader.py`; sibling loaders to be checked).

For each item, this package inventories every site, describes current behaviour and blast radius, and analyses three candidate dispositions: **REMOVED**, **EXPLICITLY CODIFIED**, **RECLASSIFIED OUTSIDE CANONICAL IDENTITY** — concluding with executor recommendations framed as advice to the Authority.

### 1.2 Method

- Read-only code inspection (`read_file`, `grep`, `sed`) against the uncommitted working tree carrying the accepted PC-1/PC-2 work (working tree untouched; no behaviour, test, or golden modification; nothing committed).
- Every cited site was verified by reading the code at the cited lines. Line numbers are current as of the working tree at time of writing; PC-2 removed 29 version-default sites (S1–S29) and 5 semver-aliasing sites (B1–B5), so line numbers reflect the post-PC-2 state.
- Blast radius measured by scripted census (Python, read-only) of `.register(` call sites in the live trees (`chorais/`, `sutarti/`, `cognition/`, `ensemble/`, `chord/`, excluding `archive/`) and in `tests/`.
- Doctrine read against `docs/adr/ADR-0151-registry-identity-model.md` (D-1, D-3, D-8 cited below).

### 1.3 Doctrine baseline (ADR-0151)

- **D-1 (Identity Definition)**: "Registry identity comprises exactly the declared tuple `{namespace, name, version}`, rendered canonically as `namespace/name@version`". "Version is part of identity: a new version is a new identity." The reference implementation's rendering (`category:name@version`, namespace carried in the identity-contract payload) is a recorded **conformance observation**, not an amendment. Namespace is therefore a *declared* component of the canonical triple, equal in standing to name and version.
- **D-3 (Declared-Tuple Stability)**: "Identity is bound to the declaration, not to its surroundings. An event preserves identity if and only if it leaves the declared tuple intact." Namespace change is identity-constituting. Any mechanism that *derives* a tuple component from surroundings rather than a declaration is in tension with D-3 unless the derivation is itself part of the declared surface.
- **D-8 (Semantic Conformance)**: conformance is evaluated on identity semantics (same tuple, same stability, same lineage, same failure semantics), not encoding. This matters for A3: a pack-level version carrier conforms if it produces equivalent identity semantics, regardless of how the version is physically declared.

Where an option below requires the Authority to rule on what counts as "declared" under D-1/D-3, that is flagged explicitly as **doctrine judgement**; the remainder is **implementation choice**.

---

## 2. A2 — Workspace Namespace Default

### 2.1 Site inventory (verified)

Absence of namespace is implicitly assigned `"workspace"` at 20 sites in the live trees:

**Registration-surface keyword defaults (17 sites)** — each is a `namespace: str = "workspace"` parameter default on a registry registration method; a caller omitting `namespace` gets `"workspace"` silently:

| # | Site | Surface |
|---|---|---|
| A2-1 | `chorais/registry/base_registry.py:152` | `BaseCategoryRegistry.register` (shared base for all category registries) |
| A2-2 | `chorais/cluster/registry.py:101` | `ClusterRegistry.register` |
| A2-3 | `chorais/persona/registry.py:102` | `PersonaRegistry.register` |
| A2-4 | `chorais/memory/registry.py:74` | `MemoryRegistry.register` |
| A2-5 | `chorais/memory/registry.py:98` | `MemoryRegistry.register_ephemeral_backend` |
| A2-6 | `chorais/memory/registry.py:121` | `MemoryRegistry.register_durable_backend` |
| A2-7 | `chorais/memory/registry.py:144` | `MemoryRegistry.register_vector_backend` |
| A2-8 | `chorais/pipes/registry.py:76` | `PipeRegistry.register` |
| A2-9 | `chorais/pipes/registry.py:156` | `PipeRegistry.register_pipes_pack_v1` |
| A2-10 | `chorais/pipes/chains/registry.py:44` | `PipeChainRegistry.register` |
| A2-11 | `chorais/providers/registry.py:86` | `ProviderRegistry.register` |
| A2-12 | `chorais/providers/registry.py:112` | `ProviderRegistry.register_backend` |
| A2-13 | `chorais/providers/registry.py:137` | `ProviderRegistry.register_llm_backend` |
| A2-14 | `chorais/providers/registry.py:162` | `ProviderRegistry.register_embeddings_backend` |
| A2-15 | `chorais/safety/registry.py:65` | `SafetyRegistry.register` |
| A2-16 | `chorais/safety/registry.py:88` | `SafetyRegistry.register_backend` |
| A2-17 | `chorais/workspace/registry.py:79` | `WorkspaceRegistry.register` |

**Entry-construction / context defaults (2 sites):**

| # | Site | Behaviour |
|---|---|---|
| A2-18 | `chorais/registry_entry_boundary_adapter.py:82` | `BoundaryContext.namespace` dataclass field defaults to `"workspace"`; every boundary context constructed without a namespace silently carries workspace scope into entry construction, diagnostics, and provenance attachment |
| A2-19 | `chorais/registry_entry_boundary_adapter.py:456-465` | `_coerce_namespace` maps a **closed vocabulary** (`stdlib`/`plugins`/`workspace`/`scena`, with aliases) and its final line `return "workspace"` (L465) silently assigns workspace to any *absent or unrecognized* value. `construct_registry_entry` (`:109-119`) routes namespace through this coercion — an unrecognised namespace string is silently re-scoped to `workspace`, not rejected |

**Inference fallback (1 site):**

| # | Site | Behaviour |
|---|---|---|
| A2-20 | `chord/stdlib/loader.py:1586-1605` | `StdlibRegistry._infer_namespace`: resolves namespace from hint or source path (`standard_library`→`stdlib`, `plugins`, `scena`); if neither resolves, returns `"workspace"` (L1605) — provenance path failure silently yields workspace scope |

**Observations (not counted in the inventory):**

- `StdlibRegistry.register` (`chord/stdlib/loader.py:705`) defaults to `"stdlib"` — a category-scoped default that is arguably already codified behaviour for the stdlib surface (it never assigns workspace).
- By contrast, several surfaces already declare namespace **explicitly** and would be unaffected: `RuntimeRegistryHubBuilder.with_workspace_entry` (`chorais/execution/discovery.py:1159-1169`), the hub-construction boundary contexts (`discovery.py:2948-3047`, `chorais/execution/hub.py:2802-2808`), and the entry-point loader (`namespace="plugins"`, `discovery.py:666`). The open question is strictly the *implicit* default sites.

### 2.2 Current behaviour

PC-2 made the **version** component fail closed (`resolve_identity_version`, `chorais/core_identity.py:92-124`; `construct_registry_entry` raises `RegistryIdentityVersionError` on absent version, `registry_entry_boundary_adapter.py:111-118`; base `register` documents "There is no silent default", `base_registry.py:163-166`). The **namespace** component did not receive the same treatment: it is silently defaulted at the 20 sites above. The asymmetry is deliberate scope-deferral by the PC-2 review (A1/A4 were reclassified out; A2/A3 and stdlib fabrication were kept in scope), not an oversight.

Note the identity consequence: the identity contract (`build_identity_contract`, `core_identity.py:186-205`) embeds `namespace` in the payload and hash. Two registrations of the same `name@version` with and without an explicit namespace produce the same identity (both workspace) — the implicit assignment is currently *value-equivalent* to an explicit workspace declaration, so no hash divergence arises today. The concern is not incorrect identity values but **undeclared** identity: the tuple is completed by the callee, not the declarer.

### 2.3 Consumers / blast radius

- **Production call sites** (census, live trees, excluding `archive/`): 61 `.register(` call sites; **20 pass `namespace=` explicitly, 41 rely on the default**. Representative relying sites: `chorais/cli/runtime_cli.py:158-164` (CLI runtime hub registers memory/persona/safety backends with no namespace — these are genuinely workspace-local assets), `chorais/cli/exec_scena.py:74`, `chorais/scena/persistence.py:584`, `chorais/cluster/registry.py:275`.
- **Tests**: 352 `.register(` call sites in `tests/`; **only 5 pass `namespace=`** — ~347 rely on the default. Directly affected suites/files include `tests/unit/test_registry_entry_boundary_adapter_x71.py`, `tests/unit/test_registry_provenance_attachment_x72.py`, `tests/admission/test_admission_gate.py`, `tests/golden/x69_asset_generators.py`, `tests/golden/governance/test_x71_boundary_adapter_diagnostics_golden.py`, `tests/test_hitl_2_batch_c_registry.py`, `tests/full_pipeline/fixtures/registry.py`.
- **Frozen hashes**: `tests/fixtures/mvp/lockdown_manifest.json` (re-frozen during PC-2) covers modified files; any code change to the registries re-triggers the XM8 lockdown re-freeze procedure (PC-2 precedent: 29 hashes re-frozen).
- **Goldens**: X71 boundary-diagnostics goldens and X710 contract-wiring snapshots exercise `BoundaryContext` defaults and `_coerce_namespace`; changing default/fallback behaviour changes diagnostic payloads.

### 2.4 Option analysis

#### Option 1 — REMOVED (absent namespace fails closed)

*Implementation*: `namespace` becomes a required keyword argument at all 17 registration sites (or required at the `BaseCategoryRegistry.register` base with the 16 subclass signatures thinned accordingly); `BoundaryContext.namespace` becomes required; `_coerce_namespace` raises on absent/unrecognized input instead of the L465 fallback; `_infer_namespace` returns a loud failure when neither hint nor path resolves. `construct_registry_entry` then fails closed on namespace exactly as it already does on version.

*Scope estimate*: ~13-14 production files (10 registry files, `registry_entry_boundary_adapter.py`, `chord/stdlib/loader.py`, plus any builder callsites that must now pass namespace). Test delta: **dominant cost** — ~347 test call sites need explicit `namespace=` (or a shared fixture helper), plus new fail-closed tests. Golden impact: X71/X710 diagnostic snapshots where namespace was previously defaulted; XM8 lockdown re-freeze. Compatibility: **breaking** for any out-of-tree registration call site that omits `namespace` (SDK surfaces); in-tree call sites (41) all updatable.

*Doctrine alignment*: strongest reading of D-1/D-3 — the full tuple is declared, nothing inferred from surroundings. Symmetric with the PC-2 version posture. **No doctrine judgement required** beyond ratifying consistency; this is implementation choice.

#### Option 2 — EXPLICITLY CODIFIED (declared default)

*Implementation*: a single named constant (e.g. `DEFAULT_REGISTRATION_NAMESPACE = "workspace"` in `chorais/registry/base_registry.py` or a shared constants module) referenced by all 17 registration sites and the `BoundaryContext` field; documented semantics ("absent namespace declares workspace scope — the local, mutable, runtime-registry scope; see ADR-0151 identity model §D-1"); docstrings updated to say the default is deliberate. The `_coerce_namespace` **unrecognized-value fallback** would ideally be separated from the absent-value case (absent → named default; unrecognized → loud error), which can be done under this option without full REMOVED cost.

*Scope estimate*: 2-4 production files (constant + import updates); test delta: small (a test documenting the codified default; optionally splitting `_coerce_namespace` behaviour with a few new cases); golden impact: none expected unless the `_coerce_namespace` unrecognized→error split is included (then X71 diagnostic goldens change).

*Doctrine alignment*: **requires Authority doctrine judgement**. D-1 requires namespace to be part of the *declared* tuple; a documented default is declaration-by-surface-contract (the registration surface's contract declares that absence means workspace) rather than declaration-by-caller. D-3 says identity is bound to the declaration "not to its surroundings" — a ratified default is a declaration, not an inference, but whether surface-contract defaults satisfy D-1's "declared tuple" is a reading the Authority must ratify. Compare D-5 (issuance posture), where the ADR accepted posture rules without requiring every issuance to be hand-declared.

#### Option 3 — RECLASSIFIED OUTSIDE CANONICAL IDENTITY

*Argument*: canonical identity concerns the *content and stability of the tuple*, not the mechanism by which a registration call acquires its namespace argument. Namespace assignment at registration is a **scoping/provenance** concern: the namespace vocabulary is a closed governance set (`INV-4`, `chorais/execution/canonical_registry_contract.py:431-435`: namespace ∈ {stdlib, plugins, workspace, scena}), and routing entries into that vocabulary is what the workspace-scoping/loader machinery does. Precedent: A1 and A4 were reclassified out of identity by the PC-2 review on exactly this style of boundary argument.

*Implementation*: none to identity code; a concern-register entry routing namespace-assignment defaults to the workspace/scoping concern boundary, with a pointer to this inventory.

*Doctrine alignment*: **requires Authority doctrine judgement** — the same judgement as for A1/A4: is "where the namespace value comes from" inside or outside the canonical-identity boundary? Genuinely arguable: the counterargument is that namespace is one of the three declared tuple components, so its assignment is identity-constituting (D-3: namespace change is identity-constituting), which distinguishes it from A1/A4. The strongest reclassification case attaches only to A2-18/A2-20 (boundary-context defaults and path inference — diagnostics/provenance machinery), not to the registration kwarg defaults.

### 2.5 Executor recommendation (awaiting Authority review)

**EXPLICITLY CODIFIED, with a scoped hardening rider.** Rationale:

1. The registration-surface default is semantically correct for its actual consumers: the 41 relying production call sites register *workspace-local runtime assets* (CLI backends, runtime registrations) — workspace is the right scope, and the identity values produced today are already what explicit declaration would produce. REMOVED would purchase doctrinal symmetry at the cost of a ~350-site test migration and a breaking SDK change, with zero identity-value change.
2. The residual genuine risk is narrow and identifiable: `_coerce_namespace`'s **unrecognized-value** fallback (`registry_entry_boundary_adapter.py:465`) silently re-scopes a misspelled or foreign namespace to workspace, and `_infer_namespace`'s path-failure fallback (`chord/stdlib/loader.py:1605`) silently re-scopes unresolvable provenance. Those two sub-sites are where an implicit assignment can *change identity semantics*, and I recommend the Authority require fail-closed (or loud-diagnostic) treatment specifically there — this rider is cheap, does not break the 41 in-tree callers, and aligns those two sites with the PC-2 posture.
3. CODIFIED requires the Authority to ratify declaration-by-surface-contract under D-1/D-3 — flagged as doctrine judgement; RECLASSIFIED is defensible but weaker, because namespace is tuple-constituting (unlike A1/A4).

Where the evidence is equivocal: CODIFIED vs RECLASSIFIED for the pure kwarg-default sites (A2-1..17) is a genuine doctrine-boundary judgement call, and I present both neutrally. REMOVED-for-everything is not equivocal — its blast radius is established fact — but the Authority may still prefer it for symmetry with the version posture; if so, expect a dedicated tranche-sized effort (see §5).

---

## 3. A3 — Pack-Level Implied Versions (Entry-Point Version Declaration Surface)

### 3.1 Site inventory (verified)

**The entry-point version declaration surface (post-PC-2 state):**

| # | Site | Behaviour |
|---|---|---|
| A3-1 | `chorais/execution/discovery.py:553-565` | `RegistryExtensionLoader._load_entry_point` (providers, memory, safety, pipes, scenas): reads `getattr(ep, "version", "")`; **absent version fails closed** with `RegistryIdentityVersionError`, collected as a load error ("PC-2 fail-closed versioning (ADR-0151)"). The declared version is recorded in `entry_point_versions` (`:481-484`, docstring "Declared identity versions keyed by entry point name (ADR-0151)") and threaded into the constructed entry payload (`:662`) |
| A3-2 | `chorais/execution/discovery.py:936` | `RegistryCategoryLoader.scan_entry_points` (the `*.registry_providers` group): constructs every discovered registry-provider entry with **`payload={"name": ep.name, "version": "1.0.0", ...}`** — a fabricated, pack-implied version. No `ep.version` read, no fail-closed check. This is the remaining pack-level implied-version site on the entry-point surface |

**Carrier gap (verified, load-bearing for the analysis):**

- `importlib.metadata.EntryPoint` objects carry **no** `version` attribute; `getattr(ep, "version", "")` therefore yields `""` for any real distribution's entry point, and A3-1's fail-closed path rejects it. In-tree, **no `chorus.*` entry-point groups are declared at all** (`pyproject.toml` declares only console scripts; no `[options.entry_points]`/equivalent section exists). Every in-repo exercise of this surface uses mocks that set `ep.version` manually (`tests/unit/test_registry_autodiscovery.py:77-87`, `tests/unit/test_loader_discovery_security_gate_authoritative_x841.py:153-163`).
- Consequence: the declaration surface *exists* (A3-1) but the **physical carrier for a member's own declared version is undefined** — no in-tree format by which a real pack member could declare one. This is precisely the open question the review kept in scope: today, the only way the surface yields a version is (a) a mock, or (b) fabrication (A3-2).

**Pack/bundle surfaces where a pack level implies (or propagates) member versions:**

| # | Site | Behaviour |
|---|---|---|
| A3-3 | `chorais/pipes/registry.py:154-186` (`register_pipes_pack_v1`) | X.13.3 Pipes Pack v1: the pack method implies `@1.0` for every member (`registry_name = f"{canonical_name}@1.0"`, ~L163) and `"version": "1.0"` inside `_pack_v1_metadata` (~L199). Members are built-in canonical entries; the version is a pack constant, not a per-member declaration site |
| A3-4 | `chorais/pipes/chains/registry.py:215-257` (`register_chains_pack_v1`) | X.13.4 Chains Pack v1: members hard-coded `@1.0` (`linear_chain@1.0`, `conditional_chain@1.0`, `branching_chain@1.0`), including referenced pipe versions inside chain metadata (`"sanitize@1.0"`, `"extract@1.0"`, `"transform@1.0"`); gazumping guard at `:71` states "only @1.0 is supported" |
| A3-5 | `ensemble/scena_library/loader.py:36-39, 75, 83` | Scena library bundles: "Templates/macros carry no version of their own; identity versioning (ADR-0151) propagates the enclosing library's declared version" — each template/macro's identity version is taken from the bundle's `library.json` `metadata.version`. **Already documented as deliberate** (the comment cites ADR-0151), with loud failure on unknown ids (`:113-123`) |
| A3-6 | `chord/stdlib/loader.py:2344-2384` | Stdlib directory-layout "pack": the version **directory** (`<name>/<version_dir>/`) declares major.minor; `_major_minor_version` truncates a semver dir to major.minor and `DeclaredIdentityMismatchError` (L2365-2384) fails closed when the file's declared version does not match the path. This is declared-and-verified, not implied — listed because it is the path-level version surface the review asked to be located |
| A3-7 | `cognition/registry/resolve.py:203, 213` | Path-reference resolution derives the version from the directory name (`StandardLibrary._major_minor_version(resolved.parent.name)`) — path-level version reading consistent with A3-6; fails closed elsewhere (`:66-73` "Fail-closed identity versioning (ADR-0151): actor references must declare their version exactly") |

**Adjacent fail-closed confirmations (no implied versions):** pipe manifests require declared versions (X7B93 path, `discovery.py:1809-1852`); pipe-chain manifest items require declared versions (X7B97, `discovery.py:1542-1558`); plugin pipe payloads require explicit versions (`discovery.py:781-791`); the sutarti engine-registry projection routes undeclared versions to the projection-failure path (`sutarti/engine/registry/registry_projection.py:201-209`).

### 3.2 Current behaviour

Post-PC-2, the five *manifest/payload* version surfaces fail closed and the entry-point adapter surface (A3-1) fails closed on absent `ep.version`. What remains open is structural:

1. **No member-level version carrier exists for entry points** — a real pack member cannot declare its own version in any defined format, so the only functioning paths are mock-carried versions or the fabricated `"1.0.0"` at A3-2.
2. **Built-in packs (A3-3, A3-4) imply member versions by pack constant** — though note each pack member's registration *key* (`name@1.0`) is itself an explicit declaration in `Name@Version` form; the pack is the declaration surface, aggregating member declarations in one place.
3. **Bundle propagation (A3-5) is pack-level version implication by design**, already documented and citing ADR-0151.

### 3.3 Consumers / blast radius

- **A3-2 (registry_providers)**: no `chorus.registry_providers` entry points are declared in-tree; discovery of this group finds nothing in production today. Blast radius confined to tests exercising `RegistryCategoryLoader` (`tests/admission/*`, golden X710 asset generators) — removing the fabrication changes payloads only where mocks drive the loader.
- **A3-3/A3-4 (packs)**: consumed by every X.13 fastlane/governance test (`tests/fastlane/test_x13_3_pipes_fastlane.py`, `test_x13_core_fastlane.py`, both modified in PC-2), the identity-enforcement suites, and any runtime path that registers the packs. Version strings appear in chain metadata (`ordered_pipe_list` references) and golden fixtures; changing the implied version would cascade into chain-resolution references.
- **A3-5 (bundles)**: `ensemble/scena_library/bundles/` fixtures and `tests/` suites covering library selection/rendering; consumers call `template_identity_version`/`macro_identity_version` (loud failure on unknown id).
- **A3-1 carrier gap**: affects any future out-of-tree plugin author; zero in-tree production consumers today (no declared groups).

### 3.4 Option analysis

#### Option 1 — REMOVED (every member declares its own version; no pack-level implication)

*Implementation*: (a) define the entry-point version carrier (e.g. entry-point group convention `name = module:attr` plus a required `version` in a declared metadata format, or an annotated-EntryPoint convention matching the mocks) and delete the A3-2 fabrication in favour of the same fail-closed check as A3-1 — registry-provider discovery then fails closed on undeclared versions like every other surface; (b) built-in packs: replace the implied pack constant with per-member declared version constants (cosmetic — keys already carry `@1.0`); (c) ensemble bundles: add a per-member version field to `TemplateMetadata`/`MacroMetadata` schema, require it, drop propagation. Scope estimate: `discovery.py` (small), `ensemble/scena_library/schema.py` + `loader.py` + bundle fixtures (moderate — schema change ripples to every bundle `library.json` and their tests), packs (trivial). Test deltas: bundle schema tests + fixture edits + new fail-closed discovery tests. Golden impact: limited to discovery/registry-provider payloads; XM8 re-freeze if `discovery.py` changes (it is in the lockdown manifest's PC-2 delta set).

*Doctrine alignment*: strongest D-1/D-3 reading — each identity fully declared by its bearer. Mostly **implementation choice**, except the definition of the entry-point version carrier (a new declaration format) should be ratified, since D-8 makes conformance semantic but the carrier defines what "declared" means on this surface.

*Compatibility*: bundle authors must add versions to every template/macro (breaking for bundle fixtures); plugin authors must adopt the carrier (no in-tree impact).

#### Option 2 — EXPLICITLY CODIFIED (pack-level implication declared deliberate)

*Implementation*: (a) A3-2: replace the bare `"1.0.0"` with a named constant (e.g. `REGISTRY_PROVIDER_PACK_VERSION`) and a documented rule ("a registry-provider entry point's identity version is the provider-contract epoch, implied by the registry_providers pack level; members do not carry individual versions") — or alternatively align it to the A3-1 carrier while under this option; (b) A3-3/A3-4: hoist `"1.0"`/`@1.0` into named pack constants (`PIPES_PACK_V1_VERSION`, `CHAINS_PACK_V1_VERSION`) with documented semantics ("pack v1 implies `@1.0` for members; the pack function is the declaration surface"); (c) A3-5: retain propagation, already documented at `loader.py:36-37`. Scope estimate: small — constants + docstrings + a few documenting tests. Golden impact: none expected. Compatibility: none.

*Doctrine alignment*: **requires Authority doctrine judgement** on each pack class: does "the enclosing pack/bundle declares the member's version" satisfy D-1's declared tuple? D-8 supports it (semantic equivalence: the tuple is fully determined and stable; the failure semantics are loud where the member is unknown), and D-3's "bound to the declaration" can be read to include the pack declaration. A3-5 already asserts this reading in code — but that is an implementation assertion, not a ratified doctrine reading; ratifying it is squarely the Authority's call.

#### Option 3 — RECLASSIFIED OUTSIDE CANONICAL IDENTITY

*Argument, surface by surface (this item is heterogeneous, so the option must be evaluated per surface):*

- **A3-5 (ensemble bundles)**: strongest case. Templates and macros are *not* canonical registry entries — `ScenaLibraryLoader` is a standalone selection/rendering surface; the identity-bearing artifact is the library bundle itself, and member "identity versions" are a bundle-content versioning concern. Routing to a bundle/packaging concern boundary mirrors the A1/A4 style of reclassification.
- **A3-2 (registry_providers)**: weak case. The constructed entry flows through `construct_registry_entry` with namespace `plugins` and participates in identity contracts — it is inside the canonical-identity boundary, and the fabricated literal is exactly the class of behaviour PC-2 removed elsewhere.
- **A3-3/A3-4 (packs)**: weak-to-moderate. Members *are* canonical entries with identity contracts; but the pack key format already declares `Name@Version` explicitly, so there is arguably nothing left to reclassify — the "implied" framing dissolves once the pack is recognised as the declaration surface (this is effectively a reclassification of the *question*, answered by codification).

*Implementation*: none to code; concern-register entries. **Doctrine judgement** on the bundle boundary.

### 3.5 Executor recommendation (awaiting Authority review)

**Split recommendation, presented for the Authority's review:**

1. **A3-2 (`discovery.py:936` fabricated `"1.0.0"` for registry-provider entries): REMOVED.** It is the same behaviour class PC-2 eliminated everywhere else (a silent version default on the canonical entry surface), the in-tree blast radius is nil (no declared `registry_providers` groups), and removing it makes the entry-point surface uniformly fail-closed pending a carrier definition. Implementation choice, not doctrine.
2. **A3-3/A3-4 (built-in packs): EXPLICITLY CODIFIED.** The pack registration keys already declare `Name@Version` per member; codifying the pack constant and documenting the pack-as-declaration-surface is low-risk and honest. No doctrine judgement beyond ratifying the framing.
3. **A3-5 (ensemble bundle propagation): genuinely equivocal between EXPLICITLY CODIFIED and RECLASSIFIED — presented neutrally.** The code already documents propagation as ADR-0151-aligned, and D-8's semantic-conformance lens supports it; equally, templates/macros are not canonical registry entries and the concern can be routed to bundle versioning. The decision is doctrine-boundary, and the evidence does not discriminate: I make no recommendation between these two. REMOVED is available but is the only option carrying real cost (schema change across every bundle fixture) for the least doctrinal gain.
4. **Carrier gap (A3-1)**: whichever disposition is chosen, the Authority should note that the entry-point version declaration carrier is undefined for real distributions; if any out-of-tree plugin ecosystem is anticipated, defining the carrier is a prerequisite for REMOVED at A3-2 to be meaningful beyond in-tree mocks.

---

## 4. Stdlib Loader Version Fabrication

### 4.1 Site inventory (verified)

Fabrication of version literals in and around the chord stdlib loading surface. Classified by whether the fabricated literal feeds a **canonical identity** (identity-bearing) or an **auxiliary/contract/diagnostic** context.

**Identity-bearing fabrication — `chord/stdlib/loader.py`:**

| # | Site | Fabrication | Reachability |
|---|---|---|---|
| SF-1 | `chord/stdlib/loader.py:735-746` (`StdlibRegistry._build_entry`) | `construct_registry_entry({"name": name, "version": "1.0.0", ...})` — the boundary payload for canonical entry construction carries a fabricated `"1.0.0"` | **Currently unreachable**: `StdlibRegistry.register` (`:696-715`) is defined but nothing in-tree calls it; personas/clusters register via `register_persona`/`register_cluster` → `_register_canonical_stdlib_entry` (`:848-892`), which uses the *declared* `ir.version` (`:866`). Additionally `_build_entry`'s signature **omits the `identity_version` kwarg the base's abstract `_build_entry` requires** (`chorais/registry/base_registry.py:402-414`), so if the path were ever reached it would raise `TypeError` before fabricating. A latent, dead, and internally inconsistent path |
| SF-2 | `chord/stdlib/loader.py:1331-1346` (`merged_registry_entries`) | Scalar registry-overlay entries are **materialized as canonical entries with fabricated `"1.0.0"`**: `"version_contract": {"schema_version": "1.0.0"}` (`:1334`) and `construct_registry_entry({"name": key, "version": "1.0.0", "adapter": scalar_adapter}, ...)` (`:1337`) | **Live path** — overlay materialization runs whenever registry overlays are merged; these fabricated versions become the canonical identity version of real entries |

**Validation/auxiliary fabrication — `chord/stdlib/loader.py`:**

| # | Site | Fabrication |
|---|---|---|
| SF-3 | `:1228-1234` (`replace_registry_overlay`) | validation payload `{"name": key, "version": "1.0.0", "layer": layer}` for `_authoritative_boundary_validate` |
| SF-4 | `:1273-1279` (`merge_registry_overlay`) | same fabricated payload as SF-3 |
| SF-5 | `:1431-1441` (`_authoritative_boundary_validate`) | `version=str(payload.get("version", "1.0.0"))` — default fabricated when the payload lacks a version (feeds BoundaryContext, i.e. diagnostics/provenance contexts) |
| SF-6 | `:1633-1643` (`_attach_provenance_metadata`) | `ProvenanceContext(..., version="1.0.0", ...)` — provenance records assert a fabricated version for every loader-attached entry |
| SF-7 | `:826-829` (`_stdlib_entry_metadata`) | `"version_contract": {"schema_version": "1.0.0", ...}` — a contract/schema version literal inside entry metadata (not the entry's identity version) |
| SF-8 | `:894-924` (`_ensure_canonical_stdlib_profile`) | synthesized default `PostureDefinitionIR(name="raise-aligned", version="1.0", ...)` (`:901`) and `ProfileDefinitionIR(name="chorais", version="1.0", ...)` (`:912`) backing the named constants `_STDLIB_DEFAULT_PROFILE_REF = "chorais@1.0"` / `_STDLIB_DEFAULT_POSTURE_REF = "raise-aligned@1.0"` (`:681-682`) — fabricated *built-in* declarations for synthesized default profile/posture |

**Sibling loader/bootstrap surfaces:**

| # | Site | Fabrication |
|---|---|---|
| SF-9 | `chord/bootstrap/chord_to_scena.py:152-158` (`_generate_default_scena`) | synthesized bootstrap `ScenaIR(name="DefaultScena", version="1.0", ...)` — a generated delegation scena; the *chorus* it delegates to uses the declared `chorus_ir.version` (`:148-150`). The scena itself is a generated artifact, not a loaded declaration |
| SF-10 | `chord/ir/effective_builder.py:2943-2952` | boundary-diagnostics capture for the scena-registry merge uses `version="1.0.0"` in both the diagnostic context and payload — a fabricated version inside **diagnostics**, not entry identity |
| SF-11 | `chord/defaults.py:41, 59, 84, 97` and `chord/expander.py:42` | minor-chord expansion defaults stamp `"version": "1.0.0"` into generated `metadata` blocks of default scena/chorus/cluster/assembly scaffolds — content metadata for generated artifacts, not registry identity |
| SF-12 | `cognition/engine/__init__.py:257-260` | `load_persona(persona_id, version="1.0.0")` / `load_cluster(cluster_id, version="1.0.0")` — a fabricated default in a cognition-side loading API signature |
| SF-13 | display fallbacks: `cognition/ui/persona_viewer.py:55`, `cognition/ui/cluster_viewer.py:55`, `cognition/tools/debug_personas.py:22,46`, `cognition/tools/benchmark.py:21,41`, `cognition/simulation/cli.py:34,57` | `raw.get("version", "1.0.0")` — display-only fallbacks in viewer/debug/benchmark surfaces (not loaders; listed for completeness) |

**Important negative findings (verified):**

- The stdlib loader's **primary identity path is not fabricated**: personas and clusters are registered from their declared `ir.version` (`:866`) and that declaration is *verified against the directory layout* (`DeclaredIdentityMismatchError`, `:2365-2384`). Fabrication is confined to overlay materialization (SF-2), synthesized defaults (SF-8), provenance/validation contexts (SF-3..6), and dead or auxiliary paths.
- The sibling surfaces most recently touched by PC-2 — `chord/cli_helpers/persona_resolver.py` and `cognition/registry/resolve.py` — contain **no fabricated versions**; both fail closed on absent versions (`persona_resolver.py:4-5` "versions are matched EXACTLY"; `resolve.py:66-73`).
- `sutarti/engine/registry/*` contains no fabricated versions (projection fails closed, `registry_projection.py:201-209`).

### 4.2 Current behaviour

Entries whose identity version is genuinely declared (stdlib personas/clusters) get declared versions; entries materialized from registry overlays (SF-2) silently receive `"1.0.0"` as their canonical identity version; provenance and validation machinery (SF-3..6) asserts a fabricated `"1.0.0"` regardless of the entry's actual version; synthesized built-ins (SF-8) fabricate `"1.0"` consistent with their named `@1.0` refs. SF-1 is dead code that would `TypeError` before fabricating if ever reached — its `"1.0.0"` literal is simultaneously harmless and a standing divergence from the base contract.

### 4.3 Consumers / blast radius

- **SF-2 (live identity fabrication)**: consumers of `merged_registry_entries` — registry overlay merge flows and anything reading stdlib canonical entries for overlay keys; tests covering overlay materialization and `version_contract` metadata. Identity values (and hashes) of overlay entries would change if the fabrication is removed and versions become declared → identity-contract/golden churn wherever overlay entries appear.
- **SF-5/SF-6**: provenance metadata snapshots and boundary diagnostics — X72 provenance attachment tests and goldens; `chorais/registry_provenance_attacher.py` documents `schema_version`/`provenance_version` as "typically `1.0.0`" (its own convention, distinct from identity).
- **SF-8**: the default profile/posture refs are consumed by default-profile resolution (`_apply_default_profile_injection`, `resolve_default_profile_ref`) — behaviour is consumed widely, but the *fabrication* is only the synthesized built-in's version literal.
- **SF-9/SF-11**: bootstrap/expansion generated artifacts — fixture and CLI-output golden surfaces where `DefaultScena@1.0` or scaffold `metadata.version: 1.0.0` appear.
- **SF-12/SF-13**: cognition engine/tests and viewer tooling only.

### 4.4 Option analysis

#### Option 1 — REMOVED

*Implementation*: SF-2 requires overlay scalar entries to declare their version (an overlay contract extension: overlay entries carry versions; absence fails closed) — the only option that makes overlay identity versions declared. SF-3/4/5: validation payloads must carry the declared version (available at every call site — persona/cluster registration already pass `ir.version`; overlay paths can thread the real version). SF-6: `ProvenanceContext.version` becomes optional/declared-only (schema change in the provenance attacher family). SF-8: synthesized built-ins are *declarations* (named constants) — REMOVED does not sensibly apply; they would be codified instead. SF-1: dead path aligned to the base signature (or deleted). SF-9..13: bootstrap/expansion scaffolds would require declared versions from callers or keep defaults — content-metadata, likely out of identity scope.

*Scope estimate*: `chord/stdlib/loader.py` (4-6 sites) + provenance attacher family + overlay fixtures; test deltas: overlay materialization tests, provenance metadata tests, new fail-closed overlay tests; golden impact: **real** — provenance/boundary snapshots and any identity-contract hashes over overlay entries change; XM8 re-freeze (loader.py is in the PC-2-modified set). Compatibility: overlay fixtures authored without versions break (in-tree only, updatable).

*Doctrine alignment*: strongest for SF-2 (D-1: version is part of identity; two different overlay contents sharing fabricated `"1.0.0"` violates version-is-identity). For SF-3..6 the removal is arguably a category error — these are provenance/diagnostic fields, not identity components (see Option 3).

#### Option 2 — EXPLICITLY CODIFIED

*Implementation*: named constants with documented semantics, e.g. `STDLIB_OVERLAY_ENTRY_VERSION = "1.0.0"` ("scalar overlay entries are contract-scoped; their identity version is pinned to the stdlib overlay contract epoch, not to per-entry content"), `STDLIB_PROVENANCE_VERSION = "1.0.0"` ("provenance record schema epoch, not entry identity"), `DEFAULT_SCENA_BOOTSTRAP_VERSION = "1.0"`, plus docstrings at each site and the synthesized built-ins documented as declared defaults. SF-1 aligned to the base signature as a rider regardless of disposition.

*Scope estimate*: small (constants + docs + documenting tests); golden impact: none expected. Compatibility: none.

*Doctrine alignment*: **requires Authority doctrine judgement**, and it is a hard one: D-1 says "version is part of identity: a new version is a new identity". A codified-but-fabricated `"1.0.0"` on SF-2 means distinct overlay content shares one identity — compatible with D-1 only if the *versioned thing* is the overlay contract itself (i.e., the entry's identity is "overlay key at contract epoch 1.0.0"), which is a substantive doctrinal reading the Authority would have to ratify. For SF-6 (provenance) codification is uncontroversial because the field is not an identity component at all — but that is precisely Option 3's claim.

#### Option 3 — RECLASSIFIED OUTSIDE CANONICAL IDENTITY

*Argument*: most of the fabricated literals (SF-3..SF-13) are **not identity components**: validation-payload and boundary-context versions (SF-3/4/5) feed diagnostics; `ProvenanceContext.version` (SF-6) is a provenance-record field; `version_contract.schema_version` (SF-7) is a contract epoch; SF-9..13 are generated-artifact metadata and display fallbacks. Routing these to the provenance/diagnostics concern boundary (precedent: `chorais/registry_provenance_attacher.py:15-16` already treats `schema_version`/`provenance_version` as a separate "typically 1.0.0" convention) removes them from the identity exceptions list without behaviour change.

*Limitation*: **SF-2 cannot be reclassified** — `merged_registry_entries` calls `construct_registry_entry`, and the fabricated literal becomes the canonical identity version of real entries with identity contracts and hashes. A whole-item RECLASSIFIED is therefore **not defensible**; only a split disposition works (reclassify the auxiliary sites, then REMOVED or CODIFIED for SF-2). SF-1 is a dead-path hygiene item (implementation choice) regardless of disposition.

*Doctrine alignment*: the reclassification itself is **doctrine judgement** (what is inside the canonical-identity boundary — same class of ruling as A1/A4), though here supported by strong textual evidence that the fields were never identity components.

### 4.5 Executor recommendation (awaiting Authority review)

**Split recommendation: REMOVED for SF-2; EXPLICITLY CODIFIED for SF-7/SF-8; RECLASSIFIED for SF-3..SF-6 and SF-9..SF-13; SF-1 fixed as hygiene under any disposition.**

Rationale:

1. **SF-2 is the only live identity fabrication** — a fabricated literal becoming the canonical identity version (and hash input) of real overlay entries. Under D-1's version-is-identity, this is the item's genuine residue, its blast radius is narrow (overlay materialization), and REMOVED there is both cheap relative to its doctrinal value and symmetric with PC-2's S1–S29 removals. Implementation choice.
2. **SF-8 is already effectively codified** (named `@1.0` constants at `:681-682`); declaring that in doctrine costs nothing. **SF-7** is a contract-epoch literal inside metadata; codify as a named contract-epoch constant.
3. **SF-3..6 / SF-9..13 are provably non-identity fields** (validation payloads, provenance records, diagnostics, generated-artifact metadata, display fallbacks) — reclassifying them to the provenance/diagnostics and generated-content concern boundaries is the honest disposition and shrinks the identity-exceptions list without behaviour change. Doctrine judgement (boundary ruling), but strongly evidenced.
4. **SF-1** must be aligned or deleted under any disposition — a dead registration path whose `_build_entry` signature diverges from the base abstract is a latent trap independent of identity doctrine. Implementation choice.
5. Equivocality note: for SF-2, CODIFIED is a coherent alternative if the Authority adopts the "overlay-contract-epoch" identity reading; I judge REMOVED the safer default because the codified reading stretches D-1's version-is-identity language, but this is a doctrine call I flag rather than make.

---

## 5. Summary and Closure-Scope Implications

### 5.1 Recommendation summary

| Item | Recommended disposition | Key evidence |
|---|---|---|
| **A2 — Workspace Namespace Default** (20 sites: 17 registration kwarg defaults, `BoundaryContext` field default, `_coerce_namespace` fallback, `_infer_namespace` fallback) | **EXPLICITLY CODIFIED** for the registration kwarg defaults + `BoundaryContext` field, **with a fail-closed (or loud-diagnostic) rider specifically for the unrecognized-value `_coerce_namespace` fallback and the `_infer_namespace` path-failure fallback** | 41/61 production and ~347/352 test register call sites rely on the default; identity values today are already value-equivalent to explicit declaration; the two fallback sites are the only ones that can change identity semantics. Doctrine judgement flagged: surface-contract defaults under D-1/D-3 |
| **A3 — Pack-Level Implied Versions** | **Split**: REMOVED for the `registry_providers` fabricated `"1.0.0"` (`discovery.py:936`); EXPLICITLY CODIFIED for the built-in pipes/chains packs (pack-as-declaration-surface); **equivocal CODIFIED vs RECLASSIFIED** (presented neutrally, no recommendation) for ensemble bundle version propagation; carrier definition for `ep.version` noted as prerequisite | No `chorus.*` entry points declared in-tree; `EntryPoint` has no `version` attribute — the member-level declaration carrier is undefined; bundles already document propagation citing ADR-0151; templates/macros are not canonical registry entries |
| **Stdlib Loader Version Fabrication** (13 sites, SF-1..SF-13) | **Split**: REMOVED for SF-2 (overlay canonical-entry fabrication, the only live identity fabrication); CODIFIED for SF-7/SF-8 (contract epoch + synthesized built-ins, already named constants); RECLASSIFIED for SF-3..6 and SF-9..13 (provenance/diagnostics/generated-content fields, provably not identity components); SF-1 (dead path, signature divergence) fixed as hygiene under any disposition | Primary stdlib identity path uses declared `ir.version` verified against path layout; fabrication confined to overlay materialization + auxiliary contexts; `persona_resolver.py` and `cognition/registry/resolve.py` verified fabrication-free |

### 5.2 What each disposition combination means for PC-2 closure scope

| Combination | Follow-on effort | Character |
|---|---|---|
| **All three CODIFIED** (A2 default + pack constants + stdlib constants; SF-2 fabrication also codified) | Smallest: constants, docstrings, documenting tests; no golden churn expected; lockdown re-freeze only if touched files overlap the manifest | Doctrinally lightest on implementation, heaviest on doctrine: the Authority must ratify declaration-by-surface-contract (A2), pack-level implication (A3), and an overlay-contract-epoch identity reading (SF-2, stretching version-is-identity). PC-2 could close with a doctrine addendum and a small hardening tranche |
| **Recommended package** (A2 CODIFIED+rider; A3 REMOVED@936/CODIFIED packs/bundles equivocal; stdlib split with SF-2 REMOVED) | Moderate: ~4-8 production files, modest test deltas, limited golden/provenance snapshot churn, one XM8 re-freeze; no breaking SDK change | One focused follow-on tranche. Removes the only two *live* identity-value fabrications (A3-2, SF-2) — the residue with real identity consequences — while codifying defaults whose identity values are already correct. Doctrine rulings needed: surface-contract defaults; pack-as-declaration; provenance/diagnostics boundary |
| **All three REMOVED** | Large: A2 alone migrates ~347 test call sites plus 41 production call sites and is SDK-breaking; A3 bundle removal is a schema change across every bundle fixture; SF-2 removal adds overlay-contract work and identity/golden churn | Likely a dedicated follow-on tranche of PC-2 scale. Maximum doctrinal symmetry (full declared tuple everywhere), highest cost, and — for A2 — near-zero change in produced identity values. Only justified if the Authority rules that undeclared-by-caller tuple components are unacceptable regardless of value equivalence |
| **Any option leaving SF-2 fabricated** (e.g. full-item RECLASSIFIED/CODIFIED for stdlib) | — | Not recommended: SF-2 is the one site where a fabricated literal enters canonical identity and hash inputs; leaving it contradicts the PC-2 posture the commission ratified |

### 5.3 Equivocality register (genuine uncertainty, presented neutrally)

1. **A2 kwarg-default sites: CODIFIED vs RECLASSIFIED.** Whether registration-surface defaults live inside the canonical-identity boundary is a doctrine-boundary ruling; the evidence (value-equivalence, blast radius) informs cost, not the boundary itself.
2. **A3-5 bundle propagation: CODIFIED vs RECLASSIFIED.** The code already asserts ADR-0151 alignment; whether templates/macros (non-registry-entry artifacts) are identity concerns at all is undecidable from the code alone.
3. **SF-2: REMOVED vs CODIFIED.** CODIFIED is coherent if the Authority adopts the overlay-contract-epoch identity reading; REMOVED is the conservative default under version-is-identity. Equivocal, leaning REMOVED.

### 5.4 Compliance statement

- Read-only with respect to code: no source, test, fixture, golden, or manifest file was modified; nothing was committed; no `.fugue/` content outside this document was touched.
- All inventories verified by direct code reading at the cited lines against the current uncommitted working tree (post-PC-1/PC-2); census figures produced by a read-only script executed in the repository.
- This document contains no authority acts; all dispositions are proposals awaiting the Identity Exceptions Disposition Review.
