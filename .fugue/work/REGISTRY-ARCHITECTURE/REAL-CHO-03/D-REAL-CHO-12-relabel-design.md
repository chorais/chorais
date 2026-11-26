# D-REAL-CHO-12 — Relabel Design (PC-3, Discovery-To-Admission Relabel)

Commission: REAL-CHO-03 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais

---

## 1. Design principle

Pure relabel: every change is a name, label, message, docstring, or documentation token. Logic, control flow, ordering, validation outcomes, trust classification, identity behaviour, and federation behaviour are untouched. Where a renamed token is *emitted* (boundary labels, payload keys, diagnostics, prose in generated assets), the consuming golden/decision records are regenerated with recorded justification (§4) — the emission sites and their shapes are unchanged, only the label bytes differ.

## 2. Rename map (old → new)

### 2.1 Modules

| Old | New | Rationale |
|---|---|---|
| `chorais/execution/discovery.py` | `chorais/execution/admission.py` | The loader module IS the admission pipeline (A1). No importers outside `chorais/`, `tests/`, `scripts/`; all import sites updated; no alias retained (estate de-aliasing direction set by PC-2). |
| `chorais/discovery_security_gate.py` | `chorais/admission_security_gate.py` | X.7.4 gate is the admission security stage (A2). |

### 2.2 Classes / functions / properties

| Old | New |
|---|---|
| `DiscoveryIngestionBoundary` | `AdmissionIngestionBoundary` |
| `RegistryDiscoveryError` | `RegistryAdmissionError` |
| `DiscoverySecurityMetadata` | `AdmissionSecurityMetadata` |
| `run_loader_discovery_security_gate_authoritative` | `run_loader_admission_security_gate_authoritative` |
| `run_loader_discovery_security_gate` (X.6.3 contract fn) | `run_loader_admission_security_gate` |
| `run_discovery_security_gate_shadow` / `_canonical` / `_authoritative` (adapter) | `run_admission_security_gate_shadow` / `_canonical` / `_authoritative` |
| `RuntimeRegistryHubBuilder.discover(...)` | `RuntimeRegistryHubBuilder.ingest(...)` |
| `RegistryExtensionLoader.scan_entry_points` / `RegistryCategoryLoader.scan_entry_points` | `ingest_entry_points` |
| `_scan_group` | `_ingest_group` |
| `discovery_errors` property / `_discovery_errors` attr | `admission_errors` / `_admission_errors` |
| `RegistryPrecedenceLayer.LOADER_DISCOVERY` | `RegistryPrecedenceLayer.LOADER_ADMISSION` |
| `ADMISSION_DISCOVERY_DIAGNOSTIC_CODE` | `ADMISSION_REJECTED_DIAGNOSTIC_CODE` |
| `TestDiscoveryAuthoritativeIntegration` / `TestRegistryDiscoveryError` / `TestBuilderDiscoveryErrors` / `TestPluginPipeDiscovery` / `TestDV1Discovery` (partial) | Admission-named equivalents |

### 2.3 Emitted labels, payload keys, values

| Old | New | Note |
|---|---|---|
| `boundary="discovery_ingestion"` | `boundary="admission_ingestion"` | Boundary label (C-7 divergence). Value renamed everywhere emitted and asserted. |
| `"discovery_mechanism"` (payload key + dataclass field + kwarg) | `"admission_mechanism"` | Record field label. **Values** (`entry_point_scan`, `runtime_hub_builder`, `shim_coercion`, `stdlib_ingestion`, `runtime_hub_construction`, `workspace_overlay`, `scena_registry_overlay`, `loader_ingestion`) unchanged. |
| `"discovery_context"` (provenance field/key) | `"admission_context"` | |
| `"discovery_group"` (gate payload field) | `"admission_group"` | |
| `layer="loader_discovery"` / `environment="loader_discovery"` / `RegistryPrecedenceLayer` value `"loader_discovery_source"` | `loader_admission` / `loader_admission` / `"loader_admission_source"` | |
| `"loader_discovery_contract_preserved"` (federation semantics tag) | `"loader_admission_contract_preserved"` | |
| `loader_discovery_interactions` (field) | `loader_admission_interactions` | |
| `call_site="discovery"` + `if call_site == "discovery"` | `call_site="admission"` / `== "admission"` | Other call-site values (`loader`, `hub`, `provider`, `persona`, `envelope`) unchanged. |
| X9.E003 message `"Discovery rejected due to governed metadata violation"` | `"Admission rejected due to governed metadata violation"` | Diagnostic code value `X9.E003` unchanged (stable recorded code). |
| `runtime.discovery.unsupported_mode` | `runtime.admission.unsupported_mode` | |
| `shim_path="execution.discovery.…"` / patch targets `chorais.execution.discovery.…` | `execution.admission.…` / `chorais.execution.admission.…` | |
| `override_flags={"discovery_contract": True}` | `{"admission_contract": True}` | Flag is a boolean label in `ShimLifecycleContext.shim_override_flags`; no matching consumer on the old key found. |
| `governanceId` prefix `"autodiscovery:"`, `context="registry_autodiscovery"`, message `"…autodiscovery payload…"` | `"autoload:"`, `"registry_autoload"`, `"…autoload payload…"` | No external assertion on the prefix (verified D-11 §2.2). |
| X69 prose/sections: `discovery_loader` var, section key `"discovery_ingestion"`, "Discovery Loaders", "Loader and Discovery", "Discovery ingestion uses …", "loader/discovery", "Discovery security evaluation" | `admission_loader`, `"admission_ingestion"`, "Admission Loaders", "Loader and Admission", "Admission ingestion uses …", "loader/admission", "Admission security evaluation" | Generated-asset prose; regeneration justified §4. |
| Docstrings/comments: "auto-discovery", "discovery loaders", "loader/discovery gate", "entry-point discovery requires a declared version", "versionless discovery fails closed", "during discovery is not …" | admission/autoload equivalents | Prose only. |
| X.6.3 docstring title "Loader/Discovery Security Gate Contract" | "Loader/Admission Security Gate Contract" | Code docstring only; recorded spec docs untouched (D-11 Q1). |

