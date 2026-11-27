# ECOS-F:8:2 — D-1 Discovery Candidate-Set Consumption Specification

> Work unit: **ECOS-F:8:2** — Discovery Candidate-Set Consumption.
> Commission: **AUTHORITY-ECOS-F-8-2-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-2-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE). Tranche: ECOS-F:8 — Understanding Services on the Certified
> Registry Architecture. Date: 2026-11-27.
>
> **CONSUMPTION/SPECIFICATION RECORD — IMPLEMENTS NO CODE.** This
> deliverable creates no discovery runtime and no discovery grammar,
> adopts no visibility policy, creates no ranking, no candidate
> materialisation and no retrieval optimisation, and amends no doctrine.
> It realises the approved consumption posture only.

---

## 1. Objective and governing law (consumed unchanged)

The commission §2 objective is realised verbatim:

> Realise: Discovery Candidate Set → Understanding Event consumption
> behaviour. Candidate sets shall remain candidate sets. No discovery
> output shall acquire: authority, trust, interpretation, governance
> standing, admission standing.

Governing doctrine, consumed with zero reinterpretation:

- **ADR-0156 D-1** (`docs/adr/ADR-0156-registry-discovery-model.md`
  L212–231): "Discovery produces: candidate sets. Discovery never
  produces: interpretations, value copies, resolution outcomes."
- **ADR-0156 D-3** candidate discipline (L282–289): "verbatim reference
  carriage (no identity minting, no resolution); … never selects,
  resolves or admits; no trust or governance evaluation."
- **:8:0 D-5 §2.2** candidate-set consumption posture (L75–88): consumed
  as candidate sets only; consumption never promotes; discovery
  expressions never persisted as references; monotonic narrowing
  preserved; Realised-Empty first-class.
- **Consumer class baseline:** :8:1 D-1 (record class), D-2 (typed
  references R-C1..R-C6), D-4 (admission contract), D-6 (invariants
  I-A..I-F) — consumed unchanged; this specification adds no class
  semantics.

## 2. Consumption boundary (what may enter an Understanding Event)

| Input | Admissible as | Never as |
|---|---|---|
| Discovery candidate set | Execution-scoped candidate-set input to the Understanding Event (path P-1) | Interpretation, authority signal, trust signal, governance standing, admitted record, resolved outcome |
| Candidate reference | Verbatim reference input (carriage unchanged; ADR-0156 D-3) | Identity-minted form, resolved outcome, embedded copy, locator |
| Filter Trail provenance of the candidate set | Replay-pinned provenance input, carried into PR-3/PR-4 (R-2; :8:1 D-2 R-C5) | Trust content; trust verdict (ADR-0157 D-5 L339–343: MUST NOT travel as provenance) |
| Realised-Empty candidate set | Valid empty input state, first-class (ADR-0156 D-3 L286–287) | Synthesised content; suppressed failure; default-to-success condition |
| Discovery expression (L4) | Execution-scoped use inside the Event only; **nothing persisted** (INV-8-19; ADR-0152 D-I) | Persisted field, persisted reference, stored expression of any form |

## 3. Realised consumption paths (P-1..P-6)

The realised posture "Discovery Candidate Set → Understanding Event"
comprises six paths. On every path the discovery output remains a
candidate set / typed reference and acquires nothing (AC-8-2-1).

| Path | Behaviour | Output remains | Prohibitions enforced |
|---|---|---|---|
| **P-1 Acquisition** | The Event receives a certified candidate set as an execution-scoped input | Candidate set | CS-1, CS-5; ADR-0156 D-1 |
| **P-2 Pinning** | The consumed candidate set and its Filter Trail provenance are pinned as replay inputs (provenance carriage or canonical digests) | Pinned candidate-set provenance (evidence, not trust) | CS-6; INV-8-21; ADR-0157 D-5/D-6 |
| **P-3 Derivation** | Understanding production derives understanding *of* candidate-referenced records; actually-derived sources are recorded as typed L2 references (R-C1) | Typed L2 references to derived sources — never candidate promotion | CS-2, CS-7; INV-8-18/8-19/8-20 |
| **P-4 Admission linkage** | The produced artefact enters exclusively via Construct → Ingest → Validate → Arbitrate → Coerce; candidates consumed in production are not thereby admitted | Admitted record (through admission only) | CS-3; INV-8-11; ADR-0154 D-2 |
| **P-5 Use-time resolution** | All reference resolution occurs exclusively through the Registry Seam, at use | Resolution outcome (seam verdict; conditions, never records) | CS-10; M6-7; ADR-0156 D-1 (discovery never resolves) |
| **P-6 Replay** | Deterministic replay re-consumes the pinned candidate set; outcomes byte-identical (INV-8-22) | Same candidate set; no reinterpretation | CS-6, CS-8; INV-8-21/8-22/8-23 |

