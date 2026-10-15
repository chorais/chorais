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
Canonical    .fugue/history/
Secondary    docs/audit  docs/design  docs/deliverables  docs/governance  docs/spec
Legacy       archive/
Retired      conversation_history/ (2026-10-13; corpus moved to .fugue/history/, original preserved at archive/conversation_history/)
```

## Historical Governance Record

### History Root

The history root contains programme,
tranche, authority, reconciliation,
ratification, closure, determination,
and governance records.

The canonical history root is resolved
according to the Governance Core History
Root Resolution Rule.

Typical locations include:

- `.fugue/history/` (canonical)

`conversation_history/` was retired on 2026-10-13; the corpus now lives at
`.fugue/history/` and the retired original is preserved at
`archive/conversation_history/`.

Consumers must resolve history root
according to the Governance Core
resolution rule and must not hard-code
history paths.

Historical records are first-class
governance evidence and are authoritative
when consumed according to repository
precedence rules.

Purpose:
Authoritative repository of programme,
tranche, authority, reconciliation,
ratification, closure, and determination
records.

Historical records are first-class
governance evidence.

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
Normally protected        History Root   .generated-backup/   graphify-out/   
                          chord/parser/generated/   .venv*
Approval required         docs/architecture/   docs/design/   docs/adr/
```

Note: historical records located within History Root that are recorded outputs
of an open tranche (session logs, DECOR files, etc.) remain mutable
while that tranche is open.

Once the tranche is ratified and closed they become nominally
protected under the Governance Core record-class model.
