# Scena Merge Semantics (Batch H.3)

## Fragment Merging
When multiple `scena` declarations share the same name in the same assembly or file, they are treated as fragments of the same logical scena.

## Rules
- **Order**: Fragments are merged in source-file order (or explicit ordering if provided).
- **Metadata**: Overwritten by later fragments.
- **Stages**: Overwritten by later fragments if names match.
- **Inheritance (`extends`)**: All fragments of a scena must declare the same parent (or no parent). Conflicting `extends` declarations are rejected.
- **Pre-Expansion**: Scena merging and inheritance resolution happen *before* the X.5 Expansion Engine runs. The Expansion Engine operates on the fully resolved `ValidatedScena`.
