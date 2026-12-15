# WS1-PHASE2-RECORD

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Executor: Zed
Tranche: CHORAIS-MVP-ER-01 · Workstream WS-1
Phase: 2 — Plugin admission (Class A: CS-P3 version carrier, CS-P2 manifest loader — COMPLETE; CS-P1 distribution BUILT, admission-blocked pending Authority ruling — see §3)
Classification: Implementation record (evidence for D3/D9 and closure assessment)
Freeze evidence: see `WS1-FREEZE-DIGEST-LEDGER.md` §I-3 / §I-3-A1
Manifest status: `tests/fixtures/mvp/lockdown_manifest.json` UNTOUCHED (consolidated re-freeze pending)

---

## 1. A-1 three-source version carrier — COMPLETE

Per commission §3 (A-1) and CS-P3 of the ratified CS-B grant.

### 1.1 Implementation (`chorais/execution/admission.py` — I-3, XM8-pinned)

- Added `split_name_and_version` to the `chorais.core_identity` import (`core_identity.py` unpinned, unmodified).
- Added module-level `_resolve_entry_point_identity_version(ep, *, subject)` implementing the three-source carrier:
  1. **Name-encoded declaration (authoritative):** `ep.name` must be `Name@Version` (`split_name_and_version`).
  2. **Distribution cross-validation:** `ep.dist.version` present and exactly equal to the name-carried version (exact string equality; `1.0` is never widened to `1.0.0`).
  3. **Manifest agreement:** deferred to CS-P2 / the admission wiring (see §2).
  - Fail-closed `RegistryIdentityVersionError` on missing/empty/inconsistent. No default, no aliasing, no distribution-metadata substitution for an absent declaration.
- Replaced the version-sourcing expressions at both gate sites: `RegistryExtensionLoader._load_entry_point` (~`:612`, subject `"plugin"`) and `RegistryCategoryLoader.ingest_entry_points` (~`:953`, subject `"registry-provider"`). The version gate precedes the security gate (pre-existing ordering; the X8419 signature gate still blocks before import — see §1.3).
- Module docstring entry-point conventions updated to `Name@Version` form.
- **Error-message contract:** `"declares no version"` and `"fail-closed versioning"` substrings are load-bearing (asserted by `test_ecosd_plugin_substrate_real_wired.py:166–167`) — preserved.
- Digests (ledger §I-3): original `94c5e016…10d0c` → resulting `d66fdfa9…cdc7a`. Manifest untouched.

### 1.2 Test-double updates (recorded batch, ST-11 attribution)

A-1 §3.5: "Existing tests using synthetic `ep.version` attributes SHALL be updated to exercise the canonical carrier."

| File | Change |
|---|---|
| `tests/unit/test_registry_autoload.py` | `_make_ep`/`_make_ep_broken` emit `Name@Version` + `ep.dist = SimpleNamespace(version=…)`; `ep.version` removed. 10 assertions updated to versioned bucket keys. `test_static_takes_precedence_over_admitted_same_name` **restored to a real collision** (static key `llm@1.0.0`, `identity_version="1.0.0"`) — under A-1 keys carry versions, so the unversioned form had become vacuously passing; static registrations resolve versions through the same exact-match path (`resolve_identity_version`), requiring `identity_version` to equal the name-carried version. |
| `tests/unit/test_pipe_admission_x81h.py` | `_make_ep`/`_make_broken_ep` emit `name@1.0` + `ep.dist`; broken double keeps version-gate pass so failure surfaces at `.load()` (ImportError → X7B98) as designed. 4 assertion sites versioned (`plugin.echo@1.0`). Pipe payload `version: "1.0"` (read from payload, not `ep`) unaffected. |
| `tests/unit/test_registry_category_loader_x410.py` | `_make_ep` emits `name@1.0` + `ep.dist`; 1 assertion versioned (`bad_provider@1.0`). Category key derivation (`registries["tools"]`) already base-name-based — unaffected. |
| `tests/unit/test_loader_admission_security_gate_authoritative_x841.py` | Caught by full suite (not the `entry_points`-patch sweep: it calls `_load_entry_point` directly). Double still used synthetic `ep.version` + versionless name; under A-1 the version gate fired first, converting the intended X8419 signature rejection into a version error. Updated to the canonical carrier (`unsafe_plugin@1.0.0` + `ep.dist`). Intent unchanged — X8419 block-before-import still proven (`ep.load` AssertionError side-effect). **Full-suite attribution: green at baseline (9858/0) → Phase-2-caused → green.** |

