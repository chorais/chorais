# DP-D7 — Documentation Coverage Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does every DP obligation carry a completed, evidence-referenced source-to-document mapping — canonical source, runtime evidence, documentation location, status and residual concern — with no empty or assumed reference (commission §8, DPT-1)?

## 2. Corpus determination

The review target for this commission is the user-facing documentation corpus at `website/lattice/custom/` (hand-authored HTML, editable), with `website/lattice/generated/**` (graph-generated 2026-11-30, 2,663 pages) assessed for routing only, and the contract documents of record at `lattice/docs/contracts/` treated as anchors (never edited). This determination follows the Authority's framing that the majority of user-facing Lattice documentation is generated into the website repository, and the session finding that the generated corpus predates the Implementation Register disposition (2026-12-10), CCR rev 18 (2026-12-04), and the UT/Iceberg realisations.

**Generation-timing framing.** The underlying foundations (understanding engine, signals, lifecycle machinery) have long existed in the runtime, but the user-facing CLI surfaces — Exchange Plane, Iceberg, Synaptic/Pathfinder surfaces, tension — only became usable through the WS-F/WS-G designs and realisations. Coverage gaps in the corpus are therefore expected to be generation-timing artefacts, not doctrine losses, and are framed and routed accordingly.

## 3. Commission §8 traceability matrix (as executed)

| Obligation | Canonical source | Runtime evidence | Documentation location | Status | Residual concern |
|---|---|---|---|---|---|
| DP-1 Lens Behaviour | LRV2 instrument set + dispositions (ECOS-F root); ADR-0121; WSG-C3 §0 | `internal/lens/{execute,conditioning,carriage,conflict}.go`; RL2 ledger; `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` | `custom/lens-scenarios.html`, `custom/multi-perspective.html`, `custom/perspectives-and-lenses.html`, `custom/determinism-and-replay.html`, `custom/capability-map.html` | CURRENT after corrections C-01..C-05 | Generated concept pages INCOMPLETE → regeneration (FUTURE-DOC-DP-1) |
| DP-2 Conditioning | MPV acceptance evidence; WSG-C4 §5; ADR-0121 | `internal/lens/conditioning.go`; `synthesis_test.go` (LensConditioningDigest); LV02 journals | `custom/perspectives-and-lenses.html` (new §), `custom/understanding-engine.html`, `custom/emerging-understanding.html` | was MISSING → supplemented (C-04..C-06) | Conditioning concept node absent from graph (FUTURE-DOC-DP-2) |
| DP-3 Knowledge Evolution | RegistryHub/Resolve determinations; Iceberg dispositions (IPD-PD-1..10, IR-D4/IR-D7); ADR-0136/0137 | `internal/repository/chains.go` (DEL-3/DEL-4); `internal/reeval/outcomes.go` (RO-1..5); `internal/iceberg/rehydrate.go` | `custom/evolving-knowledge.html`, `custom/knowledge-evolution.html`, `custom/candidates-and-promotions.html`, `custom/cognitive-tension.html`, `custom/conflict-and-dissonance.html` | CURRENT after corrections C-08..C-10 | Truth-taxonomy user page MISSING (FUTURE-DOC-DP-3) |
| DP-4 Governed Transfer | OUV-4 acceptance (Model-1 Exchange Plane); ADR-0130; SCD/P5-D determinations | `internal/exchange/`; `cmd/lattice-exchange/main.go`; `sdk/exchange.go`; EX-MPV descriptors | `custom/developers/command-reference.html` (new entry), `custom/capability-map.html` (new row + boundary note), `custom/deployments.html` | was MISSING → supplemented (C-03, C-11) | Generated structural-absence/trust conflicts; register exchange row (STOP items) |
| DP-5 Operational Recovery | Iceberg dispositions (IPD-PD-4, IR-D4/IR-D7); ISR-1..ISR-5 routing | `internal/iceberg/{rehydrate,catalogue,trigger,hooks}.go`; `iceberg_test.go` IRT set | `custom/recovery.html` (major supplement), `custom/determinism-and-replay.html`, `custom/evolving-knowledge.html` | was INCOMPLETE → supplemented (C-07) | `what-lattice-cannot-do.html` recovery-scope sentence — STOP (Authority); Iceberg dedicated page (FUTURE-DOC-DP-5) |
| DP-6 Governed Runtime Behaviour | ADR-0124/0134; SCD determinations; AG-4 posture | `internal/authoritytrust/gate_test.go`; `internal/invocation`; `internal/stimulus/behaviour/execution.go` (GD-1..5) | `custom/understanding-engine.html`, `custom/capability-map.html`, `custom/decision-support.html` | CURRENT (no edit required); boundary note added (C-03) | Generated trust badge + structural-absence citation (STOP items) |

