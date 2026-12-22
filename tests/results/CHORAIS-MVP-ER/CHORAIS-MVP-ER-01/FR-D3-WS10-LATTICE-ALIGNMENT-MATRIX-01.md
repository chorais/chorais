# D3 — WS-10 Lattice Alignment Matrix 01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-DESIRABLE-WORKSTREAM-ECOS-AND-FUTURE-CONCERN-ROUTING-COMMISSION-01 (ISSUED)
**Deliverable:** FR-D3
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Classification:** Governance/routing research — WS-10 remains NOT STARTED; Lattice estate existence is NOT equated with WS-10 implementation; no consumer work commissioned

---

## 1. WS-10 original requirement (preserved; source locations)

| Element | Source | Text |
|---|---|---|
| Work unit definition | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` L5 | "WS-10 Lattice Knowledge Integration (desirable)" — Sequence E |
| Desirable classification | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` L29 | "Desirable late-stage (not core-completion-blocking): … WS-10 Lattice Knowledge Integration …" |
| Charter Option C set | `.fugue/history/CHORAIS-MVP-ER/programme-charter.md` L30 | *"Option C knowledge capabilities (Chorais-to-Lattice integration, knowledge discovery, assertion classification and admission, synthesis, Engram construction, understanding reuse) are preserved as desirable late-stage extensions … SHALL NOT block acceptance of the core Chorais MVP"* |
| Tranche-opening act | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01.md` L53 | *"Lattice knowledge integration and understanding continuity remain desirable late-stage extensions."* |

Provenance note: accepted tranche proposal not preserved standalone (known limitation, FR-D2 §1); WS-10 text quoted from secondary instruments at the cited lines.

## 2. The Lattice estate (what exists)

Inventoried in FR-D1 §6/§9; summarised here with the distinctions that matter for WS-10:

| Estate element | Evidence | Status relevant to WS-10 |
|---|---|---|
| Lattice substrate code (Go) | Sibling repo `/Users/calum.shaw-mackay/dev/lattice` — `internal/` (assertion, discovery, fabric, certify, confidence, determination, exchange, fidelity, …), `cmd/` (lattice, lattice-exchange, understanding, semantic-matrix, conformance, …), `sdk/`, `contracts/` | REALISED (sibling-repo inspection, read-only) |
| Lattice realisation validation | `AUTHORITY-ECOS-F-15-LATTICE-REALISATION-VALIDATION-01.md` + LRV-* files (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`); WS-D preservation commit `47facab` | VALIDATED at ECOS-F:15 |
| Stage-F capabilities at L1+L2 (in-process CLI/SDK) | `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/ASSESSMENT-PACKAGE.md` §D5 L80-84, L210-243: RegistryHub, Pathfinder, Synaptic, Synthesis, assertion admission, perspective-conditioned understanding, engram construction/persistence/retrieval REALISED | REALISED in-process |
| Network service exposure | Same source: ABSENT — AG-4-gated by design (SDK-SEAM-01); `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` L251 (P5 Service Interfaces blocked by AG-4) | NOT AVAILABLE |
| Knowledge-runtime services on Lattice (ECOS-F:17 WS-G) | `WSG-*.md` in `ECOS-F/Tranche-17-Applications-Trust/` (RegistryHub, Pathfinder, Synthesis, Synaptic, Engram candidates, preservation/replay); Engram refs in `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01.md` | Executed; F:17 OPEN + implicitly PAUSED (D-5), closure pending |
| Chorais→Lattice consumption | Destination assessment §D5 L210-243: **ABSENT both directions — zero cross-references**; re-confirmed: no Chorais-side consumer obligation found in any ratified ECOS scope | NOT IMPLEMENTED, NOT OWNED |

**The binding caution (commission §B3) is evidenced:** the Lattice estate exists and is validated, but **no WS-10 capability is realised on the Chorais side** — Chorais does not consume, admit, classify or reuse Lattice knowledge anywhere in the codebase or ratified records. Estate existence ≠ WS-10 implementation.

## 3. WS-10-to-ECOS-F coverage matrix

