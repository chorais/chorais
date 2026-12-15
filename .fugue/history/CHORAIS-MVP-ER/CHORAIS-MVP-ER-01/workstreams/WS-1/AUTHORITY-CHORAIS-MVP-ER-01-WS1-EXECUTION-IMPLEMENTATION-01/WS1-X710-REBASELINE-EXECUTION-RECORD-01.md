# WS1-X710-REBASELINE-EXECUTION-RECORD-01

**Act executed:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01.md`)
**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
**Programme / Tranche / Workstream:** Chorais MVP Execution Realisation · CHORAIS-MVP-ER-01 · WS-1
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13 · **Evidence tree:** commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f` (working tree carries the Act-2 re-freeze and this Act's two-file change, uncommitted by design)
**Classification:** Corrective records and baseline act — execution record

---

## 1. Scope executed (act §3 — authorised work only)

Exactly two files modified, both within the identified X710 golden fixture population:

1. `tests/golden/x69_asset_generators.py` — `render_x710_contract_wiring_snapshot()`'s synthetic `_FakeEntryPoint` re-expressed as an A-1-compliant three-source version carrier: `self.version = "1.0.0"` replaced by `self.dist = SimpleNamespace(version="1.0.0")` (with an attribution comment citing the Act), and the call site changed from `_FakeEntryPoint("demo-provider", "demo.module:Adapter")` to `_FakeEntryPoint("demo-provider@1.0.0", "demo.module:Adapter")`. Plus the `from types import SimpleNamespace` import.
2. `tests/golden/governance/test_x710_contract_wiring_golden.py` — `EXPECTED_SNAPSHOT` line 24 updated: `"demo-provider"` → `"demo-provider@1.0.0"`.

No runtime, admission, version-carriage, plugin-loader, capability-resolution, provider-selection or governance file was touched. No other fixture was rewritten. Full diff verification: the combined `git diff` for the two files contains exactly the changes described above (test file: one line; generator: three edit loci).

## 2. Historical expected state (act §4.1)

From the pre-A-1 golden corpus (`EXPECTED_SNAPSHOT` at digest `4e96d3ad…`, evidenced in `WS1-X710-REBASELINE-RECORD-01.md` §2):

- `admission_ingestion.admitted_names = ["demo-provider"]` — bare name, D9 single-source reading; the synthetic entry point's `self.version = "1.0.0"` satisfied versioning under the pre-A-1 contract, so no name-encoded version was required.
- `admission_ingestion.shim_codes = ["X8701"]` — emitted by the admitted entry's shim-lifecycle evaluation ("Shim lifecycle stage is Active (authoritative mode)").
- The remaining five snapshot sections (`boundary_adapter`, `effective_builder`, `loader_boundary`, `runtime_hub`) carried the X8709/`federation.contract_shape`/X7*P90-family wiring codes — the contract-wiring proof the fixture exists to provide.

## 3. Current observed state pre-baseline (act §4.2)

Before this Act, the golden failed fail-closed: `admitted_names=[]`, `shim_codes=[]`, and no boundary diagnostic recorded for the provider-category load error (unlike pipes X7B98 / scenas X7C98). Attribution chain (probe evidence, `WS1-X710-REBASELINE-RECORD-01.md` §4):

1. `split_name_and_version("demo-provider")` raises → `_resolve_entry_point_identity_version` raises `RegistryIdentityVersionError` (fail-closed A-1 / ADR-0151; `chorais/execution/admission.py:131–174`).
2. The provider-category handler collects the failure as a `RegistryAdmissionError` with no boundary diagnostic.
3. No admission → no shim-lifecycle evaluation → `X8701` absent.

## 4. Attribution to authorised A-1 implementation (act §4.3)

The failure originates entirely from the ratified A-1 three-source version-carriage contract (I-3 modification, `WS1-FREEZE-DIGEST-LEDGER.md` §1), not from a runtime defect. Decisive proof: the loader-seam intercept experiment in `WS1-X710-REBASELINE-RECORD-01.md` §4 demonstrated that with **only** the carrier correction applied to the synthetic double, the full `render_x710_contract_wiring_snapshot()` render equals the historical expected snapshot with a **two-line diff — exactly the `admitted_names` entry** `demo-provider` → `demo-provider@1.0.0`. Every other wiring section is byte-identical. This is precisely the change now committed to the corpus. The alternative (re-baselining to the fail-closed `[]`/`[]` state) was explicitly rejected as NOT JUSTIFIED in the re-baseline record (it would enshrine a refused-admission state and silence the admission→shim-lifecycle wiring proof).

## 5. Digest chain (act §4.4)

| File | Before (pre-Act; equals XM8 manifest pin, verified pre-edit green + `git show HEAD` recomputation) | After (current on-disk, `shasum -a 256`) |
|---|---|---|
| `tests/golden/x69_asset_generators.py` | `ba646f09ec93b44d946a7e61e2f18ff7cefe62d35d9458db4fdb3ce6560f4844` | `089f015b0d8e04359add140faf3b11fdc8f5cfc35807c81caa5d9c8801857db5` |
| `tests/golden/governance/test_x710_contract_wiring_golden.py` | `4e96d3ad493622cac67675a434705a665cb6b9c8445f8630c50421ffd05f562f` | `cbf363b2b75675be032670a1f3eeb50e3ff3b19c2d17f066ed8ce922e43e4a6e` |

Freeze-ledger correction: `WS1-X710-REBASELINE-RECORD-01.md` §8 stated "Freeze impact: none — neither file is XM8-pinned". **That statement is wrong.** Both files are XM8-pinned (`lockdown_manifest.json` line 396 pin `ba646f09…` for the generator; line 351 pin `4e96d3ad…` for the test) and were matching before this Act. The correction is recorded here and in the freeze ledger §3.7; the re-baseline record itself is historical evidence and is not rewritten.

## 6. Validation results (act §4.5)

| Check | Result |
|---|---|
| `tests/golden/governance/test_x710_contract_wiring_golden.py` | **2 passed** (snapshot equality restored, incl. `admitted_names=["demo-provider@1.0.0"]` with `shim_codes=["X8701"]`; integration-summary doc unchanged) |
| `tests/golden/` full directory | **326 passed, 14 subtests passed, 0 failed** — no other consumer of `render_x710_contract_wiring_snapshot` or the generator regressed |
| `tests/test_golden_ingestion.py` + `tests/test_golden_runtime.py` | **6 passed, 48 subtests passed** |
| `tests/mvp/test_xm8_lockdown.py` | **Exactly 2 new subtest failures**, mapping 1:1 onto the two Act-attributed files above (`089f015b… ≠ ba646f09…`, `cbf363b2… ≠ 4e96d3ad…`); 3 passed, 401 subtests passed — i.e. all 15 Act-2 re-frozen pins remain green and the only drift is the Act-1 population |

## 7. Freeze impact and follow-up routing (NOT self-executed)

Act 2 §3 confines the executed re-freeze to A1–A11 and B1–B4; the two X710 pins fall outside that scope. Accordingly:

- The two stale-by-authorisation X710 pins are **attributed Act-1 drift**, recorded in the freeze ledger §3.7.
- They require a **narrow follow-up Authority re-pin act** (two-line manifest update limited to the `"files"` section rows for these two paths) before `test_xm8_lockdown` returns to fully green.
- **The Executor has not modified the manifest** for these pins and will not do so without an issued act.
- Until that act issues, the lockdown suite's expected failure population is exactly these 2 subtests.

## 8. RC-P5-1 disposition

Per Act §5, upon completion of this re-baseline **RC-P5-1 is ELIGIBLE FOR CLOSURE**. The residual-concerns register has been updated accordingly. The Executor does not self-close the concern; closure remains reserved to the Authority.

## 9. Outcome summary

| Act requirement | Status |
|---|---|
| Fixture re-baselined to ratified A-1 behaviour | ✅ Done (2 files, digests in §5) |
| Historical / observed / attribution evidence | ✅ §2–§4 (cross-referencing the authorised re-baseline record) |
| Before/after digests recorded | ✅ §5 |
| Validation results recorded | ✅ §6 |
| RC-P5-1 eligible for closure | ✅ §8 (Authority act pending) |
| No unauthorised surface touched | ✅ §1, §7 |
| XM8 re-pin for the 2 affected files | ⏳ Routed — separate Authority act required |

**Sequencing note (already recorded in `WS1-XM8-REFREEZE-EXECUTION-RECORD-01.md`):** the re-freeze was deliberately executed first and completed fully green; this Act's two modifications post-date it, so the consolidated re-freeze contains no X710 contamination.

---

Authority: figurativelycthulhu (act issuance) · Executor: Zed (execution) · WS-1 closure remains reserved to the Authority.
