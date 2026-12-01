# ECOS-F-11-3-d4-fixture-expansion-record.md

> Work unit: ECOS-F:11:3 — Repository Capability Realisation, executed under **AUTHORITY-ECOS-F-11-3-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Status: realisation. PROVISIONAL pending AUTHORITY-ECOS-F-11-3-REVIEW-01.

## 1. Principle

New semantics cost fixtures, not providers (RCHECK-9). Every realised capability is exercised through provider-neutral scenario fixtures; provider legs differ only by which store backs them. Adding a provider leg or a future semantic change requires no provider-specific test code.

## 2. Estate Inventory

`tests/fixtures/repository/` — 48 files, committed at lattice `56e0536`:

- `index.yaml` — estate manifest: `estate{programme: ECOS-F:11, work_unit: ECOS-F:11:3, surface: repository, pinned_register: 14}`; `documents:` manifest (18); `fixtures:` manifest (29). The runner verifies provenance and the Register-14 pin before executing anything.
- **18 scenario documents** (`rep-doc-*.yaml`): bases `asrt-rep-base-001/002`, successors `succ-001..005` (a chain with one unbound successor), tombstones `tomb-001..003` plus `tomb-001-b` (second-chain identity for DEL-4), `carrier-001` (marker-carrying update record), `tomb-unmarked`, `tomb-malformed` (malformed marker), `stale-revision` (rev:13 document for RM-1), `unknown-class` (FA-NOT-DECLARED for RM-2), `lens-001` (FA-LENS, no `Supersedes` field — UPS-9 surface). Every document satisfies the authority-trust admission gate (non-empty Evidence locators; `Provenance: Declared`).
- **29 scenario fixtures**: 12 positive (`rep-pos-*`) and 17 dark (`rep-dark-*`).

## 3. Scenario Schema

Each fixture declares: `fixture{id, kind: positive|dark, surface, requirements: [specification IDs], note}`, `seed: [{file, via: persist|retire}]`, `op: {kind: none|persist|update|retire|current|enumerate-all|retired-targets|indexed|page-walk|page|index-divergence, document, class, scope, cursor, page_size, registry_mode}`, `expect: {et: none|ET-1|ET-2, rule, refs, current_class, current, retired_targets, page_complete}`.

## 4. Coverage Map (summary)

- **Positive (12)**: persist; update-chain; update-chain-tip resolution; update-independent chains; retire-tombstone; retire-identity (per-identity, sibling survives); retire-second-chain; enumerate-multi-class; enumerate-empty; page-walk; index-consume; registry-admit (revision-conformant, declared class).
- **Dark (17)** — all fail closed with typed refusals: update-unbound (F11-UPS-BINDING), update-competing (F11-UPS-COMPETING), update-absent-predecessor (ET-2), update-terminal (F11-DEL-TERMINAL), update-carrier (F11-DEL-CARRIER), persist-carrier, retire-unmarked (F11-DEL-BINDING), retire-malformed (F11-DEL-BINDING), retire-absent-target (ET-2), retire-terminal-identity (F11-DEL-BINDING/ET-2), registry-stale-revision (F11-RM-REVISION), registry-unknown-class (F11-RM-CLASS), lens-update (F11-UPS-BINDING), page-size-zero (F11-PAG-SIZE), page-size-over-bound (F11-PAG-SIZE), page-cursor-malformed (F11-PAG-CURSOR), index-divergence (F11-IDX-DIVERGENCE).

## 5. Runner Mechanics

`internal/repository/corpus_test.go`:

1. Loads `index.yaml`; verifies estate provenance and the Register-14 pin (refuses to run against an unpinned register).
2. Integrity check: bidirectional orphan-free correspondence between the manifest and the tree; every fixture's document references resolve within the documents manifest; document IDs match filenames.
3. Executes every fixture as a subtest per provider leg (filesystem, SQLite, PostgreSQL; PostgreSQL leg runs live when a server is reachable, else is skipped honestly).
4. Before each scenario: seeds documents via `Persist`/`Retire`, records the estate digest.
5. Executes the operation; evaluates the expectation (ET class, rule label, resulting refs, current tips, retired targets, page completion).
6. For refusal expectations: asserts **INV-11-5 atomicity** — the estate digest is unchanged after the refused attempt (except the index-divergence scenario, where the scenario's own sanctioned persist is the subject).
7. Cross-provider outcome equivalence: for fixtures with ≥2 legs, canonical post-operation ref-state strings must agree across providers.

## 6. Relationship to Existing Estates

- Extends the discovery-corpus runner pattern already ratified in the programme (lineage runners in `internal/{assessment,determination,evolution,discovery}` remain untouched and green — VO-11-5 no-regression posture).
- The repository fixture estate is additive; no existing fixture was modified. `REGENERATION GATE` and `BEHAVIOURAL CORPUS GATE` both PASS empty-diff after expansion.
