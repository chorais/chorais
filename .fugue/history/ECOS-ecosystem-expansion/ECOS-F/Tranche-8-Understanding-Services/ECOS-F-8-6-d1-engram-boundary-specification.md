# ECOS-F:8:6 — D-1 Engram Boundary Specification

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable formally characterises the Understanding–Engram boundary. It
> creates **no Engram capability, no Engram persistence and no Engram
> governance mechanism**; it does not redefine Understanding, replay,
> trust, provenance or Registry Seam behaviour; it introduces no
> authority-granting semantics; it amends no ADR, no D-CON register and no
> B-1..B-5 rule (commission §7). DP-6-1..DP-6-5 are consumed exactly as
> adopted governing dependencies (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8) —
> cited, never reinterpreted. Replay concerns are settled by
> AUTHORITY-ECOS-F-8-5-REVIEW-01 and are consumed here where
> boundary-relevant, never governed or redefined (commission §10).
> Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

Commission §3 (L55–74): demonstrate that the approved Understanding
Artefact remains **structurally, semantically and governance-distinct**
from Engrams; characterise the boundary, verify the boundary, define
certification evidence for the boundary, and identify prohibited
crossings — without creating Engram functionality and without redefining
Understanding. This deliverable carries the **characterisation**
(AC-8-6-1, S-1). Interaction classification is D-2; trust/provenance/
reference interaction reviews are D-3/D-4/D-5; prohibited crossings are
D-6; evidence and mapping are D-7/D-8; the authority package is D-9.

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| Commission §4 | **BP-1** Understanding produces descriptive outputs; **BP-2** Understanding does not create Engrams; **BP-3** Engram Construction remains a separate stage; **BP-4** Governance remains the sole authority capable of elevating candidates to Engrams; **BP-5** boundary ambiguity routes under D-CON-1 CR-3 — treated as fixed authority doctrine | `ECOS-F-8-6-commission-authority-act.md` §4 L76–100 |
| AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 AD-2 | The artefact exists to describe, characterise, organise, synthesise; it does not exist to grant, govern, decide, authorise, determine trust, identity, admission or resolution (Understanding Boundary Clause) | `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` §3 L111–137 |
| Same, AD-3 | Definitive exclusions: the artefact is **not** an Engram, an Engram Candidate or an Engram Construction mechanism (nor a Governance/Trust Record, Discovery Expression, Authority Designation or Admission Decision); any future challenge routes under D-CON-1 CR-3 | same, §3 L138–157 |
| Same, AD-4 | Engram Boundary Model ratified; **B-1** the artefact never performs Engram Construction; **B-2** consumable by Engram Construction but confers no authority; **B-3** exercises no governance authority; **B-4** interaction only through typed references; **B-5** boundary ambiguity routes to Authority review — binding | same, §4 L158–208 |
| ECOS-F:8:0 D-6 | The recommended boundary model ratified by AD-4: boundary statement, interaction model, lifecycle implications (hand-off is a consumption event, not an artefact lifecycle transition) | `ECOS-F-8-0-d6-engram-boundary-review.md` §1–§3 |
| :8:7 D-6 DP-6-1 | Boundary conditions a..d: no Engram Construction/Candidate/staging field or machinery (INV-8-15); no authority exercise (INV-8-16); typed L2 linkage only, no embedded copy (INV-8-18), no persisted locator (INV-8-20); replay never converts a replayed artefact into an Engram (INV-8-25) | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-1 L95–103 |
| :8:1 D-6 I-D | Boundary invariants INV-8-15..INV-8-20 (structural, typed) | `ECOS-F-8-1-d6-invariant-catalogue.md` L57–66 |
| :8:1 D-1/D-2 | Five-block record structure with absence guarantees; reference categories R-C1..R-C6 with **R-C6 boundary references** (outbound declarative linkage only, zero authority) | `ECOS-F-8-1-d1-record-class-specification.md` §3; `ECOS-F-8-1-d2-typed-reference-model.md` §2 R-C6 |
| AUTHORITY-ECOS-F-8-5-REVIEW-01 estate | Replay identity/equivalence/failure models and the E-1..E-5 replay-half evidence model are settled and consumed where boundary-relevant — e.g. B-2: an artefact consumed by Engram Construction confers no authority; INV-8-25: replay produces no governance effect and never converts a replayed artefact into an Engram; replay does not govern Engram concerns | `ECOS-F-8-5-d1/d5/d6/d7-*.md` (accepted) |

