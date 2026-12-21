# RC-WS5A Diagnostic Matrix — live CLI probes (2026-12-21)

Command for every row: `.venv/bin/python -m chorais.cli.main run <chord> --output json` (plain CLI, no plugin env, repo HEAD b83cd562, tracked tree clean).

| Row | Providers block | Authored stage hint | capability_profile.providers | Error seam | Code | Message |
|---|---|---|---|---|---|---|
| Shipped (example1_basic) | none | `provider.default` | () | binding records empty (`_provider_records`) | `runtime.binding.provider_not_found` | Provider hint not found: provider.default |
| Probe A (a_keyhint_noblock) | none | `default_provider` | () | binding records empty | `runtime.binding.provider_not_found` | Provider hint not found: default_provider |
| Probe B (b_keyhint_block) | `default_provider: {provider_id: "provider.default"}` | `default_provider` | ("default_provider",) | binding records empty (discover miss on key) | `runtime.binding.provider_not_found` | Provider hint not found: default_provider |
| Probe C (c_nohint) | none | synthetic `default` (chorais/scena/ast.py:766-771) | () | binding records empty | `runtime.binding.provider_not_found` | Provider hint not found: default |
| Probe D (d_block_nohint) | `default_provider: {provider_id: "provider.default"}` | synthetic `default` | ("default_provider",) | membership precheck (`resolve_capabilities`, provider_adapter.py:93) | `runtime.tool.unknown_provider` | unknown provider 'default' |
| Probe E (e_block_valuehint) | `default_provider: {provider_id: "provider.default"}` | `provider.default` | ("default_provider",) | membership precheck | `runtime.tool.unknown_provider` | unknown provider 'provider.default' |

All six rows FAIL. No authoring-only configuration reaches execution through the plain CLI for a frozen-map tool (`llm_generate`).

Decisive facts:
1. Dotted string VALUES parse and lower everywhere (probes A/E authored; no parse error).
2. `ProviderBackedWorkspaceAdapter.__post_init__` (chorais/runtime/provider_backed_tools.py:679-703) ships a built-in registry containing `provider.default` (all capabilities, enabled), `provider.disabled`, `provider.embedding-only` — the VALUE namespace IS registered at the workspace layer.
3. Binding records are built from `capability_profile.providers` = providers-block map KEYS (run_chord.py:467+535 via context_builder.py:194-197); key lookups miss the built-in value registry → records always empty on plain CLI → any hint fails (provider_binding_v1.py:137-148).
4. The x142 harness passes because it sets `capability_profile.providers` from the VALUES (tests/examples/_x142_harness.py:~236) → membership passes, records populated from the built-in registry → bind succeeds.
5. MVP-R2 plugin fixtures (F01–F06, F13 variant) pass because `greet`/`delayed_echo`/hint `probe@0.1.0` are NOT in the frozen capability map (`provider_binding_v1.py:9-25`) → `capability_for_tool_id` KeyError → `_unbound_target` escape (provider_adapter.py:219-228) bypasses `DefaultProviderBindingV1` entirely.
