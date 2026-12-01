# F — Visual identity relationship recommendation

Status: Advisory investigation. **No branding designed, selected or approved.**

## Findings

- No Chorais DOCS-V1 theme file was found at the canonical location or by
  filename search within the commissioned corpus.
- Lattice's theme defines a product-specific Cognitive Fabric metaphor (X02).
  It is not evidence that Chorais should use the same metaphor.
- Lattice's documentation invariants describe platform colours and potential
  product overrides (X01). This is a relevant dependency/precedence question,
  not permission to make that sibling project Chorais's policy authority.
- Existing Lattice CSS hardcodes its palette and has shared-looking layout,
  typography fallbacks, focus treatments and status badges (X06).
  It is useful implementation comparison, not a reusable neutral design package
  already proven to exist.
- Chorais's own records describe a broad platform, including language,
  execution, cognition, distributed coordination, orchestration and operator
  experience (E24/E34). Its documentation identity must accommodate that breadth.

## Recommendation: relationship by primitives, independence by theme

| Layer | Potentially shared | Remain product-owned |
|---|---|---|
| Documentation behaviour | Accessibility baseline, evidence-link affordances, source/status visibility, responsive layout mechanics | Audience entry journeys and information emphasis |
| Design primitives | Spacing scale, layout grid interfaces, type-role interfaces, focus/interaction conventions | Actual font choices, logo, wordmark and distinctive composition |
| Semantic UI roles | Surface/text/accent/warning/focus token names and badge component contract | Token values, colour system, iconography and visual language |
| Content components | Source citation, evidence panel, uncertainty notice, navigation component interfaces | Chorais concepts/metaphors, executive framing and capability presentation |
| Theme package | A documented, versioned interface if later justified | Independent Chorais and Lattice implementations with separate release pins |

Examples of **interface roles**, not colour recommendations:
`surface`, `text`, `accent`, `focus`, `warning`.
Do not encode Lattice-specific concepts such as Assertion Cyan into neutral
component APIs. Nor should a colour itself be the only indication of status.

## Options and trade-offs

1. **Copy Lattice CSS unchanged:** quick resemblance, but embeds product
   semantics and palette decisions. Not recommended.
2. **Single live shared theme:** consistent by default, but changes can force
   simultaneous product releases and obstruct later divergence. Not recommended.
3. **Shared primitive interface, independent themes:** recognisable interaction
   and documentation behaviour; independent branding and release cadence.
   Recommended as the architectural direction, subject to later decision.
4. **Fully separate systems:** maximum independence, but duplicates maintenance
   and accessibility work. Keep viable if shared primitives prove too weak or
   costly to justify a shared package.

Start with a small interface, not a large cross-product framework.
A built Chorais site should contain its own assets and require no live CSS,
font, source or generator import from Lattice. Pin any shared package by
version/content hash. A sibling theme change must not change Chorais bytes
unless Chorais explicitly updates its inputs.

## Later decision evidence

Before any design implementation, establish:

- which invariants are truly cross-project and where their authority is recorded;
- whether the platform-colour language in Lattice applies to Chorais, and the
  lawful override mechanism if it does;
- the independent Chorais theme and scope of any shared primitive contract;
- evidence that both products can replace theme tokens/assets without content,
  URL, graph or source-schema changes;
- accessibility, offline asset and brand-separation acceptance checks.

Discovery does not resolve these decisions by copying files, assigning a brand
owner or approving a palette.
