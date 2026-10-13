# HITL-3 Chord Reference Corpus

Corpus assets created under **HITL-3 Batch P — P4.5 (P-R8)**: tranche-representative
Chord fixtures for Batches L, M, N, O, and P.

This activity creates regression corpus assets only. No grammar changes and no
capability changes are authorised or implemented by this corpus (P-R8 bounds,
verbatim: "This activity creates regression corpus assets only." / "No grammar
changes are authorised." / "No capability changes are authorised.").

## Layout

| Directory | Fixture | Tranche represented |
|---|---|---|
| `batch_l/` | `domain_remediation_contract_stabilisation.chord` | HITL-3 Batch L — Domain Remediation & RC Stabilization |
| `batch_m/` | `grammar_unification_ir_pipeline.chord` | HITL-3 Batch M — Grammar Unification & Unified IR Pipeline |
| `batch_n/` | `production_governed_cognition.chord` | HITL-3 Batch N — Production Cognition Materialisation |
| `batch_o/` | `cluster_materialisation_consensus.chord` | HITL-3 Batch O — Cluster Materialisation & Execution |
| `batch_p/` | `governed_cluster_capability_completion.chord` | HITL-3 Batch P — Governed Cluster Capability Completion |

Each fixture is a representative working example (complete declarations with
realistic field populations, not synthetic minimal snippets) exercising the
grammar surfaces its tranche built or hardened:

- **Batch L** — the unified persona declaration form (`persona > Name@version`
  with `cognition` and `config` sections), the surface whose persona metadata
  → file IR → effective IR → runtime envelope flow the hybrid replay reference
  contract validates.
- **Batch M** — split persona and cluster declarations (collation into single
  IR records), the ratified number-literal superset (including the `5e-1`
  exponent form), and both comment styles of the ratified comment family.
- **Batch N** — a governed persona declaration mirroring the governance
  carriage and metadata-requirement surfaces the production ingress authorship
  writes and the provider gate enforces.
- **Batch O** — a two-persona membership plus the coordinating consensus
  cluster (vote/dissent casting, weighted aggregation, fan-out io multiplicity,
  metadata propagation) — the declare → route → fan-out → coordinate → forward
  chain as a declaration.
- **Batch P** — the full packaging chain (persona + cluster + assembly with
  `uses` references + chorus with execution/governance posture) for the
  completed governed cluster capability. No provider is declared: provider
  transport is runtime-carried and optional (P-R4 D2); absence of transport
  preserves the deterministic path.

## Provenance discipline

Every fixture carries a header comment note declaring:

- the tranche represented,
- the capability represented,
- the expected parser/IR invariants.

The invariant line is machine-readable:

```
//   invariant: personas=1 clusters=1 assemblies=1 profiles=0 postures=0 expansions=0 choruses=1 scenas=0
```

The corpus regression suite
(`tests/test_hitl_3_batch_p_p4_5_chord_reference_corpus.py`) discovers every
fixture, runs the certified pipeline (parse → file IR → IR validate → effective
IR build, mirroring `tests/unit/test_stdlib_regression_suite.py`), and asserts
each fixture's declared invariants. The declared invariants are what make the
fixtures language-evolution sentinels: a grammar or pipeline change that alters
entity counts, breaks a declaration form, or breaks reference resolution fails
the corpus.

## Evidence

Corpus validation evidence is recorded under `tests/results/HITL-3/Batch-P/`
(`p4-5-corpus-pytest.txt`).