Every row contains actual evidence references verified in-repository during the source-map and spot-verification phases. No cell is empty or assumed.

## 4. Source maps by obligation

### 4.1 DP-1 / DP-2 source map (lens and conditioning)

| Source | Location | Class | Use |
|---|---|---|---|
| LRV2-RL2 ledger | `lattice/tests/results/.../LRV2-RL2/run-01/llv/llv-evidence-ledger.json` | Runtime evidence | 23-arm corpus, 23 replay entries, none diverged |
| MPV results note | `lattice/tests/results/.../LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` | Runtime evidence | TestMPV 9/9 PASS |
| LV02 digest table | `lattice/tests/results/.../LRV2-LV02/run-01/verify/lv02-digest-table.tsv` | Runtime evidence | Per-scenario digest identity |
| Lens execute / conditioning / carriage | `lattice/internal/lens/*.go` | Runtime implementation | Declared chains, conditioning carriage, replay-drift refusal |
| Working set | `lattice/internal/perspective/workingset.go` | Runtime implementation | Closed effect set (Include/Exclude/Prioritise) |
| WSG-C3 / C4 / C5 | Tranche-17 dir | Accepted deliverable | Reference/Operational distinction; conditioning provenance; governance boundary |
| ADR-0121 | `chorais/docs/adr/` | Doctrine | Lens doctrine anchor (cite-only) |
| Custom lens pages | `website/lattice/custom/{lens-scenarios,multi-perspective,perspectives-and-lenses,understanding-engine,determinism-and-replay,emerging-understanding}.html` | Documentation | Review + edit targets |

### 4.2 DP-3 / DP-5 source map (evolution and recovery)

| Source | Location | Class | Use |
|---|---|---|---|
| Chains / tombstones | `lattice/internal/repository/chains.go` | Runtime implementation | Retirement closes, tombstone terminality |
| Re-evaluation outcomes | `lattice/internal/reeval/outcomes.go` | Runtime implementation | RO-1..5 typed outcomes |
| Iceberg rehydrate / catalogue / trigger / hooks | `lattice/internal/iceberg/*.go` | Runtime implementation | RH-1..5, custody, T1..6, fail-closed seams |
| Iceberg tests | `lattice/internal/iceberg/iceberg_test.go` | Runtime evidence | IRT-6..14, 16, 19, 21..32 |
| IPD / IR dispositions | Tranche-17 dir + ECOS-F root | Accepted record | Preservation doctrine of record |
| Custom evolution/recovery pages | `website/lattice/custom/{evolving-knowledge,knowledge-evolution,cognitive-tension,conflict-and-dissonance,recovery}.html` | Documentation | Review + edit targets |

### 4.3 DP-4 / DP-6 source map (transfer and governed runtime)

| Source | Location | Class | Use |
|---|---|---|---|
| Exchange internals | `lattice/internal/exchange/` | Runtime implementation | Manifest Exported/Refused, provenance, admission |
| Exchange command | `lattice/cmd/lattice-exchange/main.go` | Runtime implementation | Modes, flags, agreement/steward |
| Exchange SDK | `lattice/sdk/exchange.go` | Runtime implementation | Manifest/ImportReport mirrors |
| EX-MPV descriptors | `lattice/tests/descriptors/EX-MPV-*.yaml` | Runtime evidence | Exchange legs R1..R5, I1..I3 |
| Authority trust / invocation / behaviour | `lattice/internal/{authoritytrust,invocation,stimulus/behaviour}` | Runtime implementation | Layer-A gate, zero-grant, GD-1..5 |
| Contract register | `lattice/docs/contracts/register.yaml` (rev 18) + `implementation-register.md` | Contract anchor | Concept coverage; exchange-row gap noted (routed) |
| Custom transfer/governance pages | `website/lattice/custom/{deployments,operational-scenario,what-lattice-cannot-do,decision-support,developers/command-reference,capability-map}.html` | Documentation | Review + edit targets |

## 5. DPT-1 assessment

**DPT-1 Documentation Coverage — PASS.** All six DP obligations have a completed source-to-document mapping with actual references (§3). Empty or assumed references: none.

## 6. Determination

The coverage matrix is complete and evidence-backed. The corpus determination (custom pages are the review-and-edit target; generated pages route to regeneration; contract artefacts are anchors) is recorded as the sanctioned scope of this commission and carried into DP-D8, DP-D9 and DP-D12.
