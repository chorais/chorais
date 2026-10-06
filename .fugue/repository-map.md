# Chorais Repository Map

Machine-friendly summary. Details: `.fugue/codebase-guide.md`.

## Implementation (federated platform — six peer roots)

```text
chorais/        core runtime
chord/          language and compiler
cognition/      cognitive services
sutarti/        distributed runtime
ensemble/       orchestration
presence/       operator experience (SvelteKit)
```

Supporting content: `standard_library/`, `ecosystem/`, `examples/`

## Architecture (authoritative, by priority)

```text
Priority 1  docs/architecture/   docs/design/   docs/adr/
Priority 2  governance/
Priority 3  spec/
```

## Documentation

```text
docs/            documentation, guides, cli references, diagrams
README.md        CHANGELOG.md   CONTRIBUTING.md
```

## History

```text
Canonical    conversation_history/
Secondary    docs/audit  docs/design  docs/deliverables  docs/governance  docs/spec
Legacy       archive/
```

## Validation

```text
Primary     tests/
Secondary   presence/tests/
Execution   CI scripts (scripts/) + Makefile targets
Results     tests/results/<BRANCH_NAME>/<TRANCHE_ID>/
Fixtures    tests/fixtures/<purpose>/
```

## Generated

```text
chord/parser/generated/    graphify-out/    cli_outputs/
tests/results/             chorus_runtime.egg-info/    .generated-backup/
.venv/                     .venv_py312/               .pytest_cache/
```

## Protected

```text
Always protected          archive/
Normally protected        conversation_history/   .generated-backup/   graphify-out/
                          chord/parser/generated/  .venv*
Approval required         docs/architecture/   docs/design/   docs/adr/
```

Note: `conversation_history/` items that are recorded outputs of an **open** tranche
(session logs, DECOR files, etc.) are mutable while that tranche is open; once the
tranche closes they become nominally protected.