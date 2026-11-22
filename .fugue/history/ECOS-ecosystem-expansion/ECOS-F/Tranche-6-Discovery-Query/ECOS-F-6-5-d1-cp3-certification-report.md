# ECOS-F:6:5 D-1 — CP-3 Certification Report

Execution deliverable, produced under the ECOS-F:6:5 commission
(S-1..S-8). Executes CP-3 **Discovery & Query Certification** in full
across components CP3-C1..CP3-C8, under the commissioned authority
mode: **Discovery & Verification only** — no implementation authority
(C-1), no remediation authority (C-2), no self-acceptance authority
(C-3). Findings are surfaced, not repaired. Submitted for the
ECOS-F:6:5 Disposition Review; no self-acceptance occurs.

---

# 1. Standing Rules Restated (from ECOS-F:6:0 D-7 §1)

Executed once over the complete population, no sampling; every
component PASS required for certification; CP-1 and CP-2 standing
floors; discovery-only authority; **fresh execution only — no prior
result reused without re-verification**. Every result cited in this
report was executed fresh during ECOS-F:6:5 (2026-11-20, session of
record); ECOS-F:6:4 results are cited only as prior-unit context,
never as CP-3 evidence.

# 2. Fresh Verification Battery (VB-1..VB-12)

All twelve mandated battery items executed fresh this session, in
`/Users/calum.shaw-mackay/dev/lattice` (module
`github.com/chorais/lattice`), against the uncommitted work estate:

| VB | Verification | Command (fresh) | Result |
|---|---|---|---|
| VB-1 | Build | `go build ./...` | PASS |
| VB-2 | Vet | `go vet ./...` | PASS |
| VB-3 | Complete unit battery | `go test -count=1 ./...` — 18 packages ok, 0 FAIL; executions counted via `go test -count=1 -v ./...` → **1293** `=== RUN` entries | PASS — 1293/1293 |
| VB-4 | Discovery verification | discovery gates inside VB-3 (`internal/discovery`: 13 unit + 3 corpus + 2 provider test functions) | PASS |
| VB-5 | Query verification | query gates inside VB-3 (`internal/query`: 16 unit + 4 corpus + 2 provider test functions) | PASS |
| VB-6 | Corpus verification | corpus runners `TestDiscoveryCorpus*` (3) and `TestQueryCorpus*` (4) inside VB-3, incl. `EstateIntegrity`, `IA04Coverage`, `Conformance`, `ProviderConformance` | PASS |
| VB-7 | Register verification | `go run ./cmd/registergen -verify` → REGENERATION GATE: PASS (empty diff); `go run ./cmd/behaviourgen -verify` → BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans) | PASS |
| VB-8 | CP-1 certification battery | `go run ./cmd/certify` → **CERTIFICATION: PASS** (Register revision 11; index 401 entries, no orphans; error taxonomy PASS; path PASS; drift PASS; full fixture population PASS) | PASS |
| VB-9 | CP-2 certification battery | behavioural corpus posture: behaviourgen gate PASS (0 orphans) + behaviour-corpus families within the fresh 1293 executions (accepted CP-2 posture pattern, per prior-unit acceptance precedent) | PASS |
| VB-10 | Provider certification battery | three-provider corpus gates `TestDiscoveryCorpusProviderConformance` / `TestQueryCorpusProviderConformance` + `TestQueryProviderEquivalence` + `TestDiscoveryProviderEquivalence` + `TestQueryProviderMalformedEquivalence` + `TestDiscoveryCrossProviderOrderingEquivalence`, inside fresh VB-3 | PASS |
| VB-11 | Restart certification battery | fresh SD-1 chain on new roots `/tmp/ecos-f-6-5-restart/{filesystem,sqlite,postgres}/` (D-4) | PASS |
| VB-12 | Repository truth inspection | non-sampled inspection — D-6 | COMPLETE |

The battery count (1293/1293, 0 failures) coincidentally equals the
ECOS-F:6:4 count; it was re-counted fresh this session via `-count=1`
and `-v` run listing, not reused.

# 3. CP-3 Component Certification Matrix

| ID | Component | Fresh CP-3 evidence | Determination |
|---|---|---|---|
| CP3-C1 | Discovery & query realisation completeness | B-8 and B-9 reconciled surface-by-surface against the approved charter, IA-04, invocation surface and enumeration surface — D-2 §1–§2 | **CERTIFIED — PASS** |
| CP3-C2 | Semantic correctness | corpus outcomes, fail-closed posture, visibility/trust consumption, determinism and restart equivalence all freshly evidenced — D-2 §3–§5 | **CERTIFIED — PASS** |
| CP3-C3 | Corpus & traceability certification | 28+62 fixture estate integrity, IA-04 §1–§18 coverage gate, 0 orphans, CD-1..CD-6 compliance — D-3 | **CERTIFIED — PASS** |
| CP3-C4 | Layer-boundary integrity | Schema ≠ Governance; Engines Propose, Governance Decides; Trust Never Cached; Visibility Evaluated At Access — all verified under live execution — D-5 §1–§2 | **CERTIFIED — PASS** |
| CP3-C5 | Structural & behavioural floor revalidation | CP-1 `certify` PASS and CP-2 corpus posture PASS, both executed fresh (VB-8/VB-9) — **this discharges the re-execution obligation recorded as outstanding by ECOS-F:6:4 D-6** | **CERTIFIED — PASS** |
| CP3-C6 | Provider & restart certification | three providers × 7 fresh-process phases; 4 compare manifests AGREE ×3 pairs; R-1 SATISFIED — D-4 | **CERTIFIED — PASS** |
| CP3-C7 | Runtime-governance verification | Discovery Never Grants / Query Never Grants — grant-path search zero hits; trust resolution proposal-detected only — D-5 §3–§4 | **CERTIFIED — PASS** |
| CP3-C8 | Closing repository truth inspection | non-sampled claim → code → test → evidence inspection; shadow-implementation search; documentation-only claim search — D-6 | **CERTIFIED — PASS** |

# 4. Certification Determination

CP-3 **Discovery & Query Certification: PASS** — all eight components
certified against fresh evidence. No component was accepted by
assumption; no certification assertion rests on narrative alone
(see D-6 for the per-claim inspection).

# 5. Findings Surfaced (not repaired)

No blocker-severity finding exists. Observations carried forward are
consolidated in D-6 §5 and D-7 §4 (OBS-6:4-A legacy invariant;
OBS-6:3-A §16 registry fail-closed posture; R-1 standing
PostgreSQL availability precondition; 6:1 F-1 case-insensitive
filesystem characteristic; 6:1 F-2 canonical ordering authority —
adopted). No remediation was performed (C-2).

# 6. Explicit Non-Closure Statement

This work unit does not close ECOS-F:6. Closure readiness is assessed
in D-7; the closure determination remains an act of the Authority.

End of D-1.
