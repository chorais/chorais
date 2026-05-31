# Chord Language Overview

Chord is the configuration and orchestration language used by Chorais.

Top-level declarations:
- `persona > cognition Name@Version { ... }`
- `persona > config Name@Version { ... }`
- `cluster > cognition Name@Version { ... }`
- `cluster > config Name@Version { ... }`
- `assembly Name@Version { ... }`
- `chorus > Name@Version { ... }`
- `scena > Name@Version { ... }`
- `profile Name@Version { ... }`
- `posture Name@Version { ... }`
- `expansion > <category> Name@Version { ... }`

Conceptual model:
1. Parse source into AST.
2. Build IR (`chord.ir.builder`).
3. Validate IR (`chord.ir.validator`).
4. Build EffectiveIR (`chord.ir.effective_builder`).
5. Execute via runtime.

## Unified CLI Execution Path

The Chord CLI unifies `run` and `test` command execution through one staged
pipeline:

1. `load`
2. `scena_adapter`
3. `ir_adapter`
4. `effective_ir_adapter`
5. `runtime_adapter`

Commands:

- `chord run <path>` runs the pipeline and prints minimal canonical runtime JSON.
- `chord test <path>` runs the same pipeline and additionally performs replay
	validation and golden-file comparison.

Both commands support `--no-color` for deterministic plain-text output.

## Diagnostics Commands

Read-only diagnostics commands expose deterministic pipeline artifacts:

- `chord explain <path>`
- `chord inspect scena <path>`
- `chord inspect ir <path>`
- `chord inspect effective-ir <path>`

Diagnostics integration:

- uses the unified adapter stages (`load`, `scena_adapter`, `ir_adapter`, `effective_ir_adapter`)
- does not execute runtime, replay, or golden checks

Structured output format:

- explain: stage-by-stage structured summary with artifact blocks
- inspect: structured artifact payload with `target` and `artifact` keys

All diagnostics commands support global `--no-color`.

Identifier and reference model:
- `IDENTIFIER` is strict and does not include `.`.
- `Reference` is a dotted path of reference parts.

This distinction is central to the language:
- names and many keys use strict identifiers
- path-like lookups use dotted references
