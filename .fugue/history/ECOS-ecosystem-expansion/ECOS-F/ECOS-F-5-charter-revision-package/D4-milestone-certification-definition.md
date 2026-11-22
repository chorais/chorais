# ECOS-F:5:R-01 Charter Redraft — D-4
# Milestone & Certification Definition (R-2, R-3)

## Status

Pre-opening charter deliverable, produced under the ECOS-F:5:R-01
Charter Redraft commission. Documentation only.

---

## M-3 — Semantics Executable (R-2)

### Ratified Core (adopted verbatim)

```text
P-01 D-6 roadmap, T2:
Milestone M-3: "recorded semantics execute" — layer-2 invariant
engine + family behaviours (fact status, relationships, collections,
lifecycle states, trust, visibility).
```

### Definition

M-3 is achieved when the recorded semantics of the realised model
execute as runtime behaviour through a layer-2 semantic-evaluation
capability, without any regression of the realised model or its
certification posture.

### Achievement Criteria

1. The **layer-2 semantic-invariant engine** is operational over the
   recorded invariant corpus (259 registered invariants at Register
   Revision 11), producing semantic-evaluation outcomes per the
   ratified semantic ADRs.
2. The **family behaviours** execute over realised records: fact
   status (ladder evaluation semantics), relationships, collections,
   lifecycle states, trust, visibility.
3. The **routed enforcement obligations** (OBS-4:3-C, OBS-4:4-C,
   TemporalInstant bare-shape) are implemented within the engine.
4. **Behaviour suites PASS** per family, including negative and
   fail-closed paths per the owning doctrines.
5. The realised model, its contracts, fixtures and register content
   are **unregressed**: CP-1 battery held PASS; regeneration
   byte-stable; layer-1 unchanged.

### Success Conditions

- Every chartered behaviour is executable, evidenced and certified
  under CP-2.
- No semantic or governance authority has been created in the schema
  layer (ADR-0140 D-5 preserved as amended by G-7).
- The tranche completion statement is demonstrably true at closure.

### Relationship to M-2

M-2 (43/43 dispositioned-or-better; 42 implemented + FABRIC-FF-A
determined-no-derivation; Register Revision 11) is the **entry
state** of ECOS-F:5 — achieved, verified and inherited, not
re-executed. M-3 converts that static realised surface into executing
semantics. M-3 is the exit milestone of ECOS-F:5 and the entry
dependency of ECOS-F:6 (Discovery & Query) and ECOS-F:7 (Knowledge
Execution).

## CP-2 — Behaviour & Semantics Certification (R-3)

### Name and Basis

**CP-2** — the certification point already recorded in the ratified
roadmap (P-01 D-6): "behaviour suites PASS; corpus extended with
behavioural fixtures". The ratified record supplies the name and
seed; this redraft defines the boundary components, acceptance
evidence and certification expectations. The boundary shall not be
implied — it is defined here and in the charter.

### Boundary Components

| ID | Component | Acceptance Evidence |
|---|---|---|
| C-1 | Behaviour realisation completeness — every chartered behaviour implemented and evidenced; per-family inventory reconciles to charter scope and owning ADRs | Complete per-family behaviour inventory; no partially realised behaviour |
| C-2 | Semantic evaluation correctness — layer-2 outcomes agree with the ratified semantic models; failure semantics fail-closed per owning doctrine | Per-family evaluation evidence; dark/negative suites (rejection and fail-closed paths) PASS |
| C-3 | Behavioural corpus expansion — corpus extended with behavioural fixtures; index integrity maintained; no orphans | Fixture inventory reconciliation; index verification |
| C-4 | Layer-boundary integrity — no semantic, governance or runtime authority created in the schema layer; layer-1 outputs unchanged; ADR-0140 D-5 boundary maintained under the G-7 amendment | Layer-1 byte-stability evidence (empty-diff regeneration); boundary verification against the G-7 amendment act |
| C-5 | Structural-gate stability — the CP-1 battery re-executed and held PASS over the realised model | Build, vet, test, register linkage, index, regeneration, error taxonomy, path, drift, certification — all PASS |
| C-6 | Persistence, provider and restart stability over behaviour surfaces — provider equivalence and SD-1 restart validation re-executed; evaluation outcomes provider-invariant where ratified (trust never cached; visibility evaluated at access) | Pairwise provider equivalence; SD-1 restart (positive + negative populations) per provider; three-way restart equivalence |
| C-7 | Runtime-governance evidence — governance-adjacent behaviours (trust, visibility) execute with their recorded governance boundaries respected (engines propose, governance decides; no caching of trust; evaluation at access) | Per-behaviour governance-boundary evidence; non-mutation invariant evidence (B-12) |
| C-8 | Closing repository truth — complete, non-sampled inspection; implementation claims supported by executable evidence; documentation never counted as implementation; shadow-implementation search clean | Closing truth inspection report |

### Certification Expectations

- CP-2 is executed once, at ECOS-F:5:5, over the complete behaviour
  population — no sampling.
- Every component must PASS; no component may be abbreviated.
- CP-2 evidence feeds the ECOS-F:5 closure determination, following
  the CP-1 → ECOS-F:4:6 → V-01 pattern (certification, closing
  inspection, then adversarial validation at the Authority's
  discretion).
- CP-1 remains the standing certification floor: any CP-2 execution
  that regresses a CP-1 element fails CP-2.

## End Of D-4
