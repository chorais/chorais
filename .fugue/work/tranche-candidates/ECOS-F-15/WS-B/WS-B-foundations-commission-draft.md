# WS-B FOUNDATIONS — Work-Unit Commission (DRAFT FOR AUTHORITY ISSUANCE)

<!-- RETIREMENT METADATA (ADDENDUM-03 §5 — additive only, content unaltered) -->
<!-- Status: HISTORICAL-CANDIDATE (ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE) -->
<!-- Superseded By: ECOS-F/AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01.md (issued commission) -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 -->
<!-- Date: 2026-12-03 -->
<!-- Authority status: PROVENANCE ONLY — do not use as authoritative reference; the issued commission carries Authority amendments (IA-07-O2 discharge, AUTH-HOLD-01/PSU-004/PSU-005 anchors, WS-B-5 outputs D1..D4, AD-14-ENGRAM-1 discharge) -->

> **Status:** ACTIVE-CANDIDATE (ADDENDUM-03 State A — NON-AUTHORITATIVE).
> Prepared by the executor under the preservation-grant authority
> direction ("After preservation, preparation of the WS-B Foundations
> commission is authorised"). This draft becomes authoritative only upon
> Authority issuance; candidate + disposition + promotion = mandatory
> retirement review (ADDENDUM-03 §6).

---

## Dependency Gates

*(Mandatory opening section — GR-6, ADDENDUM-01; posture per the
WS-A preservation grant Authority determination.)*

| Gate | Status | Disposition reference | Blocking / Non-Blocking for WS-B |
|---|---|---|---|
| DG-01 Confidence Behaviour | **CLOSED** | AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 | Non-blocking — confidence semantics are determined; WS-B-1 implements them |
| DG-02 Mutability Law | **CLOSED** | AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 | Non-blocking for WS-B scope; DP-D=A binds WS-B-4 (Understanding Events = persisted immutable records); DP-E=A binds WS-B-5 construction semantics; the FA-PERSPECTIVE/FA-LENS Register Revision Act is a **pending Authority act** that blocks WS-C succession implementation, not WS-B |
| DG-05 Signal Class | **CLOSED** | AUTHORITY-ECOS-F-15-D3-DISPOSITION-01 | Non-blocking — SIG-12 routes the FA-UNDERSTANDING-EVENT signal-carriage gap into WS-B-5 as routed work, not an open question |
| DG-03 Understanding Event | **OPEN** | — | **BLOCKS WS-B-4** (Understanding Event Materialisation): exact event structure, addressability, discoverability, replayability, auditability, mandatory provenance and recorded identities are undetermined |
| DG-04 Derived Assertion | **OPEN** | — | Partially blocks WS-B-5 (Engram Contract Completion): when a derived assertion exists, its promotability model and required lineage constrain the contract amendment |
| DG-08 Identity and Attribution | **OPEN** | — | **BLOCKS WS-B-2 and WS-B-3** (Identity/Attribution; Roles/Permissions): required identities for Understanding Event, Engram, Derived Assertion, System Invocation, Provider Execution, and mandatory attribution, are undetermined |

**No WS-B sub-workstream may claim completion while consuming
assumptions from an unresolved gate (ADDENDUM-01 Authority
Instruction).**

---

## 1. Purpose

Realise the foundational identity and event infrastructure required by
all interpretive capabilities (commission §4 WS-B), within the amended
scope restored by commission review amendment A-1:

> Identity · **Roles · Permissions** · Attribution · Understanding
> Event Materialisation · Engram Contract Completion · Confidence
> Formalisation

WS-B is the implementation counterpart of the three closed Critical
Foundational Determinations: it converts DG-01/DG-02/DG-05 rulings into
executable contracts and machinery, and it carries the two structural
obligations the determinations routed here (FA-UNDERSTANDING-EVENT
signal carriage — SIG-12; Understanding Event persistence model —
DP-D=A).

## 2. Sub-Workstream Structure

### WS-B-1 — Confidence Formalisation

**Posture: UNBLOCKED — first.** DG-01 is CLOSED; no further semantic
discovery is required or authorised (D13 §12).

Obligations (D13 §11, binding):

- Confidence Computation Rules
- Confidence Evolution Rules
- Confidence Threshold Definitions
- Confidence Decay Rules
- Understanding Confidence Definition (DP-5=B — first-class confidence
  class; WS-D defines its carrying structure, WS-B defines the class
  semantics)
- Perspective Confidence Profile Model (DP-1=B — canonical confidence
  plus PCP simultaneously; canonical is assertion-owned, PCP is
  perspective-relative)
- Bounded confidence behaviour model (DP-7=B): minimum categories
  Conservative · Balanced · Exploratory · Evidence Weighted ·
  Governance Weighted; additional categories require explicit
  justification
- **Representation Audit (CONF-10):** audit all existing
  confidence-bearing structures for integer/bucketed/derived confidence
  fields and presentation-only conversions against the canonical
  decimal 0.0–1.0 representation (CONF-7..CONF-9). No silent
  conversion; every schema/contract/record requiring amendment is
  identified explicitly for Authority review.
- Binding interpretive rule in force on every rule produced: confidence
  participates, influences, proposes — **never decides** (D13 §10).

Key open questions WS-B-1 must answer *within* the determined
semantics (not re-open them): where each rule attaches in the ratified
discovery/understanding flow; which structures carry decay state; how
DP-6=HYBRID (producer supplies · admission validates · policy
constrains · understanding recommends) maps onto existing admission
machinery.

### WS-B-2 — Identity and Attribution

**Posture: GATED by DG-08.** The identity model for the interpretive
surfaces must be determined before machinery is built.

Known corpus anchors (to be reconciled, not rediscovered): ADR-0140
Determination 4 IR-1..IR-8 (identity discipline — IR-1 in force,
unchanged by D3); IR-2 (identifier semantics owned by semantic ADRs);
A-1 (Roles and Permissions are F14-RC-D6 boundary items restored to
WS-B); PSU-004 divergence recorded at F:14:4 (no identity attribution
on mutation; anonymous record mutation — DS-corpus G-8/G-9 posture);
SC-15-J as amended by A-1 (Identity · Roles · Permissions · Attribution
implemented on interpretive surfaces).

WS-B-2 preparation output: an Authority determination pack in the
WS-A-D13/D1/D3 style (DG-08 disposition pack), answering the ADDENDUM-01
DG-08 questions — what identities must exist for Understanding Event,
Engram, Derived Assertion, System Invocation, Provider Execution; what
attribution is mandatory; role-binding requirements; permission model
requirements.

### WS-B-3 — Roles and Permissions

**Posture: GATED by DG-08 + WS-B-2.** Restored to scope by A-1.

Corpus anchors: PSU-004 divergence (role-driven visibility outcomes
absent — DS-corpus G-8); classification-driven visibility only
(Standard delivers; Mesh/withheld denied); DG-09 (Visibility Gate)
remains OPEN and binds WS-E/WS-F surfaces — WS-B-3 delivers the
role/permission machinery, not the visibility posture itself (WS-A-D6
determines visibility posture).

### WS-B-4 — Understanding Event Materialisation

**Posture: GATED by DG-03.**

Determinations already binding (D1): DP-D=A — Understanding Events are
persisted immutable records; corrections occur only through new events;
DP-E=A — Understanding Results remain transient, Understanding
Confidence copies into Engram Candidate and/or Event at construction
time.

Structural obligation routed here (D3 SIG-12): FA-UNDERSTANDING-EVENT
is declared (`fa-knowledge.yaml` L1067–1089, status
`field-level-implemented`, never materialised; F14-RC-D6 row 20) and
carries **no signal field** despite ACA-09 D-2 declaring Understanding
Signals as the third output class. WS-B-4 completes the contract —
including the signal-carriage decision — under the closed DG-05
posture (signals remain carriage-only, descriptive, never governance;
working catalogue = the nine IA-05 §11.3 exemplars, recorded-not-
enumerated per DP-S4=B).

Realised-estate caution: FA-UNDERSTANDING-EVENT generation is deferred
past field level; engrams reference the placeholder
(`fa-understanding-event-000`, `internal/operator/craft.go` — DS-corpus
G-2). Materialisation replaces the placeholder without rewriting engram
history (MUT-8; DP-H=A).

WS-B-4 preparation output: an Authority determination pack for DG-03 —
exact event structure, addressability, discoverability, replayability,
auditability, mandatory provenance, recorded identities — reconciling
ADR-0123 D8 (immutable completed events) with ADR-0140 IR-1..8.

### WS-B-5 — Engram Contract Completion

**Posture: PARTIALLY GATED by DG-04.** Corresponds to WS-A item D5
(Engram Contract Amendment), routed to WS-B Foundations execution.

Resolve (commission WS-A-D5 questions): Derived Assertions · Evidence
References · Lens References contract gaps. Lens References are
unblocked (D1 DP-A/DP-B: lenses are versioned artefacts; ADR-0121 D7.3
requires lens/perspective versions recorded in produced engrams).
Derived Assertion contract treatment is gated by DG-04 (when a derived
assertion exists; promotion model; required lineage). FA-ENGRAM
retains the UPS-9 refusal permanently (DP-C=B) — the contract records
evolution-by-event lineage (Evolved From / Reconstructed From /
Branched Lineage), never succession bindings.

## 3. Recommended Execution Order

1. **WS-B-1 Confidence Formalisation** — fully unblocked; foundations
   for WS-C/WS-D/WS-E confidence-influenced behaviours (D13: promoted
   to Critical Foundational Determination exactly because it influences
   nine downstream behaviours).
2. **WS-B-2 Identity and Attribution determination pack (DG-08)** —
   pack production is unblocked even though machinery is gated;
   parallel with WS-B-1.
3. **WS-B-4 Understanding Event determination pack (DG-03)** — pack
   production parallel; machinery gated.
4. **WS-B-5 Engram Contract Completion** — Lens References work may
   begin; Derived Assertion clauses wait on DG-04.
5. **WS-B-3 Roles and Permissions machinery** — after WS-B-2
   determination.
6. Machinery for WS-B-2/WS-B-4 — after their gates close.

**Rationale:** the D13/D1/D3 dispositions repeatedly found that
determination packs are cheap when the corpus is mature and expensive
when machinery has codified assumptions first. WS-B follows that
economy: pack-first for every open gate, machinery only on closed
gates.

## 4. Entry Criteria

- ECOS-F:15 OPEN · ACTIVE (met).
- WS-A Critical Foundational Determinations dispositioned: DG-01/DG-02/DG-05 CLOSED (met — D13/D1/D3 dispositions).
- Dependency Gates section present in this commission with accurate
  posture (met — above).
- Protected-area posture respected (GR-7): contracts under
  `lattice/contracts/` are write-permitted through this commissioned
  work with governing-act references; `docs/adr/` writes require
  explicit review and acceptance (register/contract amendments route
  through Authority acts, never silent implementation).
- COND-CLOSE-3 observed: the Understanding Layer is never presented as
  behaviourally realised before demonstration.

## 5. Exit Criteria

- WS-B-1: confidence behaviour model implemented at the seam with the
  CONF-7..CONF-10 audit dispositioned; every confidence-influenced
  surface consumes the bounded model, none assumes semantics beyond it.
- WS-B-2/WS-B-3: identity, roles, permissions and attribution
  implemented on interpretive surfaces per the amended SC-15-J
  (A-1), with the DG-08 determination as their contract.
- WS-B-4: FA-UNDERSTANDING-EVENT materialised as persisted immutable
  records per DP-D=A, with the DG-03 determination as its contract and
  the signal-carriage gap closed per SIG-12.
- WS-B-5: engram contract carries Evidence References, Lens References
  and Derived Assertion treatment per the DG-04 determination; FA-ENGRAM
  UPS-9 refusal intact.
- All completed WS-B units demonstrable through executable tests and
  scenario-corpus-compatible evidence; any Scenario Corpus behaviour
  change routes through an explicit COND-DS-C corpus-change act (A-5;
  GR-8).

## 6. Non-Goals

- No re-opening of DG-01/DG-02/DG-05 semantics.
- No signal record class, signal authority, signal acceptance or
  signal-driven mutation (D3 §12).
- No succession implementation for FA-PERSPECTIVE/FA-LENS before the
  pending Register Revision Act (D1).
- No visibility posture determination (WS-A-D6 territory; DG-09).
- No Engram succession binding (DP-C=B permanent).
- Commission §6 non-goals bind unchanged (GR-5).
