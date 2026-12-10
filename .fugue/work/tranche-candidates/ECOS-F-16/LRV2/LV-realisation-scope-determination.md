# LV Realisation-Scope Determination (feeds LV-D5, LV-D6, CE-D1, CE-D2)

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commissions of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-01 · AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-01
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10

---

## 1. Purpose

This candidate determines, before any LV-1..LV-5 scenario executes, what
realisation work the lens commissions require and how the eleven
execution-plane concerns classify under the Coverage-Enrichment vocabulary
(Fully / Partially / Weakly / Unexercised). It exists to keep the
Realisation Boundary intact: **what will be implemented must be declared
before operational evidence runs begin** (OUV-6 ADDENDUM-02 §6).

## 2. Execution-Plane Coverage Classification (CE-D1 input)

| Concern | Classification of record | Basis |
|---|---|---|
| Perspective | **Fully Exercised** | PC-02 PI-1..PI-5; conditioning bundle in generation input every execution; OUV runs bound named perspectives; EX-SUN / EX-P1..P4 descriptors |
| Lens | **Weakly Exercised** (execution Fully; influence Unexercised) | `lens-iv-elevate` executed throughout Tranche-15/16; `craftLens` posture hard-coded; generation lens-blind (§206 lineage); Tranche-14 d3-lens digest-identity evidence |
| Confidence Family | **Fully Exercised** | FA families exercised across LRV + LRV2 descriptors; adjustments and governance thresholds live in every run |
| Interpretation | **Fully Exercised** | IV vocabulary posture (the very adjustment `lens-iv-elevate` applies) exercised throughout |
| Knowledge Status | **Fully Exercised** | OUV-2 EV-1..EV-5 lifecycle, succession, lineage deltas |
| Knowledge Evolution | **Fully Exercised** | OUV-2 run-01; FF/FD records; foundation-trigger lifecycle (foundation-trigger-only scope disclosed in OA-D4) |
| Governance | **Fully Exercised** | OUV-6 18 governance events GOV-1..GOV-7; OUV-4 exchange gates; typed refusals throughout |
| Recovery | **Fully Exercised** | OUV-5 R1..R5; REC-1..5 schema; PF-1..4 provider-failure records |
| Stewardship | **Fully Exercised** | OUV-4 ADDENDUM-02 S1/SRV1·S2/SRV2; STA-1..5; TD-LRV2-19..24 |
| Exchange | **Fully Exercised** | OUV-4 M1..M10; Model-1 Exchange Fabric realised (`internal/exchange`, `cmd/lattice-exchange`); no-live-cooperation boundary disclosed (OA-D4) |
| Replay | **Fully Exercised** | OUV-3 11/11 stage-pair replay ×3 journals; OUV-6 drift-none; replay doctrine DG-06/DG-07 intact |

The single **Weakly Exercised** concern is Lens — and its weakness is
precisely the commission's target: Lens Execution is proven, Lens Influence
is not.

## 3. Required Realisation (code work, to be declared before LV execution)

Per the user/Authority prediction and the LV-D1 scoping findings, the
following realisation items are **required before LV-1..LV-5 can execute
honestly**:

**RL-1 — Generalised `craftLens` posture vocabularies.** Replace the
hard-coded identical elevate posture (every declared lens id → Composition
Additive / Unpacking Full / `DimInterpretiveWeight`·`FA-ASSERTION`·Elevated)
with per-declared-lens posture definitions so that distinct lens
vocabularies produce distinct posture bundles. This unblocks LV-1
(vocabulary influences understanding).

**RL-2 — Lens-conditioning bridge into `generation.Conditioning`.** Mirror
the PC-02 PI-1..PI-5 path: construct a lens-conditioning component of the
generation input bundle when declared-lens runs execute, with disclosure
equivalent to "conditioning bundle entered generation input on every
execution". This closes the §206 lens-blind lineage and makes lens influence
a first-class generation input rather than an indirect
`generation.ResolveReasoningGoal(syn)` side effect.

**RL-3 — Descriptor lens-carriage fields (as needed).** Extend descriptor
lens carriage where LV-2..LV-5 (composition, ordering, conflict, stack
depth) require declarative expression of lens stacks. The
`internal/lens/` machinery (flows, conflict, attribution) already exists;
the work is harness-level expression, not machinery redesign.

**Non-goals (preserve accepted foundations):** no redesign of replay
doctrine (DG-06/DG-07), no change to the "condition, never a record"
lens doctrine, no governance-threshold weakening, no store-write behaviour
introduced by lenses. All realisation inherits accepted Tranche-15
foundations (Realisation Boundary Note §5 trace path: WS-F Design →
Implementation → Operational Scenario → Evidence → Disposition).

## 4. Realisation Boundary Discipline (binding on LV execution)

1. All RL items are implementation work and must complete **before** any
   LV evidence run starts.
2. LV evidence packages shall contain **RB-1 Realisation Boundary Sections**
   (capability · WS-F source · implementation location · operational
   scenario · evidence path) and an **RB-2 Implementation Separation
   Statement** (no Go implementation created or modified during the LV
   execution sequence, with HEAD/mtimes of record).
3. Commit discipline: no commits (G-11/G-12 retained); lattice HEAD of
   record at realisation completion to be captured for the LV run gate.

## 5. Sequencing Flag For Authority (not resolved unilaterally)

The ratified post-assessment sequence (implementation ledger → LRV2-D3..D6 →
D9 → D7 → D8) may interact with the lens realisation: RL-1..RL-3 are
implementation work whose ledger entries would naturally belong in the
LRV2 implementation ledger / LRV2-D3..D6. **This candidate flags the
question — should lens realisation be ledgered through the D3..D6 sequence,
or executed as a directly authorised realisation under
LENS-VALIDATION-01 with ledger back-fill?** — to the Authority without
resolving it unilaterally. Executor recommendation candidate: execute RL
work under LENS-VALIDATION-01 authority (the commission explicitly
anticipates "Lens Behaviour Requires Further Realisation") and back-fill
the implementation ledger, preserving AC-LRV2-21/22 trace rows.

## 6. Expected LV-D5/D6 Posture (candidate)

| Deliverable | Expected candidate determination |
|---|---|
| LV-D5 Lens Coverage Assessment | Lens Execution Fully Exercised · Lens Influence Weakly/Unexercised pre-realisation; post-realisation, exercised per LV-1..LV-5 outcomes |
| LV-D6 Lens Determination Report | **"Lens Behaviour Requires Further Realisation"** (pre-realisation honest outcome) — matching the PC-02 Structure ≠ Influence pattern |

## 7. Provenance

- Commissions: `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-01.md` · `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-01.md` (filed verbatim 2026-12-10)
- Scoping verification: session-log §36
- Companion candidate: `LV-D1-lens-inventory.md`
- Realisation Boundary Note: OUV-6 ADDENDUM-02 (`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-6-01.md` addenda)
