# chorais-probe

System Probe reference plugin for Chorais canonical plugin execution.

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01, WS-1 (Chord and Chorais Execution Alignment)
**Authority:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
**Certified-surface class:** CS-P1 (ratified CS-B bounded extension)

## Identity (A-1 three-source version carrier, D9)

| Source | Value |
|---|---|
| 1. Entry-point name (authoritative declaration) | `probe@0.1.0` |
| 2. Supplying distribution version (`chorais-probe`) | `0.1.0` |
| 3. Packaged manifest (`chorais_probe/plugin_manifest.yaml`) | `0.1.0` |

All three agree exactly. Any inconsistency fails closed at canonical
admission; no default version, no normalisation, no aliasing.

## Entry point

```toml
[project.entry-points."chorus.providers"]
"probe@0.1.0" = "chorais_probe.adapter:ProbeProviderAdapter"
```

The plugin is independently installable (`pip install ./distributions/chorais-probe`
or the built wheel), depends only on the Python standard library, never
imports `chorais`, and is not bundled with the core runtime.

## Declared operations

| Operation | Inputs | Behaviour |
|---|---|---|
| `system_name` | none | Returns the `uname -s` system name |
| `greet` | `value` (string) | Returns `Hello {value}` — exact argument fidelity |
| `read_fixture` | none | Returns the fixed packaged fixture content |
| `delayed_echo` | `identifier` (string), `delay` (number, bounded 0–10 s) | Waits the bounded delay, then returns the identifier |

Every operation executes through an **independent shell subprocess** with a
fixed argv command form (no shell interpolation of caller values, no
`shell=True`). Argument validation is typed and fail-closed; unexpected
arguments and unknown operations fail loudly (SP-09). Subprocess exit status
is preserved as failure evidence. `delayed_echo` is sequentially invocable
only in WS-1; parallel fan-out, joins and cancellation belong to WS-4
(SP-13/SP-14 are specified, not implemented).

## Invocation contract (consumed by the canonical plugin-invocation bridge)

- `request.parameters["operation"]` — one of the four declared operations.
- `request.parameters["arguments"]` — mapping of typed operation arguments.
- Any other `parameters` key fails closed (EBC-1A no-silent-drop).
- Results are deterministic, mirroring the canonical response field shape
  (`provider_name`, `model_name`, `output_text`, `raw_output`,
  `latency_ms`, `metadata`), with the probe-side provenance record attached
  for SP-10/SP-11 evidence.

## Manifest admission

The packaged `chorais_probe/plugin_manifest.yaml` is the authoritative
admission artefact (ADR-0101 §5.3), consumed unchanged by the canonical CS-P2
loader (`chorais.execution.plugin_manifest_loader`) and the admission
substrate (`chorais.execution.plugin_admission`). Manifest admission grants
no execution authority by itself.
