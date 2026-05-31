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

Identifier and reference model:
- `IDENTIFIER` is strict and does not include `.`.
- `Reference` is a dotted path of reference parts.

This distinction is central to the language:
- names and many keys use strict identifiers
- path-like lookups use dotted references
