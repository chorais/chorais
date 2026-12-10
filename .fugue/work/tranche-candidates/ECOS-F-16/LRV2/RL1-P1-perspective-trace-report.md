# RL1-P1 — Perspective Trace Report

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 (§7)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-ADDENDUM-01 (§4 Required Perspective Trace)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Investigation posture:** read-only trace over the accepted PC-02 evidence chain construction. Lattice HEAD: `c071e980`.

---

## 1. Purpose

ADDENDUM-01 §4 requires a minimum trace path
**Descriptor → cmd/lrv → Perspective Types → generation.Conditioning →
Understanding → Proposal → Candidate → Governance** for at least one accepted
evidence chain, to determine whether perspective behaviour is a runtime
capability or an LRV harness capability (AC-RL-9, AC-RL-11, AC-RL-14).

## 2. Trace Of Record

The accepted PC-02 evidence chain construction — the named-perspective
descriptor-driven conditioned run (the construction the PC-02 disposition
evidence executed through):

| # | Hop | Location | Runtime / Harness | Evidence at hop |
|---|---|---|---|---|
| 1 | Descriptor declares perspectives + bindings | `internal/descriptor/descriptor.go` (Perspectives, PerspectiveBindings) | Runtime (shared type) | `FA-DESCRIPTOR` digest of record |
| 2 | Load → Validate → Digest bridge | `cmd/lrv/main.go:668–690` | Harness (lawful descriptor bridge) | Descriptor Posture disclosed at journal |
| 3 | Named-perspective binding guard | `cmd/lrv/main.go:696–697` | Harness | BINDING FAILURE refusal surface |
| 4 | Perspective record crafted via admission path | `cmd/lrv/main.go:802` → `craftPerspective` (`main.go:1330–1358`), `FA-PERSPECTIVE` envelope | Harness (record crafting) | `fa-perspective-lrv-<id>` record |
| 5 | RS-3 perspective execution | `internal/perspective` (`perspective.Load`, `perspective.Invoke` — `main.go:812–819`) | **Runtime** | Execution digest, replay pin |
| 6 | RS-4 working set + weighted evaluation | `internal/perspective` (`FormInitialWorkingSet`, `EvaluateWorkingSet` — `main.go:896–908`) | **Runtime** | Working-set/evaluation digests |
| 7 | PI-1..PI-5 conditioning construction | `cmd/lrv/main.go:873–895` into `generation.Conditioning` | Harness (descriptor binding) | Conditioning bundle (PI-1 declared perspective, PI-3 question, PI-5 explanation, PI-4 prioritisation, families) |
| 8 | Conditioning enters ProviderRequest | `cmd/lrv/main.go:951` (`ProviderRequest{…, Conditioning: conditioning}`) | Harness→Runtime seam | — |
| 9 | **Conditioned consumption → understanding document** | `internal/generation/echo.go` `executeConditioned` — PI-1..PI-5 enter §Summary/§Reasoning Trace/§Explanation, evidence iterated in declared order, fail-closed SELECTION FAILURE | **Runtime** | Understanding Result digest conditioned |
| 9b | Live-transport variant | `cmd/lrv/provider_llm.go` (prompt construction, salted bounded recovery `recovery.go`) | **Harness** | Captured transport evidence |
| 10 | RS-10 validation | `internal/generation` (`ExecuteProvider` → result validation) | **Runtime** | Result digest |
| 11 | Proposals | `internal/generation` `GenerateProposals` (`main.go:1007`) | **Runtime** | Proposal estate digest |
| 12 | Candidates | `internal/generation` `GenerateCandidates` (`main.go:1011`) | **Runtime** | Candidate estate digest |
| 13 | Governance handoff | `internal/generation` `GenerateGovernanceHandoff` (`main.go:1019`) | **Runtime** | Governance intake digest (J-13 boundary) |
| 14 | Replay re-derivation | `main.go:1040–1094` through realised Replay twins (runtime `Replay*` functions) | Harness invokes, Runtime re-derives | Replay transcript entries |

## 3. Determination

- **Perspective semantics are runtime capabilities.** The influence-bearing
  logic — execution (RS-3), evaluation (RS-4), and the conditioned document
  derivation consuming PI-1..PI-5 (echo path, hop 9) — executes in
  `internal/perspective` and `internal/generation`, not in the harness.
- **Harness hops are lawful roles:** descriptor bridge, binding guards, record
  crafting, conditioning construction from descriptor data. None of these
  carries perspective semantics; they bind inputs.
- **One disclosed exception (P-4):** the live transport's prompt rendering of
  conditioning is harness code (`cmd/lrv/provider_llm.go`). The deterministic
  echo provider of record — the path every recorded digest invariant executes
  on — is runtime-clean. Recorded here as a disclosed placement posture
  carried to RL1-D6; not silently normalised.
- **Conclusion:** LRV loads the perspective and hands it to core runtime
  machinery. Perspective influence does **not** exist only inside `cmd/lrv`
  (AC-RL-9 posture satisfied on the echo path; AC-RL-11/AC-RL-14 satisfied).

## 4. Traceability

Cross-references: RL1-D1 §5 (BS-5 live-transport finding), RL1-D2 §4
(Determination P-A/P-B), RL1-D6 (AC-RL-9/11/14 assessment), RL1-D5 (LRV2-D9
crosswalk rows for the perspective-boundary review).