Sweep evidence: grep for `patch("chorais.execution.admission.entry_points")` across `tests/` returns only the first three files; the fourth was found by the full suite. No other mocked entry-point doubles exist.

### 1.3 Additive conformance tests

`tests/unit/test_ws1_version_carrier.py` (new, Class A) — 7 tests:

- Exact-match admission under versioned identity (`probe@0.1.0`), `entry_point_versions` recorded.
- **No-normalisation:** `carrier@1.0` admitted exactly as declared, never present as `carrier@1.0.0`.
- Five fail-closed negatives: versionless name; empty `@` version; missing `dist.version`; exact-mismatch (`1.0.0`/`1.0.1`); distribution metadata **never substitutes** for an absent name declaration. All assert `RegistryIdentityVersionError` as cause plus the load-bearing message substrings.

### 1.4 Validation

- Targeted: `test_registry_autoload.py` 34 passed; autoload+pipe+category+real-wired 52 passed; carrier tests 7 passed.
- **Full unit suite post-A-1: 9865 passed, 12 skipped, 0 failed** (baseline 9858 + 7 new carrier tests). `tests/mvp` residual unchanged (14 expected: 13 XM8 + 1 xm7 fingerprints).

**A-1: RESOLVED AND IMPLEMENTED WITHIN AUTHORISED SURFACE.** Stop conditions: none triggered.

---

## 2. CS-P2 canonical YAML manifest loader — COMPLETE

Per commission §6 (A2) and CS-P2 of the ratified CS-B grant: minimal YAML-to-`PluginManifest` loader, unpinned area, feeds `admit_plugin` unchanged, grants no execution authority.

### 2.1 Implementation

New module `chorais/execution/plugin_manifest_loader.py` (unpinned; not in the lockdown manifest; no frozen-API surface touched):

- `load_plugin_manifest(path) -> PluginManifest` — `yaml.safe_load` (pyyaml already a core dependency); fail-closed on: unreadable file, invalid YAML, non-mapping document, missing required keys (`name`/`version`/`namespace`), **unknown top-level keys** (no silent key drop — EBC-1A), non-string identity values (a YAML float `version: 1.0` is refused, never coerced — exact-match versioning), non-mapping optional fields, non-mapping registration items. Optional keys: `metadata`, `declarations`, `registrations` (list of mappings → tuple), `distribution`.
- `enforce_manifest_version_agreement(manifest, *, entry_point_name, distribution_version)` — the **D9 §3.3 manifest-agreement leg**: manifest `name` == entry-point base name, manifest `version` == name-carried version == distribution version; all exact string equality; fail-closed `PluginManifestVersionAgreementError` otherwise. Consumes the identity already validated by the A-1 gate.
- Module docstring states the authority boundary: the loader produces the admission artefact only; admission authority, governance and registry-commit semantics remain inside `admit_plugin` and the canonical admission mechanisms; loading a manifest registers, activates or invokes nothing.
- `plugin_manifest_contract.py` / `plugin_admission.py` / `core_identity.py`: **unmodified** (matches readiness D2 "no change expected").

### 2.2 Additive conformance tests

`tests/unit/test_ws1_plugin_manifest_loader.py` (new) — 19 tests:

