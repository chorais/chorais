# Chord Onboarding LSP Setup (X.10.8)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

## Purpose
Use onboarding examples as deterministic source files to validate editor integration.

## LSP Features
- hover
- go-to definition
- completions
- document symbols
- workspace symbols

## Suggested Flow
1. Open one onboarding `input.chord` file.
2. Confirm hover and definition data on stages and transitions.
3. Confirm completions include language keywords and X.10 assets.
4. Confirm symbol lists are deterministic between requests.

## Related
- [LSP Server (X.10.5)](./chord-lsp-server.md)
- [Onboarding Examples](./chord-onboarding-examples.md)
