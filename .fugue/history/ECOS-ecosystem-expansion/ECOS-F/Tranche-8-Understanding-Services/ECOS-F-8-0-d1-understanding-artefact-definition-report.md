# ECOS-F:8:0 — D-1 Understanding Artefact Definition Report

> Work unit: **ECOS-F:8:0** — Understanding Artefact Definition and Boundary
> Realisation Review. Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> (verbatim at this directory: `ECOS-F-8-0-commission-authority-act.md`).
> Date: 2026-11-27.
>
> **ANALYSIS RECORD — DEFINITION AND CLASSIFICATION ONLY.** This report
> defines the Understanding Artefact class boundary and governing
> behaviour. It implements nothing, creates no production artefact,
> amends no doctrine, and opens no successor work unit. Schema and field
> structure remain work-unit concerns per DI-C
> (AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01 §6).

---

## 1. Commission question answered

**Q1 — Artefact Identity.** What constitutes an Understanding Artefact?
This report produces the artefact definition, purpose, ownership model
and lifecycle posture, satisfying DI-C, the Understanding Boundary
Clause and M6-1..M6-10 (charter approval §5–§7).

## 2. Definition

**The Understanding Artefact is the durable, descriptive output record of
an Understanding Event** — the persisted realisation of the output layer
that ACA-09 D-1 fixes as:

```text
Understanding Results
Understanding Candidates
Understanding Signals
```

(ACA-09 D-1, `ECOS-F/ECOS-F-ACA-09-adr-reconciliation-understanding-output-
doctrine-artefact-authority-determination.md` L116–158.)

One artefact class is authorised for ECOS-F:8 (DI-C: exactly one). The
class records what an Understanding Event derived — its interpretations,
significances, explanations, prioritisations and candidates — as
descriptive content traceable to its sources.

### 2.1 What the class is not

| Excluded from the class | Binding basis |
|---|---|
| The Understanding Event itself | The Event is "an execution artefact rather than a Registry Artefact" (understanding-model.md L1020); the Event remains execution-scoped |
| An Engram, Engram Candidate, or Engram Construction output | "Understanding does not directly produce Engrams" (ACA-09 D-1 L112–114); "Engram construction is distinct from Understanding synthesis" (IA-05 §13.4, implementation-architecture/IA-05-understanding-and-evaluation-contract.md L737–739, L966) |
| A governance record, determination, or approval instrument | Understanding Boundary Clause (charter approval §7); an artefact shall not grant authority, replace determinations, alter governance state |
| A trust record or trust verdict carrier | ADR-0157 D-5: trust verdicts/grants/interpretations/acceptance decisions MUST NOT travel as provenance; M6-8 Layer-B consumption only |
| A discovery expression, persisted discovery reference, or candidate-set interpretation | ADR-0156 D-1 (discovery = candidate sets, never interpretations/copies/resolutions); ADR-0152 D-I (discovery expressions never persisted as references); M6-6 |

### 2.2 Anchor definitions satisfied (DI-C)

| DI-C property | How the class satisfies it |
|---|---|
| Deterministic | Production of the artefact is deterministic and provider-independent (M6-2); determinism is a property of the producing Event (understanding-model.md L721–723), inherited by the artefact; replay produces the same artefact (M6-10) |
| Provenance-carried | Every artefact carries PR-1..PR-6 provenance as the carriage floor (ADR-0157 D-4 L287–316); chains extend only (D-CON-1 CR-5); M6-4 |
| Grant-free | Zero grant paths: describing/characterising/organising/synthesising never satisfies a governance decision (Boundary Clause, charter approval §7); doctrines Schema ≠ Governance, Engines Propose / Governance Decides, Discovery Never Grants, Query Never Grants, Assessment Never Grants all bind |
| Admission-governed | Enters the system exclusively through the named admission pipeline as mapped by ECOS-CON-ADM-01 (Construct → Ingest → Validate → Arbitrate → Coerce); every admission delta classified through CR-9 (M6-5) |
| Seam-resolved | Resolution of the artefact occurs exclusively through the Registry Seam (M6-7); no alternative resolution mechanism |
| Certification-traceable | Certification extends CP4-C1..CP4-C8 with an Understanding Capability Extension component (DI-A); every class property traces to a certification claim |

## 3. Purpose

The artefact exists to make Understanding durable, addressable,
provenance-carrying and replayable **as description**:

- **describe** knowledge and its sources;
- **characterise** knowledge within authorised boundaries;
- **organise** knowledge into interpretable structure;
- **synthesise** knowledge into derived understanding.

(Charter approval §7 Understanding Boundary Clause — "may" list, verbatim
scope of purpose.)

It does not exist to: decide, govern, authorise, grant, determine
admission, determine trust, determine identity, or determine resolution
(Boundary Clause "shall not" list; any ambiguity routes under D-CON-1
CR-3).

## 4. Ownership model

