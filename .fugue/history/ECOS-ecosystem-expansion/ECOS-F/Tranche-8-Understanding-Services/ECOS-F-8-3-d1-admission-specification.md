# ECOS-F:8:3 — D-1 Understanding Artefact Admission Specification

> Work unit: **ECOS-F:8:3** — Admission Integration.
> Commission: **AUTHORITY-ECOS-F-8-3-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-3-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION REALISATION RECORD — SPECIFICATION ONLY.** This deliverable
> implements no code, alters no admission semantics or admission stage,
> and amends no doctrine. It realises the admission integration for
> `ecos/understanding/<name>@<version>` through Construct → Ingest →
> Validate → Arbitrate → Coerce exactly as approved — consuming
> admission capability, never redesigning it (commission §2).

---

## 1. Commission question answered

Commission §2/D-1: realise Understanding Artefact admission through the
named pipeline **Construct → Ingest → Validate → Arbitrate → Coerce**
"as previously approved. The work package shall consume admission
capability. It shall not redesign admission capability." This
specification states how the class integrates with that capability and
what it consumes at each stage; it adds no stage, removes no stage, and
changes no stage behaviour.

## 2. Governing rule (consumed unchanged)

The Understanding Artefact enters the system **exclusively** through
the named admission pipeline (ADR-0154 D-2 L244–255: "Declaration
admission (construct → ingest → validate → arbitrate → coerce) precedes
Discovery"), staged as mapped by **ECOS-CON-ADM-01** §3 (BC-1), with the
admission contract specified at **ECOS-F:8:1 D-4**. The class is a new
artefact class: it consumes certified pipeline machinery in full — it is
**not** a seam extension (ECOS-CON-ADM-01 §4 D1). Certified fail-closed
behaviour is preserved unchanged; denials persist nothing; no bypass
exists; no default-admit exists (INV-8-11..INV-8-13; ECOS-CON-ADM-01
§5).

The pipeline's own prohibitions bind the class's admission posture
verbatim (ADR-0154 D-1 clarification L233–239): Declaration Admission
Governance "SHALL NOT construct candidate sets, select candidates,
consult authority, evaluate compatibility or invoke capability."

## 3. Register baseline consumed (Revision 14; RC-1 closed)

This work unit exists following closure of RC-1
(AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 §4: "RC-1
DISPOSITIONED... The routed concern is closed") and the lifted execution
constraint (§5). Revision 14 is confirmed as the governing register
baseline (§3 D-4: "Revision 14 is the governing register baseline for
successor ECOS work"; AN-2). Evidence consumed read-only:

| Evidence | Locator | Posture |
|---|---|---|
| Register pins revision 14 | `lattice/contracts/register.yaml` L29 (`revision: 14`); L151 (`supported_revisions: [1..14]`) | Revisions 1–13 remain supported for persisted records (L68–69) — no record rewrite, no migration |
| Revision lineage authority-complete | AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 §2 F-2 (Rev 12 → 13 → 14), F-4 (no behavioural divergence: "no admission incompatibility") | C-3 satisfied at the documentary level by the Authority's own finding |
| Registry Seam pins revision 14 at construction | `lattice/internal/registryseam/seam.go` L57 (`RegisterRevision = 14`); L190–193 (refuses construction against any other revision: "fail closed") | Construction-time refusal is fail-closed posture; consumed, unchanged (seam D-7 of the alignment determination: "consistent with the certified Registry Architecture estate and requires no modification") |
| Provenance chain declared at Rev 14 | `register.yaml` L222–308 (`provenance_chain`: PR-1..PR-6, must-answer carriage, FF-9/FF-3 failure classes) | Consumed verbatim by D-2 of this work unit |
| Layer A gate declared at Rev 14 | `register.yaml` L309–357 (`authority_trust`; claim surface = classes carrying field `Authority` of type `StructuredRecord`, L332–338) | The Understanding Artefact record-class carries **no** `Authority` StructuredRecord surface (:8:1 D-1 §3 five blocks) — the class is outside Layer-A claim scope; Layer A is untouched for authority-claim classes |

No register revision is selected by this work unit; the Revision 14
baseline is consumed as determined by authority (commission §3 mandatory
inputs). No D-10 migration item is executed (restriction; ADR-0154
D-10: "This ADR authorises NO implementation change").

## 4. Stage-by-stage admission integration (commission D-1)

The class obligation column consumes :8:1 D-4 §2 verbatim; the
realisation column states what :8:3 consumes and specifies. Delta
references resolve to the CR-9 classification register (**D-3**, this
work unit).

| Stage | Class obligation (:8:1 D-4 §2) | Admission capability consumed (unchanged) | :8:3 realisation | Delta |
|---|---|---|---|---|
| **Construct** | Identity binding per ADR-0151; identity tuple `{ecos/understanding, name, version}` (SP-2); identity well-formedness checked here (INV-8-1..INV-8-3); a constructed candidate is a proposal, never a record | ADR-0151 identity machinery as certified (Rev 14 register derives the canonical triple per class — `register.yaml` L94–98; ECOS-CON-ADM-01 §3 row 2: "assignment semantics match ADR-0151 (canonical triple) — no widening observed") | The candidate is constructed under namespace `ecos/understanding`; identity well-formedness is validated here (V-1, D-2); the constructed candidate persists nothing | **Δ1** |
| **Ingest** | Provenance carriage begins: PR-1..PR-6 carriage floor attached (:8:1 D-3 §1); replay pins (R-C5) attached; provenance never becomes trust (ADR-0157 D-5) | ADR-0157 D-4/D-5 canonical chain machinery as declared at Rev 14 (`register.yaml` L222–248: must-answer carriage model; "Provenance is evaluated read-only and never becomes trust") | The candidate travels with its six-element chain from Ingest onward; carriage is validated at Validate (V-2, V-9); unanswerable required elements fail FF-9 | **Δ2** |
| **Validate** | Fail-closed validation; typed failures at the earliest layer; round-trip byte-identity posture inherited from the certified estate; denials persist nothing | The certified fail-closed validation posture (ECOS-CON-ADM-01 §3 row 1: Layer-1 validation → Validate, **conformant-by-absence**; ADR-0154 D-6 earliest-layer typing; ADR-0157 D-8 canonical classification) | Validation obligations V-1..V-9 realised in order at this stage (D-2, this work unit); failures typed per FR-CAN-1; nothing on any failure path persists | **Δ3** |
| **Arbitrate** | **Conformant-by-absence**: the class consults no authority at understanding time (ECOS-CON-ADM-01 §3; :8:0 D-5 §1.2) | The pipeline's Arbitrate stage as certified — for this class, no arbitration machinery is required (ECOS-CON-ADM-01 §4 D2) | The class introduces no authority consultation (restriction; AC-8-3-5). Any future authority-consultation need is new Realisation Activity under D-CON-1, authority-commissioned (routed concern RC-6) | **Δ4** |
| **Coerce** | Output integrity; fail-closed output posture; the coerced output is the durable record exactly as specified (:8:1 D-1): blocks complete, absence guarantees enforced; no permission records persisted (ADR-0154 D-4) | The certified coercion/output-integrity posture (ECOS-CON-ADM-01 §3 row 4: round-trip byte-identity + denials-persist-nothing → Coerce, **conformant**) | The coerced record is the five-block durable record (:8:1 D-1 §3) with the PR-1..PR-6 floor complete and answerable; round-trip byte-identity validated (V-8); no permission record is persisted at any stage (restriction; AC-8-3-4) | **Δ5** |

**No additional stages exist** (AC-8-3-1): the realisation is exactly the
five named stages in exactly that order; every class obligation is
attached to one of the five stages; no stage is inserted, removed,
reordered or renamed.

## 5. The admission path for `ecos/understanding/<name>@<version>`

```text
Understanding Event (deterministic, execution-scoped — :8:0 D-7)
   ↓ produces the candidate (descriptive output layer, ACA-09 D-1)
CONSTRUCT   candidate bound to {ecos/understanding, name, version}
            (SP-2; ADR-0151 D-1) — a proposal, never a record
   ↓
INGEST      PR-1..PR-6 carriage floor + replay pins (R-C5) attached;
            provenance travels with the candidate, read-only from here
   ↓
VALIDATE    V-1..V-9 in order (:8:1 D-4 §3; realised at D-2);
            first failure fails typed and loud at the earliest layer;
            denials persist nothing (INV-8-13)
   ↓
ARBITRATE   conformant-by-absence — no authority consultation
            (ECOS-CON-ADM-01 §3; restriction honoured)
   ↓
COERCE      durable record: five semantic blocks (:8:1 D-1 §3),
            absence guarantees enforced (INV-8-15..8-20, INV-8-26),
            provenance floor complete, round-trip byte-identical
   ↓
Durable record  — identity immutable (INV-8-6); chains extend only
            (CR-5; INV-8-7); use is downstream of admission (ADR-0154 D-2)
```

The path consumes capability; it defines none. Every arrow above is an
approved stage or an approved posture; nothing between stages is
specified by this work unit.

## 6. Fail-closed posture (consumed, preserved)

- **Ambiguity defaults closed.** The class introduces no resolution,
  selection or ranking at admission; well-formedness is the only
  admission question and its answer is boolean; anything not provably
  well-formed fails (V-1..V-9; ADR-0157 D-8 ownership precedence:
  "classified at the earliest applicable layer; the same condition
  classified exactly once").
- **Missing information defaults failure.** An unanswerable required
  provenance element is FF-9, typed, fail closed (ADR-0157 D-5;
  `register.yaml` L233–240); partial lineage never lowers the carriage
  floor (INV-8-9).
- **Validation is not bypassable.** Every durable record of the class
  entered exclusively via the pipeline (INV-8-11); there is no
  admission path that skips Validate, and no acceptance without a
  complete carriage floor (V-2). The seam's construction-time refusal
  posture (drift, `seam.go` L190–193) and the register's
  unknown-revision refusal (`register.yaml` L38–42: "unknown revisions
  are structural non-conformance, never silently interpreted") are the
  same fail-closed pattern consumed at the class boundary.
- **Denials persist nothing.** At every stage (INV-8-13; ECOS-CON-ADM-01
  §2A; ADR-0154 D-4 "Every overlay failure is a raised condition at
  admission or access time, never a persisted permission record").
- **No default-admit.** Nothing is admitted unexamined; the class is
  outside Layer-A claim scope only because it carries no authority
  claim surface at all (`register.yaml` L332–338) — absence of the
  surface, not exemption from validation.

## 7. Restriction conformance (commission §5)

| Restriction | Conformance |
|---|---|
| No ADR-0154 semantics alteration | The pipeline is consumed as certified; §4 attaches obligations to stages without changing them (EX-5 posture) |
| No admission-stage alteration | Exactly five stages, exactly as named and ordered (§4; AC-8-3-1) |
| No authority consultation added | Arbitrate conformant-by-absence (§4; RC-6 held) |
| No D-10 migration item executed | No OB-2/OB-4/OB-7 item touched; no implementation at all (§3; ADR-0154 D-10) |
| No fail-closed weakening | §6 — every posture preserved; nothing defaults open or success |
| No permission-record persistence | §4 Coerce row; §6 — failures are conditions, not records (CON-5) |

## 8. Acceptance-criteria posture (C-1..C-6)

- **C-1:** every behaviour above traces to ADR-0154, ECOS-CON-ADM-01,
  the approved artefact specification (:8:0 D-8 as ratified; :8:1 D-4)
  or certified Rev 14 register evidence (§3, §4 traces).
- **C-2:** no new doctrine, semantics, lifecycle state, authority,
  trust or discovery model is introduced — the record is a consumption
  specification.
- **C-3:** §3 demonstrates Revision 14 compatibility via the Authority's
  own no-divergence finding (F-4), the register changelog
  (`register.yaml` L43–151) and the seam's pinned-revision evidence
  (`seam.go` L57, L190–193).
- **C-4:** §6.
- **C-5:** affected claims identified in **D-5** (M6-5, CP4-C2, CP4-C5).
- **C-6:** no challenge to B-1..B-5, R-1..R-6, the Understanding
  Boundary Clause or any settled determination; SP-1..SP-7 consumed
  verbatim (:8:1 D-1 §2).

*End of D-1.*
