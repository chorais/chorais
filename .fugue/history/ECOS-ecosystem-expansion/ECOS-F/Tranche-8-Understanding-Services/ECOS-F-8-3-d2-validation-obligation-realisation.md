# ECOS-F:8:3 — D-2 Validation Obligation Realisation

> Work unit: **ECOS-F:8:3** — Admission Integration.
> Commission: **AUTHORITY-ECOS-F-8-3-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-3-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION REALISATION RECORD — SPECIFICATION ONLY.** This deliverable
> implements no code, alters no admission semantics or admission stage,
> and amends no doctrine. It realises validation obligations V-1..V-9
> (specified at :8:1 D-4 §3) against the certified admission capability,
> consuming it — never redesigning it.

---

## 1. Commission question answered

Commission §2/D-2: "Validation Obligation Realisation — V-1 through
V-9." The nine obligations are specified at :8:1 D-4 §3 ("Validated at
Validate (and construction-time where structural), in order; first
failure fails typed and loud"). This deliverable realises each
obligation: where it is enforced, what it checks, which invariant it
realises, the typed failure class on violation, and its evidence
surface. No obligation is weakened, reordered, merged or made optional.

## 2. Realisation method (consumed unchanged)

- **Order is binding.** V-1..V-9 are evaluated in the :8:1 D-4 §3 order
  at Validate (structural checks at Construct where the obligation is
  construction-time); the **first failure fails typed and loud** at the
  earliest failing stage (INV-8-12; ADR-0154 D-6 earliest-applicable-layer
  rule; ADR-0157 D-8: "classified at the earliest applicable layer; the
  same condition classified exactly once").
- **Classification is into FR-CAN-1 only.** No new failure classes are
  created (ADR-0157 D-8: "NO NEW CLASSES"; ADR-0154 D-6: "The overlay
  introduces NO new failure classes"). FR-CAN-1 is the canonical failure
  registry FF-1..FF-10 — FF-1 Advertisement, FF-2 Discovery, FF-3
  Authority, FF-4 Resolution, FF-5 Convergence, FF-6 Compatibility,
  FF-7 Policy, FF-8 Governance, FF-9 Provenance, FF-10 Trust (AUTHORITY-AD-RA-FED-5-CLOSURE-01 §9 RF-1, Adopted Registry; semantic meaning
  authoritative, ordinals secondary).
- **All failures are Typed, Fail Closed, Conditions-Not-Records**
  (OC-01B; CON-5; ADR-0157 D-8 closing line). Denials persist nothing
  (INV-8-13). Certified structural classifications (E-*, ET-1) are kept
  where the certified estate already assigns them (`register.yaml`
  L62–63: "Grammar-level structural failures keep their E-*
  classification"; ECOS-CON-ADM-01 §2A: "collisions classified ET-1 at
  record identity") — reclassification is not authorised.

## 3. Validation obligation realisation table (V-1..V-9)

| # | Obligation (:8:1 D-4 §3) | Enforced at | Realised check | Invariant realised | Failure class on violation | Trace |
|---|---|---|---|---|---|---|
| **V-1** | Identity well-formed: tuple exact, namespace `ecos/understanding`, version non-empty, no category in identity | Construct (structural) then confirmed at Validate | The declared tuple equals `{ecos/understanding, name, version}` with `name` and `version` non-empty; namespace exactness for every record of the class; identity rendering `ecos/understanding/<name>@<version>`; category never in the tuple | INV-8-1, INV-8-2, INV-8-3 | **FF-8** — malformed construct (ADR-0157 D-8: "FF-8 malformed boundary/carriage construct"); typed, fail closed | ADR-0151 D-1; SP-2 (AD-7); ADR-0152 D-B |
| **V-2** | Carriage floor complete: all six PR elements present and answerable | Validate | Each of PR-1..PR-6 is present and answerable from the candidate as received, per the Rev 14 register carriage model (`register.yaml` L233–240: "an unanswerable required element is failure class FF-9") | INV-8-9; INV-8-6 (floor never lowered) | **FF-9** — typed failure, fail closed (ADR-0157 D-5: "Where the floor cannot be met, the condition is FF-9 — Typed Failure, Fail Closed") | ADR-0157 D-4/D-5; :8:0 D-2 #17 |
| **V-3** | Reference well-formedness: every R-C1..R-C6 reference is an L2 reference over an L1 identity; no discovery expression persisted; no locator persisted | Validate | Every persisted reference is deterministic in intent (0..1), typed to one of R-C1..R-C6, carries the target L1 identity unchanged, and is neither a wildcard/filter/expansion form nor an L3 locator | INV-8-18, INV-8-19, INV-8-20 | **FF-8** — malformed construct; typed, fail closed | ADR-0152 D-A/D-C/D-I; ADR-0151 D-2; :8:1 D-2 §3 |
| **V-4** | Must-not-travel: no trust verdict/grant/interpretation/acceptance in any provenance element or field | Validate | Every provenance element and every record field is checked for trust verdicts, authority grants, interpretations or acceptance decisions masquerading as provenance (ADR-0157 D-5 MUST NOT travel, L339–343) | INV-8-8 | **FF-9** — provenance-layer carriage violation (ADR-0154 D-6 classification-map precedent: "Provenance override violation → FF-9 Provenance Failure"); the record is inadmissible; typed, fail closed | ADR-0157 D-5; :8:1 D-3 §4 |
| **V-5** | Absence guarantees: no trust fields, no Engram machinery, no governance fields, no lifecycle machinery | Validate (structural, on the candidate as received) | The candidate carries none of: trust fields/metadata/posture (INV-8-26); Engram Construction/Candidate/Engram machinery (INV-8-15); governance-effecting fields (INV-8-16); self-owned evolution/maturity/dissonance/dormancy/decay machinery (INV-8-17) | INV-8-15..INV-8-17, INV-8-26 | **FF-8** — malformed construct carrying prohibited machinery; typed, fail closed | :8:1 D-1 §3 absence guarantees; B-1; Boundary Clause (SP-7); L-4; AD-6/AN-1 |
| **V-6** | Lineage obligation: identity-constituting events carry `supersedes`/`derived_from` to the predecessor | Validate | Any identity-constituting event (namespace/name/version change) carries lineage references (R-C2 lineage sub-kind) to the predecessor identity | INV-8-4 | **FF-9** — the lineage element of the carriage floor is unanswerable for the event (ADR-0157 D-8: FF-9 includes "any unanswerable carriage-floor element per D-5") | ADR-0151 D-3/D-4; :8:1 D-3 §1 PR-3 |
| **V-7** | Source completeness: at least one R-C1 source reference | Validate | The record's reference set contains one or more R-C1 source-knowledge references — a record with zero source references is inadmissible (:8:1 D-2 §R-C1: "nothing describes nothing") | INV-8-19-adjacent structural completeness (:8:1 D-2 §R-C1) | **FF-9** — PR-4 Evidence unanswerable with no determinate source surface (`register.yaml` L277–284: PR-4 answered by Evidence/Source Knowledge surfaces) | ADR-0157 D-5; :8:1 D-2 §R-C1 |
| **V-8** | Round-trip byte-identity: coerced record re-reads byte-identical | Coerce (post-coercion confirmation of the Validate-stage posture) | The coerced durable record, re-read through the certified persistence path, is byte-identical — the certified estate posture consumed unchanged (RESTART-BASELINE-01 §7; ECOS-CON-ADM-01 §3 row 4) | INV-8-6-adjacent output integrity (:8:1 D-4 §2 Coerce row) | **FF-8** — output-integrity failure at the Coerce posture; typed, fail closed; nothing divergent persists | ECOS-CON-ADM-01 §2A/§3 row 4; R-5 |
| **V-9** | Integrity context: canonical production digest present and verifiable | Validate (presence) / Coerce (verifiability against the coerced record) | The canonical production digest and canonical input digests (R-C5) are present and verifiable, answering PR-6 change-detectability as a requirement (`register.yaml` L295–307: PR-6 "answered_by_envelope: true"; ADR-0157 D-4: Integrity Context is the change-detectability requirement, never the mechanism) | INV-8-21 (pinned inputs); :8:1 D-3 §1 PR-6 | **FF-9** — PR-6 unanswerable; typed, fail closed | ADR-0157 D-4/D-5; R-C5 |

**Non-bypassability of the surface (C-4).** The table is enforced at
fixed stages on the single admitted path (:8:3 D-1 §5); no admission
path exists that omits it, because every durable record of the class
entered exclusively via the pipeline (INV-8-11) and nothing persists on
any failure path (INV-8-13). Validation failure is never a warning, a
degradation or a deferred condition: it is typed, loud, and terminal for
the candidate.

## 4. What validation deliberately does not do (consumed boundaries)

- **No resolution at admission.** V-3 checks reference well-formedness,
  not resolvability: stale or dangling references fail loudly and typed
  **at use time** (ADR-0151 D-4; :8:1 D-2 §1) — detection is the failure
  semantics; no proactive repair obligation exists. Admission never
  consults the Registry Seam for reference resolution; that is :8:7
  scope (M6-7).
- **No trust evaluation at admission.** The class is outside Layer-A
  claim scope (no `Authority` StructuredRecord surface — `register.yaml`
  L332–338); Layer A remains untouched for authority-claim classes. No
  Layer-B evaluation occurs before use (INV-8-27; M6-8). V-4 detects
  trust content in carriage; it does not evaluate trust.
- **No discovery, no selection, no candidate-set construction, no
  compatibility evaluation** at admission (ADR-0154 D-1 clarification
  L233–239 — the pipeline's own prohibitions, consumed verbatim).
- **No enrichment mandate.** MAY-travel enrichment beyond the floor is
  permitted but never required by validation, never replacing floor
  elements (ADR-0157 D-5; :8:1 D-3 §2).

## 5. Restriction conformance (commission §5)

No admission-stage alteration (V-1..V-9 attach to the approved stages);
no authority consultation (§4); no fail-closed weakening (every
obligation fails closed; none is optional or bypassable); no
permission-record persistence (failures are conditions, not records);
no D-10 migration item; no ADR-0154 semantics alteration (classification
consumes ADR-0154 D-6 and ADR-0157 D-8 as written).

*End of D-2.*
