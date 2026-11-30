# ECOS-F:10:0 — D-4: F:10 / F:12 Separation Review

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-4; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission question served: Q6 (AC-10-0-4).
> Governing frame: AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 (F:12 =
> Foundational Completion Review Domain; L2-R-1..L2-R-4 risk register;
> Mesh Capability ≠ Distributed Execution).

## 1. Method

Each commission-named concern (Identity, Snapshot Runtime, Sub-Lattice
Realisation, Concurrency, Sharding, B-13) is classified against the
four-value scheme mandated by the commission (F:10 / F:12 / Future /
Out-of-Scope), using three tests:

1. **Operational test:** can the concern be delivered purely as an
   operator-facing surface over the validated estate (→ F:10 territory)?
2. **Foundational test:** does the concern's absence create a Lattice
   2.0-class retrofit dependency per L2-R-1..L2-R-4 (→ F:12 territory)?
3. **Doctrine test:** is the concern pause-gated or excluded by a
   standing doctrine (SI-1, BX-9, SR, standing pauses → not F:10)?

Where a concern has both an operational facet and an architectural
facet, the facets are **split explicitly** — the operational facet may
be F:10, the architectural facet stays F:12. F:10 may identify
interactions with F:12 candidates but may never realise them
(opening act §8; mandate revision).

## 2. Classification

### 2.1 Identity — **F:12** (architectural facet) · F:10 operational facet only

- **Split:** *Platform authentication* (PS-3: operator legitimacy for
  administrative actions) is an F:10 surface obligation. *Identity
  architecture* (attested, portable identity across estates; identity as
  a first-class capability input) is the F:12 F12-A candidate.
- **Rationale:** the mandate revision lists Identity as a first-class
  F:12 review candidate; F10-R-3 (opening act §7) prohibits
  authentication expansion into identity architecture. If F:10 realised
  identity, it would (a) pre-empt the F:12 foundational review and
  (b) risk L2-R-4 architectural lock-in by baking identity assumptions
  into certified surfaces before they are reviewed.
- **F:10 carries:** the *boundary* — authentication ≠ identity (PB-3) —
  and the obligation to record where identity would later attach, as
  interaction identifications only.
- **Interaction identifications (permitted, not realisation):**
  packaging/distribution may later require signed-artefact provenance
  (an identity-adjacent need); recorded as an F:12 handoff note, not
  implemented.

### 2.2 Snapshot Runtime — **F:12**

- **Rationale:** the mandate revision lists Snapshot Runtime in F12-A
  (potentially core to long-term platform viability; retrofit-expensive
  after CP-F per L2-R-1). A snapshot *runtime* is capability behaviour
  (state capture/restore semantics over the Store seam), not an
  operator surface. F:10's PS-5/PS-6 packaging/distribution concern
  **artefacts**, not runtime state capture; conflating the two would
  create exactly the L2-R-4 retrofit risk the mandate revision exists
  to prevent.
- **F:10 carries:** the packaging discipline that keeps artefact state
  reproducible, which *preserves the option* of a future snapshot
  runtime without prejudging its design.

### 2.3 Sub-Lattice Realisation — **F:12** (realisation) · interaction identification only in F:10

- **Rationale:** the mandate revision §5 defines Sub-Lattice as a
  candidate foundational capability spanning identity, discovery,
  lineage, trust, replay and consumption between lattice estates —
  squarely F12-B. The governing distinction (mandate revision §6) is
  preserved: *mesh capability may be required; distributed execution
  remains pause-gated*. F:10 must not realise any Sub-Lattice concern.
- **F:10 carries:** deployment/config/packaging surfaces must be
  designed so they do not foreclose estate-relative addressing (i.e.,
  surfaces must not assume "the lattice" is a singleton estate in any
  way that would require certified-surface retrofit). This is a design
  constraint, not a capability.
- **Interaction identifications:** distribution integrity records may
  later need estate-scoped naming; recorded as an F:12 handoff note.

