# ECOS-HELLO Replay Evidence

Programme: ECOS-HELLO
Date: 2026-11-05

---

## 1. What Was Replayed

Two independent determinism checks were executed, per EH-06:

1. **Lowering replay** — `chord inspect effective-ir` run twice; the rendered
   YAML must be byte-identical.
2. **Pipeline replay** — `chord test` run twice; the reported replay hash
   must be identical across runs and equal to the pinned expectation.

## 2. Lowering Replay

Executed in `test_eh06_deterministic_replay`
(`tests/ecos_hello/test_ecos_hello_consumer.py` L504–L510).

| Run | Digest (`_digest` over rendered YAML) |
|---|---|
| 1 | `660844a377da11217c8c4f4d27da64ee316ebaea48f42e0487d8ad9f075c5753` |
| 2 | `660844a377da11217c8c4f4d27da64ee316ebaea48f42e0487d8ad9f075c5753` |

Equality: TRUE. Pinned-file equality (`expected/lowered_scena.yaml`): TRUE.

## 3. Pipeline Replay

Command: `.venv/bin/chord test tests/ecos_hello/scena/hello_world.scena`

The full pipeline runs
`load → scena_adapter → ir_adapter → effective_ir_adapter → runtime_adapter →
replay → golden` (`chord/test_runner/cli.py` L97–L136). The replay validator
reports `replay hash: <sha256>` at `chord/test_runner/cli.py` L131 when
`replay.is_valid`.

| Run | Replay hash |
|---|---|
| 1 | `820a0bb70e23ca97efde941997b1cdfcaaf5d0a7daafe2112c2cde3aaa6eb2bf` |
| 2 | `820a0bb70e23ca97efde941997b1cdfcaaf5d0a7daafe2112c2cde3aaa6eb2bf` |

Equality: TRUE. This digest also matched the scratch-run value obtained for
the identical source before the fixture was formalised, i.e. the digest is a
function of the source content, not of run history.

Pinned at `tests/ecos_hello/expected/replay_digest.txt`:

```
820a0bb70e23ca97efde941997b1cdfcaaf5d0a7daafe2112c2cde3aaa6eb2bf
```

EH-06 asserts both in-process runs agree AND match the pinned file
(`tests/ecos_hello/test_ecos_hello_consumer.py` L511–L520).

## 4. Determinism Posture of the Fixture

The scena declares single-run, single-hash expectations
(`concurrency_determinism: {expected_runs: 1, expected_unique_hashes: 1,
determinism_score: 1.0}` — observed in the effective-IR artifact), which the
chord determinism checker validates as part of the pipeline.

## 5. Execution Records

- `tests/ecos_hello/records/EH-06-replay-record.json` — digests, hashes,
  equality flags (regenerated on each run).
- `tests/ecos_hello/records/EH-05-lowering-record.json` — lowered digest.

## 6. Gate

**ECOS-HELLO-REPLAY: PASS**

Lowered output equality, replay equality and digest equality all demonstrated
against pinned expectations with recorded hashes.