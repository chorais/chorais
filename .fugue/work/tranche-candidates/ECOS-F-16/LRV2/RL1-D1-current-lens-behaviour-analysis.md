# RL1-D1 — Current Lens Behaviour Analysis

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 (§3 Mandatory Investigation Areas; §7 RL1-D1)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-ADDENDUM-01
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Investigation posture:** read-only, executed before any Go modification (RL1 §3 ordering requirement). Lattice HEAD at investigation time: `c071e980`.

---

## 1. Purpose

RL1 §3 directs an inspection of `cmd/lrv/main.go` `craftLens()`, the Perspective
Conditioning construction, `generation.Conditioning`, and `internal/lens/` —
documenting **Current Lens Behaviour / Current Lens Data Path / Current Lens
Blind Spots / Current Lens Influence Boundaries** — before modification occurs.
This document records those findings with exact citations.

## 2. Current Lens Behaviour

### 2.1 Lens record construction (`craftLens`, `cmd/lrv/main.go:1362–1389`)

Every declared lens id is persisted with the **identical** configuration:

- Composition Mode `Additive`, Unpacking `Full`;
- a single Adjustment: `Dimension: DimInterpretiveWeight`, `Class: FA-ASSERTION`,
  `Posture: Elevated` (the validated INT-7 reference posture);
- Purpose rendered as `"LRV corpus harness lens " + id` — the lens id appears in
  identity and purpose text only.

**Finding (BS-1):** distinct lens vocabularies cannot exist in the executed
estate. A descriptor declaring `lens-governance` and `lens-recovery` would
craft two records whose interpretive carriage is byte-equal in effect. Lens
identity is provenance, not behaviour.

### 2.2 Lens execution (`internal/lens/` — runtime, WS-C-2 realisation)

- `lens.Execute` (execute.go) runs the declared chain as RS-5; `stages.go`
  accretes posture per the six IA-05 §4.4 attribution dimensions
  (`carriage.go:25–50`: Relevance, Priority, Interpretive Weight, Narrative
  Importance, Selection Eligibility, Visibility) with governance threshold
  constraints applied after every stage (stages.go:258–313).
- `conflict.go` implements ADR-0123 D5 conflict execution with chain-order
  determinism; `flows.go` is a closed flow set (Serial/Parallel/Federated/Hybrid).
- `lens.Synthesise` (synthesis.go:158) forms RS-6 Initial Interpretive Synthesis.
- Doctrine holds throughout: "condition, never a record" — no store writes;
  the runtime consumes existing FA-LENS records exclusively (revision 18 rule).

**Finding:** the runtime lens machinery is *operational* (posture accretion,
thresholds, conflicts, replay pins are real execution), but what a lens
*declares* is today uniform — the machinery varies only over records that are
themselves non-varying under the current harness.

### 2.3 Where lens output reaches generation

`lens.Synthesise` output flows to `generation.ResolveReasoningGoal(s *lens.Synthesis)`
(`internal/generation/goal.go:105`). Beyond that digest-mediated path, the
generation layer is lens-blind: `internal/generation` contains no import of
`internal/lens`, and the conditioned echo document renders the lens chain
**as an id string only** — `"PI-2 lens chain: " + strings.Join(lensChain, " → ")`
(`echo.go`, `executeConditioned`). No lens vocabulary, posture or carriage
content enters the generation input.

## 3. Current Lens Data Path

```
descriptor.Lenses []string (internal/descriptor/descriptor.go:212 — ids only)
  → cmd/lrv run() binding (main.go:720–730)
  → craftLens(provider, id) — identical posture per id (main.go:1362–1389)
  → lens.Execute(provider, req, ws, exec, ev)   [RS-5, runtime]
      → IES posture accretion + threshold constraints (stages.go)
  → lens.Synthesise(le, ev)                      [RS-6, runtime]
  → generation.ResolveReasoningGoal(syn)         [digest-mediated, goal.go:105]
  → generation.ProviderRequest{Conditioning: …}  (main.go:951)
  → provider Execute (echo runtime / llm harness)
```

The Conditioning bundle carries the lens chain as **ids only**
(`generation.Conditioning.LensChain []string`, provider.go:91). The FA-LENS
contract declares `Vocabulary []RecordReference`
(`internal/contract/gen/latticecontracts_gen.go:261`), validated structurally
for boundary preservation (`lens.go:230–239`) — and the package header
discloses that "Vocabulary and Relationship Preference conflict classes have
no WS-C-2 surface and cannot arise (DG-07; disclosed)" (`lens.go:63–64`);
`carriage.go:173` records "the ratified lens configuration vocabulary is
deferred; CAND-0118/CAND-0126".

## 4. Current Lens Blind Spots

| # | Blind spot | Citation | Consequence |
|---|---|---|---|
| BS-1 | Lens identity does not vary posture | `cmd/lrv/main.go:1362–1389` | Every lens behaves identically; vocabulary influence is impossible |
| BS-2 | FA-LENS `Vocabulary` declared, never consumed behaviourally | `lens.go:230–239` (validation only); `lens.go:63–64` disclosure | Vocabulary is structure without influence — the exact PC-02 failure shape |
| BS-3 | Generation input lens-blind | `provider.go:86–110` (LensChain ids only); `echo.go executeConditioned` (PI-2 as id string) | Lens posture accretion reaches understanding only via synthesis digests |
| BS-4 | No lens-understanding surface outside `cmd/lrv` | `cmd/lattice/main.go:47–100` — zero imports of `internal/generation` | RS-7..RS-15 are reachable only through the LRV harness; `cmd/lrv` removal today eliminates all lens-understanding behaviour |
| BS-5 | Live-transport prompt construction is harness code | `cmd/lrv/provider_llm.go`, `cmd/lrv/recovery.go` | The live provider's consumption of conditioning (perspective *and* lens) is implemented inside the harness, not the runtime |

## 5. Current Lens Influence Boundaries

- **Structural Only:** descriptor lens ids → `craftLens` (identical posture);
  FA-LENS `Vocabulary` references (validated, never executed).
- **Operational (runtime):** RS-5 chain execution, IES posture accretion,
  governance threshold constraints, conflict handling, replay pins —
  all real, all governance-gated, none vocabulary-sensitive today.
- **Operationally Influential:** the synthesis → `ResolveReasoningGoal` digest
  path — the *only* channel through which lens execution state reaches
  understanding formation. Whether that channel is *sensitive to lens identity*
  (vs merely to chain length/order) is the RL1-D4 differential question.

## 6. Anchor Against the Commission's Question

The commission asks: *"Do lenses actually influence understanding?"* On the
evidence above: the lens **machinery** is runtime-grade; the lens **content**
is non-varying; the lens **influence channel into generation** is digest-only
plus an id string. Lens behaviour is therefore *present, operational, and
influence-unproven* — structurally the mirror of the pre-PC-02 perspective
finding, exactly as the Authority anticipated (RL1 §14).

## 7. Traceability

Feeds RL1-D2 (placement review), RL1-P1/RL1-L1 (trace reports), RL1-D3
(realisation targets BS-1..BS-4), RL1-D4 (differential evidence over BS-3/BS-5
channels), RL1-D5 (RTM/CEM/LRV2-D9 rows). LRV2-D9 candidate crosswalk rows
`RL1-D1` and `RL1-L1` reference this analysis.
