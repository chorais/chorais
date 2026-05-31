# Scena Semantic Contract (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Scope
Defines Scena stage contracts across:
- chorais/scena/ast.py
- chorais/scena/validated.py
- chorais/scena/expansion/model.py
- chorais/scena/canonical.py

## ScenaAST Contract
ScenaAST includes:
- name
- version
- stages
- transitions
- overlays
- expansions
- metadata
- source_order

StageAST invariants:
- non-empty name
- non-empty type
- order/rank integer when present
- config mappings frozen to immutable mapping

TransitionAST invariants:
- non-empty from_ and to

## Effective -> ScenaAST Mapping Contract
ScenaAST.from_effective_ir guarantees:
- stage rows sorted by (source_order, name, id)
- unique stage names enforced (duplicate is hard error)
- invocation projection sorted by (source_order, kind, target)
- transition projection sorted by (source_order, target_stage)
- transition target must resolve to known stage
- non-string predicates are canonical JSON strings
- stage governance metadata projected under stage.metadata.values.governance

## Validation Contract
validate_scena(api) is the only public entrypoint.
ValidationEngine default pass order is fixed:
1. stage validation
2. transition validation
3. metadata validation
4. overlay/expansion prevalidation
5. version validation
6. error aggregation
7. determinism validation

ValidatedScena behavior:
- accumulated errors are sorted deterministically
- validated objects are emitted even when errors are present

## Expansion Contract
expand_scena(api) is the only public entrypoint.
ExpansionEngine default pass order is fixed and deterministic.
Current pass list includes canonical passes plus explicit no-op slots.
ExpandedScena build step emits:
- ordered stages by stage index
- ordered transitions by transition index
- resolved metadata and trace
- accumulated expansion errors

## Canonicalisation Contract
canonicalise(api) is the only public entrypoint.
CanonicalisationEngine pass chain is fixed:
1. stage normalisation
2. transition normalisation
3. metadata normalisation
4. trace normalisation
5. error normalisation
6. serialisation
7. hashing

CanonicalScena invariants:
- immutable dataclass shape
- deterministic ordering enforced by shared ordering policy
- canonical hash emitted by hashing pass

## Deterministic Scena Rules
- no UUID/time/random fields introduced in canonical scena payloads
- stage/transition/error/trace ordering deterministic
- canonical serialization keys stable

## Freeze Constraints
- No ScenaAST / Validated / Expanded / Canonical dataclass shape changes in X.M.3.
- No pass-order mutation in validation/expansion/canonicalisation chains.
