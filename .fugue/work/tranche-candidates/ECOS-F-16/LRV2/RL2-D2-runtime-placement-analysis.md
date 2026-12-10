# RL2-D2 — Runtime Placement Analysis

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§5 Design Constraint — no cmd/lrv-only behaviour; §7 Traceability)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P1 before P2; §3 RL2-X1 Boundary Analysis / RL2-X2 Conditioning Mapping / RL2-X4 Runtime Neutrality)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** placement determination over the read-only findings of RL2-D1 (filed CANDIDATE, same directory, same session). Lattice HEAD at analysis time: `c071e980` (uncommitted working tree carries the accepted RL-1 realisation — disclosure of record unchanged from RL2-D1 line 9). No Go modification has occurred in the RL-2 execution window.

---

## 1. Purpose

RL-2 §5 prohibits lens behaviour "implemented solely inside cmd/lrv"; ADDENDUM-01 §3 (RL2-X1) requires the boundary analysis to state where lens influence currently terminates, and §4 (RL2-X4) requires runtime neutrality of the realisation. RL2-D1 established the evidence base (LC-1 pathway, LC-2 terminus, LC-3 opportunities, LC-4 interaction points, LC-5 governance visibility). This document records the **placement determination** for the RL2-P2 realisation: where each conditioning-grade lens behaviour must live so it is usable by LRV, LRV2, WS-G and future runtime surfaces equally — and the neutrality screen the realisation must satisfy.

## 2. Placement Inventory (state of record, from RL2-D1)

| Concern | Location today | Classification (RL2-D1) |
|---|---|---|
| Lens vocabulary resolution (`ResolveVocabulary`, RL-1 D-L1) | `internal/lens/vocabulary.go` | **Runtime** |
| Conditioning bundle type incl. `LensVocabularies` (RL-1 D-L2) | `internal/generation/provider.go:77–122` | **Runtime** |
| Echo conditioning consumption (statements, notices, carriage) | `internal/generation/echo.go:145–293` | **Runtime** |
| Descriptor conditioning construction (PI-1..PI-5 + chain binding) | `cmd/lrv/main.go:873–916` | **Harness** (lawful binding role) |
| Operational-surface conditioning construction | `cmd/lattice/understand.go:137–171` | **Harness** (operational command wiring; runtime imports only — file header + imports verified) |
| Live-transport prompt construction | `cmd/lrv/provider_llm.go:419–520` | **Harness** (P-4 disclosed posture, RL1-D2 §4) |
| **Live-transport lens-vocabulary rendering** | **absent** (LV-LLM-1: zero `LensVocabularies` references in `provider_llm.go` — verified this session) | **Gap of record** |
| Event lens-chain carriage (`WithLensChain`) | `internal/understandingevent/construct.go:189` — ratified, **never invoked** by any runtime path | **Unwired of record** |
| Proposal / candidate / engram / handoff lens inputs | none (statement text only) — `proposal.go:164–262`, `candidate.go:258–403`, `handoff.go:111–218` | **Terminus surface (LC-2)** |

## 3. Placement Determination

**D-LC1. Lens conditioning semantics → `internal/lens` (runtime).**
Everything that *interprets a lens* — what a lens notices, its concept weighting, reasoning emphasis, domain salience, explanation emphasis (RL-2 §6 set) — is lens semantics and must resolve through `internal/lens` machinery, extending the RL-1 D-L1 placement (`ResolveVocabulary`). The declared FA-LENS / FA-LENS-VOCABULARY record surfaces are the inputs; resolution produces a runtime-resolved conditioning structure consumable by any provider or surface. No resolution logic may live in `cmd/lrv` or `cmd/lattice`.

**D-LC2. Conditioning carriage extension → `internal/generation/provider.go` (runtime).**
The conditioning-grade bridge extends `generation.Conditioning` additively (the RL-1 D-L2 pattern): alongside `LensVocabularies`, carry the lens-resolved conditioning dimensions of D-LC1. Optional-means-optional is preserved: a nil Conditioning remains the unconditioned posture byte-identical to every recorded run; a present Conditioning without lens fields remains the PC-02 posture byte-identical to every recorded conditioned run; a present Conditioning with vocabulary-only fields remains the RL-1 LV-1 posture byte-identical to every recorded RL-1 run.

**D-LC3. Consumption into formation → `internal/generation` (runtime).**
Where lens conditioning changes *formation* — salience ordering over the declared basis, reasoning-emphasis trace lines, explanation-emphasis carriage, and any structured lens key riding proposal/candidate carriages — the consumption code belongs in `internal/generation` (echo provider and the proposal/candidate construction paths it feeds), converting the LC-2 typographic terminus into structured influence. Floors of record: consumption is declared-input, declared-order, fail-closed (LV-1 precedent); **no re-classification** — Finding/Proposal Class and StatusRecommendation remain strategy-vocabulary members (ADDENDUM-08 §4); confidence families remain declared-family-keyed; the reserved-governance-key refusal (`handoff.go:186–194`) is untouched (Provider ≠ Authority).

**D-LC4. Binding remains harness (`cmd/lrv` + `cmd/lattice/understand.go`) — lawful.**
Constructing the bundle from descriptor/declared estate data is binding, not semantics: `cmd/lrv/main.go:873–916` and `cmd/lattice/understand.go:137–171` stay as the two declaration sites, both resolving through the identical runtime calls (D-LC1/D-LC2). This preserves the RL1-O1 posture: `lattice understand` remains the non-LRV operational validation path and `lrv` the clean-room comparison environment (REALIGNMENT-01 §7/§8).

**D-LC5. Live-transport rendering stays in `cmd/lrv/provider_llm.go` — disclosed, and must now render vocabulary (LV-LLM-1 closure).**
Per the RL1-D2 D-L3/P-4 precedent, live-prompt rendering is harness transport code and is **not relocated in RL-2**. However, the placement finding of record (LV-LLM-1: the transport never renders `cond.LensVocabularies`) must be closed in P2 — otherwise the LLV-1..LLV-5 live programme cannot exercise lens influence at the provider at all. The fix is additive rendering of the runtime-resolved vocabulary/conditioning into the existing PC-02 conditioning block; no lens semantics move into the transport. The P-4 disclosure is thereby narrowed (vocabulary now flows on the live path) but the placement classification (harness transport) is unchanged and remains a disclosed posture carried to RL2-D6.

**D-LC6. Event/handoff carriage via ratified constructors — no new contract classes.**
Standing rule of record (register revision 18): **no new contract classes** are introduced. The unwired event lens-chain leg (LC-5: `WithLensChain` ratified at `construct.go:189`, never invoked) is closed by *invoking the existing ratified constructor* from the runtime generation path — populating position + flow type of record — not by extending contract surfaces. Goal/strategy carriage remains lens-free at the field level; lens conditioning identity rides existing disclosed carriage mechanisms (digest keys), keeping governance intake lens-visible through candidate content plus the restored event Lens leg, within the ratified handoff floors. This restores the AC-RS15-12 `Event → Perspective → Lens → Result` reconstruction claim that RL2-D1 found vacuous.

## 4. Runtime-Neutrality Screen (RL2-X4, pre-realisation)

The realisation shall satisfy all of the following before evidence capture; violations are P2 stop conditions:

| Doctrine | Screen | Status |
|---|---|---|
| Replay | No replay-path, digest, or lineage-reconstruction change; lens conditioning enters as declared input consumed verbatim; replay pins (goal-lineage Synthesis/Execution/WorkingSet digests, `goal.go:76–88`) untouched | To be asserted in RL2-D4 |
| Recovery | Recovery doctrine surfaces untouched; no recovery-path lens input | To be asserted in RL2-D4 |
| Governance | No governance-side decision surface gains a lens key; reserved-governance-key refusal intact (`handoff.go:186–194`); governance intake receives lens influence only as declared carriage + restored event Lens leg | To be asserted in RL2-D4 |
| Evidence lineage | No evidence-record shape change; contract surfaces untouched (D-LC6); journals carry no statements (stage digests + artefacts only) | To be asserted in RL2-D4 |

## 5. Usability Matrix (RL-2 §5 constraint)

| Consumer | Reaches the seam? | Mechanism |
|---|---|---|
| LRV (clean-room harness) | Yes | Descriptor binding → `cmd/lrv/main.go:873–916` → runtime calls |
| LRV2 (operational validation) | Yes | Declared estate → `cmd/lattice/understand.go:137–171` → identical runtime calls |
| WS-G / future operational surfaces | Yes | Any surface imports `internal/lens` + `internal/generation` and resolves/consumes the same conditioning bridge — no harness dependency (D-LC1..D-LC3) |
| Live transport | Yes after LV-LLM-1 closure | Harness rendering of runtime-resolved vocabulary (D-LC5, disclosed placement) |

No consumer reaches lens conditioning semantics through `cmd/lrv`; the harness binds, the runtime owns. This is the AC-RL-10/AC-RL2-9 placement posture carried into RL-2.

## 6. RB-2 Implications (Realisation Boundary)

Any Go modification in P2 (expected: `internal/lens`, `internal/generation/provider.go`, `internal/generation/echo.go`, `internal/generation/proposal.go` and/or `candidate.go` carriage, `internal/understandingevent` invocation, `cmd/lrv/main.go` + `cmd/lattice/understand.go` binding extension, `cmd/lrv/provider_llm.go` rendering) triggers the RB-2 protocol of record before any evidence run:

1. All modifications complete **before** evidence capture (no mid-scenario modification — ADDENDUM-02 §7);
2. `go vet ./...` and `go test ./...` clean;
3. All differential arms (DV-1..DV-5) re-run from the modified tree — **no arm may mix pre- and post-modification digests**;
4. New HEAD recorded in the evidence pack (HEAD `c071e980` remains of record only for the pre-modification P1 filings RL2-D1/D2);
5. Evidence roots: **new write-once journal paths** under a fresh `LRV2-RL2/` run directory (RL-1 evidence roots frozen).

## 7. Failure-Condition Check (RL-2 §9 / ADDENDUM-01 §9)

| Condition | Status under this placement |
|---|---|
| Lens influence exists only inside `cmd/lrv` | **Avoided** — semantics/consumption in `internal/lens` + `internal/generation` (D-LC1..D-LC3); exercised through `lattice understand` as well as `lrv` |
| Lens influence cannot be distinguished from perspective influence | **Avoided** — labelling + RL1-O1 pure-differential method of record (RL2-D1 §5); placement adds no perspective-side change |
| Lens influence exists but cannot be traced | **Avoided** — declared-order consumption, digest carriage, restored event Lens leg (D-LC6), replay pins intact |

## 8. Traceability

Feeds RL2-D3 (realisation follows D-LC1..D-LC6 placements and the §4 neutrality screen), RL2-D4 (DV-1..DV-5 evidence under the §6 RB-2 protocol), RL2-D5 (LLV-1..LLV-5 live evidence under D-LC5), RL2-D6 (AC-RL2-1..11 assessment), RTM-LRV2-8 + LRV2-D9 Row 6 + CEM proposed rows (D5/D6 cycle, RL-1 pattern). Architecture protection holds: no Replay/Recovery/Governance/Evidence-Lineage doctrine surface touched (RL-2 §11); no contract classes introduced (register revision 18 standing rule).

---

*Candidate of record for AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 §10 RL2-D2. Never self-ACCEPTED; awaits Authority disposition.*
