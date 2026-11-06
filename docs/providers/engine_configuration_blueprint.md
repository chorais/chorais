# Engine Configuration Blueprint

Engine admissibility guidance and the standard engine configuration
template (FC-004B GI-4, Addendum A3).

Providers **consume** configuration. Engines **govern** configuration.
The distinction is explicit and normative following FC-001, FC-003A and
FC-003B.

## Engine responsibility

Engines own:

- Admission (requirement validation at registration)
- Hydration (carriage of declared values to the runtime context)
- Validation (required present / required missing / unknown values)
- Routing (selection remains declaration-blind)
- Execution (invocation hand-off to the provider)
- Observation (provenance surfaces)

## Engine admissibility surface

| Key | Required | Purpose |
|---|---|---|
| endpoint | Yes | Connection target |
| db_path | Yes | Storage location |
| api_key | Optional | Runtime credential |

The admissibility surface above is the normative example shape. Each engine
surface documents its own keys with the same columns.

## Admission rules

| Rule | Action |
|---|---|
| Missing Required | Reject |
| Malformed Value | Reject |
| Unknown Value | Warn (`X7402` providers / `X7A02` memory) |
| Ignored Value | Disclose |

## Ownership boundaries (normative)

- **Provider** owns requirements.
- **Deployment** owns values.
- **Admission** owns validation.
- **Runtime** owns execution.

## Observation surface

- Requirement Origin (declared `configuration_requirements`)
- Value Origin (deployment-supplied values; never recorded)
- Admission Outcome (redacted `configuration_admission`)
- Hydration Outcome (declaration carriage to the runtime context)
- Consumption Outcome (`configuration_provenance` origins; memory
  `config_source` log line)

## Enforcement surface

| Posture | Engine status |
|---|---|
| Reject | Implemented — missing required / malformed declarations fail registration (`ProviderMetadataError` / `MemoryMetadataError`) |
| Warn | Implemented — undeclared supplied values produce admission diagnostics (`X7402` / `X7A02`), status `admitted_with_warnings` |
| Ignore | Disclosed — engine passes keys through; disclosure is the provider family's documentation obligation |
| Filtered | **Status: Reserved — Not Implemented** until future authority action |

## Documented engine surfaces

Filled example (proven workable): the **registry configuration-admission
surface** — the seam in
`chorais/registry/base_registry.py` (`_validate_configuration_requirements`
hook, opt-in no-op in the base class), overridden by
`chorais/providers/registry.py` (AI providers) and
`chorais/memory/registry.py` (memory providers), with the redacted outcome
carried onto entries by `chorais/registry_entry_boundary_adapter.py`
(`configuration_requirements` + `configuration_admission` metadata
domains).

That surface demonstrates every rule above: missing required values reject
before identity-contract build; required present admits with a redacted
outcome; undeclared supplied values warn without rejecting; malformed
requirement shapes fail loudly; registrations without declared requirements
are unchanged.

## Guidance for future engine surfaces

1. Implement requirement validation in the existing registration seam —
   no new admission architecture.
2. Record the admission outcome as a redacted metadata domain (key names
   and status only, never values) so it lands in entry metadata.
3. Warn, do not reject, unknown values — unknown keys are the normal
   surface of family evolution.
4. Disclose every ignored key; silent inertness is prohibited.
5. Leave Filtered reserved; do not implement without authority action.
