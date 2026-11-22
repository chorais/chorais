# ECOS-F:2
# ECOS-F:2:4
# Cross-Provider Certification & Equivalence Report — Execution Record

## Status

Executed — Awaiting Authority Disposition

## Date

2026-11-19

## Authority Basis

Executed under the ECOS-F:2:4 commission (recorded verbatim at
`ECOS-F-2-4-cross-provider-certification-equivalence-report-commission.md`)
within:

```text
ECOS-F:2
Persistence Portability & Provider Validation
```

following acceptance of ECOS-F:2:1, ECOS-F:2:2 and ECOS-F:2:3 (ECOS-F:2:4
determined READY FOR COMMISSIONING at the ECOS-F:2:3 disposition D-14) and
commissioning by separate Authority direction (E2-R2 serial discipline
honoured).

---

# Summary

ECOS-F:2:4 performed tranche-wide certification of the implemented
persistence architecture. All three certified providers — filesystem,
sqlite, postgres — executed the complete generated fixture corpus (11
fixtures) through the provider-neutral conformance harness and agree
corpus-wide in verdict, error classification and rule identity (E2-R1):
three pairwise comparisons, zero divergences, with byte-identity holding
for the persisted positive record on every provider. The consolidated
equivalence report (D-2) and cross-provider certification report (D-1)
were produced as derived evidence pointing at machine-measured artefacts;
the persistence capability inventory (D-3), persistence architecture
assessment (D-4) and outstanding-persistence-capabilities register (D-5)
characterise and bound the architecture; the ECOS-F:2:5 handoff package
(D-6) prepares CA-1 Restart / Re-Read Validation.

No provider was modified and no new provider code was written (AC19).
No contract artefacts were modified (E2-R3). No excluded capability domain
was touched (E2-R4). The regeneration gate remains passing.

---

# Implementation Evidence

## Lattice repository artefacts

No implementation code was created or modified by this work unit. The
commission is a certification and evidence exercise; its exclusions
("Implement Additional Providers, Modify Existing Providers …") and AC19
("No provider modifications are required to achieve certification") are
honoured. Deliverables are documentation and results artefacts only:

| Artefact | Path | Deliverable |
|----------|------|-------------|
| Provider Capability Inventory | `docs/providers/persistence-capability-inventory.md` (P-1..P-3, IA-1..IA-10) | D-3 |
| Persistence Architecture Assessment | `docs/providers/persistence-architecture-assessment.md` | D-4 |
| Outstanding Capability Register | `docs/providers/outstanding-persistence-capabilities.md` (OP-1..OP-16, commission classifications verbatim) | D-5 |
| CA-1 Handoff Package | `docs/providers/ECOS-F-2-5-HANDOFF.md` | D-6 |

## Results artefacts (IC-5, D-1/D-2/D-7)

| Artefact | Path | Class |
|----------|------|-------|
| Filesystem conformance RunResult | `results/ECOS-F-2-4-filesystem-conformance.yaml` | machine-measured |
| SQLite conformance RunResult | `results/ECOS-F-2-4-sqlite-conformance.yaml` | machine-measured |
| PostgreSQL conformance RunResult | `results/ECOS-F-2-4-postgres-conformance.yaml` | machine-measured |
| Filesystem ↔ SQLite equivalence report | `results/ECOS-F-2-4-equivalence-filesystem-sqlite.yaml` | machine-measured |
| Filesystem ↔ SQLite ↔ PostgreSQL equivalence report | `results/ECOS-F-2-4-equivalence-cross-report.yaml` | machine-measured |
| ECOS-F:1 certification matrix report (supporting) | `results/ECOS-F-2-4-certification-report.yaml` | machine-measured |
| Cross-Provider Equivalence Report | `results/ECOS-F-2-4-cross-provider-equivalence-report.yaml` | derived (D-2) |
| Cross-Provider Certification Report | `results/ECOS-F-2-4-cross-provider-certification-report.yaml` | derived (D-1) |

Every value in the derived artefacts is copied verbatim from the
machine-measured artefacts (IC-5 discipline: hand-authored reports never
present numbers as directly measured).

## Certification-framework agreement basis (A-5, AC10)

The ECOS-F:1 certification matrix (`cmd/certify`: register linkage, index,
validator, provider, path, regeneration, error taxonomy, drift) executes
against the certified filesystem baseline, which remains the ECOS-F:1
baseline provider; its provider surface is provider-parameterised through
`certify.Config.ProviderOpen` (ECOS-F:2:1 AC7). Corpus-wide certification-
framework agreement for sqlite and postgres is measured through the
provider-neutral conformance harness, which executes the same generated
validator, index and fixture corpus through `store.Store` with identical
expectations (verdict, ET class, rule identity, byte-identity). The
taxonomy probe surface is filesystem-mechanism-specific by design (it
corrupts stored bytes at the filesystem layer; only `fs.Provider`
implements `Root()`), so it is not reattributed to other providers.
This posture matches the ECOS-F:2:2 and ECOS-F:2:3 execution precedent and
is recorded explicitly here.

