# D-REAL-CHO-8 — Validation Report (PC-2)

Commission: AUTHORITY-REAL-CHO-02-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais

---

## 1. Baselines

### 1.1 Pre-change (mandated, run before edits)

| Suite | Command | Result |
|---|---|---|
| Unit | `python -m pytest tests/unit -q -m "not slow" -p no:cacheprovider` | 9028 passed / 12 skipped (~161s) |
| Golden | `python -m pytest tests/golden -q -m "not slow" -p no:cacheprovider` | 307 passed / 19 deselected |
| Full-pipeline pair | `python -m pytest tests/full_pipeline/test_governor_blocked_pipeline_x494.py tests/full_pipeline/test_full_pipeline_harness_x490.py -q -p no:cacheprovider` | 10 passed |
| CLI | `.venv/bin/chorais registry inspect` | works (exit 0) |

### 1.2 Post-change (final, after all fixes)

| Suite | Command | Result |
|---|---|---|
| Unit | same as above | **9021 passed / 12 skipped** (161.8s) |
| Golden | same as above | **307 passed / 19 deselected** (17.8s) |
| Full-pipeline pair | same as above | **10 passed** |
| Full-pipeline directory | `pytest tests/full_pipeline -q -p no:cacheprovider` | 94 passed / 247 subtests |
| Collateral | `pytest tests/fastlane tests/dark tests/admission tests/memory tests/mvp -q -m "not slow" -p no:cacheprovider` | **965 passed / 23 deselected** / 448 subtests (33.3s) |
| CLI | `.venv/bin/chorais registry inspect` | works (exit 0) |
| Core hash spec | `.venv/bin/python scripts/generate_core_artefact_hashes.py` | exit 0; `validation: ok`; spec byte-identical to committed spec |
| Identity enforcement | `pytest tests/unit/test_x13_core_impl_enforcement.py tests/fastlane/test_x13_core_fastlane.py tests/fastlane/test_x13_3_pipes_fastlane.py -q` | 19 passed |

---

## 2. Delta accounting

### 2.1 Unit: 9028 → 9021 (−7) — FULLY EXPLAINED

- Deleted `tests/unit/test_semver_registry_compatibility.py`: **−17 tests** (the file encoded the removed
  semver aliasing/compatibility-shim behaviour; mandate item 3 removes the behaviour, no fail-closed
  successor exists in that file).
- Added `tests/unit/test_registry_version_exactness.py`: **+10 tests** (fail-closed versioning and exact
  matching semantics).
- Net: 9028 − 17 + 10 = 9021. **Zero unexplained deltas.**

### 2.2 Golden: 307 → 307 — EQUAL

One golden snapshot was regenerated (see §3); the test count is unchanged because the X710 golden asserts a
regenerated expected snapshot rather than adding/removing cases. 19 deselected both runs.

### 2.3 Full-pipeline pair: 10 → 10 — EQUAL. Directory: 94 passed / 247 subtests.

### 2.4 Collateral suites — no pre-change baseline was captured for these in this session

(not mandated; first run happened post-change). The initial post-change run produced **60 failures**; every
failure was individually diagnosed, attributed, and resolved. Final state: **965 passed, 0 failed**. The
attributions:

