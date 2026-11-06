# ECOS-HELLO — Hello World Consumer Validation — Session Log

Programme: ECOS-HELLO (ECOS-ecosystem-expansion)
Prerequisite: ECOS-CORE (evidence under `tests/results/ECOS/ECOS-CORE/`; commission issuance treated as the authority basis for proceeding)
Records location: `.fugue/history/ECOS-ecosystem-expansion/ECOS-HELLO/`
Results location: `tests/results/ECOS/ECOS-HELLO/`
Fixture location: `tests/ecos_hello/` (long-lived canonical consumer asset)

---

### 2026-11-05 — ECOS-HELLO EXECUTED: first consumer validation PASS (ECOS-HELLO:validation:consumer)

- **Authority direction executed:** ECOS-HELLO commission — the smallest possible consumer validating the public consumption surface of ECOS-CORE; consumer experience only (no execution, scheduling, providers, packaging, marketplace); public APIs/contracts/data structures only; no platform modification; fixture becomes a long-lived canonical asset.
- **Fixture created (`tests/ecos_hello/`):** real declarative manifest `plugins/hello_world/plugin.yaml` (identity `demo.hello_world@1.0.0`, capability `hello-world` with trait `greeting`, registration `hello-greeter` → composed address `plugins.demo.hello_world.hello-greeter@1.0.0`); real behaviour module `hello_world.py` (`greet(name)`; importable, not platform-executed — runtime execution out of scope); real scena `scena/hello_world.scena` (chord grammar: profile `chorais@1.0`, assembly `Main@1.0`, chorus `HelloSuite@1.0`, scena `HelloWorld@1.0.0` with `metadata {plugin, capability}` and `tool hello-world(mode: "greet") goto Done`); consumer test `test_ecos_hello_consumer.py` (EH-01…EH-06 + single-flow end-to-end); pinned `expected/lowered_scena.yaml` + `expected/replay_digest.txt`; per-run `records/`.
- **EH-01 admission PASS** — `admit_plugin` (`plugin_admission.py` L323) admitted the manifest with zero violations; composed registry address produced; plugin origin round-trips (`assert_plugin_origin_preserved`, L146).
- **EH-02 capability discovery PASS** — `hello-world` registered into the ADR-0102 §7.2 extensible vocabulary via public `register_extensible_capability` (`capability_contract.py` L227) — the designed extension mechanism, a recorded consumer composition step; NR-7 no-implicit-capabilities verified; match produced exactly 1 possibility with plugin origin preserved.
- **EH-03 candidate production PASS** — observed resource `greeting_capacity >= 1` through public `ResourceFilter` (no exclusions); candidates realised with frozen ordering via `realise_candidate_set` (`candidate_set_contract.py` L184). Bridges B2/B3 are caller-mediated public-API compositions (ECOS-CORE G-1 posture confirmed from the consumer side).
- **EH-04 selection & admission PASS** — selection layer `intent` (`selection_stage.py` L196); resolution record verified violation-free (`resolution_stage.py` L442); trust evidence composed (frozen-input digest `e28c9bf2…452b89`); `AdmissionResult(admitted=True, short_circuited_at=None, failure_class=None)` with all five concerns PASS (`admission_stage.py` L104/L134); admission performs no authority act.
- **EH-05 scena lowering PASS** — `chord inspect ir` / `inspect effective-ir` (`chord/cli.py` L270): plugin and capability metadata survive with `provenance: "authored"`; `tool hello-world` invocation survives; `run` binding survives; identity round-trips verbatim in both artifacts.
- **EH-06 deterministic replay PASS** — lowering twice byte-identical (content sha256 `660844a3…5c5753`); `chord test` full pipeline (load → scena → IR → effective-IR → runtime → replay → golden, `chord/test_runner/cli.py` L97–L136) twice with identical replay hash `820a0bb7…6eb2bf`, equal to the pinned digest.
- **First-run defects fixed at root cause:** (1) `chord` emits an ANSI-wrapped `[diag] <command>` banner ahead of JSON even under `--output-format json` — consumer helper strips ANSI before filtering (GAP-07); (2) `hello-world` required extensible-vocabulary registration before declaration (GAP-02, correct per ADR-0102 §7.2); (3) artifact shapes differ between IR (`metadata.values.*`) and effective-IR (`metadata.*`) — assertions corrected to live shapes (GAP-08).
- **Validation:** `tests/ecos_hello/` 7/7 PASS standalone; combined run `tests/ecos_hello/ + tests/integration/` = **363 passed** (no regressions; the ecos_hello file is harness-collectable under `tests/`).
- **Records:** five evidence documents under `tests/results/ECOS/ECOS-HELLO/` — `ECOS-HELLO-VALIDATION-RECORD.md` (GATE: PASS), `ECOS-HELLO-LOWERING-EVIDENCE.md` (GATE: PASS), `ECOS-HELLO-REPLAY-EVIDENCE.md` (GATE: PASS), `ECOS-HELLO-CONSUMER-REVIEW.md` (reviewer posture: no ECOS-CORE implementation knowledge), `ECOS-HELLO-GAP-REPORT.md` (8 gaps, all NON-BLOCKING, routed DX/ECOS-E/Platform). `tests/ecos_hello/README.md` documents the fixture.
- **Completion questions both YES:** (1) A developer can create and consume a plugin using only the public ECOS-CORE surface — with five recorded composition steps, all public-API, none boundary-violating. (2) A scena references the plugin and lowers deterministically — pinned digest reproduced.
- **Deviation-with-reason recorded:** commission's suggested identity `plugins.demo.hello_world@1.0.0` conformed to the implemented ADR-0101 §7.1 identity model as `demo.hello_world@1.0.0` (namespace composes at registry-object address level, not plugin-identity level).
- **Register note (annotation only):** no register states mutated; ECOS-CORE closure/acceptance posture untouched — ECOS-HELLO is consumer validation evidence, not an acceptance act.
- **Next:** ECOS-CORE acceptance assessment / closure readiness per authority; ECOS-E remains the first major consumer of the foundation (ECOS-HELLO is the smallest consumer, retained as the canonical plugin/scena/lowering example for DX and documentation).

