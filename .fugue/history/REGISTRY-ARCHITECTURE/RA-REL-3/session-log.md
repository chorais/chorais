# RA-REL:3 — Registry Relationships — Session Log

```text
Tranche:      RA-REL:3 — Registry Relationships
Programme:    REGISTRY-ARCHITECTURE
Session ID:   RA-REL-3-EXEC-01
Date opened:  2026-11-25
Mode:         REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + Relationship Architecture Specification
Status:       CLOSED (AD-RA-REL-3-CLOSURE-01, 2026-11-25)
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-REL-3
Executor:     ZED
Tech Lead:    Authority
```

---

## 1. Tranche Identity & DECOR Anchor

| Attribute | Value |
|---|---|
| Tranche | RA-REL:3 |
| Formal name | Registry Relationships |
| Parent programme | REGISTRY-ARCHITECTURE (OPEN · ACTIVE-TRANCHE) |
| Tech lead | Authority |
| Executor | ZED |
| Mode | REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + Relationship Architecture Specification |
| Location (programme records) | `.fugue/history/REGISTRY-ARCHITECTURE/RA-REL-3/` |
| Purpose | Determine how participation connects — relationship, reference, resolution, addressability, advertisement — implementation-neutral, over the ratified Registry Core and Taxonomy baselines (commission §1–§3) |
| DECOR anchor | DECOR-REGISTRY-ARCHITECTURE.RA-REL-3 |
| Opening basis | TRANCHE COMMISSION RA-REL:3 — APPROVED TO COMMENCE; §13 declares the tranche COMMENCED with immediate effect and commissions D-8/D-9/D-10 directly. No separate opening-interview cycle was issued; the act opens and commissions in one motion |
| Foundation inputs | TM-1 (ADOPTED) / FM-7 (ADOPTED) / TY-8 (ADOPTED) per AD-WS3-TYPE-MODEL-01 §10 and AD-RA-TAX-2-CLOSURE-01 §4 |
| Lineage | Programme opened AD-REGISTRY-ARCHITECTURE-OPEN-01 (amended AD-REGISTRY-ARCHITECTURE-A1); predecessor RA-TAX:2 opened via RA-TAX-2-COMMISSION-01 Phase-3 interview, closed AD-RA-TAX-2-CLOSURE-01 (2026-11-25) |
| Predecessor | RA-TAX:2 — Registry Taxonomy — CLOSED 2026-11-25; closure authority: `AD-RA-TAX-2-CLOSURE-01`; standing architecture: TM-1 + FM-7 + TY-8, specification baseline D-5/D-6/D-7 |
| Successor | RA-API:4 — Registry API — NOT COMMISSIONED; enablement expected via AC-REL-8 |

## 2. Commission Acknowledgement & Standing Deferrals

| # | Item | Content | Source |
|---|---|---|---|
| R-REL-1 | Foundation inputs bind | TM-1, FM-7, TY-8 are normative inputs; tranche shall not reopen them (commission §2, §4) | TRANCHE COMMISSION RA-REL:3 §2/§4 |
| R-REL-2 | Non-goals bind | No federation protocols, API contracts, network transport, compatibility rule selection (commission §4) | TRANCHE COMMISSION RA-REL:3 §4 |
| R-REL-3 | CRI-1 / CRI-2 recorded-deferred | Registry Locality & Resolution; Lattice Validation — RECORDED, DEFERRED; not acceptance criteria, but findings must remain compatible with future evaluation (commission §11) | TRANCHE COMMISSION RA-REL:3 §11 |
| R-REL-4 | Hypothesis discipline | RH-1..RH-5 are authorised to test, not assume (commission §6) | TRANCHE COMMISSION RA-REL:3 §6 |
| R-REL-5 | Disposition discipline | RQ-6 topology forms and candidate models RM-A..RM-D each receive explicit dispositions | TRANCHE COMMISSION RA-REL:3 §5/§8 |

No standing pause names RA-REL:3; B1–B9 carried forward unchanged.

## 3. Work Stream & Deliverable Record