---

# Technical Environment Disposition

| Aspect | Disposition |
|--------|-------------|
| PostgreSQL server | Started 2026-11-19 under standing directive SD-1 (ECOS-F:2:3 disposition D-11 — cross-provider certification is a named required use); PostgreSQL 15.18 at `/opt/homebrew/var/postgresql@15`, accepting on 127.0.0.1:5432; server to be stopped after evidence capture (execution infrastructure, not authoritative programme state) |
| Provider-owned databases | Every postgres conformance/equivalence run provisions an ephemeral `lattice_cert_<16-hex>` database and disposes it after the run; no database created by this work unit persists as a dependency |
| Scratch state | Filesystem/sqlite runs use harness scratch roots; `cmd/certify` provisions its own temporary scratch store — all non-authoritative |

---

# Activities Disposition

| Activity | Disposition | Evidence |
|----------|-------------|----------|
| A-1 Execute the certification corpus across all certified providers | Complete | Three fresh full-corpus runs (11/11 PASS each: 1 accepted, 10 rejected, 0 failed) — `results/ECOS-F-2-4-{filesystem,sqlite,postgres}-conformance.yaml` |
| A-2 Produce pairwise equivalence reports | Complete | All three pairs measured: filesystem ↔ sqlite (`-provider sqlite -against filesystem`) and postgres vs filesystem,sqlite (`-provider postgres -against filesystem,sqlite`) — agree: true every pair |
| A-3 Produce aggregate equivalence reports | Complete | D-2 derived aggregate: 3/3 pairs agree, 0 divergences, corpus-wide verdict/ET-class/rule-identity agreement |
| A-4 Validate E2-R1 across the certified provider set | Complete | Agreement holds corpus-wide per machine artefacts; byte-identity holds for the persisted positive fixture on every run |
| A-5 Validate certification-framework agreement | Complete | `cmd/certify` PASS (matrix over the ECOS-F:1 filesystem baseline); per-provider corpus agreement via the conformance harness over the same generated corpus (see Certification-framework agreement basis) |
| A-6 Assess persistence architecture completeness | Complete | `docs/providers/persistence-architecture-assessment.md` — objective demonstrated at the implemented provider set; IA-01 store-abstraction intent evidenced |
| A-7 Assess remaining persistence implementation surface | Complete | `docs/providers/outstanding-persistence-capabilities.md` — OP-1..OP-16 explicitly recorded, commission classifications verbatim |
| A-8 Produce tranche-level certification artefacts | Complete | D-1 derived cross-provider certification report |
| A-9 Produce persistence capability inventory | Complete | `docs/providers/persistence-capability-inventory.md` — nothing silently implied (AC13) |
| A-10 Prepare handoff into ECOS-F:2:5 | Complete | `docs/providers/ECOS-F-2-5-HANDOFF.md` — CA-1 restart/re-read requirements, per-provider restart sequence, PG lifecycle entry points; commissioning remains separate authority |

---

# Acceptance Criteria Disposition

| AC | Statement | Disposition | Evidence |
|----|-----------|-------------|----------|
| AC1 | All certified providers participate in certification | MET | Filesystem, sqlite, postgres each executed the full corpus (three conformance runs) |
| AC2 | The complete generated fixture corpus executes successfully | MET | 11/11 PASS per provider (1 accepted, 10 rejected, 0 failed) |
| AC3 | Filesystem ↔ SQLite agreement is verified | MET | `results/ECOS-F-2-4-equivalence-filesystem-sqlite.yaml` — agree: true corpus-wide |
| AC4 | Filesystem ↔ PostgreSQL agreement is verified | MET | `results/ECOS-F-2-4-equivalence-cross-report.yaml` comparison 1 — agree: true |
| AC5 | SQLite ↔ PostgreSQL agreement is verified | MET | `results/ECOS-F-2-4-equivalence-cross-report.yaml` comparison 2 — agree: true |
| AC6 | Aggregate equivalence across all certified providers is demonstrated | MET | D-2 derived aggregate — 3/3 pairs, 0 divergences |
| AC7 | Verdict agreement holds corpus-wide | MET | Per-fixture verdict agreement in all three machine equivalence artefacts |
| AC8 | ET classification agreement holds corpus-wide | MET | ET-1 fail-closed on all negatives; class agreement per fixture across providers |
| AC9 | Rule identity agreement holds corpus-wide | MET | Rule identity agreement per fixture across providers (machine artefacts) |
| AC10 | Certification-framework agreement holds corpus-wide | MET | `results/ECOS-F-2-4-certification-report.yaml` PASS; per-provider corpus agreement via the conformance harness (same generated validator/index/fixtures; see agreement basis above) |
| AC11 | A persistence capability inventory exists | MET | `docs/providers/persistence-capability-inventory.md` (IA-1..IA-10) |
| AC12 | Outstanding persistence capabilities are identified explicitly | MET | `docs/providers/outstanding-persistence-capabilities.md` (OP-1..OP-16) |
| AC13 | No capability is silently implied | MET | Inventory and outstanding register are disjoint and jointly exhaustive of the reviewed surface |
| AC14 | IC-5 compliant results artefacts exist | MET | Eight artefacts captured under the tranche results root |
| AC15 | Build verification passes | MET | `go build ./...` — PASS |
| AC16 | Vet verification passes | MET | `go vet ./...` — PASS |
| AC17 | Test verification passes | MET | `go test -count=1 ./...` — all packages ok; `internal/store/postgres` executed live (not skipped) |
| AC18 | Contract-freeze rules remain satisfied | MET | `cmd/certify` REGENERATION: PASS; zero contract artefact changes (E2-R3) |
| AC19 | No provider modifications are required to achieve certification | MET | Zero provider or framework code changes in this work unit (certification and evidence exercise) |
| AC20 | ECOS-F:2:5 may commence without redefining provider behaviour | MET | D-6 handoff package; certified provider set and equivalence standard unchanged |

