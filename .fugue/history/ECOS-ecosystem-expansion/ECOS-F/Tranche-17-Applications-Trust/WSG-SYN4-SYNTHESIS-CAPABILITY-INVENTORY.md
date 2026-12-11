# WSG-SYN4 — Synthesis Capability Inventory

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Capability Inventory

## 1. Purpose

Inventories the Synthesis-relevant capabilities that already exist in the operational runtime and in accepted doctrine, and classifies each against the Synthesis ownership model (WSG-SYN1 §5). This is classification only: no capability is proposed for implementation, no surface is authorised. Findings of record: there is **no runtime service or package named Synthesis**; the Synthesis responsibility is realised as a chain of stages and packages inside the single operational runtime, consistent with Finding N:3 (service names do not prescribe deployment).

## 2. Realised Capability Inventory

Classification legend: **REALISED** (operational, accepted evidence), **REALISED-ADJACENT** (operational but owned by another stewardship boundary; listed for boundary completeness), **DOCTRINAL** (accepted concept, not independently realised as a service).

| # | Capability | Classification | Realisation Of Record |
|---|---|---|---|
| C-1 | Perspective execution (RS-3) | REALISED | `internal/perspective` (`runtime.go`, `invoke.go`); loads/executes declared FA-PERSPECTIVE records; PC-2 boundary — directive surfaces refused typed |
| C-2 | Initial working-set formation (RS-4) | REALISED | `internal/perspective/workingset.go`; "Perspective influences selection; Perspective does not create truth" |
| C-3 | Perspective conditioning (PC-02: confidence profiles, weighted evaluation, selection weighting, confidence replay) | REALISED | `internal/perspective/confidence.go`; single-member sets degrade disclosed to the PC-02 single path (`understand.go:126-136`) |
| C-4 | Lens chain execution (RS-5) | REALISED | `internal/lens` (`execute.go`, `stages.go`, `conflict.go`, `flows.go`); closed six-type flow set (Direct/Serial/Parallel/Federated/Engram Rehydration/Hybrid), declared never inferred; governance-scope confidence constraints after every stage (RT-7) |
| C-5 | Interpretive Eligibility Set + interpretive synthesis (RS-6) | REALISED | `internal/lens/ies.go`, `internal/lens/synthesis.go` — closes the executed chain into "what the chain decided, who decided it, under which conflicts, with which confidence interpretation" |
| C-6 | Lens conditioning resolution (RL-2) | REALISED | `internal/lens/conditioning.go` — canonical projection of FA-LENS fields; "the runtime can explain what the lens changed and why" |
| C-7 | Lens vocabulary carriage | REALISED | `internal/lens/vocabulary.go`, `carriage.go`; closed parsing; "the runtime reads, never invents" |
| C-8 | Reasoning goal resolution (RS-7) | REALISED | `internal/generation/goal.go` — resolves the synthesis's interpretive-aim pin into a pinned generation goal |
| C-9 | Understanding strategy resolution (RS-8) | REALISED | `internal/generation/strategy.go` — pins ur-1 schema + strategy-declared vocabularies (Finding/Proposal/Status-Recommendation classes, relationship types) |
| C-10 | Provider execution (RS-9/RS-10) | REALISED (deterministic only) | `internal/generation/provider.go`, `echo.go`; provider identity is provenance, never authority (DG-08); Real-LLM hold in force |
| C-11 | Understanding Result validation | REALISED | `internal/generation/result.go` — ProviderOutput, findings, ProposedAssertions, ReasoningTrace, Explanation |
| C-12 | Understanding Event production (RS-12) | REALISED | `internal/understandingevent` — FA-UNDERSTANDING-EVENT: 19-field baseline, attribution (DP-ID-E), closed lifecycle + completed immutability, signal carriage (DP-UE-C), Understanding Confidence (DP-UE-D), replay/stimulus projection, Engram boundary (DP-UE-F) |
| C-13 | Derived Assertion Proposal generation (RS-11) | REALISED | `internal/generation/proposal.go`; "Proposal ≠ Candidate ≠ Assertion, no promotion path" |
| C-14 | Derived Assertion Candidate construction (RS-13) | REALISED | `internal/generation/candidate.go`; ratified WS-B-5-D3 shape with evidence + lineage |
| C-15 | Engram Candidate construction (RS-14) | REALISED | `internal/generation/engram.go` (+ Perspective Lineage); one per generation chain |
| C-16 | Governance handoff (RS-15) | REALISED | `internal/generation/handoff.go`; constant "Understanding Proposes — Governance Decides"; runtime packages, governance decides (GI-5) |
| C-17 | Understanding Artefact record class (ECOS-UNDERSTANDING) | REALISED | `internal/understanding` — identity admission (V-1..V-9, F-1..F-12), provenance (PR-1..PR-6), use-time trust consumption (FF-10), deterministic replay (RP-1..RP-6), Engram boundary (B-1..B-5), provider framework |
| C-18 | Multi-perspective evaluation (MPV-RL-1) | REALISED | `internal/generation` — PerspectiveCarriage, ConflictStrategy vocabulary (priority/weighted/ordered/visibility/hybrid), MPV-RL-1A/1B posture; per-member explanations declared, absence disclosed never fabricated (MPV-RL-1C); acceptance tests `multiperspective_test.go`, `lens_conditioning_test.go`, `lens_vocab_test.go` |
| C-19 | Understanding execution surface (CLI) | REALISED | `lattice understand` (`cmd/lattice/understand.go`) — RL1-O1 operational command surface; emits goal/strategy/working-set/result/document/lens-conditioning/perspective-set digests, summary, reasoning trace, explanation, findings, proposals |
| C-20 | Understanding execution surface (SDK) | REALISED | `sdk/understand.go` — byte-identical guard order with the CLI; divergence would be an RG-1/RG-2 rollback gate (SDK-REALISATION ADDENDUM-01) |
| C-21 | Understanding explanation surfaces | REALISED | Reasoning trace + explanation on `understand`; `lattice explain/trace/verify/inspect` for address-level resolution; "refusals are explained, not hidden" |
| C-22 | Journal evidence mapping of the formation chain | REALISED | `internal/journal` — RS-2..RS-15 → J-1..J-15 closed mapping, fail-closed builder; "trust is placed in evidence, not in execution" |
| C-23 | Confidence-family taxonomy of record | REALISED | `internal/confidence` — exactly fifty ratified families (AUTHORITY-ECOS-F-15-LRV-GOVERNANCE-DISPOSITION-01); closed-surface perspective confidence profile model |
| C-24 | Re-evaluation engine (ECOS-REEVAL) | REALISED-ADJACENT | `internal/reeval` — E1/E2/E3 rules, RO-1..RO-5 closed outcomes, governance routing generation without execution; re-evaluation is event-driven (ADR-0123 Det 10, CAND-0137) |
| C-25 | Assessment surfaces (evolution/maturity/dissonance) | REALISED-ADJACENT | `internal/assessment` — "handlers observe, analyse, recognise, suggest; they never mutate, approve or apply" |
| C-26 | Proposal/determination executors (B-11) | REALISED-ADJACENT | `internal/determination` — propose persists exactly one FF-EVOLUTION-CANDIDATE; determine persists exactly one FB-GOVERNANCE-RECORDS |
| C-27 | Foundation executor (re-evaluation foundation) | REALISED-ADJACENT | `internal/evolution` (`NewFoundationExecutor`), wired in `cmd/lattice/main.go:167-173` |
| C-28 | Engram Construction (post-ACA-09 stage) | DOCTRINAL (as a *stage*); REALISED only in candidate form | ACA-09 D-2: separate subsequent stage consuming Understanding Results, zero-to-many Engrams; runtime realises Engram *Candidates* (C-15) and the Engram boundary; full construction stage ownership is Gap G-1 |
| C-29 | Engram Refresh | DOCTRINAL | NOM §6 / ADR-0115 Det 4 (Synthesis-owned); realised today only insofar as new Understanding Events can be executed against existing estates; no dedicated refresh surface of record |
| C-30 | Understanding Provenance | REALISED | PR-1..PR-6 on the artefact; provenance carriage on Events; six-element canonical chain resolution upstream (`internal/provenance`) |
| C-31 | Understanding node capability (fabric advertisement) | DOCTRINAL | DFM §5 / ADR-0142 Det 2: one of five Minimum Capability Definitions (requires AI-provider access); closed set; F9-FC9 — a node may not advertise a fraction of one |
| C-32 | Understanding locality / mesh placement | DOCTRINAL (deferred) | F10-OQ6 / F10-FC9 (ADR-0142 Det 9) |
| C-33 | Synthesis as an independent deployed service | NOT REALISED (by design posture) | Finding N:3 forbids reading the service name as a deployment prescription; WSF-D1 §7 records Synthesis capabilities as REALISED inside the single clean-room runtime |