---

### 2026-11-05 — ECOS-HELLO CLOSED (AD-ECOS-HELLO-CLOSE-01) (ECOS-HELLO:closure:programme)

- **Authority act executed:** AD-ECOS-HELLO-CLOSE-01 — closure authority APPROVED, disposition SUCCESSFUL. Preserved verbatim in `closure-authority-record.md` (this directory).
- **Authority findings accepted:** real plugin authored / admitted; real capability discovered; real candidate produced; real scena references the capability and lowers; deterministic replay succeeds — all through public ECOS-CORE surfaces. Evidence basis: Validation Record, Consumer Review, Gap Report, Lowering Evidence, Replay Evidence.
- **Designations:** ECOS-HELLO designated Canonical Consumer Validation, Canonical Plugin Example, Canonical Scena Example, Canonical Replay Fixture for future ecosystem development.
- **Fixture protection:** `tests/ecos_hello/` and its pinned artefacts (`expected/lowered_scena.yaml`, `expected/replay_digest.txt`) become protected regression assets; README protection note added; amendment requires explicit authority approval.
- **Gap disposition:** all 8 gaps remain NON-BLOCKING, accepted for routing through DX / ECOS-E / Platform Follow-Up workstreams; none resolved by this act.
- **Scope:** programme-level closure — no tranche state, compliance-register or roadmap mutation; ECOS-E remains NOT OPENED; opening ECOS-E requires a separate authority act.
- **Chronology:** ECOS-HELLO commission → fixture authored → EH-01…EH-06 + E2E executed (7/7 PASS) → evidence records produced (5 documents, all GATE: PASS) → combined regression 363 passed → AD-ECOS-HELLO-CLOSE-01 → STATUS: CLOSED.
- **Final state:** ECOS-HELLO CLOSED / SUCCESSFUL; fixture retained as long-lived canonical asset.