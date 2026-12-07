# WS-E-5-D3 — Maturity Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D3 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D4 pack (replay machinery of record); WS-E-4-D4 pack (nomination replay pattern) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` maturity-violation limb, replay clone); `maturity.go` (`maturityViolations` shared determination)
- **Architectural basis:** AC-E5-3 (candidate replay operational); AC-E5-10 (no replay fabrication); REI-3 (all re-evaluation/maturity outcomes replayable, attributable, auditable)

---

## 1. Replay is re-derivation over recorded lineage

`ReplayCandidate` reproduces a recorded candidate by re-deriving identity, intake and lineage from the recorded fields — exactly the WS-E-3 machinery of record — and now additionally re-validates the maturity nomination of record against the doctrine rules. A replayed maturity candidate is an **equivalent reconstruction**: identical fields, independently owned slices.

## 2. Fabrication refusal at replay (RAT-E5-F5)

Before the replayed copy is constructed, `ReplayCandidate` consumes the same shared determination used at production (`maturityViolations(candidate.Maturity, candidate.SignalType, candidate.Handler)`). Any violation refuses the replay with `ET-1` at surface `candidate-replay`, subject `Maturity Nomination`, suffixed *— replay would fabricate the maturity nomination (RAT-E5-F5)*. Because production, replay and audit share one determination, they cannot disagree.

Refused fabrications, each evidenced (`TestRATE5F5ReplayFabricatesMaturity`, PASS):

| Fabrication | Refusal | Rule |
|---|---|---|
| uncommissioned posture (`MaturityHasIncreased`) | replay refused | `WS-E5-M1` |
| nomination stripped below the evidence floor | replay refused | `WS-E5-M2` |
| self-sourced evidence item (cites the producing handler) | replay refused | `WS-E5-M2` |
| identity-only candidate citing no source at all | replay refused | `WS-E5-M2` |

The final sub-case is fully lineage-consistent (lawful subjects, derived digest, derived ID, `Recorded` intake) — identity alone cannot legitimise the nomination; only the evidence floor can.

## 3. Lawful evidence expansion replays

Replay validates the **lawfulness of each evidence item**, not collection equality: a recorded nomination that gains an additional *lawful* item (commissioned kind, non-empty observation, external source) replays successfully, because the identity of record is invariant to evidence content (RC-1) and every item of the expanded collection satisfies the floor. Unlawful modifications — posture changes, floor violations, self-sourcing — are refused per §2. Evidence: `TestRATE5F5ReplayFabricatesMaturity` lawful-expansion sub-case (PASS).

## 4. Deep-copy discipline at replay

The replayed copy deep-copies the nomination: `replayed.Maturity = cloneMaturityNomination(candidate.Maturity)` — the replayed evidence slice is independently owned, never aliased to the recorded candidate or the handler (D2 pack §3, boundary 3). Evidence: `TestRATE5G3ReplayReproducesCandidate` (PASS — slice identity asserted distinct).

## 5. Historical replay (RAT-E5-D3)

A historically recorded maturity candidate replays to an equivalent reconstruction on a fresh runtime: `TestRATE5D3HistoricalReplay` (PASS) re-dispatches the same stimulus envelope against a rebuilt runtime and asserts the reproduced candidate matches the recorded one field-for-field, with the evidence collection carried verbatim.

## 6. What replay still refuses

The maturity limb is additive to the WS-E-3/WS-E-4 replay refusals, all of which remain in force: identity/intake reproduction failures (`WS-E3-R1`), missing attribution (`HR-5`), uncommissioned re-evaluation triggers (`WS-E4-T1`). The replay surface therefore fabricates nothing: no lineage, no attribution, no nomination, no evidence, no posture.

*End of WS-E-5-D3.*
