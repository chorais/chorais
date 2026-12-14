# WS3-A D9: Chord Fixtures and Authoring Guidance

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

## 1. Fixture status disclosure

**No new `.chord` fixture files were added to the sanity corpus in WS3-A.**
The commission's authoring examples are realised as canonical Chord sources inside
`tests/unit/test_ws3a_system_probe_sp_a.py` (parser-valid, executed end-to-end through
the real runtime). The sanity corpus remains at the accepted baseline: **106/106 green**
(re-verified at gate 2). If the Authority requires representative `.chord` fixtures
under `tests/golden/` or `tests/fixtures/`, that is an additive follow-up requiring only
unpinned fixture additions plus a recorded sanity-count change.

## 2. Authoring examples (canonical, executed in SP-A suite)

### Example 1 — Composition input → tool (SP-A1)

```chord
stage Probe : tool {
  tool greet(value: "${inputs.query}", provider_id: "probe@0.1.0")
  goto End
}
stage End {}
```

- **Meaning**: `inputs.query` references the hosted composition input.
- **Origin**: caller-supplied `query` parameter, carried into the binding environment
  by `run_chord` (AD-16). An authored `scena_metadata["query"]` takes precedence.
- **Availability**: from the start of execution.
- **Resolution**: at the consuming tool invocation, immediately before execution.
- **On failure**: if the hosted value is absent, the tool never starts; the diagnostic
  names `inputs.query` (`binding.reference.unresolved_path`).
- **Provenance**: a `binding_resolved` trace event records root, reference,
  invocation index, resolved type and governance outcome.

### Example 2 — Stage output → subsequent tool (SP-A2)

```chord
stage Name : tool {
  tool system_name(provider_id: "probe@0.1.0")
  goto Greet
}
stage Greet : tool {
  tool greet(value: "${stages.stage_Name.system_name.output_text}", provider_id: "probe@0.1.0")
  goto End
}
```

- **Meaning**: the output of the completed stage `Name`.
- **Origin**: runtime `accumulated_outputs` under the plan id `stage_<Name>`.
- **Availability**: only after `Name` completes; earlier resolution fails loudly.
- **Identity**: author-facing `stages.stage_Name.system_name.output_text`; internal
  storage keys are concealed by the binding contract (AD-1 R3).

### Example 3 — Missing reference refusal (SP-A3)

```chord
tool greet(value: "${inputs.absent_value}", provider_id: "probe@0.1.0")
```

The dependent subprocess never starts; the failure is explicit, pre-execution and
attributable.

### Example 4 — Literal preservation (SP-A4)

```chord
tool greet(value: "Hello $5 and {x} stays", provider_id: "probe@0.1.0")
```

Ordinary strings stay literals. Only marker **expressions** (`${...}` / `{{...}}`
binding forms) are treated as references on the executor resolution surfaces.
Marker-shaped text without a reference form (e.g. `$5`) is not silently reinterpreted.
Note AD-3: an **escape mechanism** for intentional literal markers is deferred; until
separately authorised, marker-bearing text that is not a valid reference receives an
explicit diagnostic rather than silent carriage.

## 3. Author-facing rules (summary)

1. Reference qualified roots only: `inputs.`, `stages.`, `joins.`, `memory.`, `error.`
   — no implicit unqualified lookup. `joins.` and `memory.` are **recognised but
   refused** pending WS3-B/WS3-D.
2. Unresolved references fail loudly before the dependent operation.
3. Filter suffixes (`${x:fmt}`) are refused pending WS3-C.
4. Types are preserved; no string coercion.
5. Reserved runtime keys (e.g. `_policy_state`, `__last_error__`) are never accessible.
6. Governance (`binding_root_permissions` in authored governance) can prohibit a root;
   prohibited access fails closed before consumption.
