# Chord Filters

Chord Filters are compile-time interpolation helpers used by Chord IR.

## Scope
- Implemented in `chord/ir/filter_registry.py`.
- Applied during effective IR interpolation resolution.
- Deterministic built-ins:
  - `upper`
  - `lower`
  - `trim`
  - `replace`
  - `json`
  - `indent`
  - `split`
  - `join`
  - `regex_match`
  - `regex_replace`
  - `regex_extract`
  - `regex_findall`

## Separation Contract
- Chord Filters: compile-time IR helpers.
- Chorais Pipes: governed runtime units in runtime registry/hub.
- Sutarti Pipes: distributed wrapper/projection layer around Chorais runtime pipe surfaces.

## Non-Goals
- No governance contract enforcement.
- No identity/protected-core contract participation.
- No replay sealing participation.
- No RuntimeRegistryHub admission behavior.