- Minimal + full manifest loading with exact fields; registrations as tuple of mappings.
- Fail-closed parsing: missing required key; unknown top-level key (EBC-1A); non-mapping document; invalid YAML; unreadable path; non-string version (float not coerced); empty identity value; non-mapping optional field; non-mapping registration item.
- D9 agreement: three-leg agreement passes; manifest-version / manifest-name / distribution-version disagreement fails; missing distribution version fails; versionless entry-point name fails.
- **Canonical-pipeline integration:** loaded + agreed manifest admits through `admit_plugin` → `InMemoryPluginRegistrySink`, identity `probe@0.1.0`, registration inherits plugin version `0.1.0` (§6.7), `plugin_origin` stamped with namespace `plugins`; disagreeing manifest is refused before any registration (fail-before-write preserved).

### 2.3 Validation

`tests/unit/test_ws1_plugin_manifest_loader.py`: 19 passed. Full-suite consolidation joins the next batch run.

**CS-P2: IMPLEMENTED WITHIN AUTHORISED SURFACE.** Stop conditions: none triggered.

---

## 3. CS-P1 `chorais-probe` distribution — BUILT AND COMPONENT-VALIDATED; BLOCKED AT AUTHORITATIVE SECURITY GATE (ST-10) — **NOW DISPOSITIONED**

Per commission §6 (Class A1) and CS-P1 of the ratified CS-B grant. The distribution is fully built and component-validated; **real-install admission through the canonical entry-point scan fails at the authoritative loader security gate (X8419)**. Correction requires modification of a certified surface beyond the CS-P3 version-carrier-only scope. **Recorded as a stop condition and Authority decision input. No code workaround applied.**

