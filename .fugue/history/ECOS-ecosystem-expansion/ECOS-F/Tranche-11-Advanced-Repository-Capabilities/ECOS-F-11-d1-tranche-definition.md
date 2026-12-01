# ECOS-F:11 — D-1: Tranche Definition

> Work unit: ECOS-F:11 (definition estate, commissioned by
> **AUTHORITY-ECOS-F-11-COMMISSION-01** §4).
> Deliverable: D-1 Tranche Definition.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: definition-only. No implementation, specification or
> validation activity (act AD-11-2). PROVISIONAL pending Authority
> review at AUTHORITY-ECOS-F-11-REVIEW-01 (act SD-11-1).

## 1. What Is Being Built

ECOS-F:11 defines — and, in later Authority-commissioned work, realises
and certifies — the **repository-operations capability family** for the
ECOS platform: the OP-1..OP-16 family of outstanding persistence
capabilities, realised **on the certified Store seam**.

### 1.1 The documentary mandate

- **PROGRAMME-COMPLETION-PATH-01 §1** (`.fugue/history/ECOS-ecosystem-`
  `expansion/ECOS-F/POST-7-RESTART/PROGRAMME-COMPLETION-PATH-01.md`
  L48-50): *"ECOS-F:11 — Advanced Repository Capabilities (MINOR
  REVISION) — OP-1..OP-16 family on the certified Store seam
  (parallel-capable after the first successor tranche)."*
- **POST-7-RESTART/TRANCHE-REFORMULATION-01 §3.4** (L114-122) records
  the operative post-restart scope: **OP-1, OP-2, OP-4, OP-5 + general
  enumeration + registry mode + repository operations on the certified
  Store seam**, with added constraints **D-CON-1** (CR-5 provenance
  monotonicity — chains extend, never rewrite; CR-8 versioned contract
  change only) and closure criteria ("OP family realised, fixtured —
  *new semantics cost fixtures, not providers* — three-provider
  equivalence maintained").
- **ECOS-F-authority-brief Track 3** (L255-294): OP-1/OP-2/OP-4/OP-5 +
  General Enumeration + Registry Mode + Repository Operations — *"The
  Repository Operations Authority for the entire platform."*
- **Routing lineage**: EX-7 reserved to F:11
  (`ECOS-F-8-charter-DRAFT.md` L206; `ECOS-F-7-charter-evaluation-d4-`
  `exclusion-routing-assessment.md` L54); OP-1/OP-2/OP-4/OP-5 +
  general enumeration preserved to F:11
  (`Tranche-6-Discovery-Query/ECOS-F-6-0-d6-successor-input-`
  `reconciliation.md` L85).

### 1.2 The OP family (statement of absence)

The authoritative OP register is the lattice document
`docs/providers/outstanding-persistence-capabilities.md` — explicitly
*a statement of absence, not a plan*. Current posture:

| OP item | Posture | Gate |
|---|---|---|
| OP-1, OP-2, OP-4, OP-5 | not implemented | none |
| OP-3 | covered via **general enumeration** (§3.4 framing) | none |
| OP-6 | not exposed through provider surface | none |
| OP-7 | not implemented | **IA-01 pause** |
| OP-8, OP-9 | not implemented | **ADR-0137 pause** |
| OP-10 | not implemented | Fabric-era posture |
| OP-11 | not implemented | **TA-01 D-7 pause** |
| OP-12 | not implemented | none |
| OP-13, OP-14 | deferred with the record-envelope programme | record-envelope coupling |
| OP-15, OP-16 | deferred through IC-1 | IC-1 DISCHARGED (ECOS-F:3; P-CON-06 never reintroduced) |

Gate map source: `ECOS-F/ECOS-F-P-01-ECOS-ECOSYSTEM-EXPANSION/`
`D4-remaining-work-breakdown.md` O-1..O-9.

### 1.3 Capability class — MINOR REVISION

The tranche is classed **MINOR REVISION** (PATH-01 §1) because the
realisation substrate is unchanged:

- The **certified Store seam is consumed, not redefined** — operations
  are added on the seam, not in place of it.
- The **provider set is stable** — no provider expansion (that remains
  ECOS-G scope); the reformulation closure criterion holds that
  *new semantics cost fixtures, not providers*.
- Three-provider equivalence is maintained as a standing closure
  criterion (TRANCHE-REFORMULATION-01 §3.4).

## 2. Why It Is Required

1. **The recorded absence register.** The OP family exists as a
   documented gap: `ECOS-F/ECOS-F-P-01-.../D4-remaining-work-breakdown.md`
   O-1..O-12 and the capability inventory D-1 (families C-08/C-09/
   C-10/C-12) record the absence of update, transaction, registry-mode
   and repository-operation semantics on the certified Store seam. The
   platform can currently read, discover and re-evaluate; it cannot yet
   be *managed* as a repository.
2. **The F:13 prerequisite.** PATH-01 §2 records F:11 → F:13 as
   **mandatory ordering**: *"Repository-operations authority posture
   must exist before whole-register conformance."* F:13 (integration,
   hardening & certification) conformance work cannot begin without
   the F:11 posture.
