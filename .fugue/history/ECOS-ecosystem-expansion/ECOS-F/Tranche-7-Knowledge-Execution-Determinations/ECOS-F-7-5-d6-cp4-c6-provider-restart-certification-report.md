# ECOS-F:7:5
# D-6 CP4-C6 Provider & Restart Certification Report (M-5; CP4-C6)

## Status

Execution deliverable of work unit ECOS-F:7:5 "CP-4 Certification"
(milestone M-5), commissioned under Part II of the Combined
ECOS-F:7:4 Acceptance Determination & ECOS-F:7:5 CP-4 Certification
Commissioning Authority Act (fourth Fugue-Fast AF-2 activity),
certification target CP-4 (Knowledge Execution Certification, ratified
at charter approval CA-F-2). This report records the fresh SD-1
restart-chain execution across all three persistence providers and
records the per-component certification verdict for CP4-C6 as
execution evidence. Every evidence item in this report was executed
fresh 2026-11-22 this session (MR-1: no evidence reuse — the :6:5 and
:7:4 chain results are cited as provenance only; the certification
evidence is this session's fresh re-execution). SD-1 was executed
fresh (MR-4) and all provider legs were executed, PostgreSQL included
(MR-3). The CP-4 certification determination itself remains an act of
the Authority: nothing herein is self-accepted, no tranche is
certified, nothing is closed. All thirteen standing pauses remain
unlifted.

## Fresh SD-1 Chain Execution (MR-4)

The certified 11-phase restart chain was executed fresh 2026-11-22 on
all three providers, each phase a separate OS process, exit 0
end-to-end:

```text
persist → enumerate-verify (42 classes) →
discovery-persist → discovery-verify (7/7) →
determination-persist → determination-verify (candidates 5/5,
                          governance 3/3) →
foundation-persist → foundation-verify (FD 5/5, 2/2 executions) →
query-persist → query-verify → verify
```

All sub-checks PASS at every verify phase on every provider:
`exists`, `retrieved`, `sha256_match`, `contract_valid`,
`collision_fail_closed`, `reproduction_match`.

### Per-Provider Chain Table

| Provider | Chain root | Report | Final report state |
|---|---|---|---|
| filesystem | `/tmp/lattice-cp4-cert-fs` | `/tmp/lattice-cp4-cert-fs/report.yaml` | pass: true, failed: 0 |
| sqlite | `/tmp/lattice-cp4-cert-sqlite` | `/tmp/lattice-cp4-cert-sqlite/report.yaml` | pass: true, failed: 0 |
| postgres | `/tmp/lattice-cp4-cert-pg` | `/tmp/lattice-cp4-cert-pg/report.yaml` | pass: true, failed: 0 |

The filesystem chain additionally wrote `foundation-report.yaml`.
All three providers ran the full 11 phases fresh; PostgreSQL was not
skipped (MR-3).

## Foundation Record SHA-256 Cross-Provider Table

Foundation record SHA-256s are identical across all three providers
and identical to the values recorded since ECOS-F:7:3 — cross-provider
and cross-tranche byte determinism of the persisted artefact:

| Record | Class / linkage | SHA-256 | filesystem | sqlite | postgres | matches :7:3 |
|---|---|---|---|---|---|---|
| fd-re-evaluation-trigger-det-001 | Governance Initiation, linkage 2 | `faf4b4633ea3da16…` | identical | identical | identical | YES |
| fd-re-evaluation-trigger-det-002 | Explicit Submission, linkage 0 | `01986c4cde0d61d9…` | identical | identical | identical | YES |

## Three-Way Foundation Comparison

`foundation-compare` over the three per-provider reports, fresh
2026-11-22:

```text
filesystem vs sqlite      AGREE
filesystem vs postgres    AGREE
sqlite     vs postgres    AGREE
FOUNDATION RESTART EQUIVALENCE: PASS
report /tmp/lattice-cp4-cert-compare.yaml
```

2 executions on each provider, identical reproduction and persistence.

## Provider-Conformance Corpus Legs

Beyond the SD-1 chain, the corpus runners executed the sqlite and
postgres provider-conformance legs per estate fresh inside the battery
(assessment, determination and evolution estates, each leg ~10-12s).
The store packages `internal/store/fs`, `internal/store/sqlite` and
`internal/store/postgres` are all green in the fresh battery. Ordering
equivalence rides the canonical ordering authority (single shared
comparator); the compare verdict is AGREE on all pairs.

## R-1 Postgres Availability Precondition

R-1 (standing PostgreSQL availability precondition) was **SATISFIED
fresh**: the postgres SD-1 chain executed end-to-end on
`/tmp/lattice-cp4-cert-pg` with all phases exit 0 and final report
`pass: true, failed: 0`.

## Disposal Ordering (:6 SI-5)

The disposal ordering discipline held throughout the fresh chains: the
postgres final verify phase disposes the store; foundation-verify
never disposes postgres. Chain order was held on all three providers.

## Live CLI Smoke (production command)

`lattice foundation -provider sqlite -location
/tmp/lattice-cp4-cert-sqlite` was executed fresh through the
production command with request `fnd-cp4-cert-smoke-001`; the FD
record `fd-re-evaluation-trigger-cp4-cert-smoke` persisted with a full
outcome and `round_trip_verified: true`. The invocation surface
remains production-reachable.

## Component Verdict

| ID | Component | Fresh CP4-C6 evidence | Determination |
|---|---|---|---|
| CP4-C6 | Provider & restart certification | SD-1 executed fresh ×3 providers, 11 phases exit 0, all sub-checks PASS; foundation SHA-256s identical cross-provider and to :7:3; three-way compare AGREE ×3 (FOUNDATION RESTART EQUIVALENCE: PASS); provider-conformance corpus legs green; R-1 SATISFIED; disposal ordering held; live CLI smoke round_trip_verified — all fresh 2026-11-22 | **CERTIFIED — PASS** |

Per MR-6, the certification fails if any CP4 component fails; no
component of CP4-C6 failed.

## Exclusions Held (E-1..E-5)

All five commission exclusions held throughout: no tranche closure
(E-1), no validation execution (E-2), no closure determination (E-3),
no ECOS-F:9 scope (E-4), no ECOS-F:11 scope (E-5). Mandatory rules
MR-1..MR-4 are satisfied as evidenced herein; MR-5 (repository-truth
inspection) is discharged by the separate deliverable D-8.

## Submission for Determination

This report is submitted to the Authority as execution evidence toward
the ECOS-F:7:5 Certification Determination. The CP4-C6 component
verdict **CERTIFIED — PASS** is recorded as execution evidence only;
the CP-4 certification determination itself remains an act of the
Authority. Nothing herein is self-accepted, no tranche is certified,
and no closure act occurs. All thirteen standing pauses remain
unlifted.

End of D-6.
