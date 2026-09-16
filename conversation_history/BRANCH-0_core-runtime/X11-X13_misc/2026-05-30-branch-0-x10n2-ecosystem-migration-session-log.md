# X.10.N-2 Ecosystem Migration Session Log

Date: 2026-05-30
Branch: branch-0
Ticket: X.10.N-2 - Ecosystem Migration & Layer Consolidation

## Intake

- Execute a single-pass structural migration before X.11.
- Preserve frozen runtime/language/governance/precedence/provenance/security/scena lifecycle/execution hub surfaces.
- Finalize multi-layer architecture split:
  - Layer 0 runtime core under chorais/
  - Layer 1 ecosystem under ensemble/
  - Layer 2 plugins/bundles
  - Layer 3 workspace overlays

## Status

- Completed: X.10.N-2 implementation slice and targeted verification.
- Migration state: ready for X.11 pre-execution planning.

## Progress

1. Converted X10 registries to generic ecosystem loaders:
   - Added:
     - ensemble/providers/loader.py
     - ensemble/personas/loader.py
     - ensemble/scena_library/loader.py
   - Converted legacy registry modules to compatibility shims:
     - ensemble/providers/registry.py
     - ensemble/personas/registry.py
     - ensemble/scena_library/registry.py
   - Updated package exports to prioritize generic loader names.

2. Performed CLI split:
   - Added core CLI package:
     - chorais/cli/__init__.py
     - chorais/cli/main.py
   - Added ecosystem CLI entrypoint:
     - ensemble/cli/main.py
   - Reduced ensemble/cli/cli_extensions.py to compatibility shim.
   - Updated console scripts in pyproject.toml:
     - chord -> chorais.cli.main:main
     - ensemble -> ensemble.cli.main:main

3. Migrated LSP to loader-backed ecosystem snapshot path:
   - Added:
     - ensemble/lsp/hub_snapshot.py
   - Updated:
     - ensemble/lsp/server.py
     - ensemble/lsp/__init__.py
   - LSP now consumes temporary ecosystem hub snapshot (stub bridge for X.11).

4. Updated discovery path integration (additive, opt-in):
   - Added RuntimeRegistryHubBuilder.with_ensemble_ecosystem_loaders in chorais/execution/discovery.py
   - Preserves default discovery precedence behavior unless explicitly invoked.

5. Migrated chorais/x10 registry surfaces to forwarding shims:
   - chorais/x10/providers/registry.py
   - chorais/x10/personas/registry.py
   - chorais/x10/scena_library/registry.py
   - Updated corresponding __init__.py exports.

6. Removed old chord compatibility shim modules:
   - Deleted chord/cli_extensions.py
   - Deleted chord/chord_onboard.py

7. Updated tests and added new migration integration coverage:
   - Updated mvp provider/persona/scena/cli/onboarding/examples/ensemble tests to new loader and CLI split paths.
   - Added:
     - tests/mvp/ensemble/test_x10n2_migration_integration.py

8. Generated X.10 ecosystem freeze artifact:
   - ensemble/freeze_manifest_x10n2.json

## Test Delta

- Command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest tests/mvp/providers/test_provider_golden_x101.py tests/mvp/providers/test_provider_dark_x101.py tests/mvp/personas/test_persona_golden_x102.py tests/mvp/personas/test_persona_dark_x102.py tests/mvp/scena/test_scena_library_golden_x103.py tests/mvp/scena/test_scena_library_dark_x103.py tests/mvp/cli/test_cli_golden_x104.py tests/mvp/cli/test_cli_dark_x104.py tests/mvp/lsp/test_lsp_golden_x105.py tests/mvp/lsp/test_lsp_dark_x105.py tests/mvp/ensemble/test_ensemble_consolidation_golden_x10n.py tests/mvp/ensemble/test_ensemble_consolidation_dark_x10n.py tests/mvp/onboarding/test_onboarding_golden_x108.py tests/mvp/examples/test_examples_golden_x107.py tests/mvp/ensemble/test_x10n2_migration_integration.py -q
- Result:
  - 78 passed, 41 subtests passed
- Runtime:
  - ~1.17s

## Notes

- Discovery bridge is additive and intentionally opt-in to avoid perturbing frozen runtime behavior in default paths.
- Legacy X101/X102/X103 class names remain available via compatibility shims in registry modules for transition stability.
