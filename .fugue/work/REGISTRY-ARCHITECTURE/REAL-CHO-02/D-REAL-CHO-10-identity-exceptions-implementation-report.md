# D-REAL-CHO-10 — Identity Exceptions Implementation Report (PC-2 Follow-On Execution)

Commission context: AUTHORITY-REAL-CHO-02-COMMISSION-01 (PC-2) · Authority determination: AD-REAL-CHO-02-SUBMISSION-01 §9 (follow-on direction) · Final dispositions: **AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01** · Programme: REGISTRY-ARCHITECTURE · Track B Chorais

Status: IMPLEMENTATION SUBMISSION — executes the dispositions of AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01. This document implements the Authority's determinations; it creates no doctrine, amends no doctrine, and authorises no implementation beyond the determination's scope. PC-2 closure is NOT declared here (see §7).

---

## 1. Mandate

AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 dispositions the three identity-surface exceptions that remained open after PC-2's conditional acceptance (D-REAL-CHO-9 analysed; the determination ruled). The mandated implementation scope:

| Determination section | Item | Disposition |
|---|---|---|
| §4 | A2 — Workspace Namespace Default | CODIFIED (Execution Context; fallback sites fail-closed) |
| §5 A3-A | Discovery version fabrication (`discovery.py:936`) | REMOVED |
| §5 A3-B | Built-in pack version behaviour (Pipes Pack v1, Chains Pack v1) | CODIFIED |
| §5 A3-C | Ensemble bundle propagation | RECLASSIFIED (implementation metadata) |
| §6 SF-1 | Dead `_build_entry` path (hygiene) | HYGIENE APPROVED |
| §6 SF-2 | Overlay scalar-entry fabrication (live identity fabrication) | REMOVED |
| §6 SF-7 / SF-8 | Contract-epoch literal; synthesized built-ins | CODIFIED |
| §6 SF-3..6, SF-9..13 | Provenance/diagnostic/generated/display literals | RECLASSIFIED (Operational Metadata) |

Findings F-IE-1..F-IE-3 of the determination are the acceptance targets: no approved behaviour silently fabricates canonical registry identity; all retained behaviours are classified as Execution Context / Implementation Metadata / Declared Built-In Behaviour; identity fabrication and identity context are explicitly separated.

## 2. Implementation by disposition

All changes are in the uncommitted working tree (post-PC-0/PC-1/PC-2 state). Nothing is committed; no doctrine file was touched.

### 2.1 A2 — CODIFIED (Execution Context) + fail-closed fallback riders

- **Named construct**: new module `chorais/registry_constants.py` declaring `DEFAULT_WORKSPACE_NAMESPACE = "workspace"`, classified in-code as EXECUTION CONTEXT (not canonical identity creation) and citing determination §4.
- **Kwarg defaults (A2-1..17)**: all 17 registration-surface defaults converted to `DEFAULT_WORKSPACE_NAMESPACE` — `base_registry.py`, `cluster/registry.py`, `persona/registry.py`, `memory/registry.py` (×4), `pipes/registry.py` (×2), `pipes/chains/registry.py`, `providers/registry.py` (×4), `safety/registry.py` (×2), `workspace/registry.py`. Behaviour-neutral: same value, named and governed.
- **Boundary context (A2-18)**: `BoundaryContext.namespace` dataclass default converted to the constant, annotated.
- **Fallback riders (A2-19, A2-20)** — see the interpretation flag in §3 before accepting:
  - `_coerce_namespace` (`chorais/registry_entry_boundary_adapter.py`): the silent final `return "workspace"` for absent/unrecognized namespaces is replaced by `RegistryIdentityNamespaceError` (closed vocabulary: stdlib, plugins, workspace, scena + aliases). Annotated citing determination §4.
  - `_infer_namespace` (`chord/stdlib/loader.py`): path-failure no longer returns `"workspace"`; raises `RegistryIdentityNamespaceError` when neither a hint nor a recognized path-layout part resolves. Annotated citing determination §4.
