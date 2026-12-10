# RL3-D1 — Lens Stack Carriage Analysis (Investigation-First)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03 (RL-3 Lens Stack Carriage, COMMISSIONED)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980`, working tree carries accepted RL-1 + RL-2 realisations (disclosed per G-11/G-12; no commits)
**Investigation posture:** read-only — no Go modification performed in this filing cycle (RL-1 §3 / RL2-P1 discipline carried forward).
**Deliverable-set note:** the RL-3 act defines an execution checklist (RL3-X1..X6), protection checklist, AC-RL3-1..7 and stop conditions but names no deliverables. The executor proposes the RL-2-consistent set **RL3-D1 Stack Carriage Analysis (this pack) · RL3-D2 Realisation Assessment · RL3-D3 Stack Carriage Differential Evidence · RL3-D4 Live Stack Evidence · RL3-D5 Traceability Update · RL3-D6 Acceptance Recommendation**, for Authority ratification at disposition. Nothing is self-ACCEPTED.

---

## 1. Purpose and Question of Record

RL-1 established Lens Vocabulary; RL-2 established Lens Conditioning. RL-3 asks whether **composition, ordering, conflict and stacking** are first-class runtime concepts: does the runtime carry a *stack* of lenses — not merely one — through Understanding → Proposal → Candidate → Governance Intake → Replay, with order, depth and per-lens attribution preserved and explainable?

## 2. Current Stack Carriage — Findings of Record (line-cited, lattice working tree)

### F-1. Multi-lens resolution is a runtime capability, not a harness artefact

`internal/lens/conditioning.go:96–136` — `ResolveConditioning(records []*Loaded)` iterates **every** loaded lens record **in declared record order**, emitting one `LensConditioning` entry per vocabulary-carrying lens (fail-closed refusals :100–121 preserved per-lens). There is no single-lens assumption anywhere in the resolution path.

### F-2. The stack digest is order-sensitive and depth-visible

`internal/lens/conditioning.go:155–164` — `ConditioningDigest(entries)` hashes every entry **in declared order** (lens identity+version, reasoning emphasis, domain salience, explanation emphasis, concepts). Consequences, all deterministic (UR-F3):

- **Ordering (RL3-X3):** A→B and B→A resolve identical *entries* but in different sequence → different `ConditioningDigest` → different carriage digests at proposal and candidate → order is traceable and replayable by construction.
- **Stack depth (RL3-X5):** entry count enters the digest; 1/2/4-lens stacks produce distinct digests with per-entry attribution.
- **Composition (RL3-X2):** each lens contributes its declared ReasoningEmphasis/Salience/Concepts independently; no merging, no de-duplication, no re-derivation.

### F-3. Stack carriage flows the full formation chain (RL2-D3 surfaces, verified intact)

| Surface | Carriage | Citation |
|---|---|---|
| Generation input | `Conditioning.LensConditionings` (slice) | `internal/generation/provider.go:123–134` |
| Provider execution | `LensConditioningDigest` computed when stack non-empty | `provider.go:282–283`, declared `:179–184`, carriage `:214–215`, digest line `:319–320` |
| Understanding statement | per-lens carriage line (chain order) + ranked salience notes + explanation disclosure | `echo.go:217–221`, `:262–263`, `:304–305` |
| Proposal | `LensConditioningDigest` field + digest line | `proposal.go:72–76`, `:239`, `:307–308` |
| Candidate | carriage entry + digest | `candidate.go:110–114`, `:179–180`, `:378` |
| Governance intake | candidate statement + carriage (RS-15 boundary unchanged) | candidate.go carriage; RS-15 posture from RL2-D4 |
| Live transport | **full stack rendered** — every entry, in order, per-lens emphasis/salience/concepts | `cmd/lrv/provider_llm.go:512–544` |

### F-4. Binding surfaces resolve the whole chain

`cmd/lrv/main.go:901–926` and `cmd/lattice/understand.go:149–171` both load every declared lens id, resolve vocabulary (LV-1) and conditioning (LV-2) for the **full chain**, and bind into `generation.Conditioning`. The chain of record rides the Understanding Event via the ratified `WithLensChain` constructor (LC-5 closed, register revision 18; invoked since RL-2 P2).

### F-5. Chain execution semantics exist below the conditioning layer

`internal/lens/execute.go:288` (`validateFlow(req.FlowType, req.Segments, len(exec.LensChain), …)`) and `:394–435` — Serial flow executes the chain across positions; the lens-chain length is a validated input to flow planning. Stacks are executed, not merely decorated.

### F-6. Conflict visibility is structural (RL3-X4 pre-assessment)

Nothing in the carriage path merges, reconciles, de-duplicates or silently resolves competing lens emphases: opposing entries both render in the echo carriage line (chain order), both appear in live prompts (per-lens), both contribute to the digest, and each notice is attributed `LensID:terms` (`echo.go:349–380`). "Conflict silently resolved" is structurally excluded on the deterministic path; live-provider conflict behaviour (does the model expose the tension?) is the E4 evidence question for RL3-D4.

### F-7. Designed behaviour requiring disclosure (not a defect)

