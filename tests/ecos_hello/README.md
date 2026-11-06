# ECOS-HELLO — First Consumer Validation Fixture

> **PROTECTED ASSET** — Designated Canonical Consumer Validation, Canonical
> Plugin Example, Canonical Scena Example and Canonical Replay Fixture under
> authority act **AD-ECOS-HELLO-CLOSE-01** (2026-11-05), which closed the
> ECOS-HELLO programme as SUCCESSFUL. This fixture and its pinned artefacts
> (`expected/lowered_scena.yaml`, `expected/replay_digest.txt`) are protected
> regression assets: amendment requires explicit authority approval.

This directory is the canonical, long-lived consumer example for ECOS-CORE.
It answers the ECOS-HELLO commission question:

> Can a completely ordinary consumer use ECOS-CORE exactly as intended?

It validates **consumer experience**, not platform internals. The consumer in
`test_ecos_hello_consumer.py` uses only public APIs, public contracts and
public data structures (`chorais.execution.*` plus the repository `chord`
CLI). No platform module is patched, no test-only hooks are introduced.

## Layout

```
tests/ecos_hello/
├── README.md                                  this file
├── plugins/hello_world/
│   ├── plugin.yaml                            declarative ADR-0101 manifest
│   └── hello_world.py                         real behaviour (not platform-executed)
├── scena/hello_world.scena                    authoritative chord-grammar scena
├── expected/
│   ├── lowered_scena.yaml                     pinned effective-IR lowering output
│   └── replay_digest.txt                      pinned pipeline replay hash
├── records/                                   EH-01…EH-06 execution records (regenerated per run)
└── test_ecos_hello_consumer.py                the consumer validation (EH-01…EH-06)
```

## Identity model

- Plugin identity: `demo.hello_world@1.0.0` (`name@version`, ADR-0101 §7.1).
- Composed registry-object address: `plugins.demo.hello_world.hello-greeter@1.0.0`
  (namespace + plugin name + registration name + version).
- Capability: `hello-world`, registered into the ADR-0102 §7.2 extensible
  vocabulary through the public `register_extensible_capability` API.
- Scena metadata carries `plugin` and `capability` references; both survive
  lowering into IR and effective-IR with `provenance: "authored"`.

## Validation stages

| Stage | Test | Validates |
|-------|------|-----------|
| EH-01 | `test_eh01_plugin_admission` | manifest parsed, identity parsed, plugin admitted, registry entries produced |
| EH-02 | `test_eh02_capability_discovery` | capability declared → hydrated → matched (NR-7 no-implicit-capabilities checked) |
| EH-03 | `test_eh03_candidate_production` | match + resource participation + candidate-set realisation |
| EH-04 | `test_eh04_selection_and_admission` | selection (intent layer), resolution, admission (five concerns) |
| EH-05 | `test_eh05_scena_lowering` | scena lowered via `chord inspect ir` / `inspect effective-ir`; plugin reference survives |
| EH-06 | `test_eh06_deterministic_replay` | lowering twice = byte-identical; `chord test` replay hash twice = identical and matches pinned digest |
| E2E | `test_ecos_hello_end_to_end_single_flow` | the full consumer flow in one function |

## Running

```bash
.venv/bin/python -m pytest tests/ecos_hello/ -v
```

From the repository root. The test locates the `chord` CLI next to the
running interpreter and runs subprocess invocations with the repo root as
cwd.

## What this fixture deliberately does NOT do

No execution, scheduling, tool engines, providers, runtime invocation,
plugin packaging/install/distribution or marketplace behaviour. Those are
future-tranche concerns. The plugin behaviour (`hello_world.py`) is real and
importable but is not executed through the platform.

## Evidence

Validation records are written to `records/` on each run. Commission-level
evidence documents live under `tests/results/ECOS/ECOS-HELLO/`:

- `ECOS-HELLO-VALIDATION-RECORD.md`
- `ECOS-HELLO-LOWERING-EVIDENCE.md`
- `ECOS-HELLO-REPLAY-EVIDENCE.md`
- `ECOS-HELLO-CONSUMER-REVIEW.md`
- `ECOS-HELLO-GAP-REPORT.md`

## Known consumer composition steps (see gap report)

1. Capability vocabulary registration (`register_extensible_capability`) is
   required before declaring a non-core capability name (ADR-0102 §7.2).
2. ECOS-CORE does not yet provide a manifest-from-YAML loader; the consumer
   constructs the public `PluginManifest` dataclass from parsed YAML.
3. Candidate production (EH-03) is caller-mediated at bridges B2/B3 — a known
   ECOS-CORE gap validated in D7 and confirmed from the consumer side here.