- **Ownership is by reference, never by grant.** The artefact records
  understanding *of* sources; it never becomes the source. Sources
  remain authoritative: "The authoritative source remains Lattice
  Knowledge rather than the Engram itself" (engram-model.md L203–209) —
  the same reference-not-copy principle binds the Understanding Artefact
  (see D-2 concept 18). The artefact must remain traceable to source
  knowledge or source understanding artefacts
  (engram-model.md L215–233 security principle, adapted to the artefact).
- **Asserting authority is never acquired.** The artefact does not assert
  knowledge; assertions, relationships and their canonical authority
  remain owned by their existing subsystems and governance
  (governance-model.md L64–74: Understanding owns Understanding,
  Governance owns Trust).
- **Identity ownership** follows ADR-0151 D-2: ownership is expressed by
  reference only. Namespace selection for the class is an **authority
  decision item** (ADR-0152 D-G: namespace delegation is an authority
  act) — routed in D-9/A2 and the execution record.
- **Record-class status.** Establishing the class as a canonical record
  requires an authority determination granting record-class status, on
  the ACA-09 D-3..D-6 pattern (ACA-09 L314–324 grants Evolution/
  Maturity/Dissonance classes; execution record L103–129 records the
  grant instrument and the flagged instrument-form question). D-9/A4
  recommends this posture; no grant is made here.

## 5. Lifecycle posture

```text
Production (Understanding Event execution — execution-scoped)
   ↓  deterministic, provider-independent (M6-2)
Admission (Construct → Ingest → Validate → Arbitrate → Coerce)
   ↓  fail-closed; typed failures at earliest layer; denials persist nothing
Durable descriptive record (identity per ADR-0151; provenance PR-1..PR-6)
   ↓
Use (read/consumption; resolution via Registry Seam; trust evaluated at use — Layer B, never cached)
   ↓  chains extend only (CR-5); version change = new identity (ADR-0151 D-3)
Optional: consumed by Engram Construction (a separate, governance-gated
stage — the artefact is an input candidate to construction, never the
construction itself) — see D-6
```

Lifecycle rules:

- **L-1 No self-promotion.** The artefact is never promoted by
  Understanding; persistence happens only through admission
  (understanding-model.md L986–988 "Understanding may propose. Owning
  systems decide", mapped through ECOS-CON-ADM-01 §3/§5).
- **L-2 Monotonic provenance.** Provenance is preserved-and-extended,
  never replaced (ADR-0157 D-6; D-CON-1 CR-5).
- **L-3 Version = identity event.** A new version of the artefact is a
  new identity; the old version persists and is never rewritten
  (ADR-0151 D-3); lineage (`supersedes`/`derived_from`) declared on
  identity-constituting events, loud typed failure at use, no proactive
  reference repair (ADR-0151 D-4).
- **L-4 No evolution/maturity semantics of its own.** Evolution, Maturity
  and Dissonance lifecycle ownership remains IA-08 (ACA-09 D-4/D-5
  L366–373, L393–400). The Understanding Artefact carries no lifecycle
  machinery beyond L-1..L-3.
- **L-5 Retirement is not an identity event** (ADR-0151 D-6); retirement
  never destroys provenance or lineage.

## 6. Satisfaction of M6-1..M6-10 (traceability)

| Milestone | Satisfaction by this definition |
|---|---|
| M6-1 class exists as executable capability | §2 defines the class; executable realisation is successor work-unit scope (:8:1) |
| M6-2 deterministic production | §2.2 Deterministic; D-7 replay review |
| M6-3 no understanding path grants authority | §2.2 Grant-free; §3 Boundary Clause |
| M6-4 PR-1..PR-6 + monotonicity | §2.2 Provenance-carried; §5 L-2 |
| M6-5 mapped admission + CR-9 deltas | §2.2 Admission-governed; §5 admission stage; D-5 |
| M6-6 discovery candidate sets only | §2.1 exclusions (discovery row); D-5 §4 |
| M6-7 Registry Seam resolution | §2.2 Seam-resolved |
| M6-8 Layer-B trust only | §2.1 trust row; D-5 §5 |
| M6-9 provider equivalence preserved | Class adds no provider semantics; three-provider equivalence untouched (ECOS-CON-ADM-01 §2A) |
| M6-10 replay + Engram Boundaries | §5 lifecycle; D-6; D-7 |

## 7. Historical-model continuity

This definition is the preservation-first adaptation of the original
Shared Understanding design (commission §2: PRIMARY DESIGN INPUTS):
the durable record of Understanding output is the historical concept,
re-scoped to the certified Registry Architecture. The full
concept-by-concept classification is D-2; the class-level continuity
claim is: **the historical "Understanding produces Results/Candidates/
Signals" model (ACA-09 D-1) is preserved unchanged as the class anchor;
every registry-architecture contact identified in the historical estate
is adapted per D-2/D-3 without redesign of either side.**

## 8. Non-objectives honoured

No implementation; no production artefact; no discovery runtime/grammar;
no federation runtime; no provider onboarding; no admission/trust/
provenance semantic change; no corpus/ADR/D-CON amendment; no
RE-EVALUATE machinery; no opening of ECOS-F:8:1 or any successor work
package (commission §6).

*End of D-1.*
