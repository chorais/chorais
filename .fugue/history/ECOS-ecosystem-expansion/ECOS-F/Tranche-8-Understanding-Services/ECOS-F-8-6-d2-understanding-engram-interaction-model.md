# ECOS-F:8:6 — D-2 Understanding–Engram Interaction Model

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission **Q1** by classifying every
> Understanding-to-Engram interaction as **permitted, prohibited or
> neutral**. It creates no Engram capability, no Engram persistence and
> no Engram governance mechanism; it does not redefine Understanding,
> replay, trust, provenance or Registry Seam behaviour; it introduces no
> authority-granting semantics; it amends no ADR, no D-CON register and
> no B-1..B-5 rule (commission §7). DP-6-1 is consumed exactly as adopted
> (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8) — cited, never reinterpreted.
> Replay concerns are settled by AUTHORITY-ECOS-F-8-5-REVIEW-01 and are
> consumed, never governed (commission §10). Semantic-only specification:
> no serialisation format is adopted (ADR-0157 D-11; routed concern
> RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q1** — "What constitutes a valid Understanding-to-Engram interaction?
Produce: permitted interactions, prohibited interactions, neutral
interactions" (commission §5 Q1, L103–111). Acceptance criteria served:
**AC-8-6-2** (permitted interaction classes formally defined),
**AC-8-6-3** (prohibited interaction classes formally defined), **S-2**
(interaction model established). Common criteria served: C-2 (DP-6-1
consumed), C-3 (boundary doctrine unchanged), C-4/C-5 (no
authority-granting semantics; no new Engram capability).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| Commission §4 BP-1..BP-5 | Fixed authority doctrine: descriptive outputs only; no Engram creation; Engram Construction a separate stage; Governance the sole elevating authority; ambiguity routes under D-CON-1 CR-3 | commission §4 L76–100 |
| AD-2/AD-3 | Canonical class definition and definitive exclusions (not an Engram, Engram Candidate or Engram Construction mechanism) | `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` §3 L111–157 |
| AD-4 B-1..B-5 | Binding boundary rules (never constructs; consumable without conferring authority; no governance authority; typed references only; ambiguity routes to Authority review) | same, §4 L158–208 |
| DP-6-1 (a..d) | Boundary conditions: INV-8-15; INV-8-16; INV-8-18/8-20; INV-8-25 | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-1 L95–103 |
| :8:0 D-6 §2–§3 | Interaction model and lifecycle implications: Engram Construction consumes Understanding Results and the artefact as inputs (IA-05 §13.2); the hand-off is a consumption event, not an artefact lifecycle transition | `ECOS-F-8-0-d6-engram-boundary-review.md` L39–99 |
| :8:1 D-2 R-C6 | Boundary references: outbound declarative linkage only; zero authority in either direction; no construction staging | `ECOS-F-8-1-d2-typed-reference-model.md` §2 R-C6 L104–113 |
| INV-8-15..8-20, 8-25 | Boundary and replay invariants (I-D/I-E) | `ECOS-F-8-1-d6-invariant-catalogue.md` L57–76 |

## 3. Interaction taxonomy (definitions)

An **interaction** is any relationship, reference, data flow, authority
flow or stage relationship between the Understanding Artefact (or any
part of its lifecycle) and the Engram side (Engram Construction, Engram
Candidates, Engram governance, Engrams). Classification:

- **Permitted** — an interaction that crosses the boundary surface
  (D-1 §5) and preserves B-1..B-5, DP-6-1 and the consumed estate.
  Permitted interactions are **closed under the boundary rules**: each
  one's failure modes are typed and fail-closed (D-6).
- **Prohibited** — an interaction that either crosses the surface in a
  form the boundary rules forbid, or would require the artefact to
  exercise capability it structurally lacks (INV-8-15/8-16/8-17/8-18/
  8-19/8-20). Prohibited interactions **fail closed**; any attempt is a
  violation condition (D-6) and any *proposal* of one routes under
  D-CON-1 CR-3 (B-5).
- **Neutral** — an adjacency or coexistence that creates **no crossing
  at all**: no reference, no data flow, no authority flow, no stage
  relationship. Neutral interactions neither preserve nor violate the
  boundary because they never touch it.

## 4. Permitted interaction classes (formally defined)

| ID | Interaction | Boundary-preserving basis | Consumed trace |
|---|---|---|---|
| **IP-1** | **Input consumption**: Engram Construction consumes the admitted artefact — its descriptive content, references and provenance carriage — as one of its input candidates (IA-05 §13.2 inputs) | B-2: consumption without conferring authority; the consuming machinery produces any Engram Candidate through its own machinery; the artefact is unchanged by being consumed | AD-4 B-2; :8:0 D-6 §2; DP-6-1-b; R-C6 |
| **IP-2** | **Typed reference linkage**: Engram-side records (if and when they exist under their own classes) reference the artefact by typed L2 reference to its identity `ecos/understanding/<name>@<version>`; the artefact holds outbound declarative R-C6 linkage only | B-4: interaction only through typed references; deterministic-in-intent, zero-or-one (INV-8-18/8-20); resolved through the Registry Seam at use (M6-7) | B-4; DP-6-1-c; DP-6-4-a/b; :8:1 D-2 R-C6 |
| **IP-3** | **Read-only provenance visibility**: a consuming context reads the artefact's PR-1..PR-6 carriage for evaluability at its own use point | Provenance crosses as carriage only, read-only; carried ≠ trusted; favourable provenance never writes a trust outcome | DP-6-3-a/b/d; ADR-0157 D-5/D-6; D-4 of this work unit |
| **IP-4** | **Trust evaluation on the consuming side**: the consuming context evaluates its own use of the artefact through its own Layer-B gate at its own use point, from its local D-3 inputs | Layer B is local and sovereign; the artefact is the evaluated subject, never the evaluator; zero trust state crosses (INV-8-26..8-29) | DP-6-2-a..d; ADR-0157 D-3; D-3 of this work unit |
| **IP-5** | **Replay-path coexistence**: a replay run re-produces the artefact with no Engram-side effect of any kind; replay evidence, if persisted, enters through admission itself | INV-8-25: replay produces no governance effect and never converts a replayed artefact into an Engram; replay is an Understanding concern only (R-4) | DP-6-1-d; DP-6-5 B-3 row; :8:5 D-7 §6 |
| **IP-6** | **Precedence linkage in the historical chain**: the artefact participates as the upstream record of the ratified sequence (Understanding Event → output layer → artefact → [optional] Engram Construction → …), with no lifecycle coupling beyond the consumption event | The sequence is consumed verbatim (AD-4); the hand-off is a consumption event, not a lifecycle transition | :8:0 D-6 §3 L96–99; D-1 §4 |

**Permitted-class closure property:** every permitted interaction
consumes the artefact read-only and confers nothing — no permitted
interaction writes to the artefact, elevates it, converts it, or carries
authority or trust in either direction. The permitted set therefore
preserves B-1..B-5 **by construction**.

## 5. Prohibited interaction classes (formally defined)

| ID | Interaction | Prohibiting rule | Failure realisation |
|---|---|---|---|
| **IX-1** | The artefact **performs, invokes, extends or pre-stages** Engram Construction; any field, structure or machinery on the record that stages Engram Candidates | **B-1**; BP-2; BP-3; AD-3; INV-8-15 | Typed structural invariant failure (INV-8-15); the record is inadmissible; any proposal routes under D-CON-1 CR-3 |
| **IX-2** | The artefact **exercises governance authority** — satisfies, replaces or alters a governance decision, including any Engram governance decision; the artefact treated as a Governance Record or a governance input to Engram governance | **B-3**; BP-4; AD-2; Boundary Clause (SP-7); INV-8-16 | Typed invariant failure (INV-8-16); authority-granting semantics barred (C-4) |
| **IX-3** | The artefact **confers authority by being consumed** — Engram Construction treating artefact presence, content or provenance as authorising its outcome | **B-2**; designation ≠ grant (`register.yaml` L420–425, L457–460) | No authority flow exists on any permitted path (D-2 §4); an attempt is a governance-authority attempt → IX-2 class + CR-3 escalation (B-5) |
| **IX-4** | **Trust carriage across the boundary**: a trust verdict, grant, interpretation or acceptance decision travelling with the artefact, in its provenance, or into any Engram-side record via the crossing | INV-8-28; INV-8-8; ADR-0157 D-5 MUST-NOT-travel; DP-6-2-d | Typed invariant failure; FF-10-classified where it manifests as a refusal surface (D-6) |
| **IX-5** | **Untyped or non-deterministic linkage**: embedded copy of any referenced record, persisted locator (L3), persisted discovery expression (wildcard/filter/expansion form) | **B-4**; INV-8-18/8-19/8-20; ADR-0152 D-C/D-I | Typed structural invariant failures; never resolve (D-5) |
| **IX-6** | **Resolution-side widening**: cached resolution state, persisted seam outcome, or any second resolution pathway attached to the crossing | INV-8-20; `seam.go` L139–143 (outcomes are "conditions, never records"); DP-6-4-a/c | Typed failure; FF-4-only resolution at Revision 14; no fallback (`register.yaml` L465–468) |
| **IX-7** | **Replay-side conversion**: replay converting a replayed artefact into an Engram, producing Engram Candidates, or yielding any governance effect | INV-8-25; R-4; DP-6-1-d | Typed behavioural invariant failure (:8:5 D-5 §4 RT-4 posture); the divergent run produces no valid evidence |
| **IX-8** | **Lifecycle transmutation**: treating consumption as an artefact lifecycle transition — the artefact "becoming" an Engram Candidate, acquiring Engram-side maturity/evolution/dormancy state, or mutating upon consumption | AD-3; INV-8-17; :8:0 D-6 §3 (consumption event, not lifecycle transition); CR-5 | Typed invariant failures (INV-8-5/8-6/8-7/8-17); the artefact is immutable under consumption |

**Prohibited-class closure property:** every prohibited interaction
requires a capability the class demonstrably lacks (no construction
field, no governance surface, no trust carriage, no mutable lifecycle,
no locator channel) — so each fails **structurally or by typed
invariant**, never silently.

## 6. Neutral interaction classes (identified)

| ID | Adjacency | Why neutral |
|---|---|---|
| **IN-1** | Namespace coexistence: the artefact class and Engram-side classes both live within the ECOS-governed namespace family | Shared namespace family implies no relationship; namespace participation is by reference, never a linkage (ADR-0152 D-G; :8:1 D-3 PR-2 row) |
| **IN-2** | Engram outcome independence: zero-to-many Engrams may follow an Event; the Engram outcome taxonomy is out of the artefact's and replay's scope | No property of the artefact depends on, records or predicts Engram outcomes (ACA-09 D-2; R-4; INV-8-15) |
| **IN-3** | Historical doctrine adjacency: ACA-09, IA-05 and engram-model doctrine are consumed as background for boundary characterisation | Consumption of doctrine is not an interaction between record classes; no machinery or linkage is created |
| **IN-4** | Non-selection adjacency: Engram Construction may consider the artefact among inputs without selecting it | Non-selection changes nothing on the artefact (no chain append, no state change); candidacy is not an artefact property (R-C6 zero-authority) |
| **IN-5** | Replay adjacency: replay evidence records may exist in the same estate as (future) Engram-side records | Distinct record classes with distinct chains; no shared identity, no shared chain, no conversion path (INV-8-25; :8:5 D-7 §6) |

## 7. Interaction matrix (ratified sequence × classification)

| Sequence position | Interaction with the artefact | Classification |
|---|---|---|
| Understanding Event → Results/Candidates/Signals → Artefact | Upstream production; no Engram-side contact | Neutral (IN-2) until a downstream interaction arises |
| Artefact → Engram Construction (optional) | Input consumption via the artefact's own machinery-free read surface | **Permitted** (IP-1, IP-3, IP-4, IP-6) |
| Engram Construction → Engram Candidate | Downstream of the artefact; artefact holds no constructive linkage | Permitted as coexistence (IP-2 inbound typed reference); **prohibited** if staged on the artefact (IX-1) |
| Engram Candidate → Governance → Engram | Governance the sole elevating authority (BP-4) | Permitted coexistence (IP-2); **prohibited** as artefact authority exercise (IX-2/IX-3) |
| Any position, replay path | Re-execution of Understanding production only | Permitted with zero Engram-side effect (IP-5); **prohibited** on conversion (IX-7) |

## 8. The consumption event, unpacked (B-2)

The load-bearing permitted interaction is IP-1. Consumed determination:

1. **Direction**: Engram Construction reads the artefact; the artefact
   does nothing (:8:0 D-6 §2 — the artefact is "an input candidate,
   never the constructor").
2. **Immutability**: consumption mutates nothing on the artefact — no
   chain append, no identity event, no state change (INV-8-5/8-6/8-7;
   :8:0 D-6 §3).
3. **Authority**: the artefact confers no authority on the construction
   outcome and is not a governance input to Engram governance (B-2/B-3;
   R-C6 zero authority in either direction).
4. **Evaluation**: the consuming context evaluates its own use at its
   own use point (IP-4; D-3).
5. **Failure**: any attempt to make the consumption authoritative,
   mutative or constructive is a violation condition (IX-1/IX-2/IX-8)
   escalating under B-5 (D-6).

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-2 Permitted interaction classes are formally defined | **PASS** | §3 (definitions), §4 (IP-1..IP-6 with traces and closure property) |
| AC-8-6-3 Prohibited interaction classes are formally defined | **PASS** | §5 (IX-1..IX-8 with prohibiting rules and failure realisations and closure property) |
| S-2 Understanding–Engram interaction model established | **PASS** | §3–§8 (taxonomy, both classes, neutral classes, matrix, consumption-event determination) |
| C-2 DP-6-1 consumed without reinterpretation | **PASS** | §2, §4–§5 — conditions a..d mapped verbatim (INV-8-15/8-16/8-18/8-20/8-25) |
| C-4 / C-5 | **PASS** | No authority-granting semantics (IX-2/IX-3 barred); no Engram capability created (all Engram-side realisation remains reserved; interactions characterised only) |

*End of D-2.*