`lensConditioningSalience` (`echo.go:349–380`) ranks per-lens salience notices **by matched-term count** (descending) with a **stable tie-break = declared chain order**. Rendered salience-note order is therefore match-rank order, not chain order; chain order itself remains preserved in the carriage line (`echo.go:217–221`), in `LensChain` (PI-2) and in the order-sensitive digest. This is deterministic and replayable; it will be disclosed in every RL-3 evidence pack.

### F-8. Realisation assessment

**No runtime modification is required to execute RL3-X1..X6.** Every stack concept the commission requires — composition, ordering, conflict visibility, stack depth, carriage, replay — already exists as post-RL-2 runtime behaviour (F-1..F-6). RL-3 is therefore **validation-dominant**, the same posture RL-1 held. RL3-D2 will confirm this assessment or identify a required realisation before evidence runs; any modification would follow the RB-2 protocol (all modifications before evidence, vet/test clean, all arms re-run from the modified tree).

## 3. Execution Plan for RL3-X1..X6 (evidence phases)

- **RL3-X1 Single-lens baseline:** per canonical lens (governance, operational, preservation, discovery at minimum — synaptic/registry/lattice as descriptors become available), NoLens vs Lens-A arms, same evidence/perspective/question set. Reuses the accepted RL-1 DV method of record plus RL-2 DV-1..DV-5 as baseline evidence; new runs only where the canonical set extends.
- **RL3-X2 Composition:** A vs B vs A+B (three arms), byte-level differential on Result/statement/digests; explanation of *what Lens B changed* from the per-lens carriage and notice attribution (F-6/F-7).
- **RL3-X3 Ordering:** A→B vs B→A (two arms); expected difference zone = conditioning carriage surfaces (salience-note order per match-rank/tie-break, digests) per F-2/F-7; goal/strategy/working-set expected identical (lens-free per LC-2) — disclosed.
- **RL3-X4 Conflict:** Governance vs Operational, Preservation vs Evolution, Safety vs Performance arms; record resulting behaviour (both emphases visible, attributed, unreconciled deterministically; live behaviour evidenced). Safety vs Performance requires declared lens descriptors — corpus extension handled at the LENS-VALIDATION-02 cycle or via declared FA-LENS records in the RL-3 run estate.
- **RL3-X5 Stack depth:** 1/2/4-lens arms; explain differences via digest depth-sensitivity (F-2) and per-entry rendering.
- **RL3-X6 Runtime carriage:** verify stack carriage across Understanding/Proposal/Candidate/Governance Intake/Replay (F-3 table), plus 100% replay Original==Replay over all new arms and the RS-15 governance-boundary screen (0 bypasses).
- **Live stage:** E4 evidence under `gemma4:12b` @ `http://192.168.68.86:11434` (model of record; capture-and-pin + execution salt), covering composition/ordering/conflict/depth on both architectural and real-world subjects per the LENS-VALIDATION-02 coverage matrices where the RL-3 scope overlaps.

## 4. Runtime Protection Checklist (pre-evidence screen)

- Replay Doctrine: unchanged — digests remain pure functions of declared carriage (`conditioning.go:155–164`); RL-2 replay precedent 308/308.
- Recovery Doctrine: unchanged — no recovery-path modification.
- Governance Doctrine: unchanged — conditioning remains a condition, never a governance surface (conditioning.go:23–24; RS-15 posture).
- Evidence Lineage: unchanged — version-pinned per-lens provenance (`conditioning.go:66–67`); write-once evidence roots.
- Lens Stacks traceable: per-entry LensID+Version attribution and order-sensitive digest (F-1/F-2).
- Lens Stacks replayable: deterministic resolution, no wall-clock, no re-ordering (F-1, F-7 disclosed).

## 5. Stop-Condition Screen (RL-3 §5)

- **Stack order ignored** — not triggered: order is digest-visible and carriage-visible (F-2, F-3).
- **Lens conflict invisible** — not triggered deterministically (F-6); live conflict behaviour is an evidence question, and an adverse finding would be recorded as evidence, not hidden.
- **Untraceable influence** — not triggered: every surface cites LensID and digest (F-3).
- **Replay mismatch** — not triggered pre-evidence; will be screened on every arm.
- **Governance bypass** — not triggered: RS-15 boundary posture unchanged.

## 6. Claims Boundary of Record (Unsupported Claims Review, LENS-VALIDATION-02 Coverage Matrix issuance)

Recorded verbatim in intent: **RL-2 proves Lens Influence. RL-3 proves Lens Structure Interaction. LENS-VALIDATION-02 proves Lens Coverage.** Composition, ordering, conflict resolution and stacking behaviour remain classified **NOT YET PROVEN** until RL-3 and LENS-VALIDATION-02 complete; no RL-3 evidence pack may state otherwise.

## 7. Traceability and Next Steps

- Traceability update (RTM, CEM, LRV2-D9 Row 7 candidate) occurs at the RL3-D5 stage per the RL-2 pattern — not in this filing cycle.
- Next: RL3-D2 realisation assessment confirmation (expected: no-modification validation-dominant posture confirmed), then RL3-D3 deterministic stack differential arms (X1..X6), RL3-D4 live stack evidence, RL3-D5 traceability, RL3-D6 acceptance recommendation. Never self-ACCEPTED; ASSESSMENT-01 remains HELD PENDING COVERAGE COMPLETION.
