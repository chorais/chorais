# ECOS-F:6:0 D-7 — CP-3 Planning Matrix

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-7). Produces the authoritative
execution plan for CP3-C1..C-8 (approved charter §Acceptance Boundary —
CP-3). Planning only: no certification executed, no evidence produced
beyond this plan, no implementation performed. Submitted for the
ECOS-F:6:0 Disposition Review; no self-acceptance occurs.

---

# 1. Standing Rules (from the charter certification expectations)

```text
Executed once over the complete discovery/query population — no
sampling. Every component PASS; no abbreviation. CP-1 and CP-2 are
standing floors: any regression of either fails CP-3, no exception.
Certification under discovery-only authority (no implementation,
remediation or self-acceptance authority). Fresh execution only —
no prior result reused without re-verification. Evidence feeds the
ECOS-F:6 closure determination (CP-2 → 5:5 → V-01 pattern).
```

# 2. Planning Matrix

| ID | Component | Producer | Consumer | Evidence Source | Verification Method | Acceptance Destination |
|---|---|---|---|---|---|---|
| CP3-C1 | Discovery & query realisation completeness — B-8/B-9 implemented and evidenced; reconciliation to charter scope, IA-04 and the Scoped Read-Path Enumeration boundary | Implementation work unit(s) (serial-commissioned) | CP-3 certification work unit (discovery-only authority) | Per-surface realisation inventory built from D-1 (B8-1..B8-10) and D-2 (Q9-1..Q9-14) inventories; dispatch/runtime census of the realised surfaces | Reconciliation of every inventory item to executable code + invocation path (FBR-1..FBR-5); no behaviour accepted by assumption | CP-3 determination → ECOS-F:6 closure evidence |
| CP3-C2 | Semantic correctness — outcomes agree with ratified models; invalid queries rejected per IA-04 §18; fail-closed per owning doctrine | Implementation work unit(s) | CP-3 certification work unit | Evaluation evidence; negative and dark-path suites (Q9-2, Q9-12; B8-4 ambiguity; M4-4) | Fresh execution of negative/dark-path batteries; outcome-vs-model comparison per IA-04 row (D-3) | CP-3 determination |
| CP3-C3 | Behaviour corpus expansion — discovery/query fixtures; index integrity; zero orphans; full traceability | Implementation work unit(s) | CP-3 certification work unit | Corpus estate at `tests/fixtures/generated/behaviour/` (expanded with discovery/query fixtures: positive, negative, boundary, dark-path, fail-closed, ambiguity); index_gen.yaml | behaviourgen -verify; fixture-orphan detection; index validation; Rule → Code → Test → Fixture → Outcome traceability matrix (ECOS-F:5:4 pattern) | CP-3 determination |
| CP3-C4 | Layer-boundary integrity — no governance or semantic authority in the schema layer; layer-1 unchanged; ADR-0140 D-5 preserved as amended by G-7 | Implementation work unit(s) (byte-stability evidence) + CP-3 work unit (verification) | CP-3 certification work unit | Layer-1 byte-stability comparison; boundary verification against the G-7 amendment act | Byte-stability check of layer-1 contracts and generated register; adversarial grant-path/write-path search (V-01 pattern); Register Revision 11 unchanged | CP-3 determination |
| CP3-C5 | Structural floor revalidation — CP-1 battery re-executed PASS; CP-2 corpus posture preserved (0 orphans, determinism, prior families unregressed) | CP-3 certification work unit | CP-3 determination; ECOS-F:6 closure | Fresh CP-1 certification battery; corpus regression evidence | Fresh `go build` / `go vet` / `go test ./...` / `registergen -verify` / `certify` / `behaviourgen -verify`; determinism re-verification; no result reuse | CP-3 determination |
| CP3-C6 | Persistence, provider and restart stability — provider equivalence over discovery/query surfaces; SD-1 restart chain re-executed wherever store read semantics changed (mandatory, never assumed); R-1 precondition status recorded | Implementation work unit(s) + CP-3 work unit | CP-3 certification work unit | Provider equivalence evidence (Filesystem, SQLite, PostgreSQL) over discovery/query surfaces; SD-1 restart per provider with fresh roots and fresh processes | Three-way provider equivalence; three-way restart equivalence; R-1 PostgreSQL-availability status recorded in evidence | CP-3 determination |
| CP3-C7 | Runtime-governance evidence — no grant paths; Trust Never Cached; Visibility Evaluated At Access; visibility-gated discovery honoured; B-12 non-mutation preserved | Implementation work unit(s) (per-surface evidence) + CP-3 work unit (verification) | CP-3 certification work unit | Per-surface governance-boundary evidence across discovery/query surfaces (B8-4, B8-5, B8-9, Q9-11, Q9-12) | Runtime-state-change tests proving no caching (ECOS-F:5:3 pattern); adversarial grant/write-path search; non-mutation fixtures | CP-3 determination |
| CP3-C8 | Closing repository truth — complete non-sampled inspection; every claim supported by executable evidence; documentation never implementation; shadow-implementation search clean | CP-3 certification work unit (or a dedicated closing-inspection unit, per serial commissioning) | ECOS-F:6 closure determination | Closing truth inspection report over implementation, tests, fixtures, evidence, generation, documentation | Non-sampled inspection; claim → repository-reality verification for every certification claim; shadow-implementation and stub-certification search (V-01 pattern) | ECOS-F:6 closure determination |

# 3. Prerequisites Recorded at Planning Time

1. **DI-4/SD-1 dependency chain** — CP3-C6 execution presumes the
   enumeration implementation (which modifies `internal/store`) is
   accompanied by DI-4 direct provider tests; SD-1 is mandatory, and
   its re-execution cannot be waived or assumed (D-5 §4/§8).
2. **R-1 precondition** — full-skip-free provider battery requires a
   reachable local PostgreSQL maintenance server (`LATTICE_PG_BASE_DSN`
   override exists); status shall be recorded, not assumed.
3. **Floors** — CP-1 (structural) and CP-2 (behavioural) must hold
   throughout; any regression fails CP-3, no exception.
4. **No sampling, fresh execution, discovery-only authority** — per
   the charter certification expectations, restated above.

# 4. Completeness Statement

All eight CP-3 components are planned with producer, consumer,
evidence source, verification method and acceptance destination. No
component is unplanned; no obligation is implied rather than stated.

End of D-7.
