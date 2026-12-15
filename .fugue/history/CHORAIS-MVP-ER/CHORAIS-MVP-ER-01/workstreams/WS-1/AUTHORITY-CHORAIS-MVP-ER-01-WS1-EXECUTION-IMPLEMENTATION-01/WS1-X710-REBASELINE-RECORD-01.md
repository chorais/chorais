# WS1-X710-REBASELINE-RECORD-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01 (opened by AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-ACCEPTANCE-DISPOSITION-01 §9, D-7)
Authority: figurativelycthulhu
Executor: Zed
Classification: Executor assessment and recommendation — no fixture modification authorised or performed
Date: 12 December 2026
Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f`; probe `probe_x710_attribution.py` (this directory) executed with all assertions passing; no repository file modified by this commission

Deliverables: X710 Attribution Report (§1–§3) · Proposed Re-baseline Record (§4) · Determination Recommendation (§5) · Updated residual-concern entry (recorded in `WS1-RESIDUAL-CONCERNS-REGISTER.md`).

Commission constraints observed: no runtime change, no version-carriage modification, no admission modification, no plugin-loader modification, no fixture rewrite performed. The only repository artefacts created are this record and the test-only probe.

---

## §1 · X710 Attribution Report

### 1.1 What the X710 golden asserts

`tests/golden/governance/test_x710_contract_wiring_golden.py` compares an inline `EXPECTED_SNAPSHOT` against `render_x710_contract_wiring_snapshot()` (`tests/golden/x69_asset_generators.py:387–`). The golden's purpose is **contract wiring**: prove that entry-point ingestion, the shim-lifecycle evaluation, the registry-entry boundary adapter, the `RuntimeRegistryHubBuilder`, the stdlib loader boundary and the effective-IR builder all surface the same contract codes (X8701/X8709, `federation.contract_shape`, X7*P90-family hub codes). The `admission_ingestion.admitted_names`/`shim_codes` fields are one of six snapshot sections; the other five (boundary_adapter, effective_builder, loader_boundary, runtime_hub) are unaffected by the failure.

### 1.2 Historical expectation reconstruction

The snapshot's synthetic ingestion source is `_FakeEntryPoint("demo-provider", "demo.module:Adapter")` (`x69_asset_generators.py:459–463`), which carries:

- `self.version = "1.0.0"` — the **pre-A-1 single-source version carrier** (a synthetic `ep.version` attribute), and
- a **bare name** with no `Name@Version` encoding, and
- **no `dist` attribute** (no supplying-distribution metadata), and
- synthetic signature fields (`signature_status="signed"`, authority `registry-hub`).

Historically (pre-WS-1, D9 single-source reading), `_load_entry_point` admitted this entry point: the synthetic `ep.version` satisfied versioning, the name needed no encoding, so `admitted_names=["demo-provider"]` and the admitted entry's shim-lifecycle evaluation emitted `X8701` (`chorais/execution/shim_lifecycle_bridge.py:101`, "Shim lifecycle stage is Active (authoritative mode)"). The inline `EXPECTED_SNAPSHOT` encodes exactly that historical behaviour.

### 1.3 Current behaviour and causal chain (demonstrated, probe P1/P1b/P3)

Under the ratified A-1 three-source version carrier (authorised I-3 change; `chorais/execution/admission.py:131–174`):

1. **Step 1 — name-encoded version:** `split_name_and_version("demo-provider")` raises; `_resolve_entry_point_identity_version` raises `RegistryIdentityVersionError("plugin entry point 'demo-provider' declares no version; entry-point admission requires a Name@Version name-encoded version declaration (fail-closed versioning, ADR-0151; A-1 three-source version carrier)")` — probe P1, exact message captured.
2. The synthetic `ep.version="1.0.0"` is present on the fake but **no longer read** by the resolution function (P1b) — precisely the A-1 prohibition on substituting a non-declaration source for the version declaration.
3. The fake also carries no `dist`, so it would additionally fail step 2 (distribution cross-validation) even with a name-encoded version.
4. The provider-category `except Exception` handler (`admission.py:952–989`) collects the failure as a `RegistryAdmissionError` in `_load_errors` and — unlike the pipes (`X7B98`) and scenas (`X7C98`) categories — records **no boundary diagnostic** for provider load errors (probe P3: `boundary_diagnostics == []`). Consequently every rendered `admission_ingestion` field is empty: `admitted_names=[]`, `shim_codes=[]`, and no code anywhere to attribute the refusal.
5. Because no entry is admitted, no shim-lifecycle evaluation runs, so `X8701` is absent.

**Attribution finding:** the failure is authored-expectation drift against an **authorised contract change** (A-1 via I-3, ratified). The fail-closed behaviour is the ratified contract operating as specified; the admission→shim wiring machinery the golden exists to prove is intact (§2 P2). No production behaviour regression is implicated. The empty-field presentation also independently evidences the RC-P4-1 class limitation (refusal reason not surfaced in rendered diagnostics) — recorded there, not re-opened here.

## §2 · Before/after evidence package

Probe: `probe_x710_attribution.py` (this directory; test-only, modifies nothing; all assertions passed 2026-12-12).

| Probe | Experiment | Result |
|---|---|---|
| P1 | Historical fake vs `_resolve_entry_point_identity_version` | FAIL-CLOSED: `RegistryIdentityVersionError`, exact A-1 message |
| P1b | Fake attribute inspection | synthetic `ep.version="1.0.0"` present but unread; `dist` absent |
| P2 | Same fake re-expressed as A-1-compliant carrier: name `demo-provider@1.0.0`, `dist.version="1.0.0"` | Version resolves to `1.0.0`; admitted under the byte-unchanged strict gate payload; `admitted_names=["demo-provider@1.0.0"]`; **`shim_codes=["X8701"]` restored**; zero load errors; version recorded in `_entry_point_versions` |
| P3 | Historical fake through the full loader | No registration; `RegistryAdmissionError` collected with the A-1 cause; provider-category load error produces no boundary diagnostic |
| Full-render equivalence | Loader-seam intercept: only the carrier change applied (name + `dist`, dead synthetic `ep.version` deleted), then full `render_x710_contract_wiring_snapshot()` compared against the historical `EXPECTED_SNAPSHOT` | **Full render equals the historical snapshot with a two-line diff — exactly the `admitted_names` entry `demo-provider` → `demo-provider@1.0.0`** |

The full-render experiment is decisive: with the carrier alone corrected, every other snapshot section (boundary_adapter, effective_builder, loader_boundary, runtime_hub) is byte-identical to the historical expectation — the wiring the golden proves is fully preserved.

## §3 · Historical vs A-1 comparison

| Aspect | Historical (pre-A-1) | Current (A-1, ratified) |
|---|---|---|
| Version source | single-source synthetic `ep.version` | three-source: name-encoded `Name@Version` (authoritative) + `dist.version` cross-validation + manifest agreement where admitted |
| Bare-name entry point | admitted if `ep.version` present | **fail-closed** (`RegistryIdentityVersionError`) |
| X710 fake | satisfied historical contract | fails steps 1 and 2 by construction |
| `X8701` emission | fired on the admitted fake | absent because admission never occurs; machinery verified intact by P2 |
| Failure recording | n/a (no failure path) | collected `RegistryAdmissionError`; provider-category load errors carry no boundary diagnostic |

## §4 · Proposed Re-baseline Record (minimum update)

**Recommended: REBASELINE THE CARRIER, NOT THE OUTCOME.** Two unpinned test-surface files; no XM8 manifest entry exists for either; the golden's purpose is restored and upgraded to actively exercise the A-1 carrier.

**Change 1 — `tests/golden/x69_asset_generators.py` (`_FakeEntryPoint` / its single use site):**
- Instantiation: `_FakeEntryPoint("demo-provider", "demo.module:Adapter")` → `_FakeEntryPoint("demo-provider@1.0.0", "demo.module:Adapter")`.
- Class body: replace `self.version = "1.0.0"` with a supplying-distribution attribute, e.g. `self.dist = SimpleNamespace(name="chorais-demo-provider", version="1.0.0")` (import `SimpleNamespace`). This removes the dead pre-A-1 carrier and supplies the A-1 distribution source, so the golden exercises the ratified carrier rather than relying on removed behaviour.

**Change 2 — `tests/golden/governance/test_x710_contract_wiring_golden.py`:**
- `EXPECTED_SNAPSHOT`: `"demo-provider"` → `"demo-provider@1.0.0"` (single line, the admitted name is entry-point-name-keyed).

**Expected post-change state (empirically demonstrated):** full snapshot equality with today's render; the golden passes; `admitted_names=["demo-provider@1.0.0"]`, `shim_codes=["X8701"]`, all other sections unchanged.

**Explicitly rejected alternative:** re-baselining the expectation to `admitted_names=[]` / `shim_codes=[]` (accepting the fail-closed outcome as the new golden). This is the minimum *textual* change but the maximum *semantic* loss: it would enshrine a refused-admission state as the contract-wiring golden and permanently silence the admission→shim-lifecycle wiring proof the fixture exists to provide, while leaving a version-carrier-less synthetic in the corpus. Rejected as NOT JUSTIFIED under the commission's purpose.

**Freeze impact:** none. Neither file is XM8-pinned; no manifest entry; no re-freeze scope change. The update requires no runtime, admission, version-carriage or loader modification (all constraints observed — the change is confined to synthetic test doubles).

**Attribution discipline:** per-leaf attribution before overwrite (ST-11 class discipline): the single-line expectation delta and the two-line synthetic-carrier delta are fully attributed above to the A-1 contract change via the probe evidence.

## §5 · Determination Recommendation

**REBASELINE AUTHORISED (recommended).**

Basis: (i) the failure is fully attributed to the authorised, ratified A-1 contract change — not to a defect (P1–P3); (ii) the minimum update restores the golden's contract-wiring purpose and upgrades it to exercise the A-1 carrier (§4, full-render two-line proof); (iii) the alternative outcome-rebaseline is semantically destructive and rejected; (iv) the change touches only unpinned test surfaces with zero XM8, admission, loader or runtime impact. The Executor requests Authority authorisation to apply §4 exactly as recorded. No modification has been performed.

End of WS1-X710-REBASELINE-RECORD-01
