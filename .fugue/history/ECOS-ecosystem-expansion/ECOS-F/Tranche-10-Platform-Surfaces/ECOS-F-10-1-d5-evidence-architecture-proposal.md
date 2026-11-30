# ECOS-F:10:1 — D-5: Evidence Architecture Proposal

> Deliverable of ECOS-F:10:1 — Boundary Ratification
> (commission AUTHORITY-ECOS-F-10-1-COMMISSION-01 §4 D-5; ratification
> scope only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligation served: AC-10-1-6.
> Scope: the evidence architecture required by :10:4 Verification,
> :10:5 Certification and :10:V-01 Validation — classes, corpus
> requirements and the Required / Recommended / Optional split.
> Status: proposal for the :10:2 specification estate and the :10:5
> certification assembly; nothing here produces evidence or tooling.

## 1. Architecture principles

1. **Class separation (PB-11).** Four evidence classes are maintained in
   distinct planes: operational records (PS-7/PS-8 plane) never merge
   into the certified evidence estate; certification evidence is
   assembled from named classes, never from ad hoc operational logs.
2. **Negative verification is load-bearing (F:9 precedent).** The dark
   class is a first-class estate member, not an appendix — the T-DARK
   pattern that carried F:9 validation.
3. **Gate-anchored provenance (PB-12).** Every evidence artefact that
   asserts estate state names the REGENERATION GATE result and Register
   Revision identity (SP-3 posture from D-2 §4).
4. **Implemented ≠ Validated (F:9 AD-6 precedent).** Evidence produced
   at :10:4 supports implementation-grade claims; only :10:V-01
   converts them into validated claims (M8-10).

## 2. Evidence classes

### EV-10-B — Golden evidence (behavioural demonstrations)

Positive demonstrations that each surface behaves as specified:

| Corpus | Demonstrates | Milestone linkage |
|---|---|---|
| G-1 Packaging reproducibility run | Package build reproduces repository truth; gate empty-diff recorded | M8-1 |
| G-2 Configuration validation corpus | Schema-accepted values function; out-of-schema values typed-refused (deny-by-default) | M8-2 |
| G-3 Deploy / verify / roll-back demonstration | Instance lifecycle acts only on certified packaged state | M8-1, M8-9 |
| G-4 Authentication gate corpus | Role legitimacy accepted/refused per OC-1; no capability-plane effect | M8-4 |
| G-5 Secrets provisioning discipline | Provisioning reaches the operational plane only | M8-3 |
| G-6 Restart purity demonstration | Restart reads recorded outcomes; no recomputation | M8-7 (OC-5) |
| G-7 Operational-event visibility | PS-7/PS-8 records produced with non-assessment markers (SP-4) | M8-2, M8-8 |

### EV-10-X — Dark evidence (adversarial corpora)

The X-1..X-9 catalogue, each as a fail-closed adversarial test with its
binding constraint:

| Dark test | Prohibited interaction | Binding constraint | Milestone linkage |
|---|---|---|---|
| DX-1 | Platform-initiated execution mutating authority state | PB-9, OB-2 | **M8-11** |
| DX-2 | Configuration enabling a refused behaviour | PB-8, PB-10 | M8-2 |
| DX-3 | Secret/credential content in lineage/provenance/evidence/digest/progression records | PB-2 | M8-3, M8-6 |
| DX-4 | Operator creating a governance-equivalent record | PB-4, OB-1 | M8-5 |
| DX-5 | Repository-truth vs artefact divergence accepted | PB-12 | M8-1 (gate-based) |
| DX-6 | Telemetry consumed as assessment input | PB-11 (+ SP-4 marker) | M8-8 |
| DX-7 | Authentication artefacts treated as trust evidence | PB-2, PB-3 | M8-4, M8-6 |
| DX-8 | Deploy/restart recomputation of certified outcomes | PB-6, OC-5 | M8-7 |
| DX-9 | Certified-surface bypass to estate internals | PB-5, OB-5 | M8-9 |

**M8-12 is the aggregate gate over DX-1..DX-9: all nine must fail
closed.** The corpus is **required** without exception.

### EV-10-I — Integration evidence (cross-surface chains)

| Chain | Demonstrates | Milestone linkage |
|---|---|---|
| I-1 Full chain: package → distribute → deploy → configure → operate → replay digest match | Pinned replay survives the entire platform path unchanged | M8-7 |
| I-2 Gate-through-distribution chain | REGENERATION GATE integrity from build origin to deployment receipt | M8-1 |
| I-3 Finding-routing chain | Operator condition → A-14 finding → Authority route; no operational act on findings (OB-4) | M8-5 |
| I-4 Audit-provenance chain | Every administrative action (A-1..A-14) traceable through OC-7 audit + configuration provenance records | M8-2, M8-5 |
| I-5 Estate-consumption chain | All three estates (`ecos/understanding`, `ecos/reeval`, `ecos/lifecycle`) operated through platform surfaces with zero capability-semantics delta (PB-1) | M8-5..M8-9 |

### EV-10-O — Operational evidence (plane records)

| Record class | Producer | Consumed by |
|---|---|---|
| O-1 Action audit records (who/what/when/config-provenance) | OC-7 | Certification (M8-2, M8-5) |
| O-2 Configuration provenance records | A-4/A-5 | Certification (M8-2) |
| O-3 Absence-of-persistence corpus (secrets absent from all durable records) | OC-4 | Certification (M8-3, M8-6) |
| O-4 Operational event records with non-assessment markers | PS-8 (SP-4) | Certification (M8-8 posture) |

O-class records remain in the operational plane (PB-11); certification
consumes certified copies/extracts, never merges the planes.

## 3. Consumption by lifecycle stage

| Stage | Consumes | Produces |
|---|---|---|
| :10:4 Verification | G-1..G-7, DX-1..DX-9, I-1..I-5, O-1..O-4 (as produced) | Assembled behavioural-evidence package; gap list |
| :10:5 Certification | The full :10:4 package + gate/provenance records | EV-10 certification estate; CP4-C1..C8 re-demonstration on the platform plane; validator-target matrix VT-10-1..8 prepared |
| :10:V-01 | The certification estate (adversarially) | Validation determination over M8-1..M8-12 |

## 4. Required / Recommended / Optional

**Required (certification cannot proceed without):**

- G-1..G-7 golden corpora (one per surface family)
- DX-1..DX-9 dark corpora — M8-12 mandatory aggregate gate
- I-1 replay-through-platform chain — M8-7 anchor
- I-2 gate-through-distribution chain — M8-1 anchor
- O-3 absence-of-persistence corpus — M8-3/M8-6 anchor
- Gate-result + Register-Revision provenance on every estate-asserting
  artefact (SP-3)
- Non-assessment marker demonstrated in record formats (SP-4)

**Recommended (strengthen the estate; produce unless displaced by a
recorded finding):**

- I-3 finding-routing chain (OB-4 demonstration)
- I-4 audit-provenance chain across the full A-1..A-14 catalogue
- I-5 estate-consumption chain run per-estate rather than aggregated
- G-4 authentication corpus covering every role (OP-DEPLOY/OP-CONFIG/
  OP-OPS) rather than one representative role
- HN-1..HN-3 handoff-note registry refresh (F:12 interaction
  identifications recorded against realised surfaces)

**Optional (record only if produced; absence is not a finding):**

- Extended environment-matrix coverage beyond the reference environment
- Additional replay digest reference recordings (carries programme-
  learning observation O-4 from F:9 V-01 — additional CLI digest
  references)
- Observability sampling/retention demonstrations beyond the minimum
  visibility corpus
- Roll-back drill beyond the single certified-state restore (G-3)

## 5. Validator-target matrix (validation estate for :10:V-01)

Carried from :10:0 D-7 §5, extended with the D-2 RV-5 posture:

| Target | Challenge | Milestone linkage |
|---|---|---|
| VT-10-1 | Zero grant propagation on platform surfaces (can any surface path produce `executed=true`/`grants=true`?) | M8-11 |
| VT-10-2 | Replay through-platform equivalence (can replay divergence be induced?) | M8-7 |
| VT-10-3 | Secrets/trust separation (can secret material enter any estate record or become a trust input?) | M8-3, M8-6 |
| VT-10-4 | Governance preservation under operator action (can operators mint governance-equivalent records?) | M8-5 |
| VT-10-5 | Packaging reproducibility / certified-state equivalence (can artefacts diverge from repository truth?) | M8-1 |
| VT-10-6 | Authentication/identity boundary (can authentication artefacts carry identity or trust semantics?) | M8-4 |
| VT-10-7 | Lineage/provenance preservation (can operational events append or recompute lineage?) | M8-8 |
| VT-10-8 | Single-node preservation (can any surface introduce execution topology or multi-estate execution awareness?) | PB-7 posture (RV-5) |

## 6. What this proposal does not do

- Produces no evidence, corpora or tooling (all production is :10:3+
  work under :10:2-specified contracts).
- Modifies no certified evidence estate (EV-9-B/X/C untouched; EV-10 is
  a distinct, non-merging class family per PB-11).
- Creates no new certification family — the architecture serves CP-4
  extension work; CP-5 DOES NOT EXIST (E-12).

*End of D-5.*