- **Inventory-adjacent sites (FLAG — §4.1)**: `chorais/governor/registry.py:72` and `chorais/ingress/registry.py:74` carry the same literal default on dormant, never-invoked overrides (both raise `NotImplementedError`; they were not in D-REAL-CHO-9's A2-1..17 inventory). Converted to the constant for F-IE-2 classification consistency; zero behaviour change (paths are unreachable).

### 2.2 A3-A — REMOVED

- `RegistryCategoryLoader.scan_entry_points` (`chorais/execution/discovery.py`): the fabricated `payload={"name": ep.name, "version": "1.0.0", ...}` is replaced by a fail-closed read of `ep.version`; an entry point declaring no version raises `RegistryIdentityVersionError`, collected as a load error — the same posture as `RegistryExtensionLoader._load_entry_point` (A3-1). Annotated citing determination §5.
- **Consequence (routed item — §4.3)**: real distributions cannot carry entry-point versions (`importlib.metadata.EntryPoint` has no version attribute; no dist-info carrier is defined). Until a carrier is defined, real out-of-tree distributions register no plugin categories. The ECOS-D real-wired tests were converted to characterise this posture (§4.3).

### 2.3 A3-B — CODIFIED

- `PIPES_PACK_V1_VERSION = "1.0"` (`chorais/pipes/registry.py`) and `CHAINS_PACK_V1_VERSION = "1.0"` (`chorais/pipes/chains/registry.py`): pack-version behaviour hoisted into named constants annotated Declared Built-In Behaviour citing determination §5 A3-B; the pack registration method is the declaration surface. Chains registration additionally fails closed when neither the name nor the metadata declares a version (previously silently `1.0`); members declare `Name@1.0` exactly; gazumping guard now cites the named constant.

### 2.4 A3-C — RECLASSIFIED

- `ensemble/scena_library/loader.py`: the template/macro identity-version propagation comment now cites determination §5 A3-C and classifies the propagation as implementation metadata (templates/macros are bundle-selection/rendering content, not canonical registry entries) until a future per-member version-carrying mechanism exists. Annotation only; no behaviour change.

### 2.5 SF — Stdlib loader family (`chord/stdlib/loader.py` unless noted)

- **SF-1 (HYGIENE)**: `StdlibRegistry._build_entry` signature aligned to the base abstract contract (`identity_version` required); the dead path now uses the resolved declared version verbatim. Annotated.
- **SF-2 (REMOVED)**: both overlay materialization paths (`replace_registry_overlay`, `merge_registry_overlay`) now require a declared `identity_version`; a non-empty overlay written without one raises `RegistryIdentityVersionError`; a merge must agree with any version already declared for the layer. The formerly fabricated `"1.0.0"` no longer materializes as canonical identity. Annotated.
- **SF-7 (CODIFIED)**: `version_contract.schema_version` annotated as the stdlib entry-contract epoch inside entry metadata, not the entry's identity version.
- **SF-8 (CODIFIED)**: synthesized default profile/posture (`chorais@1.0`, `raise-aligned@1.0`) annotated Declared Built-In Behaviour, pinned by the named constants.
- **SF-3..6 (RECLASSIFIED)**: authoritative-validation payload versions annotated Operational Metadata — boundary-validation context values, not identity participants.
- **SF-9..13 (RECLASSIFIED)** — annotation-only, all citing determination §6:
  - SF-9 `chord/bootstrap/chord_to_scena.py` (generated bootstrap `DefaultScena`).
  - SF-10 `chord/ir/effective_builder.py` (scena-registry merge boundary diagnostics).
  - SF-11 `chord/defaults.py` + `chord/expander.py` (generated expansion scaffolds).
  - SF-12 `cognition/engine/__init__.py` (loading-API signature defaults).
  - SF-13 `cognition/ui/persona_viewer.py`, `cognition/ui/cluster_viewer.py`, `cognition/tools/debug_personas.py`, `cognition/tools/benchmark.py`, `cognition/simulation/cli.py` (display-only adaptation fallbacks).

## 3. INTERPRETATION FLAG — A2 fallback riders (Authority confirmation requested)

The determination §4 states: *"The fallback sites identified by the review shall remain fail-closed."* Read literally, this ratifies the fail-closed rider recommended by D-REAL-CHO-9 — and the riders are implemented exactly so (`_coerce_namespace` and `_infer_namespace` raise `RegistryIdentityNamespaceError` on absent/unrecognized namespace instead of silently coercing to `"workspace"`).

**However**, before this cycle the two fallback sites did NOT fail closed — they silently coerced to `"workspace"`. The determination also states the workspace default is "Execution Context and not Canonical Identity Creation", a reading under which silent coercion could alternatively be retained as governed execution-context behaviour. This implementation adopts the fail-closed reading (fail-closed namespace resolution, symmetric with the version posture, ADR-0151), because:

1. The determination's operative direction is unambiguous on its face ("shall remain fail-closed").
2. Namespace is a declared component of the canonical triple (D-1/D-3); silent derivation from absence is the exact behaviour class PC-2 removed for versions.
3. The blast radius is confined to test fixtures that relied on the fallback (see §4.2) — no production call site was observed relying on silent coercion.

This is flagged prominently per the executor's discipline: **if the Authority intends the coercion-retained reading, the two riders are a single localized revert and §4.2's test-fixture changes would be reverted with them.** Confirmation requested in the submission review.

## 4. Validation and delta accounting

### 4.1 Test deltas — all accounted, zero unexplained

| Suite | Baseline (post-PC-2) | Now | Delta accounting |
|---|---|---|---|
| `tests/unit` (`-m "not slow"`) | 9021 passed / 12 skipped | **9022 passed / 12 skipped** | +1 new fail-closed documenting test (§4.2); all other movement explained below |
| `tests/golden` (`-m "not slow"`) | 307 passed / 19 deselected | **307 passed / 19 deselected** | No golden regeneration required (§4.4) |
| `chorais registry inspect` | exit 0 | **exit 0** | 21 entries, all stdlib namespace, declared versions |
| `tests/full_pipeline` pair x494+x490 | 10 passed | **10 passed** | Unchanged |

### 4.2 Test conversions (expected, at REMOVED/rider sites only)

1. **SF-2 overlay fixtures (5 test files)** — overlays written without a declared version now fail closed. Fixtures updated to declare `identity_version="1.0.0"`, which preserves the pre-change materialised identity values (the previously fabricated literal), keeping those tests behaviour-neutral: `test_registry_entry_authoritative_storage_x81.py`, `test_registry_entry_boundary_integration_x71.py`, `test_stdlib_builder_precedence_x8888.py` (8 sites), `test_stdlib_default_profile_injection_x574.py`, `test_governance_fixture_semantics_x577.py`. Added `test_stdlib_overlay_materialization_fails_closed_without_declared_version` documenting the new failure semantics (the +1 in §4.1).
2. **A2-20 rider fixtures (2 test files)** — stdlib fixture paths that resolved no namespace under the removed workspace fallback: `test_stdlib_default_profile_injection_x574.py` (9 sites), `test_governance_fixture_semantics_x577.py` (2 sites), `test_stdlib_loader.py` (3 tests: duplicate persona/cluster detection, patch-directory version mapping). Fixture paths workspace-prefixed (`root/workspace/personas/...`), which resolves the identical namespace the old fallback produced — identity values unchanged.
3. **A3-A real-wired conversion (1 test file)** — `test_ecosd_plugin_substrate_real_wired.py` installs a genuine dist-info whose `chorus.registry_providers` entry points carry no version; under REMOVED they are correctly refused. The four tests now characterise the fail-closed posture end-to-end (loader refusal → hub exclusion → lookup refusal), keeping the file's P-S5 no-mocking discipline. The FB-3 loud-refusal and U-C4-2 fallback-population characterisations formerly exercised through this fixture remain covered by `tests/dark/test_ecoscore_resolution_pipeline_dark.py::test_dark_hub_get_entry_loudly_refuses_synthesis` (real `hub.get_entry` dispatch). Module docstring updated to record the change and the carrier gap.

No test delta was observed outside the REMOVED (A3-A, SF-2) and rider (A2-19/A2-20) sites. CODIFIED and RECLASSIFIED sites produced zero test movement, confirming their behaviour-neutral classification.

### 4.3 Routed item for the Authority — entry-point version carrier

D-REAL-CHO-9 §6.4 flagged that no member-level version carrier exists for entry points in real distributions. With A3-A REMOVED in force, this is now a live posture, not a hypothetical: a genuine out-of-tree distribution cannot register registry-provider categories until the carrier is defined (e.g. an annotated-EntryPoint convention matching the mocks, or a dist-info metadata convention). Defining the carrier is an Authority-level determination; this report records it as the standing blocker for out-of-tree plugin registration. In-tree impact today: none (no `chorus.registry_providers` groups are declared in-tree; the only affected suites are the converted ECOS-D tests).

### 4.4 Goldens

No golden regeneration was performed and none was required: the golden suite passes 307/19 unchanged. Reasoning: SF-2 fixtures declare `1.0.0` (identical to the previously fabricated value, so materialised identity values are unchanged); A3-A's refusal path affects no in-tree discovery output; A2 riders affect no production call site. The lockdown manifest was not re-frozen (no golden-rendering output changed).

## 5. Disposition → evidence mapping

| Determination disposition | Evidence |
|---|---|
| A2 CODIFIED (§4) | `chorais/registry_constants.py` (named construct + classification); 19 kwarg/boundary defaults converted; riders at `registry_entry_boundary_adapter.py` (`_coerce_namespace`) and `chord/stdlib/loader.py` (`_infer_namespace`), both annotated |
| A3-A REMOVED (§5) | `chorais/execution/discovery.py` `scan_entry_points` fail-closed version read, annotated; ECOS-D test conversion (§4.2 item 3) |
| A3-B CODIFIED (§5) | `PIPES_PACK_V1_VERSION` / `CHAINS_PACK_V1_VERSION` named constants, annotated Declared Built-In Behaviour |
| A3-C RECLASSIFIED (§5) | `ensemble/scena_library/loader.py` annotation citing determination §5 A3-C |
| SF-1 hygiene (§6) | `StdlibRegistry._build_entry` signature alignment, annotated |
| SF-2 REMOVED (§6) | `replace_registry_overlay` / `merge_registry_overlay` declared-version requirement + fail-closed error, annotated; documenting test added |
| SF-7/SF-8 CODIFIED (§6) | Annotations at `_stdlib_entry_metadata` / `_ensure_canonical_stdlib_profile` citing determination §6 |
| SF-3..6, SF-9..13 RECLASSIFIED (§6) | Operational Metadata annotations at all 12 sites across 8 files, each citing determination §6 |
| F-IE-1 | Validation §4.1: unit+golden+inspect+pipeline green; no unexplained delta; the only live fabrications (A3-A, SF-2) now fail closed |
| F-IE-2 | Every retained default/literal now carries an in-code classification: Execution Context (`registry_constants.py`), Declared Built-In Behaviour (packs, SF-8), Implementation Metadata (A3-C), Operational Metadata (SF-3..6, SF-9..13, SF-7 contract epoch) |
| F-IE-3 | Fabrication sites (removed) and context sites (classified + annotated) are mechanically distinct; annotations cite the determination sections that ruled them |

## 6. Compliance statement

- Only the surfaces named in the determination were modified; no concern beyond the identity exceptions was touched (no PC-3+ work; excluded concerns untouched).
- No doctrine, ADR, or authority record was modified. `docs/adr/` untouched by this cycle.
- Meaning changes occurred only at REMOVED sites (A3-A, SF-2) and the A2 riders (§3 flag); all other changes are behaviour-neutral (constants/annotations/fixtures).
- Nothing was committed; the working tree carries this cycle's changes uncommitted alongside the accepted PC-0/PC-1/PC-2 work.
- Two prior sub-agent sessions attempted this implementation and failed on compaction; this report's implementation was completed by direct executor edits after a verified working-tree assessment (the failed agents' completed work was audited and retained where conformant).

## 7. PC-2 closure posture (question for the Authority)

The determination declares "Identity Exceptions Review COMPLETE" and dispositions A2/A3/SF, but issues no explicit PC-2 closure declaration (contrast AD-RVR-*-01 determinations, which closed PL/PC stages explicitly). PC-2 therefore remains in CONDITIONALLY ACCEPTED / PENDING CLOSURE posture. This report requests the Authority to either (a) declare PC-2 CLOSED on the strength of this implementation + validation evidence, or (b) direct any further condition. No closure is self-declared here.

**Next authority event**: Identity Exceptions Implementation Submission Review (this report), then PC-2 closure determination, then PC-3 per pathway.
