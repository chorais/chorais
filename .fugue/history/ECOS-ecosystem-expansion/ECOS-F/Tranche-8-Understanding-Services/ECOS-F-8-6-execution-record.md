# ECOS-F:8:6 — Execution Record

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL EXECUTION RECORD — SPECIFICATION ONLY.** This record
> attests the execution of work unit ECOS-F:8:6. The work unit created
> no Engram capability, no Engram persistence and no Engram governance
> mechanism; it did not redefine Understanding, replay, trust, provenance
> or Registry Seam behaviour; it introduced no authority-granting
> semantics; it amended no ADR, no D-CON register and no B-1..B-5 rule;
> it touched no code file. DP-6-1..DP-6-5 are consumed exactly as adopted
> (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8) — cited, never reinterpreted.
> Replay concerns are settled by AUTHORITY-ECOS-F-8-5-REVIEW-01 and
> consumed, never governed (commission §10). Semantic-only specification:
> no serialisation format is adopted (ADR-0157 D-11; routed concern
> RC-3, :8:1 D-8). Behavioural certification finality remains with
> ECOS-F:8:8, ECOS-F:8:V-01 and authority acceptance.

---

## 1. Commission consumed

The commission was consumed in full, verbatim:

| Section | Content | Locator |
|---|---|---|
| §4 | Governing boundary principles BP-1..BP-5 (fixed authority doctrine) | L76–100 |
| §5 | Questions Q1..Q6 | L102–176 |
| §6 | Required deliverables D-1..D-9 | L178–231 |
| §7 | Explicit restrictions (12) | L232–247 |
| §8 | Formal acceptance criteria C-1..C-6, AC-8-6-1..AC-8-6-10; acceptance gate PASS 10/10 | L248–322 (gate L315–322) |
| §9 | Success conditions S-1..S-10 | L324–363 |
| §10 | Relationship to ECOS-F:8:5 (consume replay, never govern) | L365–380 |
| §11 | Successor direction (:8:8 then :8:V-01; no successor opened) | L382–408 |

## 2. Inputs consumed

| Input | Role | Disposition |
|---|---|---|
| `ECOS-F-8-6-commission-authority-act.md` | The commission (BP-1..BP-5, Q1..Q6, D-1..D-9, §7, §8, §9, §10) | Governing — consumed verbatim |
| `ECOS-F-8-artefact-approval-determination-authority-act.md` | AD-2 class definition; AD-3 definitive exclusions; AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-9 instrument determination; Understanding Boundary Clause | Consumed unchanged; B-1..B-5 not amended |
| `ECOS-F-8-0-d6-engram-boundary-review.md` | Ratified boundary sequence and B-1..B-5 rules | Consumed unchanged |
| `ECOS-F-8-0-d8-understanding-artefact-specification-proposal.md` | Approved artefact lifecycle | Consumed unchanged |
| `ECOS-F-8-1-d3-provenance-carriage-specification.md`; `ECOS-F-8-1-d6-invariant-catalogue.md` | PR-1..PR-6, CR-5, FF-9; INV-8-1..INV-8-29 (I-D/I-E/I-F) | Consumed unchanged |
| `ECOS-F-8-1-d2-typed-reference-model.md` (R-C6); `ECOS-F-8-1-d5-registry-seam-resolution-specification.md`; `ECOS-F-8-1-d7-certification-mapping-matrix.md` | Typed-reference zero-authority doctrine; seam resolution; M6/CP4/E-group mappings | Consumed unchanged |
| `ECOS-F-8-7-d6-successor-dependency-matrix.md` | DP-6-1..DP-6-5, adopted as governing by AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8 | **Binding constraints — consumed without reinterpretation** |
| `ECOS-F-8-7-d1/d2/d4/d5` seam, trust, failure-model and evidence deliverables | Accepted integration estate (FF-4-only resolution; stateless Layer-B; CA-1..CA-6; five-layer failure model under ADR-0157 D-8 + ADR-0152 D-H precedence) | Consumed unchanged |
| `ECOS-F-8-5-d1/d5/d6` replay deliverables; `ECOS-F-8-5-d7` M6-10 evidence model | Accepted replay baselines (FM-1..FM-5; E-1..E-5 replay half) | Consumed, never governed (commission §10) |
| `ECOS-F-8-5-d9-authority-recommendation-package.md`; `ECOS-F-8-7-execution-record.md` | Structure/rigour precedent | Consumed as style precedent |
| `/Users/calum.shaw-mackay/dev/lattice/contracts/register.yaml`; `/Users/calum.shaw-mackay/dev/lattice/internal/registryseam/seam.go` | Certified read-only evidence (Revision 14) | Read-only citation; estate untouched |

## 3. Deliverables produced

All ten files written to this directory; no other file created or
modified:

