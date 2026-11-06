# Provider Configuration Reference

Canonical operator reference for provider configuration governance.

Governance basis: FC-001 (where configuration lives), FC-003A (why it was
not consumed — wiring, not baseline capability), FC-003B (consumption
implemented and live-validated for both provider families), FC-004
(governance outcomes, adopted by authority).

## Platform expectation: consumed-or-disclosed

Configuration that reaches a provider must either alter provider behaviour
(**consumed**) or be **disclosed** as carried/ignored. Silent and
undisclosed inert configuration is prohibited.

## Configuration lifecycle

```
Declaration        provider owns requirements
  ↓
Values             deployment owns supplied values
  ↓
Admission          engine owns validation
  ↓
Hydration          engine carries values to the runtime context
  ↓
Runtime Consumption  provider owns execution
  ↓
Observation        provenance recorded (key names only, never values)
```

The same lifecycle applies to AI providers and memory providers.

## Governance postures

| Posture | Meaning | Status |
|---|---|---|
| Reject | Configuration prevents admission or execution | ADOPTED for missing required values and malformed declarations |
| Warn | Configuration reaches the provider and a warning is emitted | ADOPTED for unknown/undeclared values at admission (`X7402` providers, `X7A02` memory) |
| Ignore | Unknown configuration reaches the provider and may be silently unused | PERMITTED only when disclosed, documented, and observable |
| Filtered | Unknown configuration is removed before provider consumption; only recognised settings reach the provider runtime | RESERVED — distinct posture, recognised but NOT implemented; requires future authority action |

Ignore and Filtered make different guarantees and are not interchangeable:
Ignored keys travel to the provider; Filtered keys are removed before the
provider sees them.

## Machine-readable surfaces

The machine-readable source of truth is the registry entry. Documentation
must not diverge from it.

- `configuration_requirements` — declared requirement domain:
  `{"required": [...], "optional": [...]}`. Declared by the provider at
  registration through `metadata_extensions`.
- `configuration_admission` — redacted admission outcome recorded at
  registration: `status` (`admitted` / `admitted_with_warnings`),
  `required_declared`, `optional_declared`, `required_satisfied`,
  `missing_required`, `undeclared_values`, `redacted: True`. Key names and
  status only — never values.
- `configuration_provenance` — runtime provenance per configuration key:
  origin is `context`, `declaration:<alias>`, or `request` (deterministic
  precedence: request > declaration > context).
- Memory-side runtime provenance: `config_source=declaration:<alias>
  keys=[...]` log line.

Secret values are never recorded in any provenance or admission surface.

## Provider configuration vs engine configuration

Providers **consume** configuration; engines **govern** configuration.
The distinction, and the engine admissibility surface, are documented in
[Engine Configuration Blueprint](engine_configuration_blueprint.md).

Operators should be able to tell, for every key:

- what the engine uses (admission, hydration, validation)
- what the provider uses (consumed keys that alter behaviour)
- what is merely carried (disclosed, non-consumed keys)

## Authoring templates

- [Provider Configuration Blueprint](provider_configuration_blueprint.md) —
  standard authoring template for provider configuration surfaces.
- [Family Onboarding Template](family_onboarding_template.md) — normative
  starting point for new provider and engine families.
- Filled examples proven workable: [Ollama](ollama.md) (AI provider) and
  [SQLite Memory](memory_sqlite.md) (memory provider).

Related references: [Capability Namespaces](capabilities.md),
[Provider Binding v1](provider_binding_v1.md). Platform/Chord
configuration (a different concern) is documented in
`docs/guides/configuration.md`.
