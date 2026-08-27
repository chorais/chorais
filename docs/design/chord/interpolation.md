# Chord Interpolation

Chord interpolation is resolved during Chord IR build/effective-build phases.

## Compile-Time Model
- Interpolation markers `${...}` and `{{...}}` are parsed into `InterpolationIR`.
- Interpolation filter chains use `InterpolationIR.filters` (`FilterCallIR` entries).
- Filter execution is left-to-right and deterministic.

## Backward-Compatible Syntax
- Legacy format shorthand remains supported: `${ref:json}`.
- Filter syntax remains supported: `${ref | lower}`.
- Chained filters remain supported: `${"a,b" | split(",") | join("-")}`.

## Boundary Rules
- Chord interpolation filters are compile-time helpers.
- They do not participate in runtime governed Chorais pipe registries.
- They do not create protected-core identity or replay-sealing metadata.