## 4. Consumption rules (CS-1..CS-10)

| ID | Rule | Trace |
|---|---|---|
| **CS-1** | Consumption input is a candidate set as produced under ADR-0156 D-3 — never an interpretation, value copy or resolution outcome | ADR-0156 D-1 (L220–222); :8:0 D-5 §2.2 |
| **CS-2** | Candidate references are consumed verbatim: no identity minting, no resolution during consumption, no embedded copy | ADR-0156 D-3 (L282–284); INV-8-18 |
| **CS-3** | Consumption never promotes a candidate to a record; promotion occurs only through admission | :8:0 D-5 §2.2 (L78–79); M6-6; INV-8-11 |
| **CS-4** | Understanding never widens a candidate set beyond its discovery posture; monotonic narrowing preserved end to end | :8:0 D-5 §2.2 (L86–88); ADR-0156 D-2/D-6 (XB-4, L358) |
| **CS-5** | Candidate presence, absence or ordering is never interpreted as a governance, trust, authority or admission signal | Understanding Boundary Clause (SP-7); INV-8-16; ADR-0157 D-6 (L374–376) |
| **CS-6** | The consumed candidate set and its Filter Trail provenance are pinned inputs of the Event (PR-3/PR-4 carriage or canonical digests); no unpinned ambient discovery state exists | R-2; :8:1 D-2 R-C5; INV-8-21 |
| **CS-7** | Nothing wildcard/filter/expansion-form is persisted in any field or reference; sources are recorded only as typed L2 references for records actually derived | INV-8-19/8-20; ADR-0152 D-I; :8:1 D-2 §1 |
| **CS-8** | Realised-Empty is first-class and valid; it is never synthesised, never substituted, never treated as failure suppression. Understanding production over zero derived sources yields zero source references → inadmissible (nothing describes nothing) | ADR-0156 D-3 (L286–287); :8:1 D-2 R-C1 cardinality; admission typed failure |
| **CS-9** | Partial, truncated or ambiguous candidate-set carriage fails typed and closed; nothing is silently interpreted | ADR-0156 D-7 (L372–375: "no silently truncated exchange responses"); ownership per FR-CAN-1 (Discovery → Resolution → Trust → Compatibility) |
| **CS-10** | Discovery never resolves; candidate references resolve only at use, exclusively through the Registry Seam (exact designations only) | M6-7; ADR-0156 D-1; ADR-0153 RG-1 exactness per seam declaration |

## 5. Fail-closed posture (C-4)

- Every ambiguous or non-conforming consumption condition defaults
  **closed** (CS-9): a gap flags, never passes; nothing defaults to
  success.
- Realised-Empty ≠ success (CS-8): an empty candidate set never produces
  an admissible artefact by default; zero source references fail
  admission typed.
- Denials persist nothing (INV-8-13); consumption-side refusals persist
  nothing on the artefact.
- No bypass of the named admission pipeline exists (INV-8-11); no
  consumption path substitutes for validation.

## 6. Semantic-only posture

No serialisation, envelope or transport format is adopted or recommended
by this specification (ADR-0157 D-11, L515–534: "explicit and permanent
for this ADR"). The specification is requirement-form only. The
serialisation-format question remains routed as **RC-3** (:8:1 routed-
concerns register) — no action in ECOS-F:8.

## 7. Restriction conformance (commission §4)

| Restriction | Conformance evidence |
|---|---|
| No discovery grammar | No expression grammar adopted or authored (CS-7; ADR-0156 D-5 L334–337) |
| No discovery runtime | No runtime specified or constructed; candidate production consumed as certified (D-2 classification report) |
| No visibility policy | No visibility/discoverability surface touched (D-2 §4) |
| No discovery ranking | No ordering, scoring or preference semantics introduced; frozen ordering consumed as replay input only (CS-6) |
| No candidate materialisation | No materialisation path; references remain references (CS-2; INV-8-18) |
| No retrieval optimisation | No retrieval behaviour specified |
| Nothing against AC-08-2 / ADR-C11 | Zero contact (D-2 §4; execution record §6) |

## 8. Success conditions addressed (commission §5)

- *Candidate sets consumed only as candidate sets* — §3 path table
  (P-1..P-6) + §4 rules CS-1..CS-10.
- *ADR-0156 prohibitions preserved* — verified in D-4.
- *M6-6 evidence established* — assembled in D-5.
- *No discovery semantics altered* — no new semantics, states, failure
  classes or surface classes introduced anywhere in this specification.

*End of D-1.*
