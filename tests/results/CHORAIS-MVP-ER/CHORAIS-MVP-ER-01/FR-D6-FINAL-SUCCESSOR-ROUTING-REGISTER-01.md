# D6 — Final Successor Routing Register 01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 (ISSUED)
**Deliverable:** FR-D6
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Classification:** Governance/routing research — consolidated routing register; no successor activated, no ECOS-G opening, no implementation, no owner invented

---

## 1. Final routing register (consolidated from FR-D2/FR-D3/FR-D4/FR-D5)

| # | Item | Class | Proposed receiving destination (candidate, NOT activated) | Owner | Status of the item itself | Key evidence |
|---|---|---|---|---|---|---|
| R1 | **WS-8** MCP and External Capability Integration | Partially overlapping several established responsibilities (FR-D2 §3) | Existing Chorais MCP layer (capability-level) + **ECOS-H** (transport, ratified unopened) + **ECOS-J** (plugin/tool governance, ratified unopened); ECOS-G evidenced NOT a destination; F:18/I excluded | **OWNER DESIGNATION PENDING** (rows 2-4 of FR-D2 §4) | NOT STARTED | FR-D2 §1/§4; DECISION-PACKAGE L387; CLARIFICATION L120-172; register R-01/R-02/R-27/R-30 |
| R2 | **WS-10** Lattice Knowledge Integration | Coverage split: Lattice-side capabilities implemented (estate); network exposure planned+gated (ECOS-F); Chorais-side consumer work NOT OWNED | Estate → **ECOS-F** (Knowledge Runtime; F:17 paused/F:18 trust-only); consumer residuals → **separate future Chorais-side commissioning** (destination: Authority decision) | Estate: ECOS-F recorded. Consumer residuals: **OWNER DESIGNATION PENDING** | NOT STARTED (Chorais side) | FR-D3 §2/§3/§4; destination assessment §D5 (zero cross-refs); AG-4 gate; sibling-repo inspection |
| R3 | **WS-11** Understanding Continuity and Reuse | Explicit HIGH-VISIBILITY FUTURE CONCERN `MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01` | **Destination open** — DX/RC/ECOS-F-successor boundaries assessed without bulk assignment (FR-D4 §3) | **PRIMARY OWNER: AUTHORITY DESIGNATION PENDING** | OPEN / NOT COMMISSIONED — registration proposed as **R-33** (catalogue position pending Authority ratification; formal FCQR registration requires separate governance approval) | FR-D4 §2/§3/§4; Instrument B §B4; register R-30..R-32 precedent |
| R4 | Residue: Option C knowledge-capability set | Reconciled into R2/R3 mappings (no element dropped/duplicated) | Per element: estate rows → ECOS-F; consumer rows → WS-10 residuals; reuse → WS-11 subjects | Follows receiving lanes | Preserved | FR-D5 §2; charter L30 |
| R5 | Residue: WS3-D advanced memory semantics | Separate advanced-semantics concern — preserved distinct from R3 | Unchanged (existing disposition) | Unchanged | Preserved | FR-D5 §3 |
| R6 | Residue: WS3-D Lattice admission | Aligned to WS-10/ECOS-F posture (cross-reference, not transfer) | R2 consumer residuals + R-02 destination | Follows R2 / R-02 | Preserved | FR-D5 §4 |
| R7 | Dependencies: D10 constraint, certified-surface events, AG-4, D-5 pause, WS-7 guarantees, R-01/R-02/R-27/R-30 | Binding dependencies carried | As per FR-D5 §5 table | As recorded | All preserved | FR-D5 §5 |

**Register-level rule:** every unsettled owner in R1-R3 is recorded as OWNER DESIGNATION PENDING; no receiving destination is activated by this register; successor routing is not successor activation (MVP-PC-D4 §5 rule 4).

## 2. Explicit Authority decision points

