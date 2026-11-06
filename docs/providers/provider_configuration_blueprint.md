# Provider Configuration Blueprint

Standard authoring template for provider configuration surfaces (FC-004B
GI-2, Addendum A2). Every provider family documents its configuration
surface using this structure, in both operator-visible and machine-readable
forms. Blank template first; see [Ollama](ollama.md) and
[SQLite Memory](memory_sqlite.md) for filled examples.

## Template

### Provider Identity

```
provider:
  id:            # registry name / family id
  family:        # provider family (e.g. ollama, sqlite-memory)
  version:       # declared version
```

### Purpose

What this provider does. Primary runtime role. Dependencies.

### Configuration Surface

| Key | Required | Consumed | Default | Behavioural Effect |
|---|---|---|---|---|
| example_key | Yes/No | Yes/No | value | explanation |

Rules:

- `Required` reflects the declared `configuration_requirements`.
- `Consumed` = the key alters provider behaviour (Yes) or is disclosed as
  carried/ignored (No). Every key must be one or the other —
  consumed-or-disclosed.
- Declare defaults for every optional consumed key.

### Required Keys

```
required:
  - key_one
  - key_two
```

Must match `configuration_requirements.required` in the registry entry
exactly.

### Optional Keys

```
optional:
  - key_one
```

Must match `configuration_requirements.optional` exactly.

### Consumed Keys

Keys altering provider behaviour. Each consumed key must appear in the
Runtime Effects table with its behavioural effect.

### Ignored Keys

```
ignored:
  - legacy_mode
```

Document the rationale for ignoring each key. Ignored keys must be
disclosed here; silent inertness is prohibited.

### Admission Behaviour

- Missing Required: REJECT
- Malformed: REJECT
- Unknown: WARN (`X7402` providers / `X7A02` memory)
- Ignored: DISCLOSED

### Provenance Surfaces

- Requirements (declared `configuration_requirements`)
- Admission Result (redacted `configuration_admission`)
- Hydration Result (runtime declaration carriage)
- Consumption Result (`configuration_provenance` origins; memory
  `config_source` log line)

Key names only — secret values are never recorded.

### Runtime Effects

| Key | Runtime Effect |
|---|---|
| example_key | what changes when the value changes |

### Validation Evidence

Reference the validation report(s) that demonstrated each consumed key
altering behaviour (configuration → consumption → behavioural effect),
and the last validation date. Consumed keys without demonstrated
behavioural effect must not be marked Consumed.

## Acceptance criteria

A completed blueprint satisfies DOC-1…DOC-8 and GOV-3/GOV-4/GOV-5 of the
FC-004B Addendum A1 acceptance matrix (recorded in the tranche history,
`ECOS-E-FC-004B-provider-configuration-governance-implementation.md`):

- DOC-1 provider documented; DOC-2 required keys; DOC-3 optional keys;
  DOC-4 consumed keys; DOC-5 ignored behaviour disclosed; DOC-6
  behavioural effects; DOC-7 defaults; DOC-8 admission rules.
- GOV-3 ignored behaviour disclosed; GOV-4 no silent inertness; GOV-5
  secret values absent from documentation.

Machine-readable alignment (MR-1…MR-4): the Required/Optional key lists
must match the registry's `configuration_requirements` domain exactly;
documentation must not diverge from the machine-readable source of truth.