## 3. Inventory Observations

**O-1. The formation chain is complete and triple-wired.** RS-3..RS-15 are realised and reached identically from three surfaces (CLI, SDK, Pathfinder differential arm) — the same guards in the same order; any divergence is a rollback gate (RG-1/RG-2, SDK-REALISATION ADDENDUM-01).

**O-2. The "synthesis" token is not the service.** 248 case-insensitive occurrences of `synthes` in Go resolve to: the RS-6 interpretive-synthesis stage (`internal/lens/synthesis.go`), the anti-fabrication posture ("nothing is synthesised"), the declared stewardship lens `lens-synthesis` (LRV vocabulary; LENS-VALIDATION-02 corpus `EX-LV02-S-SYNT.yaml`, evidence id `SYNTHESIS-PERSPECTIVE-UNDERSTANDING-01`), and SDK internal naming. None names the service.

**O-3. Stewardship is already rehearsed as declared lens vocabulary, not as a runtime component.** The LV02 descriptor corpus frames stewardship as single-lens arms (`lens-governance`, `lens-iceberg`, `lens-synthesis`, `lens-preservation`, …) over the shared stewardship corpus — a rehearsal of the RegistryHub-definitions-consumed-by-Synthesis pattern.

**O-4. "Iceberg" has no runtime footprint.** 139 hits, all in test descriptors, captured evidence journals, and the LRV reference harness (`lens-iceberg` vocabulary). Preservation Stewardship is doctrine-only — consistent with WSF-D1 §7 and with WSG-SYN2 §7.

