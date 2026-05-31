# Scena EffectiveIR

`EffectiveIRBuilder` resolves and materializes scena structures into execution-ready form.

## Reference resolution behavior
Dotted references are parsed as path segments and resolved by root semantics:
- `inputs.*`
- node references
- `uses` aliases

Errors raised by resolver:
- `InvalidReferencePathError`
- `UnknownReferenceResolutionError`
- `ReferenceToNonValueError`

## Alias canonicalization
When resolving a `uses` alias reference, the effective resolver canonicalizes alias head to the target `Name@Version` head.

## Outcome
EffectiveIR contains normalized references and merged/defaulted structures needed by semantic scena validation and runtime execution.
