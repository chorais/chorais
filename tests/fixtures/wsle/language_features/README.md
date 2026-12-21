# WS-LE Language-Feature Chord Fixture Corpus (LE-M5)

Canonical corpus of real authored `.chord` files demonstrating the language
capabilities delivered through WS6-D and WS-LE, commissioned under
`AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01`
(parent commission: the LE-M5 final-integration commission).

Every file is a complete standalone Chord document (profile, personas,
assembly, chorus, scena) using accepted syntax only. Machine-readable
metadata: `manifest.json`. Canonical cross-workstream fixture inventory:
`tests/fixtures/chord-fixtures-manifest.json` and `tests/fixtures/CHORD-FIXTURES.md`.

## Layout

| Directory | Contents | Count |
|-----------|----------|-------|
| `golden/` | Successful language demonstrations (`g01..g18`) | 18 |
| `dark/` | Expected typed failures (`d01..d16`) | 16 |
| `integration/` | Multi-feature execution journeys (`i01..i10`) | 10 |

Total: **44 fixture scenarios**. Fixture IDs are `LE-M5-CF-G01` .. `LE-M5-CF-I10`.

## Execution

All 44 scenarios are executed by
`tests/unit/test_wsle_m5_language_feature_corpus.py`
(`TestGoldenCorpus`, `TestDarkCorpus`, `TestIntegrationCorpus`).

- Golden and integration fixtures parse through the production Chord parser
  (`chord_to_scena`), lower through FileIR/EffectiveIR, materialise canonical
  Scena and execute through the plan runtime pathway with deterministic
  built-in tools (`greet`, `system_name`) and the probe provider
  (`probe@0.1.0`).
- Error-path fixtures use the WS-7/LE-M4 scripted failing-invoker harness
  (`runtime.tool.execution_failed`, `runtime.policy.tool_disallowed`).
- Identity-evidence fixtures (per-iteration / per-persona records) use the
  stage-level executor bridge with journal iteration records.
- D14 Form 2 uses the LE-M4 runtime error-stage configuration harness.
- I09 wraps recorded replay in zero-call spies; provider capability
  resolution is prohibited during reconstruction.

Seeds (runner-side WS-3 accumulated outputs, keyed `stage_<Name>`) are noted
per fixture in its header and in `manifest.json`.

## Capability coverage

- **WS6-D D2 baseline**: typed scalar let, Boolean-only conditions, if/else,
  numeric comparison, literal/computed/nested indexing, immutable lexical
  scope (G01..G09, I01, I02, I10).
- **LE-M1**: computed indexing and its rejection gates (G08, D04..D06, I03).
- **LE-M2**: immutable define publication and single-assignment enforcement
  (G10, G11, D07, D08, I03, I10).
- **LE-M3**: bounded for each, nested iteration, current-item bindings,
  persona-scoped with and with-all fan-out, plus their rejection gates
  (G12..G16, D09..D12, I04..I06, I10).
- **LE-M4**: authored `stage ... : error`, existing `on_error` transition,
  `error.*` binding, handled-and-continued, handled-and-terminated,
  failed-but-complete, governance-refusal precedence, journal and recorded
  replay (G17, G18, D13..D15, I07..I09).
- **Reserved-syntax rejection**: try/catch/finally stays rejected (D16).

## Documentation policy

Fixtures carry `Documentation mapping` headers and `documentation_refs`
entries mapping to the accepted pre-M4 documentation matrices
(DOC-EX-063..070, DOC-WT-014..019, DOC-TUT-013/014). **All mapped
requirements remain EVIDENCE-PENDING.** This corpus is verified source
material for future documentation generation; it does not complete any
documentation requirement, which remains separately commissioned.

## Preservation

No product-source, grammar, parser, runtime, XM8-manifest, historical-fixture
or golden-assertion change is authorised or made by this corpus. The XM8
lockdown manifest (`mvp/lockdown_manifest.json`) remains separate and
unchanged.