3. **The knowledge-structure substrate.** The post-closure strategic
   assessment (PCSA) sequencing A→C→D places update/transactions first
   and collections/relationships LAST ("highest scope risk") — the OP
   family is the substrate on which the deferred A→C→D capability
   ladder depends.
4. **Programme concentration.** BRIEF Track 3 assigns F:11 *"The
   Repository Operations Authority for the entire platform"* — a
   consolidation the BRIEF itself flags as an Authority Watch Item
   (scope concentration; carried as F11-R-1 in D-3).

## 3. Governing Authority

- Opening and definition authority: **AUTHORITY-ECOS-F-11-COMMISSION-01**
  (EFFECTUAL UPON ISSUE). Definition/discovery/boundary/risk/dependency/
  success-criteria activity only (AD-11-2); §7 restrictions bind.
- Boundary conditions: BC-11-1 (ISR estate precedent-only), BC-11-2
  (Register Revision 14, thirteen pauses, F:12 conditional posture
  unchanged), BC-11-3 (identity/federation/distributed-execution
  constraints carried unless explicitly reconsidered by Authority).
- Programme doctrine: F:12 mandate revision governs all F:12
  interactions; D-CON-1 binds all scope formulation; SI-1 (single-node)
  carried; ISR standing guidance applied as precedent
  (repository truth first; fail closed by default; verification before
  certification; Implemented ≠ Validated; SP-3/SP-4 as precedent
  patterns).
- Definition-estate authority is **dispositional only**: this estate
  identifies and proposes; disposition (scope-tension resolution,
  milestone determination, risk acceptance) is an Authority act at
  AUTHORITY-ECOS-F-11-REVIEW-01.

## 4. Milestone Direction (candidate only)

Milestone candidate: **M-11 "the repository is manageable"** — per the
documentary lineage (`ECOS-F-P-01-.../D6-recommended-programme-roadmap.md`
L74-76, L139: F:11 milestone M-11, "OP-1..OP-5 certified; restart chain
re-run per SD-1 on every store-semantics change"; P-03 L480-486: extended
repository surfaces map to M-11). Recorded **PROVISIONAL, NOT ratified**;
full treatment in D-5. The ordinal-continuation alternative M-9 is
**consumed** by the recorded ECOS-F:13 completion milestone ("ECOS-F
complete", D-6) — no collision is created.

## 5. Definition Posture

| Question (act §3) | Answer |
|---|---|
| What is being built? | The OP-1..OP-16 repository-operations family on the certified Store seam — definition estate first (this commission); realisation/certification via later Authority-commissioned work units. |
| Why is it required? | Recorded absence register; F:13 mandatory prerequisite; PCSA substrate; Repository Operations Authority consolidation. |
| Where are its boundaries? | D-2 (operative scope, pause-gated carve-outs, external boundaries, deferred concerns, F:12 interactions). |
| What authority governs it? | §3 above — act BC-11-1..BC-11-3, §7 restrictions, D-CON-1, F:12 mandate revision, Register Revision 14. |
| What programme constraints apply? | Thirteen pauses UNLIFTED; SI-1; corpus frozen; CP4 floor; no F:10 amendment; ISR precedent-only. |
| What future milestones will govern it? | M-11 candidate (PROVISIONAL) per D-5; final wording/acceptance model is an Authority act. |

---
*End of D-1. PROVISIONAL pending AUTHORITY-ECOS-F-11-REVIEW-01.*