| Cluster | Count | Cause | Resolution |
|---|---|---|---|
| `tests/mvp/test_xm8_lockdown.py` (XM8 lockdown manifest) | 30 subtests | Frozen file hashes covered exactly the PC-1/PC-2-modified files (29 changed hashes + 1 path deleted by the PC-1 adapter move) | Manifest re-froze 29 hashes, dropped the 1 deleted path; verified every changed path is a legitimately modified file (no unrelated drift) |
| `tests/fastlane/x1011/*` execution/CLI/LSP/viability/consistency/typed-errors/snapshot-authority/provider-minimal | 17 | Fastlane scena fixtures lacked declared `version` → `ScenaMetadataError` (fail-closed conversion) | `_helpers.py` ScenaConfig declares `version="1.0.0"` |
| `tests/memory/test_capability_runtime.py` | 9 | Memory registrations lacked declared versions → `RegistryIdentityVersionError`; one assertion expected the old default `1.0.0` | Fixtures declare `identity_version="1.0.0"`; file convention aligned |
| `tests/fastlane/x1011/test_fastlane_x12_*`-adjacent (see cluster above) | — | — | — |
| `tests/admission/suite/test_x9_loader_discovery_enforcement.py`, `tests/admission/test_x9_enforcement_stability_sweep.py` | 2 | `_FakeEntryPoint` lacked `version`; the new fail-closed EP check fires before the dark-governance gate, so X9.E003 was never emitted | Fake entry points declare `version="1.0.0"` (security-gate path preserved and still exercised) |
| `tests/memory/test_governance_surface.py` | 1 | Projection test declared `identity_version="1.0"` but asserted `1.0.0` (transform inconsistency) | Declarations aligned to the file convention `1.0.0` |
| `tests/mvp/ensemble/test_x10n2_migration_integration.py` | 1 | Provider bundle registration lacked declared version (production fail-closed conversion) | Ensemble loader propagates the bundle's schema-validated `ProviderMetadata.version` (D14) |
| `tests/mvp/ensemble/test_workspace_cli_integration_x10n3.py` | 1 | Workspace manifest assets lacked versions (production fail-closed conversion) | `with_workspace_assets` reads declared manifest versions; fixture manifest declares `"version": "1.0.0"` |
| `tests/mvp/hub/test_hub_snapshot_golden_x117.py` | 1 | ScenaConfig lacked version + registration kwarg inconsistent with category hook | ScenaConfig declares `version="1.0.0"`; kwarg aligned |
| `tests/mvp/scena/test_scena_e2e_golden_x1111.py` | 1 | ScenaConfig fixture lacked version | Declares `version="1.0.0"` |
| `tests/fastlane/test_x13_4_pipe_chains_fastlane.py` | 1 | False-positive `identity_version` kwarg on `PipeChainRegistry.register` (not a fail-closed surface) | Kwarg removed (chain version is declared in `chain_contract`) |

**Zero unexplained deltas remain.** All conversions are the expected fail-closed behaviour of mandate items
1–2 applied to test fixtures and two production surfaces (ensemble loader, workspace-asset loader) that the
unit suite does not reach.

### 2.5 Mid-session blocker — core hash spec (resolved)

`scripts/generate_core_artefact_hashes.py` exited 1 ("identity hash mismatch for clusters/personareplay@1.0")
after the first regeneration. Diagnosis (evidence preserved in D-REAL-CHO-5 D15):

- The spec's `sha256` values have always matched `compute_identity_hash` (sha256 of `serialize_identity`) —
  verified against the committed HEAD spec **and** by executing the HEAD code in a temporary worktree.
- `regenerate_core_hashes.py` wrote `canonical_hash(identity)` (a different, replay-facing function) — a
  pre-existing latent inconsistency: the committed spec could never satisfy the generator's own
  `canonical_hash` validation.
- All enforcement surfaces (wrapper script, `tests/fastlane/test_x13_core_fastlane.py` tamper-detection,
  `tests/fastlane/test_x13_3_pipes_fastlane.py` spec-drift) use `compute_identity_hash`.

Resolution: aligned the generator's write and validation to `compute_identity_hash`; regenerated. The spec
file is **byte-identical to the committed HEAD spec** (identity payloads unchanged; `generated_at`
preserved), so there is no spec content change. `tests/unit/test_x13_core_impl_enforcement.py` and both
fastlane X13 files pass (19/19).

---

## 3. Goldens regenerated (identity contract transition — authorised)

| Golden | Reason |
|---|---|
| `tests/golden/governance/test_x710_contract_wiring_golden.py` — `EXPECTED_SNAPSHOT` | Diff is exactly the removal of the alias-ghost keys `clusters:Review@1.0.0` and `personas:Analyst@1.0.0` (duplicate entries produced by alias resolution alongside the declared `@1.0` keys). Direct evidence of mandate item 3 (de-aliasing). |

