# RL3-D2D — Runtime Placement Confirmation (Closure Gate)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03 · RL3-D2 Realisation Assessment (COMMISSIONED), §9 (Runtime Placement Revalidation)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` (working tree carries accepted RL-1 + RL-2 realisations, disclosed)
**Scope:** Closure gate — verify whether Lens Stack Behaviour already lives within `internal/lens` + `internal/generation`, and that nothing stack-specific lives solely in `cmd/lrv`. All citations re-verified this filing cycle at the recorded HEAD.

---

## 1. Closure-Gate Verdict

**GATE SATISFIED.** Every stack capability — multi-record resolution, order-sensitive digest, per-item weighted salience with declared-order tie-break, chain execution, and carriage through Proposal/Candidate/Governance — lives in the runtime packages. `cmd/lrv` performs **declaration and binding only**; nothing stack-specific is implemented solely inside it.

## 2. Runtime Placement Map (line-cited, HEAD `c071e980`)

### Runtime — `internal/lens`

| Capability | Citation |
|---|---|
| Multi-record conditioning resolution — iterates **every** loaded lens in declared record order; no single-lens assumption; fail-closed per-lens refusals | `conditioning.go:96–136` (`ResolveConditioning`) |
| Order-sensitive stack digest — hashes each entry in declared order (identity+version, reasoning emphasis, domain salience, explanation emphasis, concepts) | `conditioning.go:155–164` (`ConditioningDigest`) |
| Lens chain execution — declared flow validated over the declared chain length; per-lens resolution at declared versions; serial positions executed sequentially | `execute.go:235–276` (`Execute`/`Replay`/`execute`), `:341–364` (chain resolution, version-pinned), `:581–608` (`executePosition*`) |

### Runtime — `internal/generation`

| Capability | Citation |
|---|---|
| Per-item salience ranking — matched-concept count (`sort.SliceStable`) with declared-order tie-break; both attributions coexist; no merge/winner | `echo.go:366–374` (`lensConditioningSalience`) |
| Proposal carriage + order-sensitive digest entry | `proposal.go:68–80` (field), `:232–242` (carry), `:303–309` (digest line) |
| Candidate carriage + digest entry | `candidate.go:106–118`, `:175–181` (carriage), `:372–382` (carry), `:447–453` (digest line) |

### Binding surfaces (declaration/binding only — no stack semantics implemented)

| Surface | Role | Citation |
|---|---|---|
| `cmd/lrv` | Declares lens records (vocabulary table + `craftLens`) and **calls the runtime resolvers** for the declared chain | `main.go:805–809` (craftLens invocation), `:894–931` (calls `lens.ResolveVocabulary`/`lens.ResolveConditioning`), `:1424–1486` (vocabulary table + `craftLens` record declaration — the table itself is labelled D-L3: "the harness declares the records, the runtime owns the semantics") |
| `cmd/lattice understand` | Operational surface: resolves the **whole declared chain** through the same runtime resolvers and binds `generation.Conditioning` | `understand.go:33–54` (declared flags), `:143–175` (`lens.Load` → `ResolveVocabulary` → `ResolveConditioning` → `generation.Conditioning`), `:191–197` (conditioning-digest disclosure) |

## 3. Operational Surface Evidence (outside `cmd/lrv`)

11 surface captures through `cmd/lattice understand` all exit 0 and carry the full stack carriage: govop, opgov, govpres, depth4, synaptic, registry, lattice, con-gov, con-op, con-govop, con-opgov (`run-01/rl3-o1/understand-*.txt`). Three additional captures (`understand-lat/reg/syn.txt`) are **disclosed first-estate failures** — the initial 4-lens estate lacked the synaptic/registry/lattice records; the matrix estate (`rl3-o1-matrix/estate/`, 7 FA-LENS records) was crafted and the captures of record re-executed. Failures are recorded, not hidden.

The depth4 capture demonstrates the full chain carried **through the operational surface**: `PI-2 lens chain: chain lens-governance → lens-operational → lens-preservation → lens-discovery` plus the 4-entry LV-2 conditioning carriage, verbatim.

## 4. Negative Finding — What Was Checked and Not Found

- No stack-specific code path exists in `cmd/lrv` that is not a call into `internal/lens`/`internal/generation` or a record declaration: the harness's only stack-shaped artefacts are the declared vocabulary table and the resolver invocations.
- No CR-1 override path exists anywhere in the placement map (negative finding carried from RL3-D2C §2).
- `cmd/lattice understand` would resolve identical stacks with `cmd/lrv` absent — evidenced by the 11 captures, which never invoke the harness.

## 5. Acceptance Alignment

- **AC-RL3-12** (runtime placement justified): this map is the justification of record.
- **AC-RL3-13** (independent reviewer can explain where lens behaviour actually lives): §2 — `internal/lens` (resolution, digest, execution) + `internal/generation` (salience, carriage).
- **TD-RL3-6** (0 silent governance bypasses): unchanged RS-15 posture across all stack surfaces.
- Stop condition *untraceable influence*: not triggered — placement itself is traceable, and the perspective/lens placement disclosures of RL1-D2/RL2-D2 carry forward unchanged.

## 6. Perspective Boundary Carry-Forward

RL3-D2D revalidates placement for **stack** behaviour only. The RL-1 accepted finding — perspective runtime placement contains a documented **P-4 harness coupling**, disclosed and traceable — remains of record, unchanged, and remains outside RL-3 acceptance scope (RL-1 disposition §2 posture).