| File | Deliverable |
|---|---|
| `ECOS-F-8-6-d1-engram-boundary-specification.md` | D-1 Engram Boundary Specification (Q1 basis; AC-8-6-1) |
| `ECOS-F-8-6-d2-understanding-engram-interaction-model.md` | D-2 Interaction Model — permitted IP-1..IP-6, prohibited IX-1..IX-8, neutral IN-1..IN-5 (AC-8-6-2/3) |
| `ECOS-F-8-6-d3-trust-interaction-review.md` | D-3 Trust Interaction Review (AC-8-6-4) |
| `ECOS-F-8-6-d4-provenance-interaction-review.md` | D-4 Provenance Interaction Review (AC-8-6-5) |
| `ECOS-F-8-6-d5-registry-reference-interaction-review.md` | D-5 Registry Reference Interaction Review (AC-8-6-6) |
| `ECOS-F-8-6-d6-boundary-violation-catalogue.md` | D-6 Boundary Violation Catalogue — BV-1..BV-12, escalation EC-1..EC-4, CR-3 conditions CC-1..CC-4 (AC-8-6-7) |
| `ECOS-F-8-6-d7-b1-b5-evidence-model.md` | D-7 B-1..B-5 Evidence Model — EB-1..EB-8 union model; M6-10 Engram half (AC-8-6-8) |
| `ECOS-F-8-6-d8-certification-mapping-package.md` | D-8 Certification Mapping Package (AC-8-6-9) |
| `ECOS-F-8-6-d9-authority-recommendation-package.md` | D-9 Authority Recommendation Package (S-9/S-10) |
| `ECOS-F-8-6-execution-record.md` | This record |

## 4. Evidence verification method

- All lattice citations were made only after reading and verifying the
  cited lines against the read-only certified estate at commit
  `68f3ae61f70977a72ae80aa5e1a515fb2a293db3` (Revision 14): `seam.go`
  L54–57, L73–84, L89–106, L108–113, L139–143, L186–193;
  `register.yaml` L420–425, L441–451, L452–468 (D-5 §6 records the
  verification table). Where a line number was not verified, the file
  was cited without one.
- All governing-document citations (commission, AD-act, :8:0–:8:7
  deliverables) were made against files read in this work unit.
- The lattice estate was verified clean (no dirty files) at the
  certified commit before and after execution; it is read-only
  certified and was not modified.

## 5. Routed concerns

| Concern | Status | Route |
|---|---|---|
| **RC-8-6-1** (new) — boundary-claim labelling divergence between DP-6-5's rows and the AD-4 ratified B-1..B-5 rule text; both consumed verbatim, evidence model covers the union (D-7 §3), which labelling governs future citations is a constitutional question | Open — **routed** | **D-CON-1 CR-3** (BP-5/B-5); disposition recommended before/during :8:8 (D-9 §5 R-5) |
| RC-2..RC-6 | Standing — not proceeded against | :8:1 D-8 register |
| RC-1 | CLOSED (Revision 14 governing baseline) | — |
| RC-3 (serialisation format) | Standing — all deliverables semantic-only | :8:1 D-8 register |

No other constitutional ambiguity, doctrinal gap or scope question was
encountered that D-1..D-8 could not resolve by consumed law. The AN-2
bar (AC-08-2/ADR-C11 territory) was respected throughout (C-6).

## 6. §7 restriction conformance

| Restriction | Conformance |
|---|---|
| Create Engram capability | **Not done** — specification-only; no construction/staging machinery defined (D-1/D-2; non-claims §10) |
| Create Engram persistence | **Not done** — no Engram-side record class, chain or store defined |
| Create Engram governance mechanisms | **Not done** — governance consumed as the sole elevating authority; evidence is conditions, never governance acts (D-7 §5 item 6) |
| Redefine Understanding | **Not done** — Understanding consumed as accepted (:8:1–:8:4) |
| Redefine replay | **Not done** — replay consumed, never governed (commission §10) |
| Redefine trust | **Not done** — Layer-B doctrine consumed unchanged (D-3) |
| Redefine provenance | **Not done** — CR-5/PR-floor consumed unchanged (D-4) |
| Redefine Registry Seam behaviour | **Not done** — seam contract consumed at Revision 14 (D-5) |
| Introduce authority-granting semantics | **Not done** — designation ≠ grant throughout (C-4) |
| Amend ADRs | **Not done** — ADR-0157/0152/0153 consumed by reference |
| Amend D-CON | **Not done** — CR-3 used only as a routing destination |
| Amend B-1..B-5 | **Not done** — applied as ratified; divergence routed, not resolved (RC-8-6-1) |

## 7. Acceptance-criteria self-assessment (AC-8-6-1..AC-8-6-10)

