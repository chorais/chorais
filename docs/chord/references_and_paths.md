# References and Paths

Reference semantics are dotted-path semantics.

## Parsing and IR
- IR builder parses dotted references by splitting on `.`.
- Example: `foo.bar.baz` -> `ReferenceIR(path=["foo", "bar", "baz"])`.

## EffectiveIR resolution
`EffectiveIRBuilder` resolves reference paths against known roots:
- `inputs.<key>...`
- node output roots
- `uses` aliases

Failure modes:
- `InvalidReferencePathError` for malformed/empty paths
- `UnknownReferenceResolutionError` for unknown roots/segments
- `ReferenceToNonValueError` when traversing non-map values

## Practical guidance
Use dotted paths for value references:
- `inputs.user.name`
- `alias.output.field`

Do not use dotted syntax in strict identifier slots:
- stage names
- invocation target names
- declaration names

## Related policy
See `dotted_identifier_policy.md` for complete allowed/prohibited matrix.
