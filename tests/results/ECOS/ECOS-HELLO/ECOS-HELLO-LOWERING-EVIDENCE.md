# ECOS-HELLO Lowering Evidence

Programme: ECOS-HELLO
Source scena: `tests/ecos_hello/scena/hello_world.scena`
CLI: `.venv/bin/chord` (repository root)

---

## 1. Source Document

The scena is authored in the current authoritative chord grammar
(`chord/grammar/Chord.g4`; parser `chord/parser/ast.py::parse_chord_text`).
No invented syntax. Structure:

- `profile chorais@1.0` — posture reference
- `assembly Main@1.0` — assembly container
- `chorus HelloSuite@1.0` binding `main: Main@1.0`
- scena `HelloWorld@1.0.0` carrying a `metadata` block with
  `plugin: "demo.hello_world@1.0.0"` and `capability: "hello-world"`, and
  stages:
  - `Greet { tool hello-world(mode: "greet") goto Done }`
  - `Done {}`
  - `run { chorus: HelloSuite@1.0 }`

The `registry {}` scena overlay was deliberately NOT used: the overlay
validates its targets and rejects unknown ones
(`SCENA_OVERLAY_UNKNOWN_TARGET`), so plugin/capability references travel in
the metadata block, which survives lowering.

## 2. IR Stage (`chord inspect ir`)

Command (from repo root):

```
.venv/bin/chord --output-format json inspect ir tests/ecos_hello/scena/hello_world.scena
```

Observed (extracts of live output):

- `scenas["HelloWorld@1.0.0"].metadata.values.plugin`
  = `{provenance: "authored", value: "demo.hello_world@1.0.0"}`
- `scenas["HelloWorld@1.0.0"].metadata.values.capability`
  = `{provenance: "authored", value: "hello-world"}`
- `scenas["HelloWorld@1.0.0"].stages["greet__0"].invocations[0]`
  = `{kind: "tool", target: "hello-world", dsl_name: "hello-world",
      arguments: {mode: {provenance: "authored", value: "greet"}}}`
- Stage ids are slugified with disambiguating suffixes: `Greet` → `greet__0`,
  `Done` → `done__1`; `stage_order = ["greet__0", "done__1"]`;
  `entry_stage = "greet__0"`.
- Transition `goto Done` lowered to
  `{kind: "goto", target_stage: "done__1"}`.

Assertions in the consumer test:
`tests/ecos_hello/test_ecos_hello_consumer.py` L454–L465
(`_lowering_stage`), executed by `test_eh05_scena_lowering` (L495).

## 3. Effective-IR Stage (`chord inspect effective-ir`)

Command:

```
.venv/bin/chord --output-format json inspect effective-ir tests/ecos_hello/scena/hello_world.scena
```

Observed: the effective-IR artifact IS the lowered scena document (no
`scenas` wrapper at this stage — shape verified against live output).

- `metadata.plugin.value = "demo.hello_world@1.0.0"` (flattened, no
  `values` wrapper at this stage)
- `metadata.capability.value = "hello-world"`
- `stages.greet__0.invocations[0].target = "hello-world"`
- `run = {name: "HelloSuite", version: "1.0"}`
- `concurrency_determinism.determinism_score = 1.0`,
  `expected_unique_hashes = 1`
- `origins` trace every preserved element to `fragment:0` (the authored
  fragment), including `metadata.plugin`, `metadata.capability`,
  `stages.Greet`, `stages.Done`.

## 4. Survival Verdict

| Property | IR | Effective-IR | Verdict |
|---|---|---|---|
| Plugin identity reference | `metadata.values.plugin` | `metadata.plugin` | SURVIVES, provenance `authored` |
| Capability reference | `metadata.values.capability` | `metadata.capability` | SURVIVES, provenance `authored` |
| Tool invocation target | `greet__0.invocations[0].target` | same | SURVIVES |
| Stage identity / ordering | `greet__0`, `done__1` | same | SURVIVES |
| Run binding | `run: HelloSuite@1.0` | same | SURVIVES |

Identity preservation: the plugin identity string round-trips verbatim in
both artifacts; no re-rendering, no substitution, no fabricated references.

## 5. Pinned Artifact

The effective-IR scena is rendered deterministically
(`yaml.safe_dump(..., sort_keys=True, default_flow_style=False)`) and pinned
at `tests/ecos_hello/expected/lowered_scena.yaml`:

- sha256 (file): `c7c57ebf3016e66d2c8f9ff86fa5d518d4b3b107ec53acf6e96400d25345b1d6`
- sha256 (content, as computed by the consumer test `_digest`):
  `660844a377da11217c8c4f4d27da64ee316ebaea48f42e0487d8ad9f075c5753`

EH-06 asserts the live lowering equals this pinned file byte-for-byte
(`tests/ecos_hello/test_ecos_hello_consumer.py` L506–L507 in the EH-06 flow).
A rendered copy of the last run is at
`tests/ecos_hello/records/EH-05-lowered-scena.yaml`.

## 6. Gate

**ECOS-HELLO-LOWERING: PASS**

Plugin reference survives, identity preserved, capability preserved, lowering
deterministic.