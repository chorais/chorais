# ECOS-HELLO Validation Record

Programme: ECOS-HELLO
Prerequisite: ECOS-CORE (evidence under `tests/results/ECOS/ECOS-CORE/`)
Date: 2026-11-05
Question under validation:

> Can a completely ordinary consumer use ECOS-CORE exactly as intended?
> Can a scena reference that plugin and lower deterministically?

---

## 1. Scope Discipline

Validated: plugin definition, plugin admission, capability discovery,
capability matching, resource participation, candidate realisation,
selection, admission, scena lowering, deterministic replay.

Not validated (per commission): execution, scheduling, tool engines,
providers, runtime invocation, plugin packaging/install/distribution,
marketplace behaviour.

Consumer posture: `tests/ecos_hello/test_ecos_hello_consumer.py` uses only
public surfaces — `chorais.execution.*` public APIs/contracts/dataclasses and
the repository `chord` CLI. No platform module is patched; no test-only hooks
are introduced; no internal objects are used.

## 2. Fixture

| Artefact | Path |
|---|---|
| Plugin manifest | `tests/ecos_hello/plugins/hello_world/plugin.yaml` |
| Plugin behaviour | `tests/ecos_hello/plugins/hello_world/hello_world.py` |
| Scena | `tests/ecos_hello/scena/hello_world.scena` |
| Pinned lowering | `tests/ecos_hello/expected/lowered_scena.yaml` |
| Pinned replay digest | `tests/ecos_hello/expected/replay_digest.txt` |
| Consumer test | `tests/ecos_hello/test_ecos_hello_consumer.py` |

Identity: `demo.hello_world@1.0.0` (ADR-0101 §7.1 `name@version` form).
Composed registry-object address: `plugins.demo.hello_world.hello-greeter@1.0.0`.
Capability: `hello-world`, entered into the ADR-0102 §7.2 extensible
vocabulary via the public `register_extensible_capability` API
(`chorais/execution/capability_contract.py` L227–L234).

Deviation-with-reason: the commission suggested identity
`plugins.demo.hello_world@1.0.0`. The implemented ADR-0101 identity model is
`name@version`; the namespace is composed at registry-object address level
(`namespace.plugin.registration@version`). The scena metadata therefore
references `demo.hello_world@1.0.0`. This is conformance to the implemented
contract, not a redefinition.

## 3. Stage Results

Run command: `.venv/bin/python -m pytest tests/ecos_hello/ -v` (repo root).
Result: **7 passed** (EH-01…EH-06 + single-flow end-to-end).

### EH-01 Plugin Admission — PASS

- Manifest parsed and identity parsed: `tests/ecos_hello/test_ecos_hello_consumer.py` L194–L209.
- Admission through `admit_plugin` (`chorais/execution/plugin_admission.py` L323).
- Composed address produced: `plugins.demo.hello_world.hello-greeter@1.0.0`.
- Plugin origin preserved: `assert_plugin_origin_preserved`
  (`chorais/execution/plugin_admission.py` L146); version `1.0.0` round-trips.
- Record: `tests/ecos_hello/records/EH-01-admission-record.json`
  (`admitted=True, violations=()`).

### EH-02 Capability Discovery — PASS

- NR-7 no-implicit-capabilities check via `assert_no_implicit_capabilities`
  (`chorais/execution/capability_contract.py` L475).
- Hydration via `hydrate_capability_declarations` (L423) — Plugin → Manifest →
  Registry Object chain under `CAPABILITY_METADATA_KEY`.
- Match via `CapabilityMatchingEngine.match`
  (`chorais/execution/capability_matching.py` L201) with requirement
  `hello-world` + trait `greeting` — exactly 1 possibility,
  `plugin_origin = demo.hello_world@1.0.0`.
- Record: `tests/ecos_hello/records/EH-02-discovery-record.json`.

### EH-03 Candidate Production — PASS

- Resource participation: observed `greeting_capacity >= 1` through the public
  `ResourceFilter` (`chorais/execution/resource_contract.py`); no exclusions.
- Realisation via `realise_candidate_set`
  (`chorais/execution/candidate_set_contract.py` L184); lifecycle `REALISED`,
  frozen ordering `(plugins.demo.hello_world.hello-greeter@1.0.0,)`.
- Caller-mediated bridges B2/B3 are composition steps performed by the
  consumer using public APIs only; classified in the gap report.
- Record: `tests/ecos_hello/records/EH-03-candidate-record.json`.

### EH-04 Selection & Admission — PASS

- Selection layer: `intent` (expressed intent ranked the greeter);
  `select_candidate` (`chorais/execution/selection_stage.py` L196).
- Resolution verified: `verify_resolution_record` returned no violations
  (`chorais/execution/resolution_stage.py` L442).
- Trust evidence: declaration-as-evidence → `evaluate_trust` → frozen inputs
  (digest `e28c9bf219fb91c2081b99ff24f046d8c1e124306750d4f308c52f8bbd452b89`).
- Admission: `AdmissionResult(admitted=True, short_circuited_at=None,
  failure_class=None)`, all five concerns PASS
  (`chorais/execution/admission_stage.py` L104/L134). Admission performs no
  authority act — outcome is "admitted for external authority disposition".
- Record: `tests/ecos_hello/records/EH-04-selection-admission-record.json`.

### EH-05 Scena Lowering — PASS

- `chord --output-format json inspect ir tests/ecos_hello/scena/hello_world.scena`:
  scena metadata `plugin=demo.hello_world@1.0.0`,
  `capability=hello-world` (`provenance: "authored"`); stage `greet__0`
  invocation `{kind: "tool", target: "hello-world", arguments: {mode: greet}}`.
- Effective-IR preserves all of the above plus `run` binding
  `HelloSuite@1.0`.
- Details in `ECOS-HELLO-LOWERING-EVIDENCE.md`.

### EH-06 Deterministic Replay — PASS

- Lowering executed twice: byte-identical YAML
  (sha256 of YAML content `660844a377da11217c8c4f4d27da64ee316ebaea48f42e0487d8ad9f075c5753`).
- `chord test` executed twice: replay hash identical and equal to the pinned
  digest `820a0bb70e23ca97efde941997b1cdfcaaf5d0a7daafe2112c2cde3aaa6eb2bf`.
- Details in `ECOS-HELLO-REPLAY-EVIDENCE.md`.

### End-to-End Single Flow — PASS

`test_ecos_hello_end_to_end_single_flow`
(`tests/ecos_hello/test_ecos_hello_consumer.py` L548–L567) executes plugin →
admission → discovery → candidates → selection → resolution → admission →
scena lowering → behaviour-module import in one consumer flow.

## 4. Execution Environment

- CLI surfaces used: `chord --output-format json inspect {ir,effective-ir}`,
  `chord test`. Implementation: `chord/cli.py` L270 (inspect targets),
  `chord/test_runner/cli.py` L97–L136 (pipeline stages),
  replay hash reported at `chord/test_runner/cli.py` L131.
- The test file will be collected by the repository harness (`chord-test-all`)
  as part of `tests/`; it passes standalone and must keep passing.

## 5. Gate

**ECOS-HELLO: PASS**

Completion questions:

1. Can a developer create and consume a plugin using only the public
   ECOS-CORE surface? **YES** — with recorded composition steps (gap report).
2. Can a scena reference that plugin and lower deterministically? **YES** —
   replay digest pinned and reproduced.