| WS-10 / Option C capability | Status class (commission §B3) | Evidence | Receiving destination |
|---|---|---|---|
| Knowledge discovery (Lattice) | **Already implemented** (Lattice side, in-process) | Sibling repo `internal/discovery`, `cmd/` ; F:15 LRV | ECOS-F (Knowledge Runtime) — operates the estate |
| Assertion classification and admission (Lattice) | **Already implemented** (Lattice side) | Sibling repo `internal/assertion`, `internal/certify`; destination assessment §D5 | ECOS-F |
| Synthesis (Lattice) | **Already implemented** (Lattice side) | `internal/` synthesis surface; WS-G Synthesis service (`WSG-*.md`) | ECOS-F |
| Synaptic / Engram construction, persistence, retrieval | **Already implemented** (Lattice side) | Destination assessment §D5 L210-243; WS-G Engram candidates; sibling repo cmd/understanding | ECOS-F |
| Perspective-conditioned understanding | **Already implemented** (Lattice side) | Destination assessment §D5 | ECOS-F |
| Network/service exposure of Lattice capabilities | **Planned within ECOS-F, gated** — AG-4 blocks P5 Service Interfaces; F:18 owns WS-S trust foundations first | `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` L251, L238-249; F:15 SDK-SEAM-01 | ECOS-F (F:18 → later service exposure); no Chorais work |
| **Chorais→Lattice integration (consumer side): binding, admission invocation, retrieval, perspective requests** | **Consumer integration work NOT YET OWNED** — zero cross-references; no ratified ECOS tranche carries a Chorais-consumer obligation | Destination assessment §D5 (zero cross-refs); FR-D1 §10 gap table | **Separate future commissioning required** — candidate Chorais-side successor work (destination: Authority decision; no tranche assigned here) |
| Understanding reuse (Chorais side of Option C) | **Dependent on future knowledge/governance decisions** — overlaps WS-11's concern statement (continuity/reuse/provenance); not a WS-10 engineering item alone | Charter L30; Instrument B WS-11 parameters (active-tranche `:24` entry) | WS-11 FC `MVP-FC-WS11-UNDERSTANDING-CONTINUITY-01` (FR-D4) + ECOS-F knowledge foundations |
| Knowledge provenance and admission contracts (Chorais-side provenance of admitted knowledge) | **Dependent on governance decisions** — admission-refusal semantics already a recorded concern (R-02 · RC-P4-1 → ECOS-J or bridge diagnostic) | `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` R-02 L14-50 | ECOS-J (or corrective commission) for refusal semantics; Chorais consumer commissioning for invocation-side provenance |

## 4. Residual Chorais-side consumer work requiring separate future commissioning

Derived from the coverage matrix (all items NOT commissioned by this deliverable):

1. **Chorais→Lattice consumer seam** — bind Chorais execution to Lattice capabilities (discovery query, assertion admission, synthesis/engram retrieval) with deterministic identity and governance evidence. No contract, API or seam exists today (zero cross-references).
2. **Knowledge admission invocation semantics on the Chorais side** — what Chorais sends, how refusals surface (aligning with R-02), and how provenance is carried (aligning with envelope `replay_metadata`/`replay_sealing_contract` patterns, `docs/providers/mcp_envelopes.md` — pattern adjacency noted, INFERRED not ratified).
3. **Retrieval/perspective consumption contracts** — how Chorais stages consume perspective-conditioned understanding without vocabulary bypass (D10 constraint applies by analogy; INFERRED — the D10 text binds WS-8 explicitly, not WS-10).
4. **Consumer-side acceptance requirements** — future commission must define Chorais-side acceptance evidence (replay, attribution, CIET) for any knowledge-consumption surface, per existing Chorais governance conventions.

These four items constitute the **residual WS-10 scope** that neither ECOS-F nor any ratified Chorais obligation currently owns. They require a separate future commission instrument; this register records the need without commissioning it.

## 5. WS3-D Lattice admission residue alignment

Source: `MVP-PC-D2-REMAINING-DESIRABLE-MILESTONE-INVENTORY-01.md` residue table; WS-3 design evidence `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/workstreams/WS-3/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D7-memory-persistence-integration-design.md` (file existence verified this session; contents not re-read for this deliverable — contents INFERRED from MVP-PC-D2's recorded residue classification).

- WS3-D **Lattice admission** was recorded as *outside mandatory WS-3 acceptance* → aligns to **WS-10 / ECOS-F**. Confirmed alignment: the Lattice admission capability itself is realised (ECOS-F/Lattice, §3 row 2); the Chorais-side admission invocation is residual consumer work (§4 item 2). No conflict found.
- WS3-D **advanced memory semantics** is a separate advanced-semantics concern — reconciled in FR-D5 §3, not in this matrix.

## 6. Non-effects and cautions

1. **WS-10 remains NOT STARTED.** No consumer work, seam, contract or invocation is authorised by this matrix.
2. **ECOS-F:17/F:18 untouched** — this matrix does not resume F:17, open F:18, or activate any ECOS tranche. F:17's operative gate remains the MVP disposition (D-5).
3. **No assumption of coverage:** §3 deliberately splits Lattice-side capability (implemented) from Chorais-side consumption (absent/unowned). No WS-10 requirement is declared implemented by virtue of the estate's existence.
4. **No owner invented:** the §4 residual work has **no recorded owner**; its destination is reserved to the Authority (FR-D6 decision point).
5. **AG-4 unchanged:** network service exposure remains design-gated; nothing here pre-commits P5 Service Interfaces.

## 7. AC gate evidence

| Gate | Requirement (commission §B6) | Evidence section(s) |
|---|---|---|
| AC-04 | WS-10-to-ECOS-F coverage matrix + residual Chorais-side consumer work requiring separate future commissioning; estate ≠ implemented caution honoured | §3 (full coverage matrix with status classes), §4 (residual consumer items 1-4), §2 (the evidenced caution), §5 (WS3-D alignment), §6 (non-effects) |

---

*End of FR-D3. Alignment analysis only; no WS-10 work commissioned, no ECOS tranche activated, no consumer contract designed.*
