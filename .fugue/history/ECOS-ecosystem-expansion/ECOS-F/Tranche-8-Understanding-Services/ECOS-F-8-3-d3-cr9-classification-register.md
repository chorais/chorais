# ECOS-F:8:3 — D-3 CR-9 Classification Register

> Work unit: **ECOS-F:8:3** — Admission Integration.
> Commission: **AUTHORITY-ECOS-F-8-3-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-3-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION REALISATION RECORD — SPECIFICATION ONLY.** This deliverable
> implements no code, alters no admission semantics or admission stage,
> and amends no doctrine. It produces the CR-9 classification register
> for every Understanding Artefact admission delta (commission §4/D-3),
> as required by M6-5 (:8:1 D-4 §4: "produced in :8:3 scope").

---

## 1. Commission question answered

Commission §4/D-3: "CR-9 Classification Register — for all Understanding
Artefact admission deltas." CR-9 (D-CON-1) is the conformance principle
**conformance ≠ total realisation**: consuming a certified surface
conforms to it without totally realising it, and every delta a class
introduces against certified machinery is classified rather than
silently assumed. :8:1 D-4 §4 fixes the delta set ("the mapping between
the Store Seam admission model and the named pipeline as consumed by
this class") and delegates production of the classification record set
to :8:3 — this register.

## 2. Register construction rule

The delta set is enumerated from the two surfaces the class integrates:
**(a)** the ECOS-CON-ADM-01 §3 stage mapping (Store-seam admission model
↔ ADR-0154 named pipeline) and **(b)** the :8:1 D-4 §2 stage obligations
(the class's admission representation). Every entry classifies one
delta; no delta is unclassified (AC-8-3-2); no classification introduces
behaviour (C-2). ECOS-CON-ADM-01 §5 obliges exactly this: successor
classes "(a) begin from this mapping, (b) consume certified pipeline
machinery for any stage the seam does not realise, (c) classify every
delta per D-CON-1 CR-9, and (d) treat pipeline-stage extension as
Realisation Activity under D-CON-1."

Classification values used (all consumed from ECOS-CON-ADM-01 §3/§4;
none invented):

| Value | Meaning (as recorded) |
|---|---|
| **Conformant** | The delta matches certified behaviour with no widening (ECOS-CON-ADM-01 §3 row 4) |
| **Conformant-by-absence** | The seam/class satisfies a pipeline requirement by not having the relevant capability at all (ECOS-CON-ADM-01 §3 rows 1/3; §4 D2) |
| **Authorised-behavioural-delta candidate** | Recorded at ECOS-CON-ADM-01 §3 row 2 for identity assignment; dispositioned there as semantics-matching, no widening |
| **Consumption posture** | The delta is the act of consuming certified machinery for a stage, not an extension of it (ECOS-CON-ADM-01 §4 D1; §5(b)) |

## 3. CR-9 classification register (Δ1..Δ8)

### Δ1 — Identity binding at Construct

| Field | Classification record |
|---|---|
| Delta | The class binds candidate identity at Construct as the ADR-0151 tuple `{ecos/understanding, name, version}` (SP-2; INV-8-1..INV-8-3) |
| Surfaces | ADR-0151 identity machinery; ECOS-CON-ADM-01 §3 row 2 (identity assignment → Construct/Ingest) |
| Classification | **Authorised-behavioural-delta candidate → conformant, no widening** — ECOS-CON-ADM-01 §3 row 2 records: "assignment semantics match ADR-0151 (canonical triple) — no widening observed" |
| Behavioural effect on certified pipeline | None; identity binding is consumed, not redefined |
| Trace | ADR-0151 D-1; SP-2 (AD-7); :8:1 D-1 §4; `register.yaml` L94–98 (canonical triple generated per class at Rev 14) |
| Evidence obligation | M6-5 admission-surface mapping (D-5 §2) |

### Δ2 — Provenance carriage at Ingest

| Field | Classification record |
|---|---|
| Delta | The class attaches the PR-1..PR-6 carriage floor and replay pins (R-C5) at Ingest; provenance travels with the candidate and is consumed read-only thereafter |
| Surfaces | ADR-0157 D-4/D-5 canonical chain; Rev 14 `provenance_chain` declaration (`register.yaml` L222–308) |
| Classification | **Conformant** — carriage of the declared canonical chain as the floor, with the declared must-answer/may-travel/must-not posture consumed verbatim (`register.yaml` L233–248) |
| Behavioural effect on certified pipeline | None; the chain machinery is consumed unchanged; FF-9 posture preserved |
| Trace | ADR-0157 D-4/D-5; :8:1 D-3 §1/§2; INV-8-7..INV-8-10 |
| Evidence obligation | M6-5 (surface mapping); supports M6-4 (carriage, :8:4) |

### Δ3 — Validation surface at Validate

| Field | Classification record |
|---|---|
| Delta | The class realises validation obligations V-1..V-9 at Validate (D-2, this work unit) |
| Surfaces | ECOS-CON-ADM-01 §3 row 1 (Layer-1 validation → Validate); ADR-0154 D-6 typing; ADR-0157 D-8 classification |
| Classification | **Conformant-by-absence** — ECOS-CON-ADM-01 §3 row 1: "the seam performs validation-equivalent work; it neither constructs candidate sets nor selects, satisfying the pipeline's prohibitions by not having those capabilities at all." The class's obligations are checks on the candidate, not capabilities added to the pipeline |
| Behavioural effect on certified pipeline | None; fail-closed posture preserved; earliest-layer typing preserved (INV-8-12) |
| Trace | ADR-0154 D-2/D-6; ECOS-CON-ADM-01 §3; :8:1 D-4 §3; D-2 (this work unit) |
| Evidence obligation | M6-5; INV-8-12 checkability |

### Δ4 — Arbitrate conformant-by-absence

| Field | Classification record |
|---|---|
| Delta | The class requires no arbitration machinery and consults no authority at understanding time |
| Surfaces | ECOS-CON-ADM-01 §3 (Arbitrate: no seam equivalent) and §4 D2 |
| Classification | **Conformant-by-absence** — ECOS-CON-ADM-01 §4 D2: "ECOS artefact classes to date require no arbitration. If a future class does, it is new realisation work tracing to D-CON-1 — not a seam extension" |
| Behavioural effect on certified pipeline | None; no authority consultation is introduced (restriction; AC-8-3-5) |
| Trace | ADR-0154 D-1 clarification L233–239 (no authority consultation); :8:0 D-5 §1.2; RC-6 (routed, :8:1 D-8) |
| Evidence obligation | M6-5; M6-3 boundary support (:8:6) |

### Δ5 — Output integrity at Coerce

| Field | Classification record |
|---|---|
| Delta | The class's coerced output is the five-block durable record (:8:1 D-1 §3) with complete carriage floor, absence guarantees enforced, round-trip byte-identity, and no persisted permission records |
| Surfaces | ECOS-CON-ADM-01 §3 row 4 (round-trip byte-identity; denials persist nothing → Coerce) |
| Classification | **Conformant** — ECOS-CON-ADM-01 §3 row 4: "Conformant — fail-closed output posture" |
| Behavioural effect on certified pipeline | None; output posture consumed unchanged |
| Trace | ECOS-CON-ADM-01 §2A; ADR-0154 D-4 (no persisted permission records); :8:1 D-1 §3; INV-8-13 |
| Evidence obligation | M6-5; AC-8-3-4 (denials persist nothing) |

### Δ6 — Duplicate/collision refusal posture

| Field | Classification record |
|---|---|
| Delta | A candidate colliding at record identity is refused fail-closed and typed, persisting nothing |
| Surfaces | ECOS-CON-ADM-01 §2A ("collisions classified ET-1 at record identity") and §3 row 3 (duplicate rejection → Validate/Arbitrate refusal) |
| Classification | **Conformant-by-absence** — ECOS-CON-ADM-01 §3 row 3: "fail-closed refusal with typed classification (ET-1) aligns with typed-failure doctrine" |
| Behavioural effect on certified pipeline | None; the certified ET-1 classification is consumed, not reclassified (no semantics alteration) |
| Trace | ECOS-CON-ADM-01 §2A/§3; INV-8-13; catalogue row F-7 (D-4, this work unit) |
| Evidence obligation | M6-5; AC-8-3-3 (every failure class is typed) |

### Δ7 — Narrow-surface consumption (no fork, no extension)

| Field | Classification record |
|---|---|
| Delta | The Store seam realises a narrow admission policy (three steps) while ADR-0154 names five stages; the class consumes certified pipeline machinery in full rather than extending the seam ad hoc |
| Surfaces | ECOS-CON-ADM-01 §4 D1 and §5(b) |
| Classification | **Consumption posture** — ECOS-CON-ADM-01 §4 D1: "The narrower surface is a subset, not a fork. Any successor artefact class requiring full pipeline stages... must consume the certified pipeline machinery, not extend the seam ad hoc" |
| Behavioural effect on certified pipeline | None; no admission stage is added, removed or altered (AC-8-3-1) |
| Trace | ECOS-CON-ADM-01 §4 D1/§5; ADR-0154 D-2; :8:3 D-1 §4 |
| Evidence obligation | M6-5 (mapped admission surface) |

### Δ8 — No Layer-A surface created; class outside claim scope

| Field | Classification record |
|---|---|
| Delta | The class adds no Layer-A authority-trust admission surface and carries no `Authority` StructuredRecord surface |
| Surfaces | Rev 14 `authority_trust` declaration (`register.yaml` L309–357); ECOS-CON-TRUST-01 §3/§4 D2 |
| Classification | **Conformant-by-absence** — the Layer-A claim surface is identified mechanically as classes carrying field `Authority` of type `StructuredRecord` (`register.yaml` L332–338); the Understanding Artefact record class (:8:1 D-1 §3, five blocks) carries no such surface, so the gate has no claim to evaluate for this class; Layer A remains intact and untouched for authority-claim classes (FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM) |
| Behavioural effect on certified pipeline | None; Layer A is neither extended nor bypassed — there is no authority claim in scope to gate |
| Trace | ADR-0157 D-2/D-10; ECOS-CON-TRUST-01 §3; INV-8-29; :8:0 D-5 §3.2 |
| Evidence obligation | M6-5; supports M6-8 boundary posture (:8:7) |

## 4. Register completeness statement

- **Every admission delta classified (AC-8-3-2):** the delta set is
  exactly Δ1..Δ8 — the class's five stage obligations (:8:1 D-4 §4:
  "identity binding at Construct; provenance carriage at Ingest;
  validation surface at Validate; conformant-by-absence at Arbitrate;
  output integrity at Coerce") plus the three integration postures the
  ECOS-CON-ADM-01 mapping obliges the class to classify (Δ6 duplicate
  refusal; Δ7 narrow-surface consumption; Δ8 Layer-A absence). No other
  admission behaviour is introduced by the class; any future admission
  behaviour outside this set is new Realisation Activity under D-CON-1
  and requires separate authority commissioning.
- **No stage extension anywhere:** no delta constructs candidate sets,
  selects, consults authority, evaluates compatibility or invokes
  capability (ADR-0154 D-1 clarification, consumed verbatim in every
  record above).
- **This register is the M6-5 CR-9 evidence** (:8:1 D-7 §1 M6-5 row:
  evidence source D-4 + ECOS-CON-ADM-01, evidence work unit ":8:3
  (integration + delta records)"; :8:1 D-7 §4: "CR-9 delta records are
  certification evidence, produced at :8:3").

## 5. Routed item recorded, not proceeded against

**RC-2 (category value `understanding` adoption).** :8:1 D-1 §3.1/D-8
RC-2 routes adoption of the classification-dimension value
`understanding` as a register declaration act within :8:3 scope. That
adoption is **not proceeded against** in this work unit: the category
value remains routed, the category never enters identity (INV-8-3;
ADR-0152 D-B), and no register declaration is made or assumed by any
:8:3 deliverable. Any future adoption proceeds under register authority
per the routed route. Recorded here so the register's completeness
claim cannot be read as silently adopting the category value.

*End of D-3.*
