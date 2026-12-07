# E5-R-D3 — Replay Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D3; ADDENDUM-01 §4 checklist (incl. the mandatory Lawful Expansion finding) -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Replay Model (WS-E-5-D3 pack; ADDENDUM-01 §3 "Eligibility Determination Rules" content reviewed in E5-R-D1/D2)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` maturity limb); `maturity.go` (`maturityViolations` shared determination); `WS-E-5-D3` pack

---

## 1. ADDENDUM-01 §4 checklist — question by question

### Is replay a derivation? — **YES**

`ReplayCandidate` re-derives identity, intake and lineage from the recorded fields (unchanged WS-E-3 machinery of record) and re-validates the maturity nomination of record against the doctrine rules via the **same** shared determination used at production and audit (`maturityViolations(candidate.Maturity, candidate.SignalType, candidate.Handler)` — `candidate.go` L655–662). A replayed maturity candidate is an equivalent reconstruction: identical fields, independently owned slices. Evidence: WS-E-5-D3 §1–2; rules `WS-E3-R1`, `WS-E5-M1/M2`.

### Is replay deterministic? — **YES**

Pure re-derivation over recorded lineage: identity derivation excludes time; the serial deterministic posture (carried WS-E-2 disclosure) is unchanged; identical inputs produce identical replay outcomes — `TestRATE5G3ReplayReproducesCandidate` (PASS) and `TestRATE5D3HistoricalReplay` (PASS: a historically recorded candidate re-dispatched against a rebuilt runtime reproduces field-for-field, evidence carried verbatim).

### Can replay fabricate maturity? — **NO — refused by name**

Four fabrication refusals, each `store.ET1` at surface `candidate-replay`, subject `Maturity Nomination`, suffixed *— replay would fabricate the maturity nomination (RAT-E5-F5)* — `TestRATE5F5ReplayFabricatesMaturity` (PASS):

| Fabrication | Refusal | Rule |
|---|---|---|
| uncommissioned posture (`MaturityHasIncreased`) | refused | `WS-E5-M1` |
| nomination stripped below the evidence floor | refused | `WS-E5-M2` |
| self-sourced evidence item (cites the producing handler) | refused | `WS-E5-M2` |
| fully lineage-consistent identity-only candidate citing no source at all | refused | `WS-E5-M2` |

The final sub-case is decisive for VR-1 at replay: identity alone cannot legitimise a nomination — only the evidence floor can.

### Can replay fabricate lineage? — **NO**

The WS-E-3 replay refusals are unchanged and remain in force: identity/intake reproduction failures (`WS-E3-R1`), intake disposition and candidate-reference checks, `RL-1` durable-witness identifiers. The maturity limb adds no lineage surface. Evidence: `TestRATE5F2CandidateWithoutLineage` (PASS, ledger-level `RL-1` refusal); WS-E-5-D5 §4 (lineage fabrication structurally excluded).

### Can replay fabricate attribution? — **NO**

`HR-5` replay refusal unchanged (WS-E-3 machinery): a replayed candidate without attribution is refused (`candidate.go` replay limb, unchanged; `TestRATE3F2CandidateWithoutAttribution` PASS, unmodified WS-E-3 battery).

### Is lawful expansion treated correctly? — **YES — see the mandatory finding (§2)**

A recorded nomination that gains an additional **lawful** item replays successfully (`TestRATE5F5ReplayFabricatesMaturity` lawful-expansion sub-case, PASS); every unlawful modification is refused per §1. Evidence: WS-E-5-D3 §3; VR-6 satisfied.

## 2. Mandatory finding (ADDENDUM-01 §4) — Lawful Expansion: architecture or implementation behaviour?

**Classification: implementation behaviour, consistent with — but not determined by — the adopted architecture.**

- **What the architecture fixes.** The adopted acts determine identity invariance (RC-1: `CandidateID` derives from family + trigger digest; evidence is not an identity input) and replay as re-derivation over recorded lineage; evidence carriage is verbatim (RL-1 posture). Nothing in any adopted act states whether replay must enforce **collection equality** between a presented nomination and the ledger record.
- **What the implementation does.** Replay validates the **lawfulness of each evidence item** (posture → type → floor → kind → observation → source → non-self-source), not collection equality. An added lawful item is therefore indistinguishable from a lawful recorded state and replays; a dropped, replaced-with-unlawful, self-sourced or sourceless item is refused.
- **Consequence, honestly stated.** Replay **cannot detect** the addition of a lawful evidence item to a presented nomination. This does not fabricate identity, lineage, attribution or posture, and does not alter de-duplication or governance intake; the added item is itself subject to the full evidence rules. But a consumer relying on replay to prove *collection equality* with the originally produced nomination would be relying on a guarantee the implementation does not make.
- **Tightening path.** Collection-equality enforcement (comparing the presented nomination against the ledger record at replay) is implementable within the existing replay surface without architectural contradiction — it would strengthen RAT-E5-F5 further. The Authority may direct it as a condition or record the present posture as accepted.

| # | Finding | Class |
|---|---|---|
| D3-F1 | Lawful evidence expansion replays by per-item lawfulness validation; collection equality is not enforced at replay — recorded above as implementation behaviour with an explicit tightening path | DISCLOSED ACCEPTABLE DIFFERENCE |

## 3. Findings

No REPLAY DEFECT identified. One finding (D3-F1), classified above, carrying the ADDENDUM-01 §4 mandatory record.

*End of E5-R-D3.*
