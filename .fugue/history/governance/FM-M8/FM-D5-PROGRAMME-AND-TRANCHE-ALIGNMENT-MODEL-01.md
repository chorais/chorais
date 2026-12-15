# FM-D5 — Programme and Tranche Alignment Model

Commission §5 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED MODEL (no rule created by this document; generalisation prepared for the FM-M8 amendment, FM-D10).

## 1. Core Answer to the §4 Question (summary)

A project working artefact is **recognised** by the existing PWA/record-class semantics, **classified** by assessment labels (W-A..W-I, WR-D4 pattern — labels only, never lifecycle states), **owned** by its authoritative programme via a live ownership record (state domain, programme registry row, or commission identifier — never filename inference, WR-D3 pattern), and **associated** with a tranche only through formal commissioning into that tranche's workstream lifecycle. Work and evidence then follow the tranche's session-log and record-location rules, and end their life through the preservation/retirement pattern (FM-D7).

## 2. Association Scenarios (commission §5)

| Scenario | Governing treatment | Binding source today | Proposed rule (FM-D10) |
|---|---|---|---|
| S-1 Existing open tranche | Work units enter **only** via an Authority commission naming the workstream (R-17-4 serial commissioning); recording via that tranche's session log + governed evidence locations; open tranche is **not** automatically owner of every related artefact — ownership follows the commission's scope and the artefact's origin | Work Model L77–80; R-17-4; WS-5 recording determination C-1..C-3 | A-1, S-1..S-3 |
| S-2 Existing closed tranche | A closed tranche is **not reopened** to preserve evidence; preservation into its history node requires an explicit Authority act and is byte-faithful + additive (D-ACT-1 evidence: pre-existing records 0-modified) | Ratified Records mutability (Governance Core §8); D-ACT-1 gates | H-1..H-4, R-1..R-3 |
| S-3 Existing programme without an open tranche | Artefacts route to the owning programme's authority as a **decision input**; no implicit tranche creation; a new tranche opens only via the tranche-open lifecycle with its own commissioning (existence of a work directory never justifies a tranche — commission §5 principle 3) | Registry discipline R-1..R-6; tranche-open lifecycle | T-1, T-2 |
| S-4 Separately owned active programme | Cross-programme material returns to the owning programme under owner-governance approval (D-ACT-2 gates D2-G1..G10); no transfer by proximity; open status of another tranche is unaffected | D-ACT-2; active-tranche confirmation §3–4 | X-1..X-4 |
| S-5 Uncommissioned future tranche | Artefacts relating to it remain project working artefacts (PWA semantics) or route to the future-concern register; routing is **not** commissioning (commission §5 principle 5); no tranche may be treated as active merely because its artefacts exist | Future-concern process; PWA-2/3 | F-1 |
| S-6 Unresolved or disputed owner | Retain **without mutation** in current location; classify W-I (ownership unresolved); return as an Authority decision input; never guess ownership from naming (WR-D3 discipline) | WR-D4 W-I; D-ACT-2 (DEMO-AL-MINI-1 held) | O-1 |

## 3. Concurrent-Existence Clarification

Multiple programmes and tranches may be open concurrently (CHORAIS-MVP-ER-01 and ECOS-F:17 both OPEN · ACTIVE — registry OPEN section); open status confers **no blanket implementation authority** (R-17-4; active-tranche confirmation §4). Alignment model consequence: an artefact's presence in a multi-tranche estate never implies multi-tranche ownership; each association is per-commission.

## 4. Tranche-Creation Criteria (FM-WA-08)

A new tranche is justified only when all of: (a) an owning programme exists or is established via programme-open; (b) an Authority commission defines scope, acceptance and completion; (c) serial-commissioning discipline permits opening (R-17-4 and successors); (d) no existing open tranche is the correct home under S-1. The completed D-ACT-1 tranche-grouped layout (`.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/workstreams/…`) is the historical-promotion consequence of tranche identity, never a trigger for creating one.

## 5. Ownership Establishment (FM-WA-06)

Ownership is established, in precedence order, by: (1) a live Authority commission naming the artefact population; (2) the owning programme's authoritative state domain records; (3) the programme registry (derived, non-authoritative — R-1/R-4); (4) the future-concern register (for deferred material). Filename or directory naming is never ownership evidence (WR-D3: all populations attributed via live state domains, registry and commission identifiers).

## 6. Acceptance

FM-WA-06 PASS · FM-WA-07 PASS · FM-WA-08 PASS. Proposed rules A-1, S-1..S-3, T-1..T-2, X-1..X-4, F-1, O-1 are drafted in FM-D10.