### 2.4 Deliberately NOT renamed (recorded)

| Token | Why |
|---|---|
| `source_type="discovery"` value in gate trust sets; `"discovery"` in `_KNOWN_SOURCE_TYPES`-style value sets; gate docstring value table | Trust **input vocabulary**: renaming an accepted value could alter trust classification for external callers passing the legacy value — violates "no trust behaviour changes" (D-11 §5 T1). Zero in-estate producers (verified). |
| `evaluate_security_shadow` / `evaluate_security_canonical` | Already admission-neutral names; no discovery token. |
| All G1–G15 genuine-discovery surfaces (D-11 §4) | Not ingestion behaviour. |
| Golden X69/X710 **section key semantics** — key `"discovery_ingestion"` renamed to `"admission_ingestion"` but section position, shape, and ordering unchanged. |
| `tests/results/**`, `archive/` recorded outputs | Historical records. |
| Diagnostic code value `X9.E003` | Stable recorded conformance code. |

## 3. Compatibility strategy

- **No aliases.** PC-2 established the estate direction of exact naming with fail-closed exactness; introducing deprecated shims would contradict it. All renamed symbols are internal to the governed estate (verified: zero importers outside `chorais/`, `chord/`, `tests/`, `scripts/`; `pyproject.toml` references none of the renamed module paths).
- **Module moves** are executed as delete+create at the new path (git sees rename via content match; working tree is intentionally uncommitted so no git action is taken by this commission).
- **Test IDs change** for renamed files (8 files) — recorded in D-REAL-CHO-14 delta accounting; test counts unchanged.
- **`tests/fixtures/mvp/lockdown_manifest.json`** freezes production-file hashes: renamed modules change paths; every *edited* frozen file's hash changes. Manifest re-frozen for exactly the PC-3-touched file set, with justification (same discipline as PC-2 §2.4/§4).

## 4. Regeneration plan (goldens / decision records)

| Record | Why regeneration is required | Method |
|---|---|---|
| `tests/golden/governance/test_x710_contract_wiring_golden.py` `EXPECTED_SNAPSHOT` | Snapshot is rendered from runtime-emitted labels; boundary key `"discovery_ingestion"` → `"admission_ingestion"` flows into the rendered wiring snapshot | Render via `render_x710_contract_wiring_snapshot()` post-rename; replace `EXPECTED_SNAPSHOT` byte block; diff must contain only the renamed label tokens |
| `tests/golden/x69_asset_generators.py` embedded snapshots | Section key, `admission_loader`-derived names, and architecture-prose blocks are generated from renamed surfaces | Re-render generated asset sections post-rename; replace embedded expected blocks; diff review limited to renamed tokens |
| `tests/unit/test_discovery_security_gate_golden_x74.py` embedded golden payload | Payload key `discovery_mechanism` → `admission_mechanism` | Regenerate payload dict; diff limited to key rename |
| Governance/federation metadata bridge goldens (X76/X79 embedded expectations, if keyed) | `boundary`/context label tokens | Same method |
| Decision-log records | The runtime decision log appends to `~/.chorais/logs/enforcement.log` (outside the repo) — no repo-committed decision-log store exists to regenerate. The recorded *conformance* accounting surface (`admission_conformance_report.py` expected-surface label `"discovery"` → `"admission"`) is a code label, covered by §2.3; its test expectations updated in step. Recorded justification: no repository-resident decision-log regeneration is possible or required; the only recorded decision-log artefacts are historical session records under frozen `.fugue/history/` (untouched). |

**Regeneration justification (blanket, per-change verified):** every regenerated byte diff must be attributable to a token in the §2 rename map. Any unrelated diff = regression, to be fixed, not regenerated around.

## 5. Execution mechanics

1. Order-preserving token replacement script (exact-string, longest-token-first) applied to an explicit, enumerated file list — no blind global replace (protects G1–G15). Script stored alongside deliverables as evidence.
2. `git mv`-equivalent via `move_path` for the 8 test files and 2 production modules (content-preserving), then in-place token edits.
3. Post-rename: `python -c "import chorais.execution.admission, chorais.admission_security_gate"` smoke; `grep -rn` residual-token audit (expected residuals = §2.4 deliberate keeps only).
4. Fix all test failures attributed to renames; regenerate goldens per §4.
5. Re-freeze lockdown manifest for touched files; run XM8 lockdown test.
6. Full validation battery (D-REAL-CHO-14).

## 6. Risk register

| Risk | Mitigation |
|---|---|
| Token bleed into genuine-discovery surfaces | Explicit file list; post-hoc residual audit of every remaining `discovery` occurrence against D-11 §4 |
| Trust behaviour drift via value sets | §2.4 hard keep; trust-gate value sets untouched; X9 sweep + X74 gate tests validate classification unchanged |
| Golden over-regeneration (masking real diffs) | Blanket justification rule §4 |
| Hidden string-keyed consumers (patch targets, matrix bindings, manifest hashes) | Patch-target grep (`execution.discovery`), matrix runner path list, manifest re-freeze, canon-check smoke |
| Test-count deltas | Only from file renames (IDs, not counts); delta accounting in D-REAL-CHO-14 |
