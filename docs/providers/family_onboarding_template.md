# Family Onboarding Template

Normative starting point for new ECOS provider families and engine
families (FC-004B GI-5). Future work inherits configuration governance
expectations without repeating FC-004.

Use this checklist when adding:

- a reference provider (AI, memory, or future family)
- a reference engine surface
- any future family expansion

## Onboarding checklist

### 1. Declare configuration requirements

Declare `configuration_requirements` in the registration
`metadata_extensions`:

```
configuration_requirements:
  required: [key_one, key_two]
  optional: [key_three]
```

The admission seam validates required values at registration — missing
required values reject (`ProviderMetadataError` / `MemoryMetadataError`);
undeclared supplied values warn (`X7402` / `X7A02`). Malformed shapes fail
loudly. Registration without declared requirements is unchanged (opt-in).

### 2. Consume configuration through the accepted path

```
Declaration → Values → Admission → Hydration → Runtime Consumption → Observation
```

- AI providers: declaration config merges into the provider request
  (precedence request > declaration > context) via the runtime merge.
- Memory providers: declaration config is consumed by memory operations
  for the resolved backend.
- Only mark a key **consumed** when you can demonstrate
  configuration → consumption → behavioural effect.

### 3. Document the configuration surface

Complete a [Provider Configuration Blueprint]
(provider_configuration_blueprint.md) for the family:

- every key classified consumed / ignored, with defaults and behavioural
  effects
- ignored keys disclosed with rationale — no silent inertness
- admission behaviour (REJECT / WARN / DISCLOSED)
- validation evidence with dates

### 4. Engine surfaces (engine families)

For engine families, complete the [Engine Configuration Blueprint]
(engine_configuration_blueprint.md): admissibility surface, admission
rules, observation surface, enforcement surface (Filtered stays
**Reserved — Not Implemented**).

### 5. Machine-readable alignment

Documentation must match the machine-readable source of truth:

- Required/Optional key lists == registry `configuration_requirements`
- admission outcome exposed via redacted `configuration_admission`
- never record secret values in documentation or provenance surfaces

### 6. Validation evidence

Before the family is treated as reference-grade:

- admission demonstrated both ways (required missing → reject; required
  present → admitted, redacted outcome)
- at least one consumed key demonstrated to alter behaviour end-to-end
- provenance visible (key names only)
- warnings demonstrated for undeclared values

## Acceptance matrix

Evidence maps against the FC-004B Addendum A1 acceptance matrix
(DOC-1…8, MR-1…5, CON-1…5, GOV-1…5) — see
`ECOS-E-FC-004B-provider-configuration-governance-implementation.md` in
the tranche history.

## Explicit exclusions (inherited from FC-004B)

Not authorised during onboarding: Filtered enforcement, schema
introduction, secret channels, trust-model changes, ADR modifications,
provider runtime changes.
