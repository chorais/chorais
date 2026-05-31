# Chord Onboarding (X.10.8)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)

Status: Additive ecosystem documentation (post-X.M.8)

Related pages:
- [Onboarding CLI Guide](./chord-onboarding-cli.md)
- [Onboarding Examples](./chord-onboarding-examples.md)
- [Onboarding LSP Setup](./chord-onboarding-lsp.md)
- [Onboarding Ecosystem Overview](./chord-onboarding-ecosystem-overview.md)
- [Example Gallery (X.10.7)](./chord-example-gallery.md)

## First-Run Objective
Onboarding introduces new developers to the frozen Chord/Chorais pipeline and additive X.10 ecosystem surfaces without changing frozen contracts.

## First Run
Run:

```bash
chord onboard
```

Optional curated example selection:

```bash
chord onboard --example example1_basic --show-commands
```

## Frozen Pipeline Reminder
The onboarding flow explains and validates the frozen deterministic path:
- parse -> file IR -> effective IR
- scena validation + expansion
- canonicalisation
- runtime execution