| Criterion | Result | Evidence |
|---|---|---|
| AC-8-6-1 The Understanding–Engram boundary is formally characterised | **PASS** | D-1 §3–§5 (boundary locus, sequence, consumption-event semantics) |
| AC-8-6-2 Permitted interaction classes are formally defined | **PASS** | D-2 §4 (IP-1..IP-6, each preserving B-1..B-5) |
| AC-8-6-3 Prohibited interaction classes are formally defined | **PASS** | D-2 §5 (IX-1..IX-8) + D-6 §3 (BV-1..BV-12 realisations) |
| AC-8-6-4 Boundary-preserving trust interaction is demonstrated | **PASS** (specification grade; behavioural witnesses are :8:8/:8:V-01 obligations) | D-3 §3–§6 |
| AC-8-6-5 Boundary-preserving provenance interaction is demonstrated | **PASS** (same grade discipline) | D-4 §3–§6 |
| AC-8-6-6 Boundary-preserving registry-reference interaction is demonstrated | **PASS** (same grade discipline) | D-5 §3–§7 |
| AC-8-6-7 Boundary-violation catalogue is complete | **PASS** | D-6 §3 (BV-1..BV-12 + closure claim), §5–§6 |
| AC-8-6-8 B-1 through B-5 evidence model is complete | **PASS** | D-7 §4 (EB-1..EB-8, jointly sufficient under either labelling) |
| AC-8-6-9 Certification mapping package is complete | **PASS** | D-8 §3–§7 |
| AC-8-6-10 No accepted ECOS-F:8 baseline is weakened | **PASS** | All deliverables consume by reference; §6 conformance table; D-8 §5 floor unchanged |

**Gate result: PASS 10/10**, with all common criteria satisfied (§8
below) — the acceptance gate condition (commission §8 L315–322) is met
at specification grade, subject to authority review.

## 8. Common criteria (C-1..C-6)

| Criterion | Result | Evidence |
|---|---|---|
| C-1 All accepted ECOS-F:8 baselines remain valid | **PASS** | §6; D-8 §2/§5; nothing amended or reclassified |
| C-2 DP-6-1..DP-6-5 consumed without reinterpretation | **PASS** | D-1 §2, D-2 §2, D-3 §2, D-4 §2, D-5 §2, D-7 §2–§3 — verbatim consumption; divergence routed, not reinterpreted |
| C-3 Boundary doctrine remains unchanged | **PASS** | B-1..B-5/AD-4 applied as ratified; D-6 §2 |
| C-4 No authority-granting semantics introduced | **PASS** | D-5 RF-B1/RF-X6; D-7 §5 item 6; §6 above |
| C-5 No new Engram capability introduced | **PASS** | §6 above; D-9 §4 non-claims |
| C-6 No prohibited scope entered | **PASS** | AN-2 bar respected; no discovery grammar/runtime, provider onboarding, or RE-EVALUATE machinery anywhere in D-1..D-9 |

## 9. Success conditions (S-1..S-10)

| Condition | Result | Evidence |
|---|---|---|
| S-1 Engram Boundary formally characterised | **PASS** | D-1 |
| S-2 Understanding–Engram interaction model established | **PASS** | D-2 |
| S-3 Trust interaction model established | **PASS** | D-3 |
| S-4 Provenance interaction model established | **PASS** | D-4 |
| S-5 Registry-reference interaction model established | **PASS** | D-5 |
| S-6 Boundary violation catalogue established | **PASS** | D-6 |
| S-7 B-1..B-5 evidence model established | **PASS** | D-7 |
| S-8 Certification mapping completed | **PASS** | D-8 |
| S-9 Successor certification assembly can consume outputs without ambiguity | **PASS** | D-8 §7; D-9 §5 R-1..R-2 (corpus identities, production requirements and grade boundaries explicit) |
| S-10 No settled authority determination is reopened | **PASS** | No accepted determination amended; RC-8-6-1 is a new routed concern about future citation labelling — a routing, not a reopening of any settled determination |

## 10. Explicit non-claims

1. **No Engram capability, persistence or governance mechanism was
   created** — the work unit characterises and verifies the boundary and
   defines certification evidence; it creates nothing on the Engram side
   (commission §3/§7).
2. **No behavioural certification is claimed** — finality rests with
   ECOS-F:8:8 (evidence assembly), ECOS-F:8:V-01 (independent validation)
   and authority acceptance (D-7 §6; D-9 §4).
3. **Specification-grade only** — every "demonstrated" disposition in
   D-3..D-6 is specification-grade; behavioural witnesses are recorded
   obligations of :8:8/:8:V-01 (D-7 §5).
4. **No Understanding, replay, trust, provenance or Registry Seam
   redefinition** — all consumed unchanged (§6).
5. **No authority-granting semantics**; **no ADR, D-CON or B-rule
   amendment**; **DP-6 consumed, never reinterpreted**; **replay
   consumed, never governed** (commission §10).

## 11. Estate impact

- **Zero code files touched.** The work unit wrote exactly the ten
  deliverables listed in §3, all within the write-scope root. No
  `session-log.md`, no `INDEX.md`, no `.fugue/state/ecos/tranche-map.md`
  was created or modified (central-coordinator files).
- **Lattice estate untouched and verified clean** at certified commit
  `68f3ae61f70977a72ae80aa5e1a515fb2a293db3` (Revision 14); read-only
  citations only (§4).

*End of ECOS-F:8:6 execution record.*