No position above is restated in altered form anywhere in this work unit.

## 3. Formal boundary statement (characterisation)

> **The Engram Boundary** is the separation between the Understanding
> Artefact class and everything Engram-side — Engram Construction, Engram
> Candidates, Engram governance and Engrams themselves. The Understanding
> Artefact is the durable, descriptive output record of an Understanding
> Event (AD-2). Understanding work **terminates** at the Understanding
> Artefact. Engram Construction is a separate, distinct, governance-gated
> stage that may **consume** the artefact as an input candidate and
> produces Engram Candidates only through its own machinery. The artefact
> is never an Engram, never becomes one, never stages one, never performs
> or pre-stages Engram Construction (B-1), exercises no governance
> authority at or across the boundary (B-3), and holds linkage to the
> Engram side only as typed, zero-authority references (B-4). Governance
> alone elevates candidates to Engrams (BP-4). Any ambiguity about the
> boundary is a constitutional concern routed to Authority review (B-5;
> BP-5).

The boundary is **asymmetric**: the only lawful direction of substantive
flow is Engram-side consumption *of* the artefact (a reading act by
Engram Construction's own machinery, permitted under B-2); the artefact
never acts toward the Engram side (no construction, no staging, no
governance input, no authority conferment — B-1/B-3; R-C6 outbound
declarative linkage with zero authority in either direction, :8:1 D-2).

## 4. The ratified sequence (consumed unchanged)

Consumed verbatim from AD-4 / :8:0 D-6 §2 (L41–64):

```text
Understanding Event
    ↓
Results / Candidates / Signals
    ↓
Understanding Artefact
    ↓ (optional — separate stage)
Engram Construction
    ↓
Engram Candidate
    ↓
Governance
    ↓
Engram
```

Characterisation determinations on the sequence (all consumed):

1. The artefact sits **entirely above** the optional Engram Construction
   stage; every Engram-side stage is downstream of it.
2. The transition artefact → Engram Construction is a **consumption
   event**, not a lifecycle transition of the artefact (:8:0 D-6 §3
   L96–99) — the artefact is unchanged by being consumed.
3. Zero to many Engrams may follow an Understanding Event (ACA-09 D-2;
   :8:0 D-6 §1 table) — Engram outcome is never an artefact property,
   and Engram outcome taxonomy is out of replay scope (R-4).
4. Governance (BP-4) is the sole elevating authority; the artefact is
   **not a governance input** to Engram governance (B-2/B-3).

## 5. Boundary sides and the boundary surface

| Side | Composition | Governing estate |
|---|---|---|
| **Understanding side** | The Understanding Artefact class `ecos/understanding/<name>@<version>` — five semantic blocks (identity, descriptive content, provenance, reference, replay-evidence) with absence guarantees; admission Construct→Ingest→Validate→Arbitrate→Coerce; use via seam resolution and Layer-B trust at use | :8:1 D-1 §3; AD-6; :8:3/:8:4/:8:7 accepted estate |
| **Engram side** | Engram Construction (IA-05 §13 machinery, consumed as doctrine only), Engram Candidates, Governance, Engrams — reserved to their owning streams; **not realised, extended or created by ECOS-F:8** | :8:0 D-6 §5 recommendation 3; commission §7 |
| **Boundary surface** | The only elements that may lawfully traverse: (a) typed, deterministic-in-intent references (B-4); (b) the artefact's provenance carriage, read-only (D-4); (c) the consumption event itself — Engram Construction reading the artefact (B-2). Nothing else crosses | DP-6-1..DP-6-4 |

**Crossing preconditions.** A lawful crossing requires all of: the
artefact is admitted and durable (:8:3 posture); linkage is typed L2 and
deterministic-in-intent (INV-8-18/8-19/8-20); the artefact carries zero
trust state (INV-8-26..8-29); provenance is complete, answerable and
read-only (PR-1..PR-6; CR-5); the consuming side performs its own
evaluation at its own use point (Layer B; ADR-0157 D-3). A crossing that
fails any precondition is a violation condition (D-6).

## 6. Structural separation (verified against the realised class)

The structural half of the characterisation is carried by the realised
class's machine-checkable invariants (INV-8-15..INV-8-20, :8:1 D-6 I-D)
and absence guarantees (:8:1 D-1 §3):

| Separation requirement | Realised guarantee | Trace |
|---|---|---|
| No Engram Construction, Candidate, Engram or staging field/machinery on the record | INV-8-15 (structural; typed failure) | B-1; AD-3; DP-6-1-a |
| No governance effect from any field, output or method | INV-8-16 (structural + behavioural) | B-3; AD-2; SP-7; M6-3 |
| No lifecycle machinery of its own (no evolution/maturity/dissonance/dormancy/decay) | INV-8-17 | L-4; IA-08 ownership |
| Linkage by typed L2 references only; no embedded copy | INV-8-18 | B-4; reference-not-copy |
| No persisted discovery expression | INV-8-19 | ADR-0152 D-I |
| No persisted locator; deterministic-in-intent references only | INV-8-20 | ADR-0152 D-C/D-I |

**Verification determination:** the class is structurally incapable of
Engram formation — there is no field to stage in, no machinery to
construct with, no authority to exercise, and no non-typed channel to
cross through. The boundary's structural half is therefore
**guaranteed by record structure and absence**, not by procedure alone.

## 7. Governance distinctness

Consumed from AD-2's definitive "does not exist to" list and the
Boundary Clause (SP-7): the artefact never grants, governs, decides,
authorises, or determines trust, identity, admission or resolution — at
either side of the boundary. Three consumed consequences:

1. The artefact is **not a Governance Record** (AD-3): its descriptive
   outputs cannot be elevated into Engram governance inputs by any
   ECOS-F:8 path.
2. The artefact exercises no ACA-09-reserved authority classes
   (Evolution/Maturity/Dissonance; IA-08 ownership) — B-3 (:8:0 D-6 §2
   B-3 derivation).
3. Replay, an Understanding concern, produces no governance effect and
   never converts a replayed artefact into an Engram (INV-8-25) — the
   governance-distinctness holds on the replay path too (:8:5 D-5 §4
   RT-4; DP-6-1-d).

## 8. Boundary-preserving interaction summary

| Interaction domain | Review deliverable | Boundary-preserving determination |
|---|---|---|
| Understanding ↔ Engram interaction classes (permitted/prohibited/neutral) | D-2 | Permitted classes preserve B-1..B-5; prohibited classes fail closed |
| Layer-B trust at the boundary | D-3 | Zero trust state crosses; evaluation only at use, on the consuming side |
| Provenance at the boundary | D-4 | Carriage is read-only and extend-only; carried ≠ trusted |
| Registry references at the boundary | D-5 | Typed, deterministic-in-intent, seam-resolved at Revision 14; designation ≠ grant |
| Violations and escalation | D-6 | Typed, fail-closed, classified through the consumed five-layer model; ambiguity routes to Authority review |
| Evidence and certification | D-7/D-8 | Complete B-1..B-5 evidence model; mapping within CP-4 + Understanding Capability Extension |

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-1 The Understanding–Engram boundary is formally characterised | **PASS** | §3 (formal statement), §4 (ratified sequence), §5 (sides and surface), §6 (structural separation), §7 (governance distinctness) |
| C-2 DP-6-1 consumed without reinterpretation | **PASS** | §2, §5, §6 — conditions a..d applied verbatim |
| C-3 Boundary doctrine remains unchanged | **PASS** | §2 — BP-1..BP-5, AD-2..AD-4, B-1..B-5 consumed by citation only |

*End of D-1.*