| ID | Decision | Where evidenced | Options |
|---|---|---|---|
| D-FR-1 | **Ratify R-33** — append the FR-D4 §4 addendum to `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (next free number R-33) | FR-D4 §4 (proposal text) | Ratify / amend / reject; separately approve any FCQR (R-NN) registration — catalogue change requires its own governance approval |
| D-FR-2 | **WS-8 owner designation** — destination-establishing act(s) for the ECOS-H transport lane and the provider-binding governance owner (also resolves R-27, and per the FC-2 hold row, adjudicates FC-2) | FR-D2 §4 rows 2-4; register R-27/FC-2 rows | Designate owner per lane / defer with recorded trigger / combine into one destination act |
| D-FR-3 | **ECOS-J commissioning posture** for plugin/tool governance (R-01/R-02 destinations + WS-8 row 3) | FR-D2 §4 row 3; register L14-50 | Commission ECOS-J / alternative corrective commission / defer |
| D-FR-4 | **WS-10 consumer residual destination** — where the four Chorais-side consumer items (FR-D3 §4) are commissioned, and whether inside or outside ECOS | FR-D3 §4; FR-D6 §1 R2 | Future Chorais-side commission / ECOS-anchored act / defer with trigger |
| D-FR-5 | **WS-11 destination + owner** — designate destination (or assessment programme) for MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01 and its primary owner | FR-D4 §3 boundary matrix | DX candidate / RC lens / ECOS-F successor / hybrid or new destination-establishing act |
| D-FR-6 | **Stale-record dispositions** — the read-only variances in §3 below (esp. destination-assessment "WS-8" numbering) | §3 | Authorise correction record / annotate / leave as historical with pointer |

Decision points D-FR-1..D-FR-6 are recorded for the Authority; none is decided by this register. They complement (do not supersede) the MVP-PC decision register D-PC-1..D-PC-8.

## 3. Stale and conflicting records surfaced (read-only, not actioned)

1. **Destination-assessment numbering conflict:** `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/ASSESSMENT-PACKAGE.md` §D5 uses "WS-8" for **Lattice** integration (pre-proposal numbering); current ratified numbering is WS-8 = MCP, WS-10 = Lattice (tranche-map L5). Already flagged by MVP-PC-D2 as a variance; re-surfaced here as D-FR-6. Not corrected.
2. **FCQR R-4 (Stream H) staleness:** FCQR records Stream H "ECOS OPEN · DORMANT" while `.fugue/state/ecos/active-tranche.md` records F:17 OPEN · implicitly PAUSED (D-5). Surfaced by MVP-PC-D3 (D-PC-4) as a read-only refresh proposal; remains unactioned; re-surfaced here.
3. **MVP-PC-D3 path citation variance:** MVP-PC-D3 cites `.fugue/state/ecos-f/`; the actual ECOS-F state directory is `.fugue/state/ecos/` (verified this session). Cosmetic citation variance in a recorded deliverable; not corrected.
4. **Tranche proposal provenance limitation:** `CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01` not preserved standalone (WS5-ASSESSMENT-DELIVERABLES-01.md L21; MVP-PC-D2 §0) — WS-8/10/11 texts reconstructed from secondary instruments throughout FR-D1..D5, with quotes at cited lines.
5. **CLE crosswalk "WS-9 desirable" variance:** recorded and NOT adopted (Instrument A confirmed WS-9 ESSENTIAL); carried here only as context for the Sequence-E desirable classification of WS-8/10/11.

## 4. Non-effects declaration (binding on this commission)

1. **No successor activated:** no ECOS tranche (G/H/I/J, F:17, F:18) is opened, resumed, chartered or commissioned; naming a destination is not activation.
2. **No ECOS-G opening:** ECOS-G remains NOT opened, NOT chartered; its P-1/P-2/BC-5 gates and D-10 Authority-reserved opening are untouched.
3. **No implementation:** no product code, grammar, transport, contract, API, manifest or pin change; WS-8/WS-10 remain NOT STARTED; WS-11 remains NOT COMMISSIONED.
4. **No owner invented or transferred:** all pending owners remain OWNER DESIGNATION PENDING / AUTHORITY DESIGNATION PENDING.
5. **No protected-catalogue change:** no FCQR file, register, or `.fugue/state/*` file modified by this executor; R-33 exists only as proposal text (FR-D4 §4).
6. **No requirement retired, duplicated or declared implemented:** preserved per FR-D5 §6.

## 5. AC gate evidence

| Gate | Requirement (commission §B6) | Evidence section(s) |
|---|---|---|
| AC-08 | Dependencies reconciled; no requirement retired/duplicated/declared-implemented | §1 (register carries each dependency lane), FR-D5 §5-§6 (detailed reconciliation), §4 (non-effect 6) |
| AC-09 | Final routing register consolidating WS-8/WS-10/WS-11 + residues with proposed destinations and pending owners | §1 (rows R1-R7) |
| AC-10 | Explicit Authority decision points; non-effects: no successor activated, no ECOS-G opening, no implementation | §2 (D-FR-1..D-FR-6), §4 (non-effects 1-6) |

---

*End of FR-D6. Final consolidated routing register; all decisions reserved to the Authority. FR-D7 is NOT written by this executor — it belongs to the parent instrument's recording step after evidence is known.*