| # | Work | Deliverable | Status | Key determinations |
|---|---|---|---|---|
| 1 | Whole-tranche execution | D-8 `registry-relationship-model-v1.md` | SUBMITTED | RL-1: relationship = interpreted connection fact from a declared Reference; not an entity. RL-2: relationship is neither Object nor distinct entity; relationship doctrine is the tranche's product. RL-M: Declared-Reference Model (RM-A refined; RM-B/RM-C/RM-D rejected). RL-3: topology dispositions (Object→Object supported; Object→Family as registry addressing; Family→Family rejected; Domain→Domain routed RA-FED:5). RL-5: G-7 RESOLVED — cross-family references permitted by default; ContractType-match validation at resolution; no ownership/meaning transfer. RL-6: compatibility evaluation = use-time reference-context act; rule content routed RA-API:4. RH-1..RH-4 supported; RH-5 partially confirmed |
| 2 | Whole-tranche execution | D-9 `registry-reference-model-v1.md` | SUBMITTED | RF-1: reference structure = {ContractType, RecordId}; ContractType is the reference's expectation, validated at resolution. RF-2: RecordId IS version-pinned (determined from ratified I-3 + O-6 + IP-2); exact-version references; version-agnostic selection is discovery, not reference. RF-3: three-identity boundaries — Object Identity is the only identity in the connection path; relationship identity does not exist; resolution identity does not exist. RF-4: addressability via I-5 chain; boundary is a role (I-6). RF-5: resolution = use-time act by substrate realising the addressability boundary role; returns authoritative state; locality-neutral (CRI-1 compatible); cross-estate resolution routed RA-FED:5. RF-S1..S5 stability rules |
| 3 | Whole-tranche execution | D-10 `registry-advertisement-model-v1.md` | SUBMITTED | AD-1: Advertisement is a DECLARATION, not a Registry Object (G-8 RESOLVED). Three grounds: no evidence of advertisement records; TP-1 self-referential holding regress; participant properties absent (all borrowed from declarer). AD-2: participation is declaration participation by the Owning Domain (distinct from record participation P-1..P-6); surface = registry entrypoint role. AD-3: advertisement identity derived from (Domain, Family designation); re-declaration replaces, never versions. AD-4: protocol/freshness/composition routed RA-FED:5; compatibility content routed RA-API:4 |

**Session evidence basis:** ratified RA-CORE:1 outputs (`registry-core-v1.md`, `registry-object-v1.md`, `registry-identity-v1.md`) and RA-TAX:2 baseline (`registry-taxonomy-v1.md`, `registry-family-v1.md`, `registry-type-v1.md`) cited by locator, not re-derived (R-REL-1/R-TAX-3 pattern). Key ratified readings relied upon: O-5 (identity-only references, four classes), I-3 (canonical form; version part of identity), I-4 (Identity/Locator/Discovery distinct), I-5 (Address → Reference → Record), I-6 (addressability boundary as role), OP-6 (declared compatibility policy), FM-4 (A-1..A-4 advertisement content), TP-1..TP-9.

**Next authority event:** RA-REL:3 Submission Review.

---

## 4. Submission Review Determination — AD-RA-REL-3-SUBMISSION-01

**Date:** 2026-11-25
**Authority determination:** AD-RA-REL-3-SUBMISSION-01 — EFFECTUAL UPON ISSUE.
Review conducted against the submitted artefacts themselves (confirmed by
the Authority), not solely against execution summaries. Filed at
`programme-history/AUTHORITY-AD-RA-REL-3-SUBMISSION-01.md`.

**General finding:** RA-REL:3 successfully answers the governing
question — "How participation connects" — with no contradiction of
RA-CORE:1, RA-TAX:2, TM-1, FM-7 or TY-8.

**Deliverable dispositions:**

- `registry-relationship-model-v1.md` (D-8) — **ACCEPTED**
- `registry-reference-model-v1.md` (D-9) — **ACCEPTED**
- `registry-advertisement-model-v1.md` (D-10) — **ACCEPTED**

**Findings confirmed:**

- RL-1 relationship = interpreted connection fact — **CONFIRMED**
  (WF-RL1); Relationship ≠ Registry Object and ≠ independent entity
- RL-M Declared-Reference Model — **ADOPTED** (WF-RL2); the connection
  primitive is the Declared Reference, not a relationship record/entity/
  registry
- RL-3 topology dispositions — **CONFIRMED** (WF-RL3): Object→Object
  SUPPORTED; Object→Family SUPPORTED as registry addressing; Object→Domain
  partially supported and routed; Family→Family REJECTED; Domain→Domain
  ROUTED
- **G-7 RESOLVED** (WF-RL4) — cross-family references permitted by
  default; references carry ContractType + RecordId, never Family
  membership; classification and connection orthogonal
- Compatibility evaluation = use-time reference-context act —
  **CONFIRMED** (WF-RL5); rule selection remains RA-API:4
- RF-1 {ContractType, RecordId} — **CONFIRMED** (WF-RF1)
- RF-2 RecordId **IS version-pinned** (derived from I-3, O-6, IP-2; no
  separate doctrine created) — **CONFIRMED** (WF-RF2)
- RF-3 identity boundaries: Object Identity YES; Relationship Identity NO;
  Resolution Identity NO — **CONFIRMED** (WF-RF3); Registry Identity is
  the sole identity concept
- RF-4 resolution = use-time substrate act, locality-neutral pending
  CRI-1 — **CONFIRMED** (WF-RF4)
- AD-1 Advertisement = Declaration, not Registry Object — **CONFIRMED**
  (WF-AD1); **G-8 RESOLVED** (WF-AD4)
- AD-2 record participation vs declaration participation as distinct
  modes — **CONFIRMED** (WF-AD2)