Result: **20/20 MET.**

---

# Tranche Ruling Posture

| Ruling | Posture | Evidence |
|--------|---------|----------|
| E2-R1 Provider Equivalence Standard | COMPLIANT | All three pairs agree corpus-wide (verdict, ET class, rule identity); byte-identity holds for the persisted positive record |
| E2-R2 Serial Discipline | COMPLIANT | ECOS-F:2:4 executed only on its own commission; ECOS-F:2:5 NOT commissioned — commissioning requires separate authority |
| E2-R3 Contract Freeze | COMPLIANT | Zero contract artefact changes; regeneration gate PASS |
| E2-R4 Scope Boundary | COMPLIANT | No provider implemented or modified; no excluded capability domain touched |

---

# Deliverables Checklist

| Deliverable | Status |
|-------------|--------|
| Cross-Provider Certification Report (D-1) | ☑ `results/ECOS-F-2-4-cross-provider-certification-report.yaml` (derived) |
| Cross-Provider Equivalence Report (D-2) | ☑ `results/ECOS-F-2-4-cross-provider-equivalence-report.yaml` (derived) |
| Provider Capability Inventory (D-3) | ☑ `docs/providers/persistence-capability-inventory.md` |
| Persistence Architecture Assessment (D-4) | ☑ `docs/providers/persistence-architecture-assessment.md` |
| Outstanding Capability Register (D-5) | ☑ `docs/providers/outstanding-persistence-capabilities.md` |
| CA-1 Handoff Package (D-6) | ☑ `docs/providers/ECOS-F-2-5-HANDOFF.md` |
| Dedicated Results Artefacts (D-7) | ☑ eight artefacts (six machine-measured, two derived) |
| Build Verification | ☑ PASS |
| Vet Verification | ☑ PASS |
| Test Verification | ☑ PASS (postgres live) |
| Execution Record | ☑ this record |

---

# Completion Statement

```text
The implemented persistence
architecture is certified,
characterised and bounded,
and all remaining persistence
capabilities are explicitly
known and recorded.
```

Demonstrably true: three certified providers agree corpus-wide on the
complete fixture corpus under one contract-derived standard (certified);
capabilities inventoried and architecture assessed (characterised); every
absent or deferred capability explicitly recorded, nothing implied
(bounded and known).

---

# Handoff

ECOS-F:2:5 — CA-1 Restart / Re-Read Validation — is prepared via
`docs/providers/ECOS-F-2-5-HANDOFF.md` (from/to context, restart/re-read
requirements per provider, PostgreSQL lifecycle entry points under SD-1,
and pointers). Commissioning of ECOS-F:2:5 requires separate Authority
direction (E2-R2).

---

# IC Disposition Within This Work Unit

| Item | Disposition |
|------|-------------|
| IC-1 CCR-STAGE-1..42 | Unchanged (OP-15/OP-16 remain deferred through IC-1) |
| IC-2 CC-4 naming / instrument-form review items | Unchanged |
| IC-3 CC-5 C-R7 + OC-5 alignment items | Unchanged |
| IC-4 AQ-2 envelope evolution | Unchanged |
| IC-5 Results capture discipline | Compliant — eight dedicated artefacts captured |

CA-1 remains OPEN and is consumed by ECOS-F:2:5 per charter §9.

## End Of Execution Record