No other golden was regenerated. No golden changed for unrelated drift (golden suite count identical,
307/307).

## 4. Tripwire manifests updated

- `tests/fixtures/mvp/lockdown_manifest.json`: 29 file hashes re-frozen, 1 deleted path removed. Every
  affected path is a PC-1/PC-2-modified file; verified exhaustively against the working-tree change list
  (§2.4 row 1).

## 5. Doctrine ambiguities ROUTED TO AUTHORITY (recorded in D-REAL-CHO-5 §5)

- **A1** — scena run_id versionless keys (conservative reading implemented: version from declared
  `ScenaConfig.version`, key unchanged).
- **A2** — absent-namespace `"workspace"` default (unchanged; successor-commission item).
- **A3** — plugin/entry-point version declaration surface (conservative fail-closed implemented for the
  whole discovery surface, D13; pack-level implied-version doctrine question remains).
- **A4** — versionless scena invocation targets vs the fail-closed identity probe (conservative local
  reading implemented: `@`-carrying keys probed strictly, versionless keys skipped; grammar cannot express
  versions and addressability is excluded; recorded with evidence).

## 6. AC evidence mapping

| AC | Evidence |
|---|---|
| **AC-RCHO2-1** — silent version defaults removed | `split_name_and_version` `"1.0"` fallbacks removed; `getattr(ep,"version","1.0.0") or "1.0.0"` and hardcoded `"1.0.0"` construct default removed; sutarti phantom `"0.0.0"` fallbacks removed; Ollama transport kwarg now required; ensemble/workspace loaders propagate only *declared* versions (D14). Inventory: D-REAL-CHO-5 §1. |
| **AC-RCHO2-2** — absent versions fail closed | `RegistryIdentityVersionError` raised on absent/unresolvable versions at registration, discovery, identity resolution; `ScenaMetadataError` for versionless `ScenaConfig`; manifest diagnostics for versionless manifests; sutarti `E-SUT-REG-VERSION`. Error mapping: D-REAL-CHO-5 §3. Tests: `test_registry_version_exactness.py` (incl. `test_versionless_registration_raises`), 19 X13 enforcement tests. |
| **AC-RCHO2-3** — semver aliasing removed | Exact-match lookups; no variant expansion in resolver (`chord/cli_helpers/persona_resolver.py`, `cognition/registry/resolve.py`); X710 alias-ghost keys gone; aliasing test file deleted, exactness file added. D-REAL-CHO-5 D8/D9. |
| **AC-RCHO2-4** — identity triple canonical | `canonical_entry_identity` / `build_identity_contract` resolve `{namespace, name, version}` with explicit version everywhere identity is constructed; schema v2; inconsistency raises. D-REAL-CHO-5 §1.3/D4/D5. |
| **AC-RCHO2-5** — identity contract transition documented | This report §2.5/§3; D-REAL-CHO-7 §1.3/§5; D-REAL-CHO-5 D4/D12/D15 (schema v1→v2, hash instability, spec tooling alignment). |
| **AC-RCHO2-6** — no concerns beyond PC-2 modified | Excluded surfaces untouched (addressability, consultation, trust, discovery doctrine, federation, replication, family constructs; ADR-0151 rendering unchanged; `replay_contract.py` untouched). Change inventory D-REAL-CHO-6 §10; compat "did NOT change" D-REAL-CHO-7 §3. One recorded out-of-scope residue (chord stdlib fabricated version) is flagged, not changed. |
| **AC-RCHO2-7** — PC-2 complete | All five mandate items implemented; all mandated suites green post-change (§1.2); delta accounting closes to zero unexplained (§2); deliverables D-REAL-CHO-5/6/7/8 written. |

## 7. Exit condition

**Zero unexplained deltas.** Every pre/post count difference is attributed (§2.1–§2.4), the mid-session
blocker is resolved with documented evidence (§2.5), goldens regenerated are enumerated with cause (§3),
and doctrine ambiguities are routed rather than locally decided (§5).
