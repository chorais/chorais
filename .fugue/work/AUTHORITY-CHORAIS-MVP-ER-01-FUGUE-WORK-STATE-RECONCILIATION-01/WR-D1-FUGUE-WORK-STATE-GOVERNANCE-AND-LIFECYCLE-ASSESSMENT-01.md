# WR-D1 — Fugue Work-State Governance and Lifecycle Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§3, §19)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Implementation authority:** NONE (read-only; no file moved, deleted, rewritten or retired under this assessment)

## 1. Governing sources inspected

Every relocation rule proposed in this package cites one of the following authoritative sources. No rule is invented.

| # | Source | Governs |
|---|---|---|
| G1 | `.fugue/work/README.md` — established by **ADR-SKILLS AS-T2-D1** (Repository Bootstrap, 2026-11-04), implementing ratified AS-T1 baseline D4 (DA-1, DA-2) and D5-4 rules **PWA-1…PWA-8** | The `.fugue/work/` surface itself: purpose, ownership, standing rules |
| G2 | `.fugue/work/adr-candidates/README.md` — ADR-SKILLS AS-T2-D1, implementing AS-T1 D5-3 (**CM-1…CM-5**) and PWA rules | The ADR candidate surface: lifecycle, ownership, promotion |
| G3 | **Fugue Governance Core v1.7** (`.agents/skills/fugue-governance/SKILL.md`), §7 History Root, §8 Record-Class Model, §9 Lifecycle Rules, §10 Mutation Discipline | Record classes, promotion, protection, mutability, archive/ protection |
| G4 | FM-M5 (Dormancy/Registry) as applied — `.fugue/programmes/INDEX.md` discipline R-1…R-6 | Programme discovery and state-domain precedence |
| G5 | Fugue ADR lifecycle skills (`adr-lifecycle`, `adr-quality`, `adr-draft`, `adr-governance`) and CM-1…CM-5 conventions | ADR candidate states and promotion mechanics |
| G6 | Fugue future-concern conventions — `.fugue/future/fcqr/INDEX.md`, `FCQR-CURRENT-STATE.md`, FCQR allocation procedure | Future-concern records and currency |
| G7 | XM8 preservation conventions — `.fugue/preservation/` and the XM8 lockdown/re-freeze instruments | Immutable manifest and drift-ledger records |
| G8 | FM-M6 future concern (`.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`, via work README) — **not implemented** | Project-scope formalisation (the very governance that would define work-state disposition at scale) |

## 2. What the work surface IS (verbatim positions)

From G1: `.fugue/work/` is the **Project Working Artefact Surface** — "the transient stratum between informative Project Artefacts and Programme Working State: in-flight, project-scoped work products **awaiting disposition by an external authority**."

From G1 (PWA-6, CR-05): only an **explicit external authority act** dispositions work-surface artefacts.
From G1 (PWA-2, PWA-7): artefacts are **project-scoped**; ownership **never depends on the liveness of any programme**.
From G1 (PWA-3, PWA-8): nothing here is programme state or programme records; no Governance Core record-class amendment is created by this surface.

From G3 (§8): Programme Records are authoritative history; **promotion** is the one-way act of copying content from working state into programme records; after promotion the programme record is authoritative and the working-state copy is a staging mirror. `archive/` is always protected, never modified.

## 3. Findings

**F1 — The decisive governance finding.** Existing Fugue governance defines *creation* of the work surface (G1) and *protection* rules (G3 §9/§10), but **no established Fugue lifecycle procedure defines a work-directory archival, relocation or retirement transition**. The only disposition mechanism named in the governing sources is the PWA-6/CR-05 **explicit external authority act**. Consequently:
- every proposed relocation, archival and retirement in this package is **permitted only after a specific Authority act** (Commission §16 taxonomy);
- none is "already permitted by existing governance";
- none is invented as a new convention — the Commission's §3 mandatory safeguard is honoured by routing every action through the PWA-6 act mechanism.

**F2 — FM-M6 gap.** The governance that would formalise project-scope/work-state disposition (FM-M6) is recorded as an unimplemented future concern (G1 "What this surface is NOT" §; G8). This assessment therefore operates **within** the existing PWA framework and does not pre-empt FM-M6.

**F3 — Promotion asymmetry.** G3 §8 defines promotion *into* programme records, and G1 PWA-7 decouples work ownership from programme liveness. Together these mean: closing a workstream (WS-1/WS-3/WS-4 CLOSED) creates **historical value** but confers **no relocation permission** — exactly the Commission's §2 governing principle. The authoritative programme-history copies of dispositions already exist (`.fugue/history/CHORAIS-MVP-ER/programme-history/`); the work directories hold the **evidence corpus** those dispositions cite.

**F4 — Reference density is high.** WR-D8 measures citations of each top-level work entry across authoritative surfaces (history, state, future, programmes registry, docs): every MVP population is cited by 1–9 records; `REGISTRY-ARCHITECTURE/` by 195; `adr-candidates/` by 103; `tranche-candidates/` by 95. No population is unreferenced. A move without reference mapping would invalidate accepted evidence chains (Commission §12 mandatory principle).

**F5 — No active MVP execution requires the estate.** With WS-3 CLOSED (confirmation recorded 2026-12-15) and WS-5 unopened, no MVP commission is open. Active-lifecycle populations are: `adr-candidates/` (CM lifecycle, project-owned), and ECOS-owned material (`tranche-candidates/ECOS-F-17/` relates to the ACTIVE ECOS-F:17 tranche).

**F6 — Contradiction check (§5 core).** No contradiction between the work surface's recorded purpose (G1) and observed contents: the estate contains completed evidence (PWA-consistent — awaiting authority disposition), cross-programme material (PWA-2 project-owned, correct), and specialised records (PWA-8-consistent). One drift observation: `.fugue/work.txt` (the inventory baseline cited by Commission §4) records "97 directories, 951 files"; observed 2026-12-15: 954 files + `__pycache__` (2 bytecode files), drift fully explained by post-snapshot additions (WS3-XM8-REFREEZE, WS3-FCQR, WS3-CLOSURE-DISPOSITION, RECONCILIATION commission dirs). Recorded as an observation, not a conflict.

**F7 — Mutation discipline (§10 core) applied throughout.** Housekeeping is proposed, never performed. This entire package is the proposal.

## 4. Confidence

Confidence Score: 88 · Level: HIGH — all governing sources read directly; ownership facts verified against live state domains and the programme registry; reference counts measured mechanically; the F1 finding follows from exhaustive inspection of the named governance surfaces.

Unknowns: whether the Authority intends to issue FM-M6-class formalisation before any archival act (held for clarification in WR-D11 D-ACT-4).