**DISPOSITION (supersedes the stop, does not rewrite it):** the Authority ruled AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/`): **D-OPT-1 SELECTED with a provenance-aware LOCAL-DEVELOPER restriction** (ruling §2/§7/§13). The blocker evidence below is preserved verbatim as the ruling's evidentiary basis; the authorised correction is the bounded I-11 provider-loader extension recorded in §6.

### 3.1 What was built (all new, unpinned; no XM8-pinned file touched; freeze ledger unchanged)

- `distributions/chorais-probe/pyproject.toml` — name `chorais-probe`, version `0.1.0`, no dependencies (stdlib only; never imports `chorais`), entry-point group `chorus.providers`, quoted key `"probe@0.1.0" = "chorais_probe.adapter:ProbeProviderAdapter"`, package-data for `plugin_manifest.yaml` + `data/*.txt`.
- `distributions/chorais-probe/src/chorais_probe/operations.py` — the four SP operations (`system_name` / `greet` / `read_fixture` / `delayed_echo`), all via `subprocess.run` with **fixed argv forms, `shell=False`** (no caller-controlled shell interpolation): `uname -s`; `printf "Hello %s" <value>`; `cat <importlib.resources-derived fixture path>` (never caller-controlled); `sleep <delay>; printf %s <identifier>`. Fail-closed typed validation: unknown operation loud (`ProbeOperationError`, EBC-1A), unexpected arguments loud, `delay` bounded `[0, 10.0]` with bool rejection, exit status preserved as failure evidence.
- `distributions/chorais-probe/src/chorais_probe/adapter.py` — `ProbeProviderAdapter` (bare no-arg-instantiable class, duck-types the `ProviderAdapter` seam `invoke`/`capabilities` from `chorais/providers/adapter.py:48–54`). Invocation contract for the Phase-3 bridge: `request.parameters["operation"]` + `request.parameters["arguments"]`; any other parameters key fails closed (`ProbeResultContractError`); `request.metadata["invocation_id"]` echoed into `raw_output`/`metadata`; returns a `ProbeResult` mirroring the canonical response field shape (`provider_name`, `model_name`, `output_text`, `raw_output`, `latency_ms`, `metadata`) with probe provenance attached.
- `distributions/chorais-probe/src/chorais_probe/provenance.py` — deterministic SP-10 provenance record (no timestamps): `chorais-probe` / `probe@0.1.0` / `plugins` / `chorus.providers` / A-1 three-source note.
- `distributions/chorais-probe/src/chorais_probe/plugin_manifest.yaml` — `name: probe`, `version: "0.1.0"`, `namespace: plugins`, one registration `probe.provider` (category `provider`) with entry-point/adapter/operations payload, `distribution_id: chorais-probe`.
- `distributions/chorais-probe/src/chorais_probe/data/probe_fixture.txt` — fixed packaged fixture (`fixture_id: probe-fixture-01`).
- `distributions/chorais-probe/src/chorais_probe/__init__.py` — exports incl. `__version__ = "0.1.0"`.
- `distributions/chorais-probe/README.md` — three-source identity table, operations table, invocation contract, manifest-admission notes.
- `tmp/validate_probe_install.py` — real-install validation harness (kept as evidence; referenced below).

### 3.2 Component test evidence

- `tests/unit/test_ws1_probe_adapter.py` (new, Class A): **26 tests + 15 subtests, all passing** (0.22 s standalone; 0.42 s in the combined run) — four operations, argument fidelity, zero-argument ops, bounded-delay negatives, unknown-op and unexpected-arg loud failures, exit-status preservation, invocation-contract fail-closed behaviour, provenance attachment.
- `tests/unit/test_ws1_probe_manifest_admission.py` (new, Class A): **all passing** — packaged manifest loads via the CS-P2 loader; `enforce_manifest_version_agreement` passes for `probe@0.1.0` / `0.1.0`; `admit_plugin` → `InMemoryPluginRegistrySink` succeeds (identity `probe@0.1.0`, §6.7 version inheritance, `plugin_origin` stamped, namespace `plugins`); negatives (manifest/version disagreement, distribution disagreement, `probe@0.1` never normalised, missing distribution leg) all fail closed `PluginManifestVersionAgreementError`.
- Per-file counts: adapter **26 tests + 15 subtests**; manifest admission **9 tests**.
- Combined Phase-2 targeted run: **61 passed + 15 subtests** (adapter + manifest admission + version carrier + manifest loader).
- **Full unit suite post-CS-P1: 9919 passed, 12 skipped, 0 failed, 254 subtests passed** (2:47). Delta attribution exact: 9865 post-A-1 + 19 (CS-P2 loader, §2.3 consolidation) + 26 (probe adapter) + 9 (probe manifest admission) = 9919; no unexplained delta; zero regressions. `tests/mvp` residual unchanged (14 expected: 13 XM8 + 1 xm7 fingerprints).

### 3.3 Packaging validation (real mechanism, not test doubles)

- `uv build --wheel distributions/chorais-probe --out-dir /tmp/probe-wheel` → `chorais_probe-0.1.0-py3-none-any.whl`. Setuptools emits a **warning-only** pattern notice (`Entry point 'probe@0.1.0' does not follow recommended pattern`); the `@` survives intact in the wheel's `entry_points.txt` (`probe@0.1.0 = chorais_probe.adapter:ProbeProviderAdapter`) — verified inside the wheel, not trusted from the warning.
- `uv pip install --python .venv/bin/python --no-deps --target /tmp/probe-target <wheel>` installs cleanly.
- `PYTHONPATH=/tmp/probe-target .venv/bin/python tmp/validate_probe_install.py` establishes:
  - **A-1 sources 1+2 validated against the real packaging mechanism:** real `importlib.metadata.entry_points(group="chorus.providers")` → `['probe@0.1.0']`; `ep.dist.name == "chorais-probe"`; `ep.dist.version == "0.1.0"`.
  - **A-1 gate passes on real EntryPoints:** canonical `RegistryExtensionLoader` records `entry_point_versions == {'probe@0.1.0': '0.1.0'}`.
  - **BLOCKED:** the authoritative security gate rejects the real entry point; `providers` ends empty and the script asserts/ exits 1 (see §3.4).

### 3.4 The blocker — X8419 authoritative security gate rejects every real pip-installed distribution (ST-10)

Exact observed evidence (validation script output):

```
load_errors: [RegistryAdmissionError("Failed to load 'providers' adapter from entry point 'probe@0.1.0': Missing or unverified loader signature; Missing provenance chain for authoritative loader gating")]
```

Root-cause analysis (read-only inspection; no file modified):

1. `RegistryExtensionLoader._load_entry_point` (`chorais/execution/admission.py:626–642`, non-pipe categories) always constructs a **full authoritative gate payload** containing the envelope keys `metadata`, `provenance_chain`, `signature_status`, `signature_authority` (via `getattr(ep, …)` with fallbacks).
2. `_is_authoritative_loader_envelope` (`chorais/admission_security_gate.py:575–584`) triggers on **key presence**, not values — so the strict fail-closed X841x path **always** applies to provider entry-point scans.
3. Real `importlib.metadata.EntryPoint` objects carry **no** `provenance_chain` / `signature_status` / `signature_authority` attributes, so the payload receives `provenance_chain=[]`, `signature_status="missing"`, `signature_authority=""` → strict checks X8412 (missing/unverified signature) and X8415 (empty provenance chain) both fail → pre-load X8419 block; `ep.load()` never runs.
4. **No sanctioned producer of signing/provenance evidence exists anywhere in the estate:** grep of `scripts/` (incl. `xm8-repin-m21.py`) for `signature_authority|provenance_chain` returns nothing; no `.fugue` record defines how a distribution obtains verified-signature status or a provenance chain.
5. The Phase-2 **test doubles fabricate the envelope** (`signature_status="verified"`, `signature_authority="chorus-runtime"`/`"registry-hub"` — the latter two being declared legacy-bootstrap designation tokens per D-REAL-CHO-17), which is why the unit suite is green while reality blocks. `tests/unit/test_loader_admission_security_gate_authoritative_x841.py::test_registry_loader_blocks_unsigned_entrypoint_before_import` asserts block-before-import **by design**, but its double explicitly carries the envelope attributes that real EntryPoints lack.
6. **In-estate precedent for the asymmetry:** ECOS-D:1 §4.3 records the gate-stack asymmetry as KNOWN — the extension tier pre-load X8419 with signature metadata defaulting `missing`; deliberately unfixed under P-S7 restraint (runtime change requiring its own authority disposition; PG-1…PG-10 successor obligations for any ratifying plugin ADR). The **same `_load_entry_point` was already remediated for the `pipes` category** under Branch-0 X.8.8-5 "Option 1 Execution (x81h Pipe Discovery Cluster)": a shadow-compatible minimal gate payload, warning-first, so load failures surface as X7B98 rather than pre-load X8419 blocks. The rationale comment is in the pinned file itself (`admission.py:615–618`).
7. Shadow-compat path note: `_run_loader_gate_shadow_compat` would accept an `entry_point`-source payload with a missing signature as X7402 warning-only — but that path is unreachable for entry-point scans because the loader always includes the envelope keys. **Omitting envelope keys from the loader payload would silently re-route real entry points to shadow-compat; that is a governance-semantics change to a pinned file and is NOT self-executable by the Executor.**

**Consequence:** no pip-installed distribution can currently pass the canonical `chorus.providers` entry-point scan. SP-06 (canonical capability resolution) is unachievable, which blocks the Phase-3 (A2) bridge and all downstream SP gates (SP-01..SP-15 through the canonical runtime). WS1-B cannot pass in this state.

**Stop condition: ST-10** (a frozen API or certified surface requires an unapproved modification) — and adjacent **ST-4** (canonical admission mechanism change beyond granted scope). Correction requires touching either `chorais/execution/admission.py` gate-payload construction (beyond CS-P3's version-carrier-only authorisation) or `chorais/admission_security_gate.py` (excluded surface, Addendum B §B.4).

### 3.5 Authority decision input — candidate dispositions (recorded, not selected)

| # | Disposition | Scope | Assessment |
|---|---|---|---|
| D-OPT-1 | Extend the accepted pipes-category precedent to the `providers` category: entry-point scans construct the shadow-compatible minimal gate payload (warning-first; load failures surface as X7B98 / the post-load admission gate), mirroring Branch-0 X.8.8-5 Option 1 | `admission.py` `_load_entry_point` non-pipe branch only (pinned; XM8 re-freeze) | Smallest delta; direct accepted in-estate precedent (same function, same decision shape); preserves refusal-before-execution via the post-load admission gate and tool governance. Authority must confirm the pre-load→post-load governance shift is acceptable for the certified provider path. |
| D-OPT-2 | Keep the strict authoritative envelope; authorise gate-payload construction that populates provenance/signature carriage from manifest-derived provenance (CS-P2 loader output) for admitted plugins | `admission.py` payload construction + a defined provenance-producer contract + trust-classification ruling for plugin distributions (guest posture?) | Preserves pre-load strict gating; materially larger; requires a new provenance production mechanism and a trust-posture ruling (real distributions cannot carry verified signatures without one). |
| D-OPT-3 | Keep strict X8419; commission a signing/provenance production mechanism for distributions as separate authority work | New machinery; likely separate commissioned workstream | No existing machinery anywhere in the estate; largest scope; would block WS-1 completion indefinitely. |

Executor recommendation: **D-OPT-1**, on precedent-fidelity and minimal-delta grounds, subject to Authority confirmation that post-load admission-gate plus diagnostics governance satisfies the certified-surface posture for `providers`. Per commission §15/§B.6 this is recorded with the smallest proposed corrective disposition; selection is an Authority act.

**No `admission.py` or `admission_security_gate.py` edits were made for this finding. The Authority ruling subsequently selected D-OPT-1 with the LOCAL-DEVELOPER restriction; the bounded I-11 implementation record follows in §6.**

---

## 4. Pending Phase 2 / subsequent work

1. ~~**X8419 disposition (Authority):** select D-OPT-1/2/3 (§3.5); gates Phase 3.~~ **DONE** — ruled AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01 (D-OPT-1 + LOCAL-DEVELOPER restriction); I-11 implemented and validated (§6); consolidated re-freeze request updated (I-3 + I-11 + I-13 digests).
2. **Phase 3 (A2):** plugin-invocation bridge module + narrow `run_chord.py` injection (`:672–687`/`:716–723`); record I-4 original digest before modification.
3. Phase 4: SP operations via shell subprocess (sequential only).
4. Phase 5: SP-01..06, SP-08..12, SP-15 five routes.
5. Phase 6: D1–D13, WS1-A..E, D13 closure recommendation.

## 5. Authority-boundary confirmation

- Class-A surfaces only: `admission.py` version-sourcing expressions (CS-P3), new unpinned loader module (CS-P2), the `distributions/chorais-probe/` distribution (CS-P1), additive tests. No excluded surface touched (Addendum B §B.4 verified: `hub.py`, `providers/registry.py`, `admission_security_gate.py`, core `pyproject.toml`, frozen vocabulary all untouched).
- **ST-10 stop condition recorded (§3.4):** the X8419 finding requires certified-surface modification beyond the issued grant; no such modification was made; returned to the Authority with the smallest proposed corrective disposition (§3.5).
- No manifest edit; consolidated re-freeze request pending (C-3 discipline).
- No implementation beyond the issued authority envelope; R-17-6 ledger and all thirteen standing pauses respected.

---

## 6. I-11 bounded provider-loader disposition — IMPLEMENTED AND VALIDATED (ruling AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01)

Full deliverable detail: `WS1-I11-LOADER-DISPOSITION-REPORT.md` (same directory; I11-D1..D7; classification **PASS WITH RESIDUAL CONCERNS**).

**ACCEPTED:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/`) — D-1..D-4 accepted (I11-D1..D7; PASS WITH RESIDUAL CONCERNS; LOCAL-DEVELOPER posture accepted; strict third-party loading unchanged); D-5/D-6 residual concerns OPEN (see `WS1-RESIDUAL-CONCERNS-REGISTER.md`); D-8 authorises Phase 3 (A2) continuation, no additional certified-surface scope (D-9); Phase-3 evidence requirements per disposition §11.

Summary:

- **Implementation (permitted surface only — `chorais/execution/admission.py`, provider entry-point loading branch + minimum associated logic):** origin classification per ruling §3/§4 (LOCAL-DEVELOPER / WORKSPACE-OWNED / INSTALLED-THIRD-PARTY / VERIFIED-DISTRIBUTION / UNKNOWN-ORIGIN; LD-1..LD-8; providers category only per ruling §7); `RegistryExtensionLoader.__init__(…, local_development_plugins=None)` policy input (absent policy = strict default); eligible LOCAL-DEVELOPER provider candidates receive the pipes-precedent minimal shadow-compatible gate payload (envelope keys omitted — key presence is what triggers the strict gate; missing signature stays recorded-as-missing via X7402, never claimed verified); every other candidate keeps the strict payload byte-unchanged (X8419 refusal retained). Loading decision auditability via `I11-LOCAL-DEV-LOAD` diagnostics. Stages remain distinct: Discovery → Origin Classification → Loader Eligibility → Loading → Canonical Admission → Capability Resolution → Runtime Authorisation → Execution.
- **Tests:** 26 new passing — `tests/unit/test_ws1_i11_loader_disposition.py` (23 synthetic; I11-01..09, 12..14, 16, 18, 24..28) and `tests/unit/test_ws1_i11_real_distribution.py` (mandatory RD-1..RD-3 on real installed wheels, subprocess-isolated). Existing loader/pipes/carrier/manifest suites: 66 passed unchanged (I11-19/20). **Full unit suite post-I-11: 9945 passed, 12 skipped, 254 subtests, 0 failed** (9919 baseline + 26). I11-15/I11-23 gated on SP-08 (Phase 4) — not faked.
- **Freeze ledger (I-11, separately attributable from I-3):** original digest `d66fdfa94ebf53abfebdf7d42966bcb8fb5854573eee90986e23f400ce0cdc7a` (post-I-3, recomputed and confirmed before modification); resulting digest `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272`; lockdown manifest UNTOUCHED; both digests join the consolidated re-freeze request.
- **Critical both-facts statement (ruling §8.3 / Addendum I-11 §5):** SP-08 proves refusal before the shell subprocess starts; it does **not** prove that Python plugin import was prevented. Importing a plugin executes module-level code; the local-development pathway is an explicitly authorised **execution-risk posture**, not cryptographic verification. Both facts must be stated separately in the acceptance report.
- **Design gap DG-I11-1 (recorded, not fixed under I-11):** two ADMITTED entry points with the same name silently overwrite (last-wins; `_providers[ep.name] = obj`); pre-existing behaviour identical on the strict path. Reported to the Authority with a proposed narrow decision input (explicit collision diagnostic/refusal between admitted entries); no precedence model invented.
- **Prohibitions honoured:** no `admission_security_gate.py` change; no signature/provenance/ownership fabrication (incl. tests); no general third-party warning-first loading; no workspace auto-discovery; no second registry; no governance bypass; no frozen-vocabulary change; no manifest re-pin; no standing pause lifted. Pre-existing note: `_entry_point_versions` records declared versions even for refused candidates (assignment precedes the gate; untouched by I-11).
