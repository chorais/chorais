# D-REAL-CHO-13 — Implementation Changes (PC-3, Discovery-To-Admission Relabel)

Commission: REAL-CHO-03 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Design basis: D-REAL-CHO-12 (rename map §2, compatibility §3, regeneration §4, mechanics §5)

---

## 1. Execution method

Changes were applied in five ordered stages, per D-REAL-CHO-12 §5. Every change is a name, label, message, docstring, key, path, or generated-asset byte. No function body, control-flow branch, validation predicate, trust classification, or federation/identity behaviour was altered. The rename script (`rename_pass.py`, stored alongside these deliverables as evidence) performed exact-string, longest-token-first replacement over an explicitly enumerated file list — no blind global replace — protecting the genuine-discovery keeps (D-11 §4 G1–G15). The pass was re-run until it reported **0 files changed** (two extra iterations were required; see §7 execution notes).

## 2. Module and file moves (content-preserving)

| Old path | New path | Kind |
|---|---|---|
| `chorais/chorais/execution/discovery.py` | `chorais/chorais/execution/admission.py` | Production module (A1) |
| `chorais/chorais/discovery_security_gate.py` | `chorais/chorais/admission_security_gate.py` | Production module (A2) |
| `chorais/tests/unit/test_registry_autodiscovery.py` | `chorais/tests/unit/test_registry_autoload.py` | Test file (T-A1) |
| `chorais/tests/unit/test_discovery_security_gate_x74.py` | `chorais/tests/unit/test_admission_security_gate_x74.py` | Test file (T-A2) |
| `chorais/tests/unit/test_discovery_security_gate_integration_x74.py` | `chorais/tests/unit/test_admission_security_gate_integration_x74.py` | Test file (T-A3) |
| `chorais/tests/unit/test_discovery_security_gate_golden_x74.py` | `chorais/tests/unit/test_admission_security_gate_golden_x74.py` | Test file (T-A4) |
| `chorais/tests/unit/test_loader_discovery_security_gate_authoritative_x841.py` | `chorais/tests/unit/test_loader_admission_security_gate_authoritative_x841.py` | Test file (T-A5) |
| `chorais/tests/unit/test_pipe_discovery_x81h.py` | `chorais/tests/unit/test_pipe_admission_x81h.py` | Test file (T-A6) |
| `chorais/tests/fastlane/test_fastlane_loader_discovery.py` | `chorais/tests/fastlane/test_fastlane_loader_admission.py` | Test file (T-A7) |
| `chorais/tests/admission/suite/test_x9_loader_discovery_enforcement.py` | `chorais/tests/admission/suite/test_x9_loader_admission_enforcement.py` | Test file (T-A8) |

## 3. Token-pass renames (D-12 §2 map applied verbatim)

Applied across `chorais/`, `chord/`, `tests/`, `scripts/` on the enumerated file list; ~82 distinct files received replacements in the first pass, with a small residual set (notably `tests/golden/x69_asset_generators.py`, 21 replacements) converted on a later re-run after the initial pass partially persisted (§7). Token coverage, all traced to D-12 §2:

- Compound tokens: `discovery_ingestion` → `admission_ingestion`; `discovery_mechanism` → `admission_mechanism`; `discovery_context` → `admission_context`; `discovery_group` → `admission_group`; `loader_discovery` → `loader_admission` (including enum `LOADER_DISCOVERY` → `LOADER_ADMISSION`, value `"loader_discovery_source"` → `"loader_admission_source"`, semantics tag `"loader_discovery_contract_preserved"`, field `loader_discovery_interactions`).
- Symbols: `DiscoveryIngestionBoundary` → `AdmissionIngestionBoundary`; `RegistryDiscoveryError` → `RegistryAdmissionError`; `DiscoverySecurityMetadata` → `AdmissionSecurityMetadata`; `run_loader_discovery_security_gate*` → `run_loader_admission_security_gate*` (all three adapter variants); `scan_entry_points` → `ingest_entry_points`; `_scan_group` → `_ingest_group`; `discovery_errors`/`_discovery_errors` → `admission_errors`/`_admission_errors`; `RuntimeRegistryHubBuilder.discover` → `.ingest`.
- Diagnostic/label tokens: `runtime.discovery.unsupported_mode` → `runtime.admission.unsupported_mode`; `call_site="discovery"` → `"admission"` (comparison sites included); X9.E003 message "Discovery rejected…" → "Admission rejected…" (code value `X9.E003` unchanged); `ADMISSION_DISCOVERY_DIAGNOSTIC_CODE` → `ADMISSION_REJECTED_DIAGNOSTIC_CODE`; `override_flags={"discovery_contract": True}` → `{"admission_contract": True}`; `autodiscovery` → `autoload` (governanceId prefix, context label, message).
- String-path tokens: `execution.discovery.` shim paths and `patch("chorais.execution.discovery…")` targets → `execution.admission.` / `chorais.execution.admission.…`; `(".discovery", …)` lazy-map keys in `execution/__init__.py`.
- Gate golden payload key `discovery_mechanism` in the moved X.7.4 golden test (T-A4) regenerated to `admission_mechanism` during the pass (per D-12 §4).

## 4. Manual residual edits (post-token-pass audit)

A same-invocation grep audit identified residuals the mechanical pass deliberately could not catch; each was edited by hand:

