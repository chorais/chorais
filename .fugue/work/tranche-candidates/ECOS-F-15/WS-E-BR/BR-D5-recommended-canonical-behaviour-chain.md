# BR-D5 — Recommended Canonical Behaviour Chain

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) §5 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions; consolidates AC-D5 (model of record) for the BR deliverable set. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Recommended canonical chain (consolidates AC-D5 §1 and BR-D2/D3/D4)

```text
UNIVERSAL (all behaviour):

    Stimulus → Signal → Handler → Outcome
                                   (recorded, classified, closed)

SPECIALISED BRANCH (knowledge-plane evolution, family-permitted):

    ... → Outcome: Candidate → Governance → Evolution
```

**Outcome classification:** Observational · Operational · Candidate · Governed — with the **Recording** invariant (never silent) and **Closure** invariant (family-matrixed spaces, AC-D3 §2).

**Family chain determinations:** Required — F-4 Review only. Optional — F-1, F-2, F-3, F-6. Invalid — F-5, F-7, F-8 (AC-D2 §3).

## 2. Why this chain and not the SR chain

| Criterion (Authority §9 preference) | SR chain (universal) | This chain |
|---|---|---|
| **Replayable** | Terminal outcomes unclassified — replay scope ambiguous | Every outcome recorded *and* classified; replay covers all four classes (RA-1..RA-8 as amended) |
| **Auditable** | "Governed outcomes" wording blurred rule vs decision governance | Explicit governance-by-rule vs governance-by-decision split (BR-D2 §3) |
| **Minimal** | Forced candidacy of all signals; governance intake flooded with non-decisions | Candidacy only where doctrine grants it; governance decides only knowledge-plane propositions |
| **Correct** | Invalid for 3 of 8 families; contradicted by its own sources | Matches the realised estate (`DispatchOutcome`, SCR-9-2, DP-UE-C, ADR-0131) with zero doctrinal breakage |
| **Merely consistent** | Internally consistent but architecturally false at plane scale | Favours architectural truth over preservation of prior structure — per the Authority's stated intent |

## 3. What the SR chain becomes under this model

`Candidate → Governance → Evolution` is retained **verbatim, intact, and strengthened** as the specialised branch: the contract of the Review family, the optional path where families permit candidacy, and prohibited where knowledge-plane inertness is doctrinally mandated. Nothing about evolution behaviour changes; what changes is that the estate stops pretending every signal is an evolution petition.

## 4. Binding consequences for WS-E (per AC-D6)

1. D1 gains the outcome-space derivation dimension; D2/D3/D4 amendments per the AC-D6 §2 register; `DEAD-LETTER` handler added to the production set.
2. WS-E-1 conformance check verifies: handler outcome class ∈ family's Permitted set; Required outcomes resolvable; Prohibited outcomes unreachable.
3. Escalation across families is by new Stimulus/Signal only (HR-8) — chains stay acyclic and lineage-complete.
4. Boundary rule for any future behaviour: *closeable by ratified doctrine → govern by rule; not closeable → Candidate → governance-by-decision* (BR-D4 §4).

## 5. Commission §6 acceptance answers

- **What outcomes exist?** Four classes: Observational, Operational, Candidate, Governed — all recorded, all inside closed family spaces.
- **Which outcomes require governance?** Candidate (by decision, always) and Governed (by having been decided or doctrine-mandated).
- **Which outcomes do not?** Observational and Operational — governed by pre-ratified closed rules, recorded, knowledge-plane inert.

Answered without ambiguity. **Recommended determination: the evolution chain is Specialised; the universal chain is Stimulus → Signal → Handler → Recorded Outcome.**

*End of BR-D5.*
