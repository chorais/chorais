# Chord Onboarding CLI Guide (X.10.8)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

## Command
`chord onboard`

Behavior:
- prints Chord and Chorais introduction
- explains frozen pipeline stages
- explains provider/persona/scena library integration
- shows docs site navigation links
- runs deterministic walkthrough summary for a curated example

## Options
- `--example example1_basic|example2_provider_persona|example3_scena_library`
- `--show-commands`

## Walkthrough Steps
The onboarding command runs and summarizes:
- `fmt`
- `lint`
- `explain`
- `graph`

It also prints deterministic canonical and runtime digests from two independent passes.

## Related
- [CLI Extensions (X.10.4)](./chord-cli-extensions.md)
- [Onboarding Examples](./chord-onboarding-examples.md)
