# RL1-D2 — Lens Runtime Placement Review

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 (§4 Realisation Boundary; §5 Runtime Placement Review; §7 RL1-D2)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-ADDENDUM-01 (§2 Runtime Placement Review; §3 Perspective Boundary Review; §9 Failure Conditions)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Investigation posture:** read-only placement review executed before any Go modification. Lattice HEAD at review time: `c071e980`.

---

## 1. Purpose

RL1 §5 directs the executor to determine what lens behaviour belongs in
`cmd/lrv`, `internal/lens`, `generation.Conditioning`, understanding
generation and runtime services — and to justify the placement. ADDENDUM-01
extends this review to the **perspective** boundary (§3) and makes harness
trapping of either lens (§9a) or perspective (§9b) influence a failure
condition. This document records both determinations and the resulting
realisation plan.

## 2. The Placements That Exist Today (verified)

| Concern | Location | Classification |
|---|---|---|
| FA-LENS model, validation, lifecycle, participation | `internal/lens/lens.go` | **Runtime** |
| Lens carriage vocabulary (dimensions, postures, composition modes, adjustments) | `internal/lens/carriage.go` | **Runtime** |
| Chain execution, posture accretion, threshold constraints, conflicts, replay | `internal/lens/execute.go`, `stages.go`, `conflict.go`, `flows.go` | **Runtime** |
| Interpretive synthesis | `internal/lens/synthesis.go` | **Runtime** |
| PC-02 Conditioning type, validation, provider consumption (echo) | `internal/generation/provider.go`, `echo.go` | **Runtime** |
| Perspective execution machinery (RS-3/RS-4) | `internal/perspective` | **Runtime** |
| Lens record crafting (identical posture) | `cmd/lrv/main.go:1362–1389` | **Harness** (record crafting is a lawful harness role) |
| PC-02 conditioning construction (PI-1..PI-5 binding) | `cmd/lrv/main.go:873–895` | **Harness** (descriptor binding; see §4) |
| Live-transport prompt construction + bounded recovery | `cmd/lrv/provider_llm.go`, `recovery.go` | **Harness** (see finding P-4 below) |
| Understanding generation (RS-7..RS-15) invocation | `cmd/lrv/main.go:921–1022` | **Harness invocation of runtime machinery** |
| Any understanding-generation operational surface outside `cmd/lrv` | — | **Does not exist** (`cmd/lattice` imports no `internal/generation`) |

## 3. Lens Placement Determination

**D-L1. Lens vocabulary semantics → `internal/lens` (runtime).**
The interpretation of a lens's declared vocabulary — what a lens *notices*,
its emphasis/de-emphasis carriage — is lens semantics (DG-07 territory). Per
RL1 §4 it is "a runtime concern, not merely a harness concern". The vocabulary
floor of RL1 §8 (Governance, Operational, Recovery, Forensic, Preservation,
Discovery, Relationship, Registry) must resolve through runtime machinery
usable by LRV, LRV2, production surfaces and WS-G equally. The FA-LENS
`Vocabulary []RecordReference` field (`latticecontracts_gen.go:261`) is the
declared surface to consume — closing the disclosed WS-C-2 gap
(`lens.go:63–64`) as authorised realisation, not doctrine revision.

**D-L2. Lens conditioning bridge → `generation.Conditioning` (runtime).**
RL1 §2 RL-2 authorises "a bridge equivalent in intent to Perspective
Conditioning". The PC-02 precedent is exactly in point: the Conditioning
*type*, its validation and its provider consumption live in
`internal/generation` (runtime); construction from descriptor data lives in
the harness. The lens analogue adds lens-vocabulary carriage to the existing
`Conditioning` struct (additive field, optional-means-optional preserved: nil
Conditioning remains the unconditioned posture byte-identical to every
recorded run; a present Conditioning without lens vocabulary remains the
PC-02 posture byte-identical to every recorded conditioned run).

**D-L3. Harness wiring → `cmd/lrv` (lawful harness role).**
`craftLens` per-vocabulary posture construction and conditioning construction
remain in the harness — crafting records and binding descriptor data is the
harness's legitimate job. What may NOT stay harness-only is the *semantics*
of that vocabulary (D-L1) and its *consumption* in generation (D-L2).