### 2.4 Concurrency — **F:12** (F12-C) · operational configuration facet only in F:10

- **Split:** *Concurrency architecture* (execution-model semantics,
  parallel estate operation) is F12-C — recognised as potentially
  valuable but "not presently assumed to be foundational". *Operational
  concurrency controls* (safe single-node operation of surfaces —
  e.g. ensuring two packaging runs or CLI invocations do not corrupt
  operational records) is ordinary platform-engineering hygiene within
  F:10's PS-1..PS-8 realisation, and requires no architectural work.
- **Rationale:** F:10 realising concurrency architecture would exceed
  the operational mandate and drift toward runtime scale concerns that
  the mandate revision explicitly parked in F12-C.

### 2.5 Sharding — **F:12** (F12-C)

- **Rationale:** sharding is a scale/operational extension (F12-C
  candidate member verbatim). It presumes a partitionable state model —
  an architectural property — and is therefore outside the single-node,
  consume-only F:10 perimeter. F:10's SI-1 posture forbids it; the
  mandate revision's L2-R-3 (ineffective scaling) concern is exactly
  why it is parked in F:12 review rather than silently dropped.

### 2.6 B-13 — **F:12** (G-8 gated)

- **Grounding:** B-13 is a residual boundary item explicitly routed to
  ECOS-F:12 at gate G-8 in the F:6 estate
  (`ECOS-F-6-0-d6-successor-input-reconciliation.md` SI-1 residual
  table: "B-13 | ECOS-F:12 (G-8) | Preserved; no wiring"; ownership
  preserved through the F:6 opening readiness review). The mandate
  revision lists B-13 among F12-A candidates "subject to future
  Authority review".
- **F:10 carries:** nothing except the routing preservation — no wiring,
  no realisation, no reclassification. The routing is recorded here so
  the F:10 boundary estate does not disturb the G-8 gate.

### 2.7 Summary matrix

| Concern | Classification | Facet split | F:10 obligation | L2-R linkage |
|---|---|---|---|---|
| Identity | **F:12** (F12-A) | Auth (F:10 PS-3) ≠ Identity (F:12) | Authentication surface only; boundary PB-3; handoff note | L2-R-1, L2-R-4 |
| Snapshot Runtime | **F:12** (F12-A) | none | Artefact reproducibility preserves the option | L2-R-1 |
| Sub-Lattice Realisation | **F:12** (F12-B) | none | Estate-relative-safe surface design; handoff note | L2-R-1, L2-R-3 |
| Concurrency | **F:12** (F12-C) | op-controls (F:10) vs architecture (F:12) | Single-node operational hygiene only | L2-R-3 |
| Sharding | **F:12** (F12-C) | none | none (SI-1) | L2-R-3 |
| B-13 | **F:12** (G-8) | none | Routing preservation only | — |

**No concern classifies as Future or Out-of-Scope:** every
commission-named concern has a live F:12 routing (F12-A, F12-B, F12-C
or G-8), which is the correct disposition under the mandate revision —
they are neither abandoned (L2-R-2) nor silently absorbed into F:10
(F10-R-1).

## 3. Anti-expansion findings

AE-1 — The split-facet approach (§2.1, §2.4) is the general defence
against F10-R-1 (operational surface creep): each creep attempt is
met by asking which facet the work belongs to.
AE-2 — F:10's obligations toward F:12 candidates are all of the form
"do not foreclose" (design constraints, handoff notes, routing
preservation) — never "partially implement".
AE-3 — The mesh/distributed-execution distinction (mandate revision §6)
is carried verbatim: no F:10 surface design may reason about
multi-estate *execution*; estate-relative *addressing* in deployment
and packaging records is the only permitted multi-estate awareness, and
it creates no execution path.

## 4. Adoption recommendation

The Authority is asked to adopt the §2.7 matrix as the authoritative
F:10/F:12 separation record for the tranche, with the handoff notes
(collected in D-8 §5) forwarded to the F:12 review domain as
interaction identifications — not capability obligations.

*End of D-4.*