- AD-3 advertisement identity derived (Domain, Family), not minted —
  **CONFIRMED** (WF-AD3)
- RH-1 supported with refinement; RH-2/RH-3/RH-4 supported; RH-5
  partially confirmed (§7)

**Authority's architectural assessment (§8):** the recurring pattern —
Identity, Authority, Evidence, Lineage, Type, Relationship all carried
by Registry Objects rather than by separate structural layers — accepted
as an observed architectural characteristic of the Registry. No
additional doctrine created by the observation.

**Adopted as standing doctrine (§11):** RL-M (Declared-Reference
Model); RF-2 (Version-Pinned RecordId); AD-1 (Advertisement As
Declaration).

**Acceptance criteria:** AC-REL-1..AC-REL-8 — all **SATISFIED**.

**Routed matters unchanged (§12):** compatibility rule content,
validation mechanics, resolution protocol mechanics → RA-API:4;
inter-Domain semantics, advertisement protocol, propagation,
convergence, cross-estate resolution → RA-FED:5; CRI-1/CRI-2 recorded-
deferred.

**Final determination:** RA-REL:3 **COMPLETE** — Registry
Relationships ESTABLISHED. Submitted deliverables retain their
SUBMITTED status lines; acceptance lives here and in the authority
record.

**Next authority event:** RA-REL:3 Closure Determination. No further
work-stream action until that determination issues.

---

## 5. Closure Determination — AD-RA-REL-3-CLOSURE-01

**Date:** 2026-11-25
**Authority determination:** AD-RA-REL-3-CLOSURE-01 — EFFECTUAL UPON
ISSUE. Filed at
`programme-history/AUTHORITY-AD-RA-REL-3-CLOSURE-01.md`.

**Tranche review:** the Authority reviewed D-8/D-9/D-10 together with
the commission, AD-RA-REL-3-SUBMISSION-01 and session records; finds
the tranche internally consistent, complete within scope, and aligned
with all inherited doctrine (RA-CORE:1, RA-TAX:2).

**Tranche outcomes confirmed (TO-R1..TO-R7):**

- TO-R1 Relationship = Interpreted Connection Fact; ≠ Registry Object,
  ≠ independent entity; possesses no identity, authority, lifecycle or
  participation independent of the declaring Object
- TO-R2 RL-M ADOPTED — connection primitive = Declared Reference; the
  Registry creates no relationship records, no relationship registry,
  no relationship structural layer
- TO-R3 RF-2 ADOPTED — RecordId IS version-pinned; a Reference denotes
  exactly one versioned Registry Identity; version-agnostic selection
  remains Discovery, not Reference
- TO-R4 Resolution = Use-Time Substrate Act; Resolution ≠ Location;
  the tranche remains locality-neutral
- TO-R5 AD-1 ADOPTED — Advertisement = Declaration, not Registry
  Object; a Family is advertised through Owning-Domain declaration
- TO-R6 **G-7 RESOLVED** — cross-family references permitted by
  default; references carry ContractType + RecordId, never Family
  membership
- TO-R7 **G-8 RESOLVED** — the advertisement record-class question is
  closed

**Architectural characteristic (§4):** Identity, Authority, Evidence,
Lineage, Type, Relationship are all carried by Registry Objects rather
than independent structural layers — accepted as an observed
architectural characteristic of the Registry; no additional doctrine
created; no authority position altered.

**Programme architecture position (§5):** three established layers —
Registry Core (what participates; RA-CORE:1), Registry Taxonomy (how
participation is organised; RA-TAX:2), Registry Relationships (how
participation connects; RA-REL:3).

**Adopted standing doctrine (§7):** RL-M, RF-2, AD-1 — standing
Registry Architecture doctrine unless displaced by future explicit
Authority action.

**Closure reconciliation (§8):** CRI-1 (Registry Locality & Resolution)
and CRI-2 (Lattice Validation) remain RECORDED, DEFERRED; neither
dispositioned by the determination; neither affects closure.

**Routed matters unchanged (§9):** validation mechanics, compatibility
rule content, resolution protocol mechanics → RA-API:4; inter-Domain
semantics, advertisement protocol, propagation, convergence,
cross-estate resolution → RA-FED:5.

**Final position (§11–§12):** Foundational Relationship Discovery
COMPLETE; Foundational Relationship Specification COMPLETE; RA-REL:3
COMPLETE; Registry Relationships tranche CLOSED.

**Inter-tranche transition:** the authoritative inter-tranche
reference `.fugue/state/REGISTRY-ARCHITECTURE/prior-tranche.md` has
been regenerated for RA-REL:3 (its prior version recorded RA-CORE:1
and had not been regenerated at RA-TAX:2 closure — recorded there as
an observation, never silently corrected).

**Next authority event:** Successor Tranche Commission (expected
successor: RA-API:4 — Registry API, per AC-REL-8 enablement and the
EP-7 routing; not commissioned).

---