**D-L4. Lens stack carriage (RL-3) is out of RL-1 scope** (RL1 §2) but the
D-L1/D-L2 placements are chosen so ordered/composed stacks extend them
without relocation.

## 4. Perspective Boundary Determination (ADDENDUM-01 §3)

The addendum asks: *is Perspective merely carried by LRV, or does LRV simply
load it and hand it to core runtime machinery?* Trace findings (full path in
RL1-P1):

- Perspective execution machinery (RS-3 Invoke, RS-4 working set/evaluation)
  is runtime (`internal/perspective`).
- The Conditioning bundle type and its echo-provider consumption are runtime
  (`internal/generation`).
- Conditioning *construction* is harness descriptor-binding
  (`cmd/lrv/main.go:873–895`) — the same lawful role as descriptor loading
  itself (A1-REALISATION-01 §5).

**Determination P-A:** Perspective semantics are **not** trapped in the
harness — LRV loads and hands to runtime machinery. Perspective influence on
the echo path executes entirely in runtime code.

**Finding P-4 (exception):** the **live transport's** prompt construction —
including its rendering of conditioning — is harness code
(`cmd/lrv/provider_llm.go`). On the live path, perspective influence is
harness-implemented. This is disclosed as a placement finding of record, not
silently: the echo path (the deterministic provider of record, every recorded
digest invariant) is runtime-clean; the live path is a disclosed harness
implementation of the transport layer, consistent with its capture-and-pin
evidence role. Realisation work does not relocate it in RL-1 (out of scope);
the finding is carried to RL1-D6 as a disclosed posture with a future
runtime-relocation option.

**Determination P-B:** the ADDENDUM-01 §9 failure condition ("perspective
influence exists only inside cmd/lrv") is **not** met — the deterministic
conditioned posture of record executes in `internal/generation/echo.go`
(`executeConditioned`), runtime code.

## 5. RL1-O1 Operational Surface Determination (ADDENDUM-01 §6/§7)

The addendum requires ≥1 validation path outside `cmd/lrv` and asks: *"If
cmd/lrv disappeared, would lens behaviour survive?"*

Verified: `cmd/lattice` (the operational command surface, `main.go:47–100`)
imports no `internal/generation`; no operational surface executes
understanding generation. **Today the honest answer is no** — RS-7..RS-15 are
reachable only through the LRV harness.

**Recommendation (RL1-O1 realisation):** add a minimal operational command
surface — `lattice understand` — in `cmd/lattice`, implemented exclusively as
wiring over runtime packages (`internal/lens`, `internal/perspective`,
`internal/generation`): load estate + declared lens records, execute the lens
chain, construct the conditioning bundle (including lens vocabulary carriage),
execute a generation provider, emit the understanding result + proposals.
No lens semantics in the command file itself (D-L1/D-L2 hold); the command is
an *operational command surface* in the ADDENDUM-01 §6 sense. This is
authorised implementation evidence (ADDENDUM-01 §6: "a small operational
surface may need adding (that is authorised implementation evidence, record
placement reasoning in RL1-D2)" — this section is that record).

Placement reasoning: `cmd/lattice` is the INV-1 Scoped Runtime Invocation
Surface — the operational command plane of record; placing understanding
there (a) satisfies non-LRV validation, (b) preserves the Realisation Boundary
(runtime semantics stay in `internal/`), (c) leaves `lrv` untouched as the
clean-room comparison environment (REALIGNMENT-01 §7/§8).

## 6. Failure-Condition Check (ADDENDUM-01 §9)

| Failure condition | Status after planned realisation |
|---|---|
| Lens influence exists only inside `cmd/lrv` | **Avoided** — vocabulary semantics in `internal/lens`, consumption in `internal/generation`, exercised via `lattice understand` |
| Perspective influence exists only inside `cmd/lrv` | **Not met today** (echo path runtime-clean); P-4 live-transport finding disclosed |

## 7. Traceability

Feeds RL1-D3 (realisation follows D-L1/D-L2/D-L4 placements), RL1-O1 (surface
per §5), RL1-D5 (RTM/CEM/LRV2-D9 rows), RL1-D6 (AC-RL-6, AC-RL-10..14
assessment). Architecture protection holds: no Replay/Recovery/Governance/
Evidence-Lineage doctrine surfaces touched (RL1 §11).