**O-5. No `internal/governance` package exists.** Governance surfaces live in `internal/reeval/governance.go`, `internal/determination` and the `FB-GOVERNANCE-RECORDS` contract class — the structural encoding of "Governance decides" outside the formation chain.

**O-6. Protected mechanisms abut Synthesis by design.** `internal/journal` (evidence), `internal/stimulus` (envelope engine), `internal/authoritytrust`, `internal/provenance`, `internal/store/admission`, `internal/certify`, `internal/fidelity`, `internal/restart` are the protected seams the formation chain consumes or feeds without exposing (SDK-REALISATION-01 §6 exclusions remain in force for any future Synthesis SDK surface).

## 4. Threshold Contribution

- TD-WSG-SYN-1/TD-WSG-SYN-2: the inventory covers every formation capability and its adjacency — no unclassified capability remains.
- AC-WSG-SYN-9/AC-WSG-SYN-10 ground: an independent reviewer can explain why Synthesis exists (WSG-SYN1 §8) and why no other service is Synthesis (WSG-SYN2 §2–§7), using this inventory as the operational evidence layer.

## 5. Source Register

Runtime paths cited in §2–§3; doctrine sources as WSG-SYN1 §9; SDK-REALISATION-01 + ADDENDUM-01 (boundary exclusions, rollback gates); WSG-PFR1..PFR4 (differential arm wiring).