| Surface | Edit |
|---|---|
| `admission_conformance_report.py` expected-surface accounting label | `"discovery"` → `"admission"` (A15) |
| Hub builder method name | `runtime_hub_discover` → `runtime_hub_admission` (helper name only) |
| Provenance/snapshot builder helper | `_build_admission_discovery_metadata` → `_build_admission_metadata` |
| Precedence evaluation helpers | `_evaluate_discovery_precedence_*` → `_evaluate_loader_admission_precedence_*` |
| X.7.4 gate test docstrings | "Loader/Discovery Security Gate" prose → "Loader/Admission" |
| Shim-lifecycle test names | discovery-named test IDs → admission-named equivalents |
| Autoload test methods | `discover()` calls/assertions → `ingest()`; `discovery_runs` → `admission_runs`; call-site assertions updated |
| X.6.3 contract docstring title | "Loader/Discovery Security Gate Contract" → "Loader/Admission Security Gate Contract" |

**Post-audit state:** a final single-invocation grep over all `.py` under `chorais/`, `chord/`, `tests/`, `scripts/` for the D-11 search-term compound set (`discovery_ingestion`, `discovery_mechanism`, `loader_discovery`, `RegistryDiscoveryError`, `DiscoveryIngestionBoundary`, `DiscoverySecurityMetadata`, `run_loader_discovery`, `runtime_hub_discover`, `scan_entry_points`, `_scan_group`, `autodiscovery`, `discovery_errors`, `execution.discovery`, `discovery_security_gate`) returns **0 matches**. Remaining `discovery` occurrences are exactly the D-11 §4 deliberate keeps: trust-gate input values `source_type="discovery"` (T1), provenance source-list comments, fixture IDs (`discovery-ok`, `gov-bad-discovery`, `gov-discovery`, `discovered_llm`), and G1–G15 genuine-discovery surfaces.

## 5. Rename-map addendum (recorded against D-12 §2)

One rendered-key rename was required that D-12 §2 did not enumerate, discovered during golden regeneration:

| Old | New | Where | Justification |
|---|---|---|---|
| `"discovered_names"` (rendered snapshot key) | `"admitted_names"` | `tests/golden/x69_asset_generators.py` `render_x710_contract_wiring_snapshot()` + expected block in `test_x710_contract_wiring_golden.py` | The key names the loader's admitted provider list — pure admission semantics under ADR-0154. Rendered-key only; no runtime emission. Diff verified to contain only this key rename. |

## 6. Regenerated assets (per D-12 §4; justification ledger in D-REAL-CHO-14 §3)

| Asset | Change |
|---|---|
| `tests/golden/x69_asset_generators.py` | Token-pass renames in generated prose/snapshot builders (21 replacements) + `discovered_names` key (§5) |
| `tests/golden/governance/test_x710_contract_wiring_golden.py` | `EXPECTED_SNAPSHOT` regenerated: `admission_ingestion` block (key rename + JSON sort-key repositioning) |
| `tests/golden/governance/test_x710_matrix_conformance_golden.py` | `EXPECTED_SNAPSHOT` hash updated to the derived conformance hash of the relabelled report text (`102a0618…` → `74a32e30…`) |
| `tests/unit/test_registry_contract_matrix_runner_integration_x78.py` | Canonical conformance-hash pin updated (same derived hash; mechanical consequence of renamed report prose) |
| `docs/governance/x6-x7-contract-integration-summary.md` | Regenerated from generator (4 lines, all renamed tokens) |
| `docs/architecture/x6-canonical-registry-architecture-governance-diagrams.md` | Regenerated (2 diagram-node labels) |
| `docs/governance/x6-registry-version-compatibility-policy.md` | Regenerated (1 policy line: "evaluate at load and discovery" → "…and admission") |
| `docs/architecture/x6-x7-updated-governance-diagrams.md` | Regenerated (1 diagram-node label) |
| `docs/governance/x8-conformance-report-x69-baseline.md` | Regenerated (1 prose line + derived conformance hash) |

The five generated docs are the **only** documentation touched; they are generator-owned rendered assets whose committed bytes are pinned to their generators by golden tests, so regeneration is mandatory when generator prose renames. Recorded spec doctrine (`docs/spec/**`) and audit/design records were untouched (D-11 §4 G15, Q1).

## 7. Execution notes

- **Filesystem-view lag:** the first token-pass invocation reported ~80 files but some writes partially persisted; re-running the identical pass converted the remainder (`x69_asset_generators.py`, 21 replacements) and then reported 0 files changed twice consecutively. All audits were re-verified in single terminal invocations.
- **Lockdown manifest re-freeze** (`tests/fixtures/mvp/lockdown_manifest.json`): executed via evidence script `xm8-refreeze-REAL-CHO-03.py` (alongside these deliverables, following the loud-refreeze precedent of `tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/`). 32 edited entries re-pinned; 2 entries **replaced** because the relabel itself renamed their pinned files (`chorais/discovery_security_gate.py` → `chorais/admission_security_gate.py`; `chorais/execution/discovery.py` → `chorais/execution/admission.py`) with new-path live hashes; membership unchanged 397 → 397; `version`, `status`, `locked_surfaces` asserted unchanged; rebaseline ledger entry `real_cho_03_relabel_refreeze` recorded.
- **No aliases/compat shims** introduced (D-12 §3; PC-2 estate direction of exact naming). Zero importers existed outside the governed estate.
- **Untouched by design:** `.fugue/history/`, `.fugue/state/`, `docs/adr/`, `docs/spec/**`, `docs/audit/**`, `docs/design/**`, `docs/references/**`, `tests/results/**`, `archive/**`, trust-gate value sets (T1), diagnostic code `X9.E003`, all G1–G15 surfaces.
- **No commits performed**; the working tree remains intentionally uncommitted (whole-tree status including prior PCs: ~314 dirty paths).
