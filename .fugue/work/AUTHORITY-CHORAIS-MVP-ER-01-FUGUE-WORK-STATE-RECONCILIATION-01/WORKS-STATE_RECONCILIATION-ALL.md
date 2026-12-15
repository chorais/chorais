# WR-D1 — Fugue Work-State Governance and Lifecycle Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§3, §19)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Implementation authority:** NONE (read-only; no file moved, deleted, rewritten or retired under this assessment)

## 1. Governing sources inspected

Every relocation rule proposed in this package cites one of the following authoritative sources. No rule is invented.

| # | Source | Governs |
|---|---|---|
| G1 | `.fugue/work/README.md` — established by **ADR-SKILLS AS-T2-D1** (Repository Bootstrap, 2026-11-04), implementing ratified AS-T1 baseline D4 (DA-1, DA-2) and D5-4 rules **PWA-1…PWA-8** | The `.fugue/work/` surface itself: purpose, ownership, standing rules |
| G2 | `.fugue/work/adr-candidates/README.md` — ADR-SKILLS AS-T2-D1, implementing AS-T1 D5-3 (**CM-1…CM-5**) and PWA rules | The ADR candidate surface: lifecycle, ownership, promotion |
| G3 | **Fugue Governance Core v1.7** (`.agents/skills/fugue-governance/SKILL.md`), §7 History Root, §8 Record-Class Model, §9 Lifecycle Rules, §10 Mutation Discipline | Record classes, promotion, protection, mutability, archive/ protection |
| G4 | FM-M5 (Dormancy/Registry) as applied — `.fugue/programmes/INDEX.md` discipline R-1…R-6 | Programme discovery and state-domain precedence |
| G5 | Fugue ADR lifecycle skills (`adr-lifecycle`, `adr-quality`, `adr-draft`, `adr-governance`) and CM-1…CM-5 conventions | ADR candidate states and promotion mechanics |
| G6 | Fugue future-concern conventions — `.fugue/future/fcqr/INDEX.md`, `FCQR-CURRENT-STATE.md`, FCQR allocation procedure | Future-concern records and currency |
| G7 | XM8 preservation conventions — `.fugue/preservation/` and the XM8 lockdown/re-freeze instruments | Immutable manifest and drift-ledger records |
| G8 | FM-M6 future concern (`.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`, via work README) — **not implemented** | Project-scope formalisation (the very governance that would define work-state disposition at scale) |

## 2. What the work surface IS (verbatim positions)

From G1: `.fugue/work/` is the **Project Working Artefact Surface** — "the transient stratum between informative Project Artefacts and Programme Working State: in-flight, project-scoped work products **awaiting disposition by an external authority**."

From G1 (PWA-6, CR-05): only an **explicit external authority act** dispositions work-surface artefacts.
From G1 (PWA-2, PWA-7): artefacts are **project-scoped**; ownership **never depends on the liveness of any programme**.
From G1 (PWA-3, PWA-8): nothing here is programme state or programme records; no Governance Core record-class amendment is created by this surface.

From G3 (§8): Programme Records are authoritative history; **promotion** is the one-way act of copying content from working state into programme records; after promotion the programme record is authoritative and the working-state copy is a staging mirror. `archive/` is always protected, never modified.

## 3. Findings

**F1 — The decisive governance finding.** Existing Fugue governance defines *creation* of the work surface (G1) and *protection* rules (G3 §9/§10), but **no established Fugue lifecycle procedure defines a work-directory archival, relocation or retirement transition**. The only disposition mechanism named in the governing sources is the PWA-6/CR-05 **explicit external authority act**. Consequently:
- every proposed relocation, archival and retirement in this package is **permitted only after a specific Authority act** (Commission §16 taxonomy);
- none is "already permitted by existing governance";
- none is invented as a new convention — the Commission's §3 mandatory safeguard is honoured by routing every action through the PWA-6 act mechanism.

**F2 — FM-M6 gap.** The governance that would formalise project-scope/work-state disposition (FM-M6) is recorded as an unimplemented future concern (G1 "What this surface is NOT" §; G8). This assessment therefore operates **within** the existing PWA framework and does not pre-empt FM-M6.

**F3 — Promotion asymmetry.** G3 §8 defines promotion *into* programme records, and G1 PWA-7 decouples work ownership from programme liveness. Together these mean: closing a workstream (WS-1/WS-3/WS-4 CLOSED) creates **historical value** but confers **no relocation permission** — exactly the Commission's §2 governing principle. The authoritative programme-history copies of dispositions already exist (`.fugue/history/CHORAIS-MVP-ER/programme-history/`); the work directories hold the **evidence corpus** those dispositions cite.

**F4 — Reference density is high.** WR-D8 measures citations of each top-level work entry across authoritative surfaces (history, state, future, programmes registry, docs): every MVP population is cited by 1–9 records; `REGISTRY-ARCHITECTURE/` by 195; `adr-candidates/` by 103; `tranche-candidates/` by 95. No population is unreferenced. A move without reference mapping would invalidate accepted evidence chains (Commission §12 mandatory principle).

**F5 — No active MVP execution requires the estate.** With WS-3 CLOSED (confirmation recorded 2026-12-15) and WS-5 unopened, no MVP commission is open. Active-lifecycle populations are: `adr-candidates/` (CM lifecycle, project-owned), and ECOS-owned material (`tranche-candidates/ECOS-F-17/` relates to the ACTIVE ECOS-F:17 tranche).

**F6 — Contradiction check (§5 core).** No contradiction between the work surface's recorded purpose (G1) and observed contents: the estate contains completed evidence (PWA-consistent — awaiting authority disposition), cross-programme material (PWA-2 project-owned, correct), and specialised records (PWA-8-consistent). One drift observation: `.fugue/work.txt` (the inventory baseline cited by Commission §4) records "97 directories, 951 files"; observed 2026-12-15: 954 files + `__pycache__` (2 bytecode files), drift fully explained by post-snapshot additions (WS3-XM8-REFREEZE, WS3-FCQR, WS3-CLOSURE-DISPOSITION, RECONCILIATION commission dirs). Recorded as an observation, not a conflict.

**F7 — Mutation discipline (§10 core) applied throughout.** Housekeeping is proposed, never performed. This entire package is the proposal.

## 4. Confidence

Confidence Score: 88 · Level: HIGH — all governing sources read directly; ownership facts verified against live state domains and the programme registry; reference counts measured mechanically; the F1 finding follows from exhaustive inspection of the named governance surfaces.

Unknowns: whether the Authority intends to issue FM-M6-class formalisation before any archival act (held for clarification in WR-D11 D-ACT-4).
# WR-D10 — Proposed Staged Cleanup and Archival Plan

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§13)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Status:** proposed **assessment waves only** — this plan authorises no execution. Every wave's execution requires the corresponding act from WR-D11.

## 1. Consolidated placement matrix (single matrix, per the Authority's preference)

| Population (top-level) | Class | Proposed action (§16 category) | Authorising act | Mapping required |
|---|---|---|---|---|
| 34 MVP commission dirs (WR-D3 §2, W-B/W-C) | W-B/W-C | **PRESERVE IN HISTORY** (archive with reference mapping; working copies may be retired only after authoritative preservation is verified) | D-ACT-1 | Yes — additive mapping |
| `adr-candidates/` | W-D | **RETAIN IN WORK / FOLLOW SPECIALISED LIFECYCLE** | none — no act needed to retain | No move proposed |
| CAND-0162 evidence dirs (2) | W-D/W-C | **PRESERVE IN HISTORY** via ADR-lifecycle-compatible mapping | D-ACT-1 (with ADR-reference rider) | Yes |
| ECOS-J documentation concern dir | W-D | **PRESERVE IN HISTORY** via FCQR-compatible mapping | D-ACT-1 (with FCQR-reference rider) | Yes |
| MVP residual register commission dir | W-G | **PRESERVE IN HISTORY** (authoritative register stays in state) | D-ACT-1 | Yes |
| `WS3-COMMISSIONING-INPUTS/`, destination-assessment dir | W-G | **ARCHIVE WITH REFERENCE MAPPING** | D-ACT-1 | Yes |
| `REGISTRY-ARCHITECTURE/` (49 files) | W-E | **TRANSFER TO EXISTING OWNER** (closed programme's records) | D-ACT-2 | Yes — 195 citations |
| `adr-extraction/`, `tranche-candidates/ECOS-F-15/16/`, `semantic-matrix-capture.txt` | W-E/W-F | **TRANSFER TO EXISTING OWNER** (ECOS) | D-ACT-2 | Yes |
| `tranche-candidates/ECOS-F-17/` | W-A/W-E | **RETAIN IN WORK** — active ECOS material; ECOS owner governs final disposition | none by this programme | n/a |
| `DEMO-AL-MINI-1` candidate | W-E/W-I | **HOLD FOR CLARIFICATION** (owner confirmation) | D-ACT-2 rider | n/a |
| `__pycache__/` ×2, `.DS_Store` | W-H | **RETIRE SUBJECT TO AUTHORITY** | D-ACT-3 | n/a |
| `tmp-wsb5-preserve/` | W-H | **RETIRE SUBJECT TO AUTHORITY** (ECOS notified) | D-ACT-3 | single-citation mapping |
| `README.md`, `.fugue/work.txt` | W-C | **RETAIN** | none | n/a |

## 2. Staged assessment waves (§13)

| Wave | Population | Key assessment outputs | Gating act |
|---|---|---|---|
| 1 — Closed MVP workstreams | WS-1, WS-3, WS-4 dirs (19 dirs) | Evidence-corpus preservation; citation mapping | D-ACT-1 |
| 2 — Completed corrective commissions | RC-FCP-1, C-7a, XM8 populations, fixture corpora, standing-pauses, CAND-0162, register-commission, ECOS-J-concern dirs (15 dirs) | Same as Wave 1 + XM8/ADR/FCQR riders | D-ACT-1 |
| 3 — ADR and future-concern reconciliation | `adr-candidates/` + CAND-0162 + ECOS-J concern dirs | Lifecycle reconciliation (WR-D6); ADR surface untouched | D-ACT-1 riders |
| 4 — Cross-programme material | REGISTRY-ARCHITECTURE, adr-extraction, tranche-candidates (15/16), semantic corpus, DEMO candidate | Owner-governance transfer with mapping | D-ACT-2 |
| 5 — Reproducibility & temporary material | W-H candidates + retention confirmation of the reproducibility spine | Retirement checklist; retention verification | D-ACT-3 |

Sequencing principle: **Wave 3's reconciliation is complete as assessment** (WR-D6); Waves 1–2 may be consolidated into a single execution order under D-ACT-1; Wave 4 must not begin until owner approvals are recorded; Wave 5 is independent and smallest.

## 3. Execution-safety rails (for any future executing act)

1. Every execution wave begins by re-verifying WR-D2 digests (WR-18 repeatability).
2. No wave deletes before its destination preservation is verified (Commission §7 principle).
3. Mapping files are additive and attributable; no historical document is rewritten (Commission §12).
4. ECOS-F-17 material is excluded from every wave's actionable set while ECOS-F:17 is live.
5. Each wave produces an execution record analogous to the XM8 re-freeze record (pre/post digests, mapping, deviations).
# WR-D11 — Required Authority Acts and Governance Decision Register

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§15, §17)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Design:** per the Authority's stated preference, a **consolidated decision register of four narrow acts** — not dozens of per-file proposals. Every action's authority class follows WR-D1 F1: **permitted only after a specific Authority act** (PWA-6/CR-05).

## D-ACT-1 — MVP Completed-Evidence Archival Act

| Field | Entry |
|---|---|
| Decision category | PRESERVE IN HISTORY / ARCHIVE WITH REFERENCE MAPPING |
| Scope | 34 MVP commission directories classified W-B/W-C/W-G (WR-D4 §1) + CAND-0162 and ECOS-J-concern evidence dirs with ADR/FCQR reference riders |
| Effect | Preserve each population into authorised MVP programme-history locations with an additive old→new reference mapping; working copies retired **only after** destination preservation is digest-verified |
| Preconditions | WR-D2 digest baseline; per-population citation inventory (WR-D8 JSON); mapping files additive and attributable |
| Authority class | After-act (required) |
| Held separately | XM8 pre-edit manifest copy and RC-WS4-6 baseline are excluded from any retirement and carried forward intact |
| Risk if not issued | Estate continues to grow as the default; governance clarity deferred (no evidence at risk) |

## D-ACT-2 — Cross-Programme Transfer Act (owner approval required)

| Field | Entry |
|---|---|
| Decision category | TRANSFER TO EXISTING OWNER |
| Scope | `REGISTRY-ARCHITECTURE/` (49 W-E files + 1 W-G draft, 195 citations) → closed programme's records; `adr-extraction/`, `tranche-candidates/ECOS-F-15/16/`, `semantic-matrix-capture.txt` → ECOS records |
| Owner approvals required | REGISTRY-ARCHITECTURE owner-governance (closed programme); ECOS owner. **ECOS-F-17 material explicitly out of scope while ECOS-F:17 is live** |
| Riders | DEMO-AL-MINI-1 owner confirmation (HOLD FOR CLARIFICATION); REGISTRY-ARCHITECTURE draft handled by archive-mapping, not deletion |
| Authority class | After-act (required); prohibited without owner approval |
| Risk if not issued | Cross-programme material remains in MVP work view; closed-programme material unowned in working state |

## D-ACT-3 — Retirement Act (narrowly enumerated)

| Field | Entry |
|---|---|
| Decision category | RETIRE SUBJECT TO AUTHORITY |
| Scope — exactly three candidates | `WS3-D-MEMORY-.../probes/__pycache__/` (2 bytecode files); `.DS_Store` (work root); `tmp-wsb5-preserve/propagate.py` (ECOS notified; single legacy citation) |
| Individually justified | WR-D9 §3 checklist — no accepted-evidence, concern, baseline, ADR or preservation dependency |
| Total reclaim | ~62 KB of 14.48 MB estate — clarity-motivated, not space-motivated |
| Preconditions | WR-D2 digest re-verification immediately before execution; single-citation mapping for tmp-wsb5 |
| Authority class | After-act (required) — even regenerable bytecode requires explicit permission per PWA-6 |
| Risk if not issued | None material |

## D-ACT-4 — Governance Clarification Hold (FM-M6 / lifecycle gap)

| Field | Entry |
|---|---|
| Decision category | HOLD FOR CLARIFICATION |
| Subject | WR-D1 F1/F2: no established Fugue lifecycle defines work-directory archival/relocation/retirement transitions; FM-M6 (project-scope formalisation) is unimplemented |
| Question for the Authority | Whether D-ACT-1..3 should execute under the existing PWA-6 act mechanism (this package's assumption), or whether FM-M6-class formalisation should be commissioned first so future dispositions inherit an established convention |
| Effect | No action blocked in principle — D-ACT-1..3 are fully specified under the existing mechanism; the hold concerns convention-formalisation sequencing only |
| Authority class | Requires Authority determination; no workaround assumed |

## Register-level verification

| Commission §17 stop condition | Status |
|---|---|
| Governance conflicts with a proposed relocation | None — all actions routed through the only disposition mechanism the sources define (PWA-6) |
| Historical evidence cannot be preserved | No — every population has a verified destination mechanism |
| Ownership disputed | One hold: DEMO-AL-MINI-1 (D-ACT-2 rider) |
| Reference cannot be maintained | None — mapping discipline specified (WR-D8 §3) |
| ADR lifecycle bypassed | No — ADR surface untouched; CAND-0162 history preserved via riders |
| Future concern lost or reassigned | No — WR-D6 verified; no concern touched |
| Closed programme reopened | No — transfers route through records, not activity |
| Preservation manifest requires unauthorised modification | No — WR-D2 is additive evidence, not a modified manifest |
| Artefact unclassifiable without inventing authority | No — one W-I item held for clarification |
| Retirement could remove unique evidence | No — three candidates verified dependency-free |

**No act is recommended for immediate execution.** The register is presented for Authority determination; the safe default until any act issues is full retention in place (WR-D12).
# WR-D12 — Executive Recommendation and WS-5 Readiness Impact

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§15, §18)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Deliverable set:** WR-D1..D12 complete in this directory; supporting data: WR-D2 manifest (JSON+MD), WR-D8 reference-counts JSON.

## 1. Executive summary

The `.fugue/work/` estate was inventoried at **954 files / 43 top-level entries / 14,484,273 bytes** (plus 2 excluded bytecode files), digest-manifested in WR-D2 and classified per Commission §5 without any file being moved, deleted or rewritten. Ownership was verified against live state domains and the programme registry: 34 populations belong to CHORAIS-MVP-ER-01's closed commissions; 8 are cross-programme (REGISTRY-ARCHITECTURE — formally closed; ECOS incl. the **live ECOS-F:17**; one DEMO candidate); the ADR surface and work README are governance-owned.

The decisive governance finding (WR-D1 F1): **no established Fugue lifecycle defines a work-directory archival, relocation or retirement transition** — the only disposition mechanism is the explicit external authority act (PWA-6/CR-05). Every action in the package is therefore classified **after-act**, and none was executed.

## 2. Headline results

| Question | Answer |
|---|---|
| Can the estate be reduced without losing evidence? | Marginally (~62 KB, 3 candidates) — the estate is evidence, not waste |
| Are any populations unreferenced? | No — every population is cited 1–9×; REGISTRY-ARCHITECTURE 195×; adr-candidates 103× |
| Is any unique evidence at risk? | **No** — nothing has moved; XM8 pre-edit copy and baselines are intact |
| Which populations are active? | This commission's deliverables; `adr-candidates/` (CM lifecycle); `tranche-candidates/ECOS-F-17/` (live ECOS tranche) |
| What governance conflict exists? | One: the relocation-convention gap (F1), held as D-ACT-4 |
| Required Authority actions? | Four narrow acts: D-ACT-1 (MVP archival), D-ACT-2 (cross-programme transfer, owner approval), D-ACT-3 (three-item retirement), D-ACT-4 (FM-M6 sequencing hold) |

## 3. Recommendation

1. **Retain everything in place until acts issue.** This is the safe default and imposes no risk: the estate is 14.48 MB of referenced evidence, and retention is already PWA-compliant.
2. Issue **D-ACT-1** when MVP-history preservation is desired — it is fully specified (scope, mapping discipline, XM8/ADR/FCQR riders) and can execute in one wave.
3. Issue **D-ACT-2** only with REGISTRY-ARCHITECTURE and ECOS owner approvals; exclude ECOS-F-17 material while ECOS-F:17 is live.
4. Issue **D-ACT-3** at the Authority's convenience — three dependency-free candidates.
5. Determine **D-ACT-4** sequencing (act-under-PWA-6 now vs FM-M6 formalisation first). This assessment assumed the existing mechanism and pre-empted nothing.
6. **WS-5 commissioning is not blocked by physical relocation** (Commission §18): the estate is inventoried, completed and active material distinguished, preservation obligations identified, and no unique evidence at risk. WS-5 readiness is unaffected by whether D-ACT-1..3 have executed.

## 4. Acceptance-matrix conformance (Commission §14)

WR-01..WR-05: satisfied (WR-D2 inventory; WR-D4 classification; WR-D3 ownership; WR-D1 lifecycle citation; WR-D3 status). WR-06: satisfied (WR-D5). WR-07/08: satisfied (WR-D6 — ADR and FCQR lifecycles untouched). WR-09: satisfied (WR-D9). WR-10: satisfied (WR-D8 + mapping plan). WR-11: satisfied (existing locations only, WR-D10 matrix). WR-12: satisfied (three candidates individually justified). WR-13/14/15: **verified — no file moved, deleted or rewritten; no programme reopened; nothing modified outside this commission dir and the additive tranche-record append**. WR-16: satisfied (all actions after-act). WR-17: satisfied — WS-5 remains unopened. WR-18: satisfied — WR-D2 digests are byte-exact recomputable.

## 5. Final posture

FUGUE WORK-STATE RECONCILIATION: COMPLETE (READ-ONLY).
WORK ESTATE: INVENTORIED · CLASSIFIED · OWNERSHIP-VERIFIED · UNCHANGED.
DECISION REGISTER: FOUR CONSOLIDATED ACTS AWAITING AUTHORITY.
WS-5: NOT OPENED — READINESS UNAFFECTED.
CLEANUP EXECUTED: NONE.
{
 "generated": "2026-12-15",
 "root": "fugue:work/",
 "file_count": 954,
 "total_bytes": 14484273,
 "directories": [
  {
   "name": ".DS_Store",
   "files": 1,
   "bytes": 49156,
   "dir_digest_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01",
   "files": 1,
   "bytes": 46442,
   "dir_digest_sha256": "b343aad355c8f5c8ca3d95ad40f4b2d057e108b5a462556421047147a6527f7f"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01",
   "files": 1,
   "bytes": 8492,
   "dir_digest_sha256": "75e3708acd1db82fc6c1272256ab74e9b9cbf46f9f4670d081e77974062b8fca"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01",
   "files": 11,
   "bytes": 53633,
   "dir_digest_sha256": "afecd79cf00234f5cebbaf5b112413210f3b594d1abebaa4b08de1dcf73cf3a0"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01",
   "files": 11,
   "bytes": 106438,
   "dir_digest_sha256": "d3c484c35c5f9788a421d6f10b99a2ba127064c3e54661978622c00ad5e25ea6"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01",
   "files": 1,
   "bytes": 10840,
   "dir_digest_sha256": "00c45b772ceda73f2cff5e3ad964ceaa8e400b9514e72648ea25a057cb54b63a"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01",
   "files": 20,
   "bytes": 96818,
   "dir_digest_sha256": "fba963af871833f748349a9a68c87a91dbdfcc583fd897a00a6e3ef15fdf276e"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01",
   "files": 21,
   "bytes": 60216,
   "dir_digest_sha256": "a4a82928c573bbc52d1a49ce7d43afa39f72d817b15e37a3c24be111e424abe1"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01",
   "files": 12,
   "bytes": 151898,
   "dir_digest_sha256": "05ca2b211fe8f211a12752daeb5695c35fdfbf48b43bcc1b9f04b6662fb7a43c"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01",
   "files": 7,
   "bytes": 76261,
   "dir_digest_sha256": "c334688615915cd041224abdaab50fd0fdb70496053ec474d5089630a66a9c72"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01",
   "files": 17,
   "bytes": 167758,
   "dir_digest_sha256": "85cdcd71138aeff37503b964608a3b207f396f18ba35ca19915a48f4460ae322"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01",
   "files": 31,
   "bytes": 1341103,
   "dir_digest_sha256": "6749ccb4fc8bf9ae0675a0d4f548e93afe2598507a8c31d5730e668db3123463"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01",
   "files": 5,
   "bytes": 72599,
   "dir_digest_sha256": "51437425a943d79947e9fe7d8bd857b9ade28b2c50771576e3937c3c600c0d55"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01",
   "files": 1,
   "bytes": 20234,
   "dir_digest_sha256": "61a823bb3826465d832a919eb3b5892f64e4f6c629d94bf65f0fee4952566b25"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01",
   "files": 35,
   "bytes": 717394,
   "dir_digest_sha256": "9cf0e515586911fa9d956ac616b05d0a97a9a6491311d55c5c679f364b6185b1"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01",
   "files": 1,
   "bytes": 58234,
   "dir_digest_sha256": "2dba0d38c07c8c0f5aa0023f65901dcb0b8afb087b564a4609c7a80cef05b9db"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01",
   "files": 13,
   "bytes": 65077,
   "dir_digest_sha256": "8ef93b563b4cf5457581778962184c7040f2b995a540af5d0264cd41c496bb30"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01",
   "files": 2,
   "bytes": 14197,
   "dir_digest_sha256": "09b2548abe531ecfbe063b1951b0e35ab155a6337e1c569e9a1ccaa5ef089c42"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01",
   "files": 11,
   "bytes": 37470,
   "dir_digest_sha256": "80c98dfd8938863816d7805e8bd4e5730b08580d7d84f4734a90a6c95b9f8656"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01",
   "files": 14,
   "bytes": 70713,
   "dir_digest_sha256": "00995ffab7eb5f4e0cfc090220db8b3cb871bda9c5f673233259f062286983cb"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01",
   "files": 10,
   "bytes": 57494,
   "dir_digest_sha256": "05476b912e59998d64687928d06d06d23fe66cb6f479e029d779f59445fbdbd6"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01",
   "files": 1,
   "bytes": 11041,
   "dir_digest_sha256": "a173639a65c1a991943a622dfc003c3516b577a48dec540593890805d304732c"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01",
   "files": 26,
   "bytes": 146629,
   "dir_digest_sha256": "42fec9d99254d2c0a76211ec2397b17d5882e4b5c95c45f742629194496082c9"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01",
   "files": 12,
   "bytes": 71474,
   "dir_digest_sha256": "f4e831b55ebf7d31c8d7b4e4606a81467ac3c60b1278f90a5d4bf343d1158b49"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01",
   "files": 32,
   "bytes": 221522,
   "dir_digest_sha256": "215bb43c61a681e305b535ddc70b846e651f54c579c8ec61e1ee6e62edb91724"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01",
   "files": 18,
   "bytes": 361652,
   "dir_digest_sha256": "56d69a0f0b77af444f4e4e73e606a53b4dc17705b33868ec8d834393a40fe603"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01",
   "files": 4,
   "bytes": 39535,
   "dir_digest_sha256": "038a48cc33599e23bece16c7bbd90ed73c65b8033cebd0d55198edc70181d6ed"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01",
   "files": 7,
   "bytes": 17592,
   "dir_digest_sha256": "1c730e7c35f5270da237410724465a508f6191669f14ebf8ee35676ce64d93e0"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01",
   "files": 1,
   "bytes": 10332,
   "dir_digest_sha256": "b42a96db9074cbfe5c5f0dc4a4a77aad2b40f3abd3a50b8efb1846e6081393d3"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01",
   "files": 3,
   "bytes": 91794,
   "dir_digest_sha256": "46d81994bf565ee5388c95673763496f2e7e3aad70a2ea08ff44888be9a7535f"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01",
   "files": 8,
   "bytes": 35437,
   "dir_digest_sha256": "9b1d6a8aaf60c488f5012d23c721692ea966cfbaa3dcf7be6f441267ac4b6686"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01",
   "files": 49,
   "bytes": 503670,
   "dir_digest_sha256": "d883063640fcf8ad11caeb0d1e901523a99cd8856b8245f7e9dfcf798ed7b69f"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01",
   "files": 7,
   "bytes": 50787,
   "dir_digest_sha256": "6c9728c386b05c82561242b1a3afdeb28684108972420749a01f9c1b487c63fb"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01",
   "files": 1,
   "bytes": 67620,
   "dir_digest_sha256": "7ad1afe1a69abd37c669bb5d383758bd2bf9b3f32beda1d62eeb89d4eff34aaa"
  },
  {
   "name": "AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01",
   "files": 1,
   "bytes": 67542,
   "dir_digest_sha256": "08ae36bc47e44316f5008e153acf6bc4a53dd5e3439a8a2fee3146f6fe57d1da"
  },
  {
   "name": "README.md",
   "files": 1,
   "bytes": 2345,
   "dir_digest_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  },
  {
   "name": "REGISTRY-ARCHITECTURE",
   "files": 50,
   "bytes": 565722,
   "dir_digest_sha256": "bde7efdb9434970877fb61db24a1572a7f457509e7c225d5347ddd5c5f84d734"
  },
  {
   "name": "WS3-COMMISSIONING-INPUTS",
   "files": 1,
   "bytes": 9096,
   "dir_digest_sha256": "ec9177bc0693c9e3b668b8be5047e573531dac447576e6a029043a444b457c24"
  },
  {
   "name": "adr-candidates",
   "files": 132,
   "bytes": 4465469,
   "dir_digest_sha256": "ef46cf43ad933abcef353431ea548c1001b5d0d90aec23308e50c0e9930972be"
  },
  {
   "name": "adr-extraction",
   "files": 11,
   "bytes": 252600,
   "dir_digest_sha256": "906c1794b6bcf726b9416ac92b94f7a0959a8d98ce1bd6ed122f0bd57bce5989"
  },
  {
   "name": "semantic-matrix-capture.txt",
   "files": 1,
   "bytes": 58334,
   "dir_digest_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  },
  {
   "name": "tmp-wsb5-preserve",
   "files": 1,
   "bytes": 11569,
   "dir_digest_sha256": "d724556213c14996120c5e535625b685a6b31e626123349902d5ace1cc59a1c6"
  },
  {
   "name": "tranche-candidates",
   "files": 361,
   "bytes": 4140044,
   "dir_digest_sha256": "7210fc5627d21e1c06008384c95e5cb64b9a244bfbfd5f71a2aff519b84d4044"
  }
 ],
 "files": [
  {
   "path": "fugue:work/.DS_Store",
   "type": "unknown",
   "bytes": 49156,
   "sha256": "93472da5ab5a21f83e2dd03c3106d07de37ac3ada5900032aa01df6064543394"
  },
  {
   "path": "fugue:work/README.md",
   "type": "document",
   "bytes": 2345,
   "sha256": "8fe91cbc2eccc15eccfbc4bab2dba3bf5d7bf17f98269c43a17fcd9145316d6b"
  },
  {
   "path": "fugue:work/semantic-matrix-capture.txt",
   "type": "text-data",
   "bytes": 58334,
   "sha256": "3c9f125c596132c8df4a4697325871d1cc1292e53502a551d96e0135e1584dfb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/ASSESSMENT-PACKAGE.md",
   "type": "document",
   "bytes": 46442,
   "sha256": "34de0e2c8ff799171365cca30010a7348f60d0a0bd7cb2165a71e76766b59e3a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01/D1-STOP-AND-RETURN-RECORD.md",
   "type": "document",
   "bytes": 8492,
   "sha256": "8be591b844642bb9014fd1f5697edc30b90d38d33fc99fd68cfc2eab519a8ee9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D1-OPENING-BASELINE-AND-SCOPE-RECORD.md",
   "type": "document",
   "bytes": 8500,
   "sha256": "87e83871a9ff4c280591fa7b806650b7ccba7c7c05a04eb9a6e661c2659f001f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D10-AGGREGATE-STRATEGY-PRESERVATION-IMPACT.md",
   "type": "document",
   "bytes": 3307,
   "sha256": "92a5816739d64bc145bce3d2a7d9715a77680346054e65c609a2842c954318cf"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D11-AUTHORITY-COMPLETION-RECOMMENDATION.md",
   "type": "document",
   "bytes": 5590,
   "sha256": "6a48a454b3df65d346c4d0e1617304c1cce19943b5f1bbf66786f580f85322c2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D2-NAMED-AGGREGATE-CORRECTION-REPORT.md",
   "type": "document",
   "bytes": 4920,
   "sha256": "0fb56404a4621ccc0f61d5bc8e6435bb0e0e23c92b3e1bcea5028d1381c144ca"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D3-C7A-ACCEPTANCE-MATRIX.md",
   "type": "document",
   "bytes": 4819,
   "sha256": "e5158a049c73d4d09d2a9d03e15a9519c883fb1335229f1dc3b9549aa96b5d57"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D4-GOVERNANCE-REFUSAL-REPLAY-EVIDENCE.md",
   "type": "document",
   "bytes": 5147,
   "sha256": "d357383f4d98eddb52ddc537a44cde695246376bc5defc6f4e5a3ab5e96204c9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D5-C8A-WS3-ROUTING-RECORD.md",
   "type": "document",
   "bytes": 3682,
   "sha256": "f55724c3d59011c0b37874a1f3b8bf7b8bb5315bce9980aa4ad58f5dcbccb8c0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D6-C8B-WS3-ROUTING-RECORD.md",
   "type": "document",
   "bytes": 4564,
   "sha256": "11935497478c4e5cb4ca644993b9907f40b9b1087fea1ea3f87762391fb86273"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D7-CONSOLIDATED-FUTURE-CONCERN-LEDGER.md",
   "type": "document",
   "bytes": 5767,
   "sha256": "7326258bf7a2f488db22cff91ff73a8546f26eb448d3a83add703a8178cbebeb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D8-FIXTURE-AND-SANITY-REPORT.md",
   "type": "document",
   "bytes": 2688,
   "sha256": "299c4bbb08805745e234d1c15df404fe4c99fcc5315bf55c40622f3b9f289157"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/D9-REGRESSION-FREEZE-DIGEST-REPORT.md",
   "type": "document",
   "bytes": 4649,
   "sha256": "f11bf9e10bf58bb66bc2064c4023f0e1c41133c2e5839c389dbb0c047db5b3b8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-CAND-0162-ALL-DELIVERABLES.md",
   "type": "document",
   "bytes": 53219,
   "sha256": "71d27f1938e77ff5f9ebc315c53caa86043f52a3197e0069ac5b89f6d2bd51e1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D1-CANDIDATE-QUALITY-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 6462,
   "sha256": "47767d93b13bd891dacd61c105b24b610f9bd12eaa94c6595eab316260019cc2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D10-RATIFICATION-READINESS-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 4404,
   "sha256": "5af03824cfa4497f164a372509e26ec328eaa3e9c4dea10ce57b787b8b4efd71"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D2-REC-AD-DECISION-MATRIX-01.md",
   "type": "document",
   "bytes": 12712,
   "sha256": "3fcb1a24a43e451ee404f8d2b55d0dba3e78a86327818b0df2d56351cdd4faed"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D3-RECOVERY-OPTIONS-COMPARISON-01.md",
   "type": "document",
   "bytes": 5184,
   "sha256": "56d17b7ad09b7a98a4bb4d17cd0a8f57c47ee0d6b5f385d3fead9fb150dbd571"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D4-CHECKPOINT-REHYDRATION-CONTRACT-01.md",
   "type": "document",
   "bytes": 4514,
   "sha256": "4ef09de1bee609b546fd10fb8599943028ed2a591fad2a1de4a0cafd00dbb7ef"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D5-GOVERNANCE-AND-SIDE-EFFECT-SAFETY-01.md",
   "type": "document",
   "bytes": 3863,
   "sha256": "ebe31a6f4b4f8f2d27ca110b25af7d57d2903a427595eeeaa0ed995ab08d82e5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D6-CONCURRENT-RECOVERY-SCOPE-01.md",
   "type": "document",
   "bytes": 3514,
   "sha256": "f1d17e0ba5ccf5807fa7f42230f8c506040bb91d34d85cdcb85095d1c13d98c2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D7-ADR-CANDIDATE-COMPATIBILITY-REVIEW-01.md",
   "type": "document",
   "bytes": 4599,
   "sha256": "50e15724cac9cb706032170448f0b663074ac41f1f07e7ac7f1ff334d58c281c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D8-FUTURE-CONCERN-OWNERSHIP-AND-DESTINATION-01.md",
   "type": "document",
   "bytes": 3932,
   "sha256": "e894c323974e8ffba6ca6804d8fb69707b0f3d40dc8d8c2b6fdc66c5550fa25a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/ADR-D9-REVISION-RECORD-01.md",
   "type": "document",
   "bytes": 4035,
   "sha256": "a910db62ef1d854f871e50eae2b579998728ea4d89a31cc588da64685e046f17"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/ADR-LIFECYCLE-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 10840,
   "sha256": "a65b4aad94eb020bec26acbe5b15c077d96c4b75c408a901817e02b3494e1d74"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D1-EXISTING-FIXTURE-AND-COVERAGE-INVENTORY.md",
   "type": "document",
   "bytes": 4969,
   "sha256": "fc0ba2b25f0669b16ad93bb1e34c1b5d5e80315ee51395e27379e9d17707da76"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D10-AUTHORITY-COMPLETION-RECOMMENDATION.md",
   "type": "document",
   "bytes": 3202,
   "sha256": "5544f13d9ef614efe9b8400dbfe73e09c305842d4382aaf41a49120f9a04a3ef"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D2-SANITY-COMMAND-BEHAVIOUR-ASSESSMENT.md",
   "type": "document",
   "bytes": 4335,
   "sha256": "cb1bd3396022925dab37df6090653cf8aa8d69ec23e64d78b4f99bedd20e39e2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D3-FIXTURE-ORGANISATION-AND-NAMING-PLAN.md",
   "type": "document",
   "bytes": 2823,
   "sha256": "9f3cb9df8e88cb10fcf7d577e658f0eeb5526448f47167a44dedace904417e02"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D4-NEW-AND-REUSED-FIXTURE-CORPUS.md",
   "type": "document",
   "bytes": 3398,
   "sha256": "9efa1ab917671282c5ba92ffebfa196b863fd1f6d952035f506a122c6b9f26e0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D5-LANGUAGE-TO-FIXTURE-TRACEABILITY-MATRIX.md",
   "type": "document",
   "bytes": 4895,
   "sha256": "7ac3742c96011dd27451e3bb7265d716ac68f076d027831e724578a1cae1f74c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D6-FIXTURE-TO-RUNTIME-EVIDENCE-MATRIX.md",
   "type": "document",
   "bytes": 4775,
   "sha256": "bd6f18da1d337f1dba3b662c0bf8bc588f7199d602f61f84a2e25d2560a88d0c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D7-SANITY-EXECUTION-REPORT.md",
   "type": "document",
   "bytes": 3835,
   "sha256": "df656b1547721ded26909cbfb6d35fdb8f8d52ca941f9844269ba94a430740e5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D8-REGRESSION-AND-PRESERVATION-REPORT.md",
   "type": "document",
   "bytes": 2515,
   "sha256": "10d4183d4128721160fb290b7e3568d1412561ce61460ae4a617c6da57623488"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/D9-FUTURE-PARSER-REBUILD-BASELINE-RECORD.md",
   "type": "document",
   "bytes": 4059,
   "sha256": "2e9a9265ccf33f59ff4fae2c7cd437c117759df8a71f7e32f67de393173a27de"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/ER-01-CHORD-FIXTURES-ALL.md",
   "type": "document",
   "bytes": 38806,
   "sha256": "67d284b2d90f40538eaafaf04c9c3fd55b9753dfbf82a99683cad6c3651174ee"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/FIXTURE-MANIFEST-01.md",
   "type": "document",
   "bytes": 6456,
   "sha256": "c173a9f2cecf4035099b16579c82cbd3a46e38ff6c2adcdd177b3cc3a9ac808b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/guard-demo-case1.log",
   "type": "log",
   "bytes": 433,
   "sha256": "398755eee84d95a1dc4b73b74507f7dd2a503f7990dde1ff1c8bd21a7529f20b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/guard-demo-case1.txt",
   "type": "text-data",
   "bytes": 19,
   "sha256": "ded069d9cb0bba65bf5a178da4b9cf9de07821fb8b6b7a7e758de999b28332a8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/guard-demo-case2.log",
   "type": "log",
   "bytes": 769,
   "sha256": "e6ccf7ad6d949e041db3c445144dbfe25dd8e92059183c6c559e68d79bad078f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/sanity-post-change-repeat.json",
   "type": "json-data",
   "bytes": 154,
   "sha256": "ffef1e275fc6f315a76da2c68b6cc3376d35e9d3d45dc8b4715edca392fc8b58"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/sanity-post-change.json",
   "type": "json-data",
   "bytes": 154,
   "sha256": "ffef1e275fc6f315a76da2c68b6cc3376d35e9d3d45dc8b4715edca392fc8b58"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/sanity-post-change.log",
   "type": "log",
   "bytes": 5849,
   "sha256": "cf0fe19f38614e9c20b2f9e0e6df375737725e3734519214224a4932c9a7be11"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/sanity-pre-change.json",
   "type": "json-data",
   "bytes": 154,
   "sha256": "14c18e2638a08758916ad971f33cb5d35ac061209bd65dcb9241d4830ce6f6aa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/sanity-pre-change.log",
   "type": "log",
   "bytes": 5218,
   "sha256": "ae5562edfc1a4d7ffbf2f1c02cd4dcbb1c584e0162831c4ea2f218acefc6e843"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D1-EVIDENCE-baseline.txt",
   "type": "text-data",
   "bytes": 1266,
   "sha256": "68fa0ec0213f63e9aba8b27c4787838cf444de7afe27932cc08a004d7f387d47"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D1-OPENING-BASELINE-AND-SCOPE-RECORD.md",
   "type": "document",
   "bytes": 4226,
   "sha256": "605cfb728564bf591519f6e33d6ac43996a1a3b07f0ce70c5f7fa7f84525f1d2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D10-ORIGINAL-COMMISSION-REASSESSMENT.md",
   "type": "document",
   "bytes": 5834,
   "sha256": "132c4dc3f4d7ae74d1d1890518d73033c9b576a4998bf04a4a5649bede4877eb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D11-AUTHORITY-DECISION-BRIEFING.md",
   "type": "document",
   "bytes": 4248,
   "sha256": "c4828d8cdbcbb0c83abeac6289dd1dc117565086a875836b2c6e93aa8193e876"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D2-L1-SANITY-COMMAND-IMPLEMENTATION.md",
   "type": "document",
   "bytes": 2710,
   "sha256": "34e139949bf9ee43807792365fce6ea41b88c9cdab35b0b170c242a3894591e4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D3-L2-VALIDATION-BOUNDARY-DISPOSITION.md",
   "type": "document",
   "bytes": 3944,
   "sha256": "9a3f98767de8072f4dd64f3803e07a63d250e0eb38283c1168e46fa8fd0b5bf0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D4-L3-NEGATIVE-CONFORMANCE-IMPLEMENTATION.md",
   "type": "document",
   "bytes": 4980,
   "sha256": "54193d5eeb91b99015eebc53bf02aa8c07ee313069ad24d952435826d62f2a90"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D5-L4-FUTURE-CONCERN-ROUTING.md",
   "type": "document",
   "bytes": 2756,
   "sha256": "08849577503506b5c939e68729d7fa0db82d731d332b3c0e2a3c532a3eed5c2c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D6-L5-LEGACY-FIXTURE-CLARIFICATION.md",
   "type": "document",
   "bytes": 2878,
   "sha256": "a3d996ab08dc56445705eb723ff55005d58695fdae1fb883ed0c594666fe7612"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D7-CONSOLIDATED-ACCEPTANCE-MATRIX.md",
   "type": "document",
   "bytes": 1762,
   "sha256": "c97c61870c3e5fbe59922280639be77cc6dcca772c5fe481c8d7da62b4c57152"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D8-REGRESSION-AND-PRESERVATION-REPORT.md",
   "type": "document",
   "bytes": 4200,
   "sha256": "dcac02e4ea2e1644c75ae294254539d5eeb0c02fdd6f675c6868cbe55a7007ba"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/D9-UPDATED-FIXTURE-AND-LIMITATION-REGISTER.md",
   "type": "document",
   "bytes": 3333,
   "sha256": "ab230b3355b6c48e504de7a73506bd47ae561219991786d2765568f3875ef42e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/EVIDENCE-FIXTURE-DIGESTS.txt",
   "type": "text-data",
   "bytes": 1261,
   "sha256": "04958ff1d4f079c2ca24c3327fff2f5bd7fc35a164ed53319ce677022ebba128"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/EVIDENCE-L1-EQUIVALENCE.txt",
   "type": "text-data",
   "bytes": 1261,
   "sha256": "aa0b51bb089ba2b772c1cc505696da83ebe740e8670c53a6d5ccb7623d2cbac9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/EVIDENCE-PROTECTED-DIGESTS.txt",
   "type": "text-data",
   "bytes": 1968,
   "sha256": "24ee0567e5fab58e4d65dad9642ef616fd418c05c51c3143bc1c23d9fafbe2af"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/EVIDENCE-REGRESSION.txt",
   "type": "text-data",
   "bytes": 1821,
   "sha256": "b043eac35c0c63e8ce5519c4de8ae93b205ab7b68b8fd9b4cccd96fcae5b9e90"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md",
   "type": "document",
   "bytes": 5411,
   "sha256": "6d6b417c43bc4d8e46ff85bc4aa8c735f6a8de0f36df3dba9494122d3299fde6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/sanity-opening.json",
   "type": "json-data",
   "bytes": 155,
   "sha256": "ad9d98d2328ef29ccdd4898e2f94b890b07012e3beb07e769d6ee4ea992ca8ee"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/sanity-opening.log",
   "type": "log",
   "bytes": 5572,
   "sha256": "63e894009d16a832739e69d1e6edd30211858498ed05b3352b2fbcd792e08306"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/sanity-post-fixture-fix.json",
   "type": "json-data",
   "bytes": 155,
   "sha256": "ad9d98d2328ef29ccdd4898e2f94b890b07012e3beb07e769d6ee4ea992ca8ee"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/sanity-pre-fixture-fix.json",
   "type": "json-data",
   "bytes": 475,
   "sha256": "660cb0fe6a905816b932ed618032b0184635fff77f837a6364a12ecf3fb026f0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D1-EXISTING-DOCUMENTATION-AND-EXAMPLE-INVENTORY-01.md",
   "type": "document",
   "bytes": 25704,
   "sha256": "bd9176d7489fe817e4aed4f627b560f28afa0b74b448e7ec1eda7c1afe246670"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D10-DM-DM-D10-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 9665,
   "sha256": "9c6221e940550eb3210c3060f1f40721281babf584baa227bac1012fa8862877"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D2-CHORD-LANGUAGE-DOCUMENTATION-COVERAGE-MATRIX-01.md",
   "type": "document",
   "bytes": 16674,
   "sha256": "d1b3d8bd74b6757784eefb476a49fde453b3e8b0dc875816bbff775bdd45bbe5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D3-DEVELOPER-TUTORIAL-SCENARIO-CATALOGUE-01.md",
   "type": "document",
   "bytes": 18467,
   "sha256": "a75d926ba5b2516532bc57c670985d479e5e27fbb980c02d6656e5074d6af4e8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D4-TUTORIAL-INSTRUCTION-TEMPLATE-01.md",
   "type": "document",
   "bytes": 5549,
   "sha256": "14972192a702f8acecf1ada97b26049a3f061e79a94ce4761776fd4d68b9d60d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D5-DOCUMENTATION-SKILLS-HANDOVER-SPECIFICATION-01.md",
   "type": "document",
   "bytes": 5565,
   "sha256": "7d0015a8b8b413ea778f1bcbe7a038632d43c9e6e66a7a05362e4705bad02b18"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D6-FIXTURE-TO-DOCUMENTATION-TRACEABILITY-MATRIX-01.md",
   "type": "document",
   "bytes": 23547,
   "sha256": "1d6800ede9ee99fa41e148bc3f26a5225e4aa8a1089cf138f3a7cb70b99c563a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D8-CROSS-PROGRAMME-DEFERRED-CONCERN-RECONCILIATION-01.md",
   "type": "document",
   "bytes": 25547,
   "sha256": "d52e64f7c4601c124314d679708bcd882e3957731cb7cdad36a1d1f24e40516c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/D9-FUGUE-FUTURE-CONCERN-RECORDING-REPORT-01.md",
   "type": "document",
   "bytes": 6835,
   "sha256": "713220e5114d1bddea4110c3a9217ee459bc4f6a1074f3c57a4237efe8e7b190"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/DM-D7-MATRIX-CROSS-REFERENCE-AND-DEPENDENCY-REPORT-01.md",
   "type": "document",
   "bytes": 5305,
   "sha256": "6dbfbd4b3a52c9d2adad264136f5c7fe9d806f626462fad3ddb7688818e5cb92"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/DM-D8-FUGUE-FUTURE-CONCERN-ALIGNMENT-RECORD-01.md",
   "type": "document",
   "bytes": 3593,
   "sha256": "91295d0c543bf2ca693dc80b42c77c0af7e9fbafffbcbd702c7405494c4e3368"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/DM-D9-FUTURE-DOCS-EXAMPLES-SKILL-CONSUMPTION-SPECIFICATION-01.md",
   "type": "document",
   "bytes": 5447,
   "sha256": "b5c04367b5d882284719bd4be1e5beae3213dbe8a7fe3db990c3a58e615775ec"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D1-EXISTING-CONCERN-INVENTORY-01.md",
   "type": "document",
   "bytes": 5447,
   "sha256": "f34dc3884b87af55934c3ee2621a0912b4a81ec1c3d08d5c1408931b2cddd5f2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D2-MVP-RESIDUAL-CONCERNS-REGISTER-01.md",
   "type": "document",
   "bytes": 40502,
   "sha256": "049366d219de845dbd5e7f93a677067772f2af868e0bc8c709205c0aa54c0a92"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D3-FUGUE-FCQR-RECONCILIATION-MATRIX-01.md",
   "type": "document",
   "bytes": 7094,
   "sha256": "0c3393d15343f9374914543f2f50c8115204f0e38976647f4c1e44d830ba1769"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D4-OWNERSHIP-AND-CLOSURE-GATE-MATRIX-01.md",
   "type": "document",
   "bytes": 7786,
   "sha256": "5418dca753b9fdb1ff415035533c16a06c73195c0b71600ef5405cce6270fe55"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D5-DUPLICATE-AND-CONFLICT-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 5341,
   "sha256": "81b6a7268c6c1cbdc3d0986f3d52ef90cc7d24614dd81f31ee60a360f2b496ef"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D6-RECORDING-AND-PRESERVATION-REPORT-01.md",
   "type": "document",
   "bytes": 5117,
   "sha256": "d2cfcb9cb1392d8204d30d5297d2c3d07f24b192f23b1033be8bbcde84a873da"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/D7-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 4974,
   "sha256": "01fcab8a7aa30ea0ef75a7be95d89fad46cbf02d60fe879d594d87f69ea02281"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D1-OPENING-BASELINE.md",
   "type": "document",
   "bytes": 3324,
   "sha256": "10fdb7642f903e04b78d9b23910b8203ee3fdf5528d0c7e31177bb44b341311b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D10-BINDING-CONFORMANCE-MATRIX.md",
   "type": "document",
   "bytes": 5754,
   "sha256": "02eee0861dd24005c7c8ad043129052a656f7f99dd6db6102d6253ba31793c23"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D11-FIXTURE-CORPUS-AND-SANITY-REPORT.md",
   "type": "document",
   "bytes": 4180,
   "sha256": "f11c6e13f2835fea98db998198542b28e12c143f924055d50ef8a38f5bece332"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D12-L1-L5-REASSESSMENT.md",
   "type": "document",
   "bytes": 3762,
   "sha256": "517984db4e936c696effdad828029d21b558f689918906b3f050488fa434b6af"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D13-RC-FCP-1-DISPOSITION-RECOMMENDATION.md",
   "type": "document",
   "bytes": 4222,
   "sha256": "6a0eb7a9de898b4831805f020cc87380d6788c9e6a2500aa97994c9d6d6000f7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D14-REGRESSION-AND-FREEZE-DIGEST-REPORT.md",
   "type": "document",
   "bytes": 6132,
   "sha256": "d353fc6d37776a20e0b83eba677d01411beaa524fd8d9b437646f1b0ae3625e7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D15-XM8-REFREEZE-REQUEST.md",
   "type": "document",
   "bytes": 4398,
   "sha256": "679a9f894c7ef90142324caf4f9106724ae29c953affe461d55b71f540a3695e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D16-AUTHORITY-COMPLETION-RECOMMENDATION.md",
   "type": "document",
   "bytes": 6301,
   "sha256": "a973c3c174374278ed5fc045a4277395d1285d9f0d5810bf3c732af97ee1a0ea"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D2-REBUILD-SCRIPT-ASSESSMENT.md",
   "type": "document",
   "bytes": 3867,
   "sha256": "f04f1dcfad4d9538f22df90470f1000e6c4e0bcf0545a2dd66a5e588748b72d6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D3-G4-FIRST-AGGREGATE-STRATEGY-AMENDMENT.md",
   "type": "document",
   "bytes": 3330,
   "sha256": "dd620a526277ea81b88a773c973083adc2d510f64ef5702da11faefd66a4e051"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D4-G4-EBNF-EQUIVALENCE-REPORT.md",
   "type": "document",
   "bytes": 1757,
   "sha256": "ce867e1423ea1c55bc439aae8cb7021c18aa4e5d63d302c2bac9b7db9ce518a3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D5-PARSER-REGENERATION-AST-PRESERVATION.md",
   "type": "document",
   "bytes": 3863,
   "sha256": "85555a05739d18d06d803473033a076529401a6135a44dd731d8f0093fcbef4d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D6-STRATEGY-CARRIAGE-AND-RUNTIME-CONSUMPTION.md",
   "type": "document",
   "bytes": 4094,
   "sha256": "db97a5e9e174461773deb8a1b5aef067178880f5e7d7ae552446ee804bbb0c7c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D7-SCOPE-INTEGRITY-REPORT.md",
   "type": "document",
   "bytes": 9725,
   "sha256": "f3e62191b4d992a4b53bf219a0461fb343247bf2e5b5ebb0cf4f4acdcdc68f3a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D8-AGGREGATE-BINDING-ASSESSMENT.md",
   "type": "document",
   "bytes": 11465,
   "sha256": "6ef03a7ad8e06655af783c4c751bb157f43c91476b44f8d08777fdae7cd992b1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/D9-STRATEGY-ACCEPTANCE-MATRIX.md",
   "type": "document",
   "bytes": 7705,
   "sha256": "3352b49ea29135d5af8f6104d5463962b87e4e4c5df42570bf59c6ed2d894259"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/ER-01-RC-FCP-01-AGGREGATE-STRATEGY-ALL.md",
   "type": "document",
   "bytes": 83879,
   "sha256": "657dd5df75ef43e878ecf6ad271a7f39696cf7f493e6934b72a5621a996ee849"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D1-BASELINE-AND-AST-PRESERVATION-ASSESSMENT.md",
   "type": "document",
   "bytes": 10596,
   "sha256": "52f756d1df3026604060d11b4596b56452a61223f73c6aa28fded1a45a6ed884"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D10-REGRESSION-ASSESSMENT.md",
   "type": "document",
   "bytes": 3093,
   "sha256": "f3786817c51abf282b076f03bf7b0006ceb65574ce394e115821fc9142a15012"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D11-XM8-FREEZE-DIGEST-LEDGER-AND-REFREEZE-REQUEST.md",
   "type": "document",
   "bytes": 4987,
   "sha256": "5640b863f9a428a596e432bc6fb03fdc14bf19db271d6a6ae7b22cd6f6018990"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D12-RC-WS4-6-CLOSURE-ASSESSMENT.md",
   "type": "document",
   "bytes": 4131,
   "sha256": "9f4abea49cc49810ffb923a59a613b807b938f54c924f63c47d11922c11a92bf"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D13-AUTHORITY-COMPLETION-RECOMMENDATION.md",
   "type": "document",
   "bytes": 3928,
   "sha256": "2ddee542f5ca8d4633b7848ea7122fbad1b547bf322eb63e5d751f4a43fc7e72"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D2-REBUILD-SCRIPT-INSPECTION-REPORT.md",
   "type": "document",
   "bytes": 7223,
   "sha256": "bc3e994092f84875941f0f40a2ad92a8e8728814658a97f7ab07d0a4eb96c4db"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D3-G4-FIRST-GRAMMAR-AMENDMENT-REPORT.md",
   "type": "document",
   "bytes": 5983,
   "sha256": "bc137e83b23815648adf4b167aa5f601a0847f941ee49b97666c6c662d2cf34f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D4-G4-EBNF-EQUIVALENCE-MATRIX.md",
   "type": "document",
   "bytes": 4612,
   "sha256": "62567e9325d68587e8f0c8a9a35089e042e07241bbb4484b399c1aa71fbdeadd"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D5-PARSER-REGENERATION-AND-AST-RECONCILIATION-REPORT.md",
   "type": "document",
   "bytes": 6513,
   "sha256": "30ba9b6b747902e182e0ab3067636bd8d6840c238ccf7dc8b767dd5b7818f368"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D6-AST-AND-IR-CARRIAGE-REPORT.md",
   "type": "document",
   "bytes": 5999,
   "sha256": "b3a6af771df9651fc964815f8ead8591b1d1e115d5a47206bd62d23b5883c4a1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D7-TREE-SITTER-ALIGNMENT-REPORT.md",
   "type": "document",
   "bytes": 4200,
   "sha256": "0078128796a95cea42d84939bb6cc0617a64f04e69fc065a5d74ed7624f44b23"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D8-CHORD-TO-RUNTIME-TIMEOUT-TRACEABILITY-MATRIX.md",
   "type": "document",
   "bytes": 4909,
   "sha256": "1897dd87c1b0909c41af2a1f2f38cff964b8b6fff478d576bef0de3363b0db86"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/D9-ACCEPTANCE-TEST-RESULTS-LST01-LST34.md",
   "type": "document",
   "bytes": 5638,
   "sha256": "b1e8fd38613d8b418b9f1f0bd47072e9bc51e49b06c653e486760fab03de165c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/RC-WS4-6-XM8-REFREEZE-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 4630,
   "sha256": "35a5c5428b5b04f1bdd349ddb9d32b717a16ec00b9eca5ab9693f2e3e98da5f4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/smoke_carriage.py",
   "type": "python-script",
   "bytes": 6277,
   "sha256": "e4574b9c85b25e06cef3c40dc8b5338254428812e755ae5b929f6487ab2584a2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/SHA256-MANIFEST.txt",
   "type": "text-data",
   "bytes": 1572,
   "sha256": "54d5a8c68fc0e1502ba4bfcce04378babb824063e0cdd6b2f7e6659d796479ba"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chorais/scena/ast.py",
   "type": "python-script",
   "bytes": 35880,
   "sha256": "e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/grammar/Chord.g4",
   "type": "data:.g4",
   "bytes": 23960,
   "sha256": "e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/ir/builder.py",
   "type": "python-script",
   "bytes": 133091,
   "sha256": "a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/ir/effective_builder.py",
   "type": "python-script",
   "bytes": 139403,
   "sha256": "54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/parser/ast.py",
   "type": "python-script",
   "bytes": 77851,
   "sha256": "3a77b2f6df4fc3a2f9da63b5e6b090509fb613934b54ae6bfcf6eec34de1707a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/parser/generated/ChordLexer.py",
   "type": "python-script",
   "bytes": 47912,
   "sha256": "90c6a0114d781f248241c6948d0e0e621c75a35ad1833adffad26dc350ce6279"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/parser/generated/ChordParser.py",
   "type": "python-script",
   "bytes": 473870,
   "sha256": "a56b79ae3c89f31c791ce815b818e7b35cc84d1d06b4468218b76eb574fe47a0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/parser/generated/ChordVisitor.py",
   "type": "python-script",
   "bytes": 35842,
   "sha256": "c6aad822a88ffe30082ca5be560b236e50de1f4f489d119c6209e8d4e90a2993"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/parser/generated/ast_model_v2.json",
   "type": "json-data",
   "bytes": 162695,
   "sha256": "89a925fd1f2b545b865e2559c56f9f829158146d6b35ae66db3a000eedb0ae47"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/chord/parser/generated/ast_model_v2.py",
   "type": "python-script",
   "bytes": 20850,
   "sha256": "761c4c28eb8662daf10c7ad92526a605c506998fbe183c6db17e748aae5ee76f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/scripts/generate_ast_model_from_spec.py",
   "type": "python-script",
   "bytes": 10985,
   "sha256": "62677d81f2c5d0e636dc7c38b6e680c3c22e5ce75410352b8268425382fa21bc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/scripts/generate_chord_g4_from_spec.py",
   "type": "python-script",
   "bytes": 24996,
   "sha256": "c9cda8422025940bca33e323f8869b00bccca0802ec88b204f50f8aacb6b49ea"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/scripts/rebuild_chord_parser.sh",
   "type": "shell-script",
   "bytes": 4870,
   "sha256": "6af3ca9d829eee28c4a16b5a0ff7ae34c624ad64b6a16b030cc7b9dbc55c3448"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/scripts/reconcile_grammar.py",
   "type": "python-script",
   "bytes": 39179,
   "sha256": "b641b79f02bd68e8fa045742148d3da2655e8e5119db60af747944c891e418e3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/baseline/spec/chord.ebnf",
   "type": "data:.ebnf",
   "bytes": 25428,
   "sha256": "c764579865e5eef259ae85ad18d83e2d3c33a85794fe4fbc56efb5f73d67029a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D1-STANDING-PAUSE-INVENTORY-01.md",
   "type": "document",
   "bytes": 17669,
   "sha256": "71d7d841d1d8877e965042c79b92d91ed4d4dbd8d0bf143ed50b11c9ce191ec5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md",
   "type": "document",
   "bytes": 21559,
   "sha256": "d97f4fe186fbcefe49a8e7da807da0e139d331a17bb02e1814aea64140567892"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D3-GOVERNANCE-AND-REGRESSION-IMPACT-01.md",
   "type": "document",
   "bytes": 18100,
   "sha256": "8789ca63a2f47686a50e5c453eedbe66c6a29442e4a89fabc30e8e998cb03498"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D4-PROPOSED-LIFT-NARROW-RETAIN-DETERMINATIONS-01.md",
   "type": "document",
   "bytes": 7338,
   "sha256": "f2bdf15902db66e152f3d5a936b52c069f2d5b2cb792810097d02cdcea9a6016"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D5-AUTHORITY-DECISION-BRIEFING-01.md",
   "type": "document",
   "bytes": 7933,
   "sha256": "fc0591e24edec6aa8dc6cbe1dfa8fe8f4ddfa675bd30aa9a6d40afae4ffddc4e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01/CS-DETERMINATION.md",
   "type": "document",
   "bytes": 20234,
   "sha256": "eefe9f73d4ba5a35a210b15a56fa1ea9f5404f895eaab7b9d61fa9e9c8e4ffb2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/COMMISSION.md",
   "type": "document",
   "bytes": 33084,
   "sha256": "0ef5e9c30ddf54b26626763cc3564a37045c46fc5ed6e29c44d07b272d402bac"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-6A-TOOL-ANCHOR-RECORD-01.md",
   "type": "document",
   "bytes": 7233,
   "sha256": "cad099d55c4ad3885383221befceead97d6d1f841ddc8d59da2d5f85927445d8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-CLOSURE-ASSESSMENT-RECORD-01.md",
   "type": "document",
   "bytes": 15815,
   "sha256": "9f815dae365b637f29f9ed52507516b5b4e5ff8f57d6f30379bd0ce8491a0c95"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-CLOSURE-RECORD-01.md",
   "type": "document",
   "bytes": 3186,
   "sha256": "90a8e2f018fd379a305300076f63b875a25788ab9a6fbd26336787e1a2239afe"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-FREEZE-DIGEST-LEDGER.md",
   "type": "document",
   "bytes": 28941,
   "sha256": "24c73cfbe685a8d1b6d38bb77fe8346104e4b66ffd6fa942362cc751b043edd8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-I11-LOADER-DISPOSITION-REPORT.md",
   "type": "document",
   "bytes": 23021,
   "sha256": "7e3293abe55ad82af12fe77faf0f1e515f9265200188386552ab819874b1426e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-I13-FIXTURE-REWRITE-RECORD-01.md",
   "type": "document",
   "bytes": 18862,
   "sha256": "b082ccd9e25742355c9dc6338d1111512a045e93b4541f534f8c9959b135d961"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-OPENING-VERIFICATION-01.md",
   "type": "document",
   "bytes": 18725,
   "sha256": "41d9ef467ce81262db00f5f2303d94ac085fd21372852d495fa400af13a8ddd7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-PHASE2-RECORD.md",
   "type": "document",
   "bytes": 26872,
   "sha256": "29edcfbb3b9624ee5773e50a9356979465a7e097d85068f5139874b0739e5d75"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-PHASE3-BRIDGE-RECORD.md",
   "type": "document",
   "bytes": 13408,
   "sha256": "2a9128112636ba0452caf9c0bba7dff7f7a575a9fcfb56381e3b03bdd28f4ce2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-PHASE4-RECORD.md",
   "type": "document",
   "bytes": 18191,
   "sha256": "fe2f4bdf2f4adc2912cb47da66be292a25c2d674b587194fe1130bc51ba4f9ec"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-PHASE5-DELIVERABLES-DIGEST-ALL-01.md",
   "type": "document",
   "bytes": 343310,
   "sha256": "5c1a24514b15bc8a76e7e84b70af93268a54128dadd75a5d72c607d8fa240f38"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-PHASE5-RECORD.md",
   "type": "document",
   "bytes": 24176,
   "sha256": "31d9b13951f85f3d477ac040f3981a44b112a9b2e7cf5c1fec6e89aa1f41e63d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-RESIDUAL-CONCERNS-REGISTER.md",
   "type": "document",
   "bytes": 22018,
   "sha256": "136e275812c162ae19ceff9dfc428f894eeb9f7315f1d4c1615ea956b242fc7c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-SCOPE-CONSISTENCY-RECORD-01.md",
   "type": "document",
   "bytes": 20058,
   "sha256": "948631a857733546a6414c2a00f67b7f5b4fce2b4b85b2dd9682642aa433edb1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-X710-REBASELINE-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 8271,
   "sha256": "50c395f9ccd3ba13a39e73eceaebaf631e94482b7388090fd3528948d7c30cb9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-X710-REBASELINE-RECORD-01.md",
   "type": "document",
   "bytes": 10344,
   "sha256": "b08e5131b2b9ce88bdb59399ab8c9e8b8424282ff96224d3620569a8e7b3e1bf"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-X710-REPIN-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 5337,
   "sha256": "218616b16c86f294ddb40bebc52e69280a3cf468810910eda9d5d788e7e94bd4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md",
   "type": "document",
   "bytes": 9027,
   "sha256": "ec8b8496949d0714efb5effe0e407ee42a11f168a93e56fb14cbcda48b6c97b7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01.md",
   "type": "document",
   "bytes": 6318,
   "sha256": "c6d855d9d0e7b189d8dff24ca44551172433dd737cfd9f0f76c13080c53f0310"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-XM8-REFREEZE-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 8239,
   "sha256": "6b11bd6a951b00741e2cc02d7f6e81507fb1dce8368f34b54e19fa8671f77cf8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md",
   "type": "document",
   "bytes": 15433,
   "sha256": "059b530ccec3cadd2ca2122da8e2bc0efe400e7c0439f05fe8b1007c0b13e204"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/dump_onboarding_runtime.py",
   "type": "python-script",
   "bytes": 1396,
   "sha256": "1569bd93dead741af21a0ff03ecdc74710f8a65c2e0b80c7f51afc4b288304f6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/gen_digest_all.py",
   "type": "python-script",
   "bytes": 3403,
   "sha256": "14926e644c0cb854d99ea2458e745983f2f54364a90a9e0e91124743fed5be3a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/gen_fixture_6a_tool_anchor.py",
   "type": "python-script",
   "bytes": 2756,
   "sha256": "66e910b3dc334ff79d9234211aea69dcdf91c3d4f922457b05b4db47697b605d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/gen_runtime_result_6.py",
   "type": "python-script",
   "bytes": 1869,
   "sha256": "20c6f2b96f811a4a529b19efc7c8cb45d6d66385e8f1b0da3a388b7f9cd22b7c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_6a_tool_anchor.py",
   "type": "python-script",
   "bytes": 1979,
   "sha256": "65047838389029792ddd18f04ebc078a505b78d7ac548ca67a3aeda8c45499ad"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_6b.py",
   "type": "python-script",
   "bytes": 2084,
   "sha256": "8b010b6b1c9c107e8f656fa93e7d2f37987978a8afef04c3ef38bb0ad4eca9b6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_mixed_rows.py",
   "type": "python-script",
   "bytes": 4414,
   "sha256": "eea47e4ba799a7d0e5b51e4f59705a7d05abd2776f6cdaa61353be31aa3dbfad"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_phase4_canonical.py",
   "type": "python-script",
   "bytes": 3596,
   "sha256": "d8e36f4222ff1cb2254369c1df8e8313b7de240cf80672ceb300bb5020be878b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_phase4_grammar.py",
   "type": "python-script",
   "bytes": 2699,
   "sha256": "dafad5f2642452d6fe9de933b559b3d4948050111fe29ac7aa2a19620c787479"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_phase4_negative.py",
   "type": "python-script",
   "bytes": 4272,
   "sha256": "7a2231133af0a1bba3fc381949df52f179345c071147ff7fe0328bfd22620b71"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_phase5_http.py",
   "type": "python-script",
   "bytes": 3079,
   "sha256": "4ee8d799da2f3bcf1425a9b60652ad4856b3332fd4fe3d42dba69a1c26bb293b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_query_x10.py",
   "type": "python-script",
   "bytes": 477,
   "sha256": "5e4cc50843864637c825334e62163ade12ca11d1a9c17a90b1c10a086e98e13a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_x710_attribution.py",
   "type": "python-script",
   "bytes": 5501,
   "sha256": "fbf87c0601f7fb7eb1344823c1f7050fa48b8ce396bd29476b9668a0ea81920b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01/READINESS-PACKAGE.md",
   "type": "document",
   "bytes": 58234,
   "sha256": "9fbd9f9a590c40ba0976249c1b253869c8cb764ae722bbd3f90aff2165a80c0f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D10-REGRESSION-AND-XM8-INTERIM-LEDGER-01.md",
   "type": "document",
   "bytes": 3836,
   "sha256": "0d969c1742d7949bf4981fc54c09af74618da064d32930856cee31a23e4392fa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D11-RESIDUAL-CONCERNS-AND-SUCCESSOR-DEPENDENCIES-01.md",
   "type": "document",
   "bytes": 3433,
   "sha256": "3b465f1c2a89d8f65a4a9f437776985567dcb166d0b30a4144071110d76e980b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D12-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 3068,
   "sha256": "897ca32af1cfcc02ad70f46b2438a918a51c83827178cd3acb18bd1e8abedc63"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D2-BINDING-PRODUCER-IMPLEMENTATION-REPORT-01.md",
   "type": "document",
   "bytes": 4755,
   "sha256": "c73dc99605c9885973b1db111b527e413d0045665feaf4eaaee41e5cb5aa67b0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D3-RESOLUTION-AND-LOUDNESS-REPORT-01.md",
   "type": "document",
   "bytes": 4181,
   "sha256": "3fe540f12418fd6ebf541798705c5c1878dbc9bcfc74539986b19b5c1bb696b0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D4-HOSTED-INPUT-CARRIAGE-REPORT-01.md",
   "type": "document",
   "bytes": 1675,
   "sha256": "f03f0efea13ed2c2ecabe7f58ca86c1a404668cb1f827f8436a673c66c40a272"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D5-RESERVED-KEY-PROTECTION-REPORT-01.md",
   "type": "document",
   "bytes": 1971,
   "sha256": "1dbc42ae9d7e09f4d26c06157310c919d54f18c822f6b52770870b4689400664"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D6-BINDING-PROVENANCE-AND-REPLAY-REPORT-01.md",
   "type": "document",
   "bytes": 2684,
   "sha256": "b0c1033381c0edd0bce0672da578cfcf6a02c4cc6e9b57845a1a6b64d6dd34c5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D7-C8A-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 3982,
   "sha256": "68d588982682b1215a6b0ba8ccbcd263620590f21b752b616cf4e730f2b7eabc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D8-SPA-END-TO-END-EVIDENCE-01.md",
   "type": "document",
   "bytes": 2159,
   "sha256": "ea173ee975a059350c6c68f7296c9fb2e6e8358f3cebb21e50f6d856321c8a14"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-D9-FIXTURES-AND-AUTHORING-GUIDANCE-01.md",
   "type": "document",
   "bytes": 3791,
   "sha256": "a70d3ee9ba58cbf3feed0843efa588f2c457b04b5394afc4bccfb8e8fe17b2a4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-FIXTURE-COMPLETION-REPORT-01.md",
   "type": "document",
   "bytes": 9144,
   "sha256": "56355a3e20be8a44a00a6120110e4ccb6165727863c6f53c6e5015da3ea1bb74"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/WS3-A-OPENING-AND-SCOPE-RECORD-01.md",
   "type": "document",
   "bytes": 20398,
   "sha256": "63da11e0b0e5f95f914dcbd792279783ea622afffb40b84b7088efe8f03c20a2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01/C7B-FCQR-CURRENCY-CORRECTION-RECORD-01.md",
   "type": "document",
   "bytes": 3158,
   "sha256": "4609978eff66760f88ae3525c5657e7693ea61094acf65decf52630ad8d45377"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01/WS3-B-OPENING-AND-SCOPE-RECORD-01.md",
   "type": "document",
   "bytes": 11039,
   "sha256": "f33c1bcb7d2f9777915207f373fc02701c263f3969739557b290973d77a8bb2a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-CONSOLIDATED-DIGEST-01.md",
   "type": "document",
   "bytes": 4353,
   "sha256": "80bb3a3334693b92ac5a0543eb169d5419c3cfbfd55296df43aacdca52481d3b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D10-RESIDUAL-CONCERNS-UPDATE-01.md",
   "type": "document",
   "bytes": 2920,
   "sha256": "da32d946e5230c435ef1cadf9181d5115d0273b30696f5bd3e874d77f669436e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D11-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 3254,
   "sha256": "04122a2c7fc93b25b3749e0350b335270d775404e1c5bc2e3c4be477a02b795f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D2-BINDING-IMPLEMENTATION-REPORT-01.md",
   "type": "document",
   "bytes": 6454,
   "sha256": "555e4e12e6372cd9397953496818718c609d5522afa7d639dfda1b0bf2e34f29"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D3-PARTICIPANT-IDENTITY-MAPPING-REPORT-01.md",
   "type": "document",
   "bytes": 3471,
   "sha256": "297d27c32db658f83944ec2097652d81bbb116905df720439a1b00e32271dcf1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D4-C8B-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 2794,
   "sha256": "b02952e5bffb58f6f5472a9c46bfa68a5176baa89573e9af8c249ad0dec93542"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D5-SPB-END-TO-END-EVIDENCE-01.md",
   "type": "document",
   "bytes": 2722,
   "sha256": "6a52f9af3f70a4235a9c88b37b5cba8a3cba50bcd40a132f7d7d4e8fdda03f47"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D6-NEGATIVE-PATH-AND-GOVERNANCE-REPORT-01.md",
   "type": "document",
   "bytes": 3329,
   "sha256": "28a6e1ebd04b5f1748614bf6751206ab4860b4c5570e6272310f427a1aa2e1d5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D7-AUTHORING-EXAMPLES-AND-FIXTURES-01.md",
   "type": "document",
   "bytes": 3481,
   "sha256": "45a3cf2137d3da7cb055ec5e6af64b91cf1bada5a0e5af37bca3305ff5e81b25"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D8-PROVENANCE-AND-REPLAY-REPORT-01.md",
   "type": "document",
   "bytes": 1750,
   "sha256": "4675f2616d3a173fbbf7f83889e3bcb4e23b802d85729aa35998f0d3765717aa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/WS3-B-D9-REGRESSION-AND-XM8-REPORT-01.md",
   "type": "document",
   "bytes": 2942,
   "sha256": "131c8788f7e7d98f2d2de155a0a3152542eb0bba853b9358f5d4632d503e0d7f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-ACCEPTANCE-RECORDING-REPORT-01.md",
   "type": "document",
   "bytes": 3652,
   "sha256": "55049c687244ba9074b243be7a447665253fabef4a95c45a1205fc5b55edc0ad"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D10-REGRESSION-AND-XM8-REPORT-01.md",
   "type": "document",
   "bytes": 4539,
   "sha256": "46bdfcf1680d85a5784d7f7311d9a2544bec2e34f5caaa444dff213f8c7119b7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D11-RESIDUAL-CONCERNS-01.md",
   "type": "document",
   "bytes": 6457,
   "sha256": "482d3e5c79e725a953f8c5647d240069b1025b000fb9adfb2af65646e5be3978"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D12-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 5734,
   "sha256": "e2efc2c6daa4d3414576a3cfc3cf40fdd9f9062b80ea12b01eb074ca6a6bfb30"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D2-TRANSFORMATION-TRACEABILITY-MATRIX-01.md",
   "type": "document",
   "bytes": 5480,
   "sha256": "b14703e1562f79068842cd75424f3ffb4dee397580bf8f6b1f4f7e82335cc8a4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D3-INTERPOLATOR-IMPLEMENTATION-REPORT-01.md",
   "type": "document",
   "bytes": 5782,
   "sha256": "9ce5305244d9319b5cc6c6e3163c6fc73076a81f33af43f3bfcea0cccfddd82f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D4-INT-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 4258,
   "sha256": "e730f18819b2e35ad44225d1a0cd409debfa3d8b8115b13fd98d3c6c20ce5337"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D5-SPC-END-TO-END-EVIDENCE-01.md",
   "type": "document",
   "bytes": 2836,
   "sha256": "46a2f436ee9c6889c1225e79ec0bfc9b503453bba0f1e89e3d580f517b326964"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D6-NEGATIVE-PATH-AND-GOVERNANCE-REPORT-01.md",
   "type": "document",
   "bytes": 3117,
   "sha256": "448a991b0b475fa8b3bebfffdb51aea2b72060001d5c17acb4b6e7fbf05aaed3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D7-PROVENANCE-AND-REPLAY-REPORT-01.md",
   "type": "document",
   "bytes": 2248,
   "sha256": "2811f8ff62c86bb4e72da8e7cb41eb113ebc67d8cbfc111c03b0e68df00fa398"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D8-FIXTURES-AND-SANITY-REPORT-01.md",
   "type": "document",
   "bytes": 3375,
   "sha256": "ca1b229f65a74132fdae43df351dc18f4dc993a393c04a4b56c1e0c842abfbfd"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D9-DOCUMENTATION-MATRIX-UPDATES-01.md",
   "type": "document",
   "bytes": 2950,
   "sha256": "7d36179ecb6a4310b8a8a1cea3fa466513c193e13435fa758f6fd4a3a1c026f0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-OPENING-AND-SCOPE-RECORD-01.md",
   "type": "document",
   "bytes": 15833,
   "sha256": "6b378fd830cadd71101b91b407c4033efc4ff9d156fd0a7c14ae6bea8ba1a9fe"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-D-COMMISSIONING-INPUTS-01.md",
   "type": "document",
   "bytes": 4452,
   "sha256": "c1d0fe3c5c6a125482855cff5f38692080c8f0cb054a1608b5d80bb3404109c9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D1-WS3-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 7167,
   "sha256": "5c783a33fb6600637b135b83eaa179533aa84c24821a513cafaf23efc9291793"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D10-EXECUTIVE-CLOSURE-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 5026,
   "sha256": "88753476e3f81c09cba70a08d04a6194460d1f20f23a855208b33fe8056c8ffb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D2-END-TO-END-REALISATION-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 4380,
   "sha256": "359170cf72929b350a02a3d2ffd022040d2cb35ed234a37ba544ded452b0955d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D3-REGRESSION-AND-PRESERVATION-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 4367,
   "sha256": "4019ba4be0390ee74c59c2ccb8abf9c92d69a811495dba068115ca4b7ce70bb8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D4-STANDING-PAUSES-SUMMARY-01.md",
   "type": "document",
   "bytes": 3402,
   "sha256": "a6cd799748b8cd4df93234fa0879003742af7ca243a4e980fc17ee2a6eab8ee3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D5-RESIDUAL-AND-FORWARD-CONCERNS-REGISTER-01.md",
   "type": "document",
   "bytes": 16163,
   "sha256": "f704c5260bfe7ad42b75b00672a52c89aae706ca029629473bf8651622a7f996"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D6-FUGUE-FUTURE-CONCERN-RECONCILIATION-01.md",
   "type": "document",
   "bytes": 6100,
   "sha256": "f0dc6a8b97f22b7c45cf7a58d37896d757897c35fb7dc5f9d8d1216bf40c108b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D7-DOCUMENTATION-AND-FIXTURE-COVERAGE-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 3014,
   "sha256": "044cddae666258f673e2f992832491ec01a9bd7e1b5e5ab59cb928007f6e081e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D8-SUCCESSOR-DEPENDENCY-MATRIX-01.md",
   "type": "document",
   "bytes": 4032,
   "sha256": "0a962c96c573ef146aca7f48188aae135c38ae93e1d35e84eecbb642a3c3ef52"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/CL-D9-OUTSTANDING-AUTHORITY-DECISIONS-01.md",
   "type": "document",
   "bytes": 3843,
   "sha256": "e666abcfcb5430bcc0a026f680d2ceaac0662a3015820254a604be0fef56a686"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01/WS-3-CLOSURE-CONDITIONS-VERIFICATION-01.md",
   "type": "document",
   "bytes": 11041,
   "sha256": "caefbffbdc527279ff5da8159dc6f5b9bd72a55f23901ff21c928a42fe12eaa3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/D11-INTERIM-XM8-AND-REGRESSION-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 3602,
   "sha256": "2d5474c7eec9731353421a11c504fb195841c6459e1751c61c6b6d6fbb0eee4d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/D12-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 4712,
   "sha256": "283271218b8aa1f9e2a8e3f2b49c23b98855505651108f31041f7afa99d6d856"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/D7-DOCUMENTATION-MATRIX-UPDATES-01.md",
   "type": "document",
   "bytes": 6402,
   "sha256": "e366e65cb0ebaa9ffb6e26be9b4776420fa3cacbfed9f7205f33a922d3a98f2b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D1-RECOVERY-CAPABILITY-INVENTORY-01.md",
   "type": "document",
   "bytes": 11069,
   "sha256": "94ff6a10a50f4c8983a41b94a8ad58be279f12958080d696143d2f6c058503fc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D2-CHECKPOINT-AND-REHYDRATION-BOUNDARY-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 8708,
   "sha256": "7b598a4444f5e4042026820775c701a878fb37a684b6b78655ebd601ba26f277"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D3-RECOVERY-ARCHITECTURE-OPTIONS-MATRIX-01.md",
   "type": "document",
   "bytes": 6690,
   "sha256": "c12ca37ea3904e09ca0d5778a330d359a2e0bf59891c8931338dc3dd18917d69"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D4-ADR-ALLOCATION-AND-PRECEDENT-REPORT-01.md",
   "type": "document",
   "bytes": 6425,
   "sha256": "34e2acad8662d54fce7af069477298fb792b82d40c1493f235b7d1439c4e1290"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D5-ALLOCATED-ADR-CANDIDATE-01.md",
   "type": "document",
   "bytes": 1573,
   "sha256": "7fd3b272bced63d810b262893362e3be68437a47a1c33ebf010ec9e77c532eb7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D6-RECOVERY-FUTURE-CONCERN-RECORD-01.md",
   "type": "document",
   "bytes": 7184,
   "sha256": "eca72ff29fdd3f1c57504052aa8bab1ed7363487b863107a6263b8dc8aba8ac2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D7-REC-01-14-ACCEPTANCE-SPECIFICATION-01.md",
   "type": "document",
   "bytes": 6546,
   "sha256": "2b02fa3e37a0645fc83d4d1de8c5c46824576cacbf27d1678d11c05d3375a611"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H1-D8-AUTHORITY-RATIFICATION-AND-COMMISSIONING-BRIEF-01.md",
   "type": "document",
   "bytes": 5264,
   "sha256": "60003543b3d0c816fe05a35458cdb0b3b448e386f484649ac5d8ebdeb52f2789"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D1-EVIDENCE-STRATEGY-COMPARISON-01.md",
   "type": "document",
   "bytes": 3234,
   "sha256": "043e8682e5b5841587a8562c22815625c7a094c6629cf0aa08823ef2642d6876"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D2-INTEGRATED-CHORD-FIXTURES-01.md",
   "type": "document",
   "bytes": 2776,
   "sha256": "e64a6f584262e8536e3a44cdd116e7307400830718d31b32c13264577ffdce3e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D3-REPEATABLE-CONFORMANCE-SUITE-01.md",
   "type": "document",
   "bytes": 2289,
   "sha256": "f90f47e7ceb3e61b02aa650f5b040a252ebeb3c284af7936c83d61f643191d2a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D4-INTEGRATED-JOURNEY-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 4204,
   "sha256": "e207fa8328087d82856055c4265c8115dd9cd8e3705aaf57631e505a6d2ed5b5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D5-GOVERNANCE-NEGATIVE-PATH-RECORD-01.md",
   "type": "document",
   "bytes": 2788,
   "sha256": "7991026d4a1d5270d58ceb3dc2d052bd2d75bc8a6ada6d62dc492bbd4dd66ff3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D6-EVIDENCE-COVERAGE-AND-CLASSIFICATION-MATRIX-01.md",
   "type": "document",
   "bytes": 4370,
   "sha256": "df9b969e64c5c4a956962d35b6ba44977d3cf6577cce7870ddbe16fac5f9412c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D7-REGRESSION-AND-PRESERVATION-REPORT-01.md",
   "type": "document",
   "bytes": 2540,
   "sha256": "f6780f08e038d69d4af123be0fda78e75762b0bff9703337dbf42ff8c9033792"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H2-D8-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 2600,
   "sha256": "1139bed258f6a9852c953dce6675b1e56dc11ed834c53d54158d241ced83531d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D1-CLI-COMMAND-INVENTORY-01.md",
   "type": "document",
   "bytes": 15750,
   "sha256": "77fe0b1978fd95f51f0a301cc8afe7de11f3a145a8ac127cb511f5fb6df08e98"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D2-OUTPUT-OPTION-COMPATIBILITY-MATRIX-01.md",
   "type": "document",
   "bytes": 10707,
   "sha256": "3953bd73de38fc6c5c678ff47dd083b18ad00f8ef72d7b55bc75d0497f3137ce"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D3-CANONICAL-CLI-OPTION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 6299,
   "sha256": "3901f372feb1507b9a225efe465ef4c19dc4f2ec5a4ec14a7ff8634202744bd7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D4-CLI-PARITY-01-08-TEST-SPECIFICATION-01.md",
   "type": "document",
   "bytes": 6165,
   "sha256": "a97929ff9908963484830d16c1221c80790ae10a4508001152433dcafe61fc3d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D5-CLI-REGRESSION-RESULTS-01.md",
   "type": "document",
   "bytes": 5311,
   "sha256": "c08b0f2239b4c85ef73b67cd7325d0440601672d59b0344681722f18bd6dafc1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D6-HELP-TEXT-ALIGNMENT-PLAN-01.md",
   "type": "document",
   "bytes": 3520,
   "sha256": "df5f17e7f931c70116ce0e1210924270c1bf041b3c71251969e3db4dc128b8a2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/H3-D7-AUTHORITY-DECISION-BRIEFING-01.md",
   "type": "document",
   "bytes": 5901,
   "sha256": "ab1b0b5c4853b0ae39b419d5513b40e1bfe2f38ebff9fbafbc51bf627af828c3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D10-REGRESSION-AND-XM8-RECONCILIATION-01.md",
   "type": "document",
   "bytes": 10781,
   "sha256": "5a53617447b02f2b8db6fae9fea8744c16686c955fd2e5745fadb42a4709b770"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D11-DOCUMENTATION-DESIGNATOR-UPDATES-01.md",
   "type": "document",
   "bytes": 6301,
   "sha256": "38563adcb6c666308f3725eb13a8a8b9715cfb3090b35080d77e04a579e060a4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D12-AUTHORITY-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 10211,
   "sha256": "cbf01198cc1369e49e8e23e16cdc1bc80ba47442f0f3f79e84f2bf60a92b0fb7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D2-CLI-OPTION-IMPLEMENTATION-REPORT-01.md",
   "type": "document",
   "bytes": 5432,
   "sha256": "ca6f84dd784562b7b18755201d0ac40c892b66ecfb47a5c8549f9bc90f6fe9f2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D3-COMPATIBILITY-AND-PRECEDENCE-MATRIX-01.md",
   "type": "document",
   "bytes": 3639,
   "sha256": "6f9e9347df30c6a010b8d13ae6669c424a69e1f89ebf4da1ebdf2c1cb4202a6b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D4-TEXT-JSON-YAML-CONFORMANCE-REPORT-01.md",
   "type": "document",
   "bytes": 4542,
   "sha256": "ccc06aaad7713400c11f44fc0efe8b28008730691379c57c3394a6ce8eec9139"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D5-FAIL-EXPLICIT-FORMATTER-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 4608,
   "sha256": "42f0aca10b6b2ca45c65dc353eaee2f28478b6eaf9529dc398c0cbe1f5847ad2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D6-HELP-TEXT-CORRECTION-RECORD-01.md",
   "type": "document",
   "bytes": 3668,
   "sha256": "450a4b42f297e0c9f4295f7f74a0792ca8ae6adb53d44e437745015aa38d69bb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D7-EXIT-CODE-AND-REPLAY-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 3804,
   "sha256": "5c194077131a9b886ee26ce6377fc34856dc55a609334517e6b619ab9b1ac21f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D8-CLI-PARITY-TEST-RESULTS-01.md",
   "type": "document",
   "bytes": 3673,
   "sha256": "d2ae257d9b3749ae316208ee953ae676ec61476b955b2a24240ba3c045143bd3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/H4-D9-SYSTEM-PROBE-END-TO-END-EVIDENCE-01.md",
   "type": "document",
   "bytes": 3448,
   "sha256": "0026e7175e3f98fb04fffda43f9aa99117566fdb0a196f2253d141e52bc5872a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/WS3-D-H4-OPENING-SCOPE-RECORD-01.md",
   "type": "document",
   "bytes": 11367,
   "sha256": "392292b1b383b78736db194b98eb68ca4f144612295d0f2a490054aa5b246845"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-ACCEPTANCE-RECORDING-REPORT-01.md",
   "type": "document",
   "bytes": 3710,
   "sha256": "036c7dc035f65b7a9e0d37eb97009d389453eaeadf6aa9a0bf94df46878d01cb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D10-ABS-01-12-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 3147,
   "sha256": "bcb3dcc5d653844d58952aa0deca36726392eec1fd27ad46052ab843b42dada7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D11-OUT-ACCEPTANCE-MATRICES-01.md",
   "type": "document",
   "bytes": 5694,
   "sha256": "8291b2623b8b50c7650306cb3ca30119e936a1517efb9e6bf798cbf5f88f0caa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D12-SYSTEM-PROBE-END-TO-END-EVIDENCE-01.md",
   "type": "document",
   "bytes": 3490,
   "sha256": "b99a1d055bc1b7f312acf8a512eb154b002c74d1bd23033e935136be8f50d71c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D13-CHORD-FIXTURE-AND-SANITY-REPORT-01.md",
   "type": "document",
   "bytes": 3052,
   "sha256": "7dd88ede9ebcc50410fdc9e0c3ff59aefb8278e5ccaae44a16ffadf16bcd297e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D14-DOCUMENTATION-DESIGNATOR-UPDATES-01.md",
   "type": "document",
   "bytes": 3102,
   "sha256": "df4f5ef1329db1b9dce216d127807ba0935067a2f27b364e6c7717913774dc91"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D15-GOVERNANCE-PROVENANCE-AND-REPLAY-REPORT-01.md",
   "type": "document",
   "bytes": 3388,
   "sha256": "a8b74fe849546e11d042aa7a60eba4ba24c77b8f3bf32324aef13d0b3f6c2965"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D16-REGRESSION-AND-INTERIM-XM8-LEDGER-01.md",
   "type": "document",
   "bytes": 3274,
   "sha256": "1ce2d983347af5b9e5e4b4134c0f3fe87b1e0488d4712628546f1b192216a27e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D17-RESIDUAL-CONCERNS-AND-SUCCESSOR-ROUTING-01.md",
   "type": "document",
   "bytes": 4253,
   "sha256": "58b7e87c5ead3d5feee246b588518f3473eb2c97bd7a384468dc76253be06f12"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D18-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 4271,
   "sha256": "75ef608737f88217c3463e61bdf95ba6e7a0ba71261698815a2be23cd4cce5b3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D2-MEMORY-GOVERNANCE-AND-ADMISSION-REPORT-01.md",
   "type": "document",
   "bytes": 4523,
   "sha256": "a96ba8c97df4e7074718e2f4f1b9a1a19b4a636799d046919ee4bcee4b9ff33f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D3-MEMORY-REFERENCE-REALISATION-REPORT-01.md",
   "type": "document",
   "bytes": 2952,
   "sha256": "99f1941bba5b7a74352a86ed67db5e601fffb1235f9d2642bfd6957a06ec9813"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D4-CROSS-EXECUTION-PERSISTENCE-EVIDENCE-01.md",
   "type": "document",
   "bytes": 3304,
   "sha256": "9fed2b25786cbba9ebab51b24c4b00c6c04243a5fcf65cafc1bb9da55f444e06"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D5-DEFAULT-EXISTS-SEMANTIC-CONTRACT-AND-TESTS-01.md",
   "type": "document",
   "bytes": 4311,
   "sha256": "106b5140789d65b9a4db5d0fdcc9d2bda4ab8934260729d8486b2cbc9999d9b7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D6-OUTPUT-AUTHORITY-DECISION-INPUT-01.md",
   "type": "document",
   "bytes": 6377,
   "sha256": "2ff409f6abd98ebbc7ca9dc01505ecb0ebdec5aade2b3f6e5300d931bed59838"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D7-CANONICAL-OUTPUT-IMPLEMENTATION-REPORT-01.md",
   "type": "document",
   "bytes": 5026,
   "sha256": "f4b21938462e4716eff0a03b9094103aba445901743d9a7049a4fdda9b935b90"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D8-CLI-AND-PROGRAMMATIC-OUTPUT-EVIDENCE-01.md",
   "type": "document",
   "bytes": 4034,
   "sha256": "e2b7802b8c7c59badf3dd65b1feb766f7f022e073c0b8f6887dec968b61fa7ae"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-D9-MEM-01-14-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 3305,
   "sha256": "4cf700a19807fb24c9c08e1ed92299c8e5301b3dd663a8663c67d9df200d32ad"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D1-CLI-OUTPUT-PRESENTATION-DESIGN-01.md",
   "type": "document",
   "bytes": 1950,
   "sha256": "f7da1b891cc351264e55379315cebc3373e2c62dd522bdac625aac12dd5fb84b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D10-COMPLETION-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 1970,
   "sha256": "73cf1bddf5e7fbbddde45d086655b2f6c1b25ed6bff88b77ad819ec0583ac483"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D2-INTEGRATION-REPORT-01.md",
   "type": "document",
   "bytes": 2411,
   "sha256": "0b3bbf1defff6d07b1a0aacc712ccf79412af6aee22591852340eaf9b7d93684"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D3-OB-01-20-ACCEPTANCE-MATRIX-01.md",
   "type": "document",
   "bytes": 4160,
   "sha256": "617e3f14ba36a587d181f89b693f10e98901aedab704cc42d2c64648625f9791"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D4-SP-OB-END-TO-END-EVIDENCE-01.md",
   "type": "document",
   "bytes": 2246,
   "sha256": "e99a69699c6620e6c65e2cd03ae6f5eea4110bb472c36e8b1ee265f4b8e138fa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D5-STRUCTURED-OUTPUT-AND-TYPE-INTEGRITY-01.md",
   "type": "document",
   "bytes": 2477,
   "sha256": "b8778dcf18e1ed026233918db6b205f08a0965450ce347a0da6b9fe160a48e2c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D6-GOVERNANCE-AND-FAILURE-PRESENTATION-01.md",
   "type": "document",
   "bytes": 2679,
   "sha256": "ca565012d25cf82e16b85724e46801390b0f797927969285d5d0f8b038800ef6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D7-FIXTURES-AND-SANITY-01.md",
   "type": "document",
   "bytes": 2183,
   "sha256": "5abaca72ad6a7e2592ac57f9ed660bf333302e9267d13d2452372ba1f39b293f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D8-REGRESSION-AND-XM8-01.md",
   "type": "document",
   "bytes": 1969,
   "sha256": "2577b69ff8e14f6fde57d86fe81dbf169f7cb2b6c09d8e44dc5dbeb80dcc5409"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OB-D9-DESIGNATOR-UPDATES-01.md",
   "type": "document",
   "bytes": 1482,
   "sha256": "cf0850a6448d4a7c379b13d6b00f8b224369b091c3b9124076694291c6f0e933"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OPENING-ARCHITECTURE-AND-SCOPE-RECORD-01.md",
   "type": "document",
   "bytes": 17202,
   "sha256": "f8a1cffb9b05274ef7fb19de7715d095ceeb359c9aa4986e156abe3871bdb311"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3D-ALL-DELIVERABLES.md",
   "type": "document",
   "bytes": 91030,
   "sha256": "7aa49d6ca1d171bbc2b629c410fbd1a8ffd21ecad2fc30291f3358f88f65cd58"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/probes/ws3d_ob_cli_probe.py",
   "type": "python-script",
   "bytes": 11685,
   "sha256": "6a5e27128cfd4a78f914a7902634ec739c891b0eee29cc882bc14c0e2527588e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/probes/ws3d_p1p2_probe.py",
   "type": "python-script",
   "bytes": 6865,
   "sha256": "7634edffb60c3d226ed301fbe96f310528be756254895f4b1641d125fdeba6bc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D1-binding-dataflow-architecture-audit.md",
   "type": "document",
   "bytes": 11349,
   "sha256": "7e95ea5ed8d2b78794708f4afd4d037b19cd1266750fd125ea0c2d95cb067a6e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D10-end-to-end-acceptance-test-specification.md",
   "type": "document",
   "bytes": 9660,
   "sha256": "ab50346427044f534900cda15a91b0741802523f4a1d240432bac4e0eb55c7c5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D11-risk-dependency-authority-register.md",
   "type": "document",
   "bytes": 8066,
   "sha256": "6edc064d548f53bbdab149c100b72e02176fc684c56f7af6c18c7c07f697841d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D12-interim-xm8-preservation-ledger.md",
   "type": "document",
   "bytes": 15838,
   "sha256": "f55b81b0a49b045439e54b741761bceaac5d41916189a735afb69a31a4a8488c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D13-implementation-sequence-and-commission-boundaries.md",
   "type": "document",
   "bytes": 5965,
   "sha256": "d0dfdc328b4c9e66a721c5634de4045b913cbfc0fa3338d3d976240ce62c04f3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D14-executive-architecture-recommendation.md",
   "type": "document",
   "bytes": 12154,
   "sha256": "321de4d791865207e8eae84e9cf177462f37660557b350ed1ee64af9a226b449"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D2-user-facing-value-scope-model.md",
   "type": "document",
   "bytes": 10141,
   "sha256": "892f85c26f74f9ce7112cb2ba51482e1f1010d8b9e156c5cba173606206db40d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D3-binding-design-options-decision-matrix.md",
   "type": "document",
   "bytes": 6269,
   "sha256": "02df8839b709b151e9188f9135b21061a285aff339077bcfe4e8dfc3942a5668"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D4-c8a-reference-resolution-contract.md",
   "type": "document",
   "bytes": 8995,
   "sha256": "fbbba2004be89dc143a1dd645c54c33b6f32c6f600f8f1bc24bb5e9d3b715740"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D5-c8b-participant-join-result-contract.md",
   "type": "document",
   "bytes": 9863,
   "sha256": "2f4b74f438c7f4887cce856f0d58c9519418d03c55fd6f6b805349b9acdb07f1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D6-interpolator-consumption-design.md",
   "type": "document",
   "bytes": 6694,
   "sha256": "7075e3c39d00615a248894a769eb3224c256b626fdd10179b524e588f8a800dc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D7-memory-persistence-integration-design.md",
   "type": "document",
   "bytes": 25673,
   "sha256": "d368eb7c81e7460f312e67dbd714dbe90d0a83f1140e9043934b7e2b7562f0e2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D8-system-probe-sufficiency-extension-assessment.md",
   "type": "document",
   "bytes": 22545,
   "sha256": "11239551f84b25103c858dfb5b218a6ffe315c14df4f0f76740604936175a17b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/D9-user-facing-chord-examples-authoring-guidance.md",
   "type": "document",
   "bytes": 27006,
   "sha256": "274ef12b5d7face0314a4b93cc4bda516333743f3f6c6486c7ea73251f987e37"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/WS3-DESIGN-PACKAGE-CONSOLIDATED-DIGEST-01.md",
   "type": "document",
   "bytes": 36430,
   "sha256": "6d656d13ad060c9d2b6bc3a57ed94b358ceee59c820fde0fb59ede0ffa5a4eab"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/investigation-A-chord-side.md",
   "type": "document",
   "bytes": 42499,
   "sha256": "c7ab1a10bd9fe4f5beceede519a96597e1ec1d530505a5e5af1d311203a01dff"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/investigation-B-runtime-side.md",
   "type": "document",
   "bytes": 44085,
   "sha256": "6f9cf9a5cd7299258b8c73ef1d67d1843cd7fd80bc8edf2064ef5973484745a5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/investigation-C-memory-governance.md",
   "type": "document",
   "bytes": 58420,
   "sha256": "56fd79ab914613377138d413552240bbc1e03663fe11e929f50034281979ba0c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01/AD-DISPOSITION-LEDGER-01.md",
   "type": "document",
   "bytes": 15071,
   "sha256": "4c088a0a8cd4d669b486d8827aea7b708989542fd5f3174b6e057bea0f2f2195"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01/MVP-GOV1-01-IDENTIFIER-MAPPING-RECORD-01.md",
   "type": "document",
   "bytes": 2593,
   "sha256": "700a4544b383b51f68a8022ccb1c325e92e99a1ebb0c8ca2dd1339a7f9b47495"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01/WS3A-COMMISSIONING-PRECONDITIONS-RECORD-01.md",
   "type": "document",
   "bytes": 8943,
   "sha256": "0dcbe13c7bf1e7814f565d22d34805ddb802c677469363ea7cd3ccdba1be85fa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01/WS3A-IMPLEMENTATION-COMMISSION-DRAFT-01.md",
   "type": "document",
   "bytes": 12928,
   "sha256": "0d938cb4113cff988954ac263f076dc2cc64f346951571ca2c4bd616771debf2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D1-EXISTING-CONCERN-EQUIVALENCE-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 2781,
   "sha256": "3baf21932813bd4a02b8e05d36495f955b2925e36329c63a68874b9b4fe7bbdd"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D2-SEVEN-CONCERN-CURRENCY-MATRIX-01.md",
   "type": "document",
   "bytes": 3439,
   "sha256": "0b03c317b1af0a323a2434cc63b96961b9ae48115ab2d0842f3eb987f8d018bc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D3-AUTHORITATIVE-FUTURE-CONCERN-RECORDS-01.md",
   "type": "document",
   "bytes": 1810,
   "sha256": "ec88a396cf5392ea291114a88979b8e13af4901d439be39c82261f5c29f5b1fc"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D4-INDEX-AND-CURRENT-STATE-RECONCILIATION-01.md",
   "type": "document",
   "bytes": 1940,
   "sha256": "0056bcd88fd7f7b351d9f232082fb8ec8b645157dc17b0d61909787177c57745"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D5-MVP-RESIDUAL-REGISTER-ALIGNMENT-01.md",
   "type": "document",
   "bytes": 1597,
   "sha256": "9a0031a2bda3c370a11121d18914cc036f05821f7843ead58b3c6e3a3253699d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D6-OWNERSHIP-AND-CLOSURE-GATE-SUMMARY-01.md",
   "type": "document",
   "bytes": 3100,
   "sha256": "09b27a5cff3824d577453f8f8953e881b736ad9d3204163e53af5454b8c86e5b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/FCQR-D7-RECORDING-AND-PRESERVATION-REPORT-01.md",
   "type": "document",
   "bytes": 2925,
   "sha256": "d9871b4c94e54382dace59c88511ccd4d732446c75024e2de45e0c831802b517"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01/TRANSITION-READINESS-REPORT-01.md",
   "type": "document",
   "bytes": 10332,
   "sha256": "bcf8fcc177486a50515adfac97e8f37707b2ac3bf798072bcc570b60c036b122"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/WS3-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 15279,
   "sha256": "f7f746c016810bd9ab62713126ad3bc446075e940360170e084d87523217080d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json",
   "type": "json-data",
   "bytes": 72201,
   "sha256": "c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/refreeze-diff-summary-01.json",
   "type": "json-data",
   "bytes": 4314,
   "sha256": "f9b7a3e8926fec7544ff2e71d3810d6c5e275e0a4afea7bbd521e1708c0d6de8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D1-CONSOLIDATED-CHANGE-INVENTORY-01.md",
   "type": "document",
   "bytes": 7612,
   "sha256": "1b6e142366617feb44d89b0e16be0720e08a26b33ac4f8ad0aa5f3360b698132"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D2-DIGEST-AND-ATTRIBUTION-MATRIX-01.md",
   "type": "document",
   "bytes": 8812,
   "sha256": "67773cb1e61f5d4f6fb24a3850b017501cb7ebac0387f35f53240dbd5803ee79"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D3-REGRESSION-AND-LOCKDOWN-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 3738,
   "sha256": "87b58cfb5ae7ffe376dbf624cee7f688181b6de22539fb01bc83836a31c9309f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D4-MEMBERSHIP-CHANGE-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 2545,
   "sha256": "7fcc679dfed1909f086563794e473d2602b3ba9145068949b78da05e890757fa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D5-PROPOSED-MANIFEST-DIFF-01.md",
   "type": "document",
   "bytes": 4662,
   "sha256": "8f6975c0f06820f7eee7d9289630ecb42092976f1d71402524d5ce290568af84"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D6-REFREEZE-EXECUTION-CHECKLIST-01.md",
   "type": "document",
   "bytes": 2965,
   "sha256": "631d18ca3e973448fa09d636bcc4db45b752392ca16253ab1f3d38eeac95b4f4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D7-DRAFT-AUTHORITY-REFREEZE-ACT-01.md",
   "type": "document",
   "bytes": 3028,
   "sha256": "bc3e90b717c0188b6bc4c72e98f4e0d6f38d4c83d130279d4e0a013e23bb0b0b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/XM8-D8-PRESERVATION-READINESS-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 2075,
   "sha256": "9dc4b13d300c3695a41257550716b67cb2dcc4f65a5ec7fe9ae06fb3310bef37"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/AUTHORITY-CHORAIS-MVP-ER-01-WS4-CORRECTIVE-ACCEPTANCE-DISPOSITION-01.md",
   "type": "document",
   "bytes": 6380,
   "sha256": "5916c51965b98f0cc0c263124d408fbe5494c2dad969a95f835ef20213030545"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01.md",
   "type": "document",
   "bytes": 5685,
   "sha256": "4f758a0e2d0f7da71e51ffc90a067942a23d7eaf012c545baa6e0eec60e8502c"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/RC-WS4-6-LANGUAGE-HANDOVER-REGISTER-01.md",
   "type": "document",
   "bytes": 4095,
   "sha256": "76c2fde5d58edcb6cf8f4a3ada200f777bb569833b57c332920998edd4905ccb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-ACCEPTANCE-D1-DECISION-RECORDING-REPORT-01.md",
   "type": "document",
   "bytes": 3943,
   "sha256": "a52e62639e72ff69f51cac73604852393e64121bd4c0f08c7f538b9dfec394e0"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-ACCEPTANCE-D2-AI-DISPOSITION-MATRIX-01.md",
   "type": "document",
   "bytes": 3920,
   "sha256": "c622a080e4a0699ecf85ad64d26b329c89fd4fa88eb9e51d3db5ae1d2b6544a7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md",
   "type": "document",
   "bytes": 4419,
   "sha256": "89fdac043751f04f36de35ccc47f9b6ebf08dff5ac06acd55bcbc9c4bace530b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD1-RC-WS4-2-IMPLEMENTATION-EVIDENCE-REPORT-01.md",
   "type": "document",
   "bytes": 4249,
   "sha256": "84b99a2a5323ce8d5d0b17b65201aee9c4c460886ff2e436b16aa0f20bcccc31"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD2-RC-WS4-3-IMPLEMENTATION-EVIDENCE-REPORT-01.md",
   "type": "document",
   "bytes": 6090,
   "sha256": "539b8b5cdf2bc9256c493e0e5753e7dda04101e34758bbbb701b62a82826e9e6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD3-COMBINED-ACCEPTANCE-TEST-MATRIX-01.md",
   "type": "document",
   "bytes": 3328,
   "sha256": "4397f9bba4b8c1229aa68d812c46ed6548c7dd0ce444cf776c2d95b59a4305c8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD4-CHORD-TO-RUNTIME-TRACEABILITY-UPDATE-01.md",
   "type": "document",
   "bytes": 4895,
   "sha256": "4a8e7d2924620e7d556ae1dd1015ee48bd8473a4c9da3f3a8866bbf7bd873083"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD5-REGRESSION-FREEZE-RECONCILIATION-01.md",
   "type": "document",
   "bytes": 2807,
   "sha256": "95b8eda5efdb747c713567c03f70e05b94d69728509144fc5598e0ed617d8256"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD6-RESIDUAL-CONCERN-REGISTER-UPDATE-01.md",
   "type": "document",
   "bytes": 3377,
   "sha256": "93571efc2b1722d68f5ca92b440512130932833271076309c8102e00af64df00"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CD7-AUTHORITY-CLOSURE-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 3728,
   "sha256": "b51210e088f93ac6e07cbbb942f8cb6d278fcbf056992e667d9a4a36ec889f46"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-CLOSURE-READINESS-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 4983,
   "sha256": "1deb96d4e97400e359dad61df4a0fd02928a138e62f9b64e28e3a079b0aebf78"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D1-RUNTIME-SCHEDULING-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 14224,
   "sha256": "c05b9dd9c62ff4f89fd949999ae073a30092251c87219e5576bd534997d0cfd8"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D10-EXECUTIVE-RECOMMENDATION-01.md",
   "type": "document",
   "bytes": 8368,
   "sha256": "30935cf77825c1f90a0feb57a4549c2619d428cea6d393386d413c817c1af048"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md",
   "type": "document",
   "bytes": 21224,
   "sha256": "6da37b2f2b94a193ebef2c48f6f14b1a97589b85c2b14c15241810bb1ffce139"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md",
   "type": "document",
   "bytes": 14917,
   "sha256": "91ca8e69788323a9568d37ee710051e6a5fc74c6f956d4631eb200bcb0e0a7a7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D2-PARALLEL-EXECUTION-DESIGN-01.md",
   "type": "document",
   "bytes": 21194,
   "sha256": "36340cb8aac520128fa3b17dbead599e86d4f2333f94c2d1829334a2190684dd"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md",
   "type": "document",
   "bytes": 16172,
   "sha256": "440da42ceb34a153db4f2845ee284608122278e32283cca491c8d044ca1b6c22"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D4-CONTEXT-ISOLATION-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 5142,
   "sha256": "86ff02bd38ee37ff61c7a29db4e4789f7523bdd3e64bc2c9c8b858f9e5abad56"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D5-TIMEOUT-CANCELLATION-MODEL-01.md",
   "type": "document",
   "bytes": 7231,
   "sha256": "8a7241951d0336633e70aa4c3b3304494001492a9db246b0cceab1fccd7f18e9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D6-SYSTEM-PROBE-PARALLELISM-EVIDENCE-01.md",
   "type": "document",
   "bytes": 4818,
   "sha256": "d3df3e7020077cd4ffc16058e820a61ff1e7310a74fa959d3da33323ad84cede"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D7-ACCEPTANCE-TEST-RESULTS-01.md",
   "type": "document",
   "bytes": 7867,
   "sha256": "8a4136d548f51fa9d2374aa46c05a8043bcb9493eeff1c59b073e8d4ae344c77"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D7-XM8-REFREEZE-PREPARATION-01.md",
   "type": "document",
   "bytes": 4230,
   "sha256": "ae20c078e17a7dcec20ce9a5218ad8da78814c0f32e2f55129fdf6eae292b694"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D8-REGRESSION-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 4292,
   "sha256": "3530e1bbf66ae56808efbaa3956c755c06b1a39e0362a2349ab69ec0d2b1b76d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-D9-REPLAY-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 4456,
   "sha256": "0dd8fdc2171e4e53ccff80df207b38d21120a6ce300852e0a9361e8b3f308460"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-DELIVERABLES-ALL-01.md",
   "type": "document",
   "bytes": 175054,
   "sha256": "243949d379d3da41858e1645a277a4bb0717f9a630c49abce628a595c737f6fe"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-FREEZE-DIGEST-LEDGER-01.md",
   "type": "document",
   "bytes": 17804,
   "sha256": "ecbe6f4d58f4f6469fd676220451ad83bf66a49ab2219b9392d200b1f725c88f"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-FUTURE-CONCERN-ROUTING-LEDGER-01.md",
   "type": "document",
   "bytes": 8366,
   "sha256": "911940257362915561a93f5a4faad5d1b2f2717f4cdc8b45cc670a9dbe6795e9"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-GBR-PRESERVATION-COMPLETION-ASSESSMENT-01.md",
   "type": "document",
   "bytes": 3203,
   "sha256": "991ef4e408d266b0c57a048c73c123886e1496070a3269be90d31d6e31db99a7"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-GBR-PRESERVATION-RECORD-01.md",
   "type": "document",
   "bytes": 4094,
   "sha256": "6828304f75bf30bfc4914c762fdb3af92204014bdff236090f3b9404b138cf9e"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-GRAMMAR-BLAST-RADIUS-REPORT-01.md",
   "type": "document",
   "bytes": 12669,
   "sha256": "7faa693d64020c6da3ab134314834c7c53aba3b899f88554a3a8c64477619256"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-LADMIT-IMPLEMENTATION-RECORD-01.md",
   "type": "document",
   "bytes": 20433,
   "sha256": "c364dcd089094ea7befe297f699485d75388ec999e0a684bc490a244a5c30a22"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-PRESERVATION-COMPLETION-EVIDENCE-01.md",
   "type": "document",
   "bytes": 3420,
   "sha256": "875a9f032e08de3acab7dc68a193206e31309dd7122b2b4517775d61acd518fa"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-PRIMITIVE-INVENTORY-01.md",
   "type": "document",
   "bytes": 21354,
   "sha256": "021ec5f6c156305a53a29ad38d7c6f3fab490ec6a36b07c94dd54b1cfa1e1ce1"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-RESIDUAL-CONCERNS-REGISTER-01.md",
   "type": "document",
   "bytes": 19476,
   "sha256": "fabaca29ac11e4bf9a87586e9a5808c685e24e3e8f527ab367de1ac87ca07cb2"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-STRATEGY-PARSE-PROBE-RESULTS-01.json",
   "type": "json-data",
   "bytes": 6749,
   "sha256": "3e2005e2e1385dfe49bd1ca011b3f018788d4e42379d19dcea812615fb3080a6"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/WS4-XM8-REFREEZE-EXECUTION-RECORD-01.md",
   "type": "document",
   "bytes": 4640,
   "sha256": "af197d5d67b1077941c5d672d65ba7379b1c111c5e7c887c3f2fc2a143b70a3d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/prototype_entry_rule.py",
   "type": "python-script",
   "bytes": 3135,
   "sha256": "8dcb4ae89393ef04661c993b06fa4b8ab62e278b5db3246976b8bd0deed20e7a"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy_parse_probe.py",
   "type": "python-script",
   "bytes": 4400,
   "sha256": "4f7b866a11be2db94a505bb9c07b42516c1162908ef45331ffc5f7d5e6258df3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_ALL_upper.chord",
   "type": "chord-fixture",
   "bytes": 357,
   "sha256": "a64fefd952004e495f61f2b73039a8c6abb2252fd8051a962515be19a6278fa4"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_all.chord",
   "type": "chord-fixture",
   "bytes": 342,
   "sha256": "164dda62a3d663047f1b0f64006fb5f93a492d40fac4a345be05b57c76772a29"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_any.chord",
   "type": "chord-fixture",
   "bytes": 340,
   "sha256": "43f0d4a5a6ae48f7733c88e1b10d6e21e881e36af1784a0220bcd652025ab6ec"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_first.chord",
   "type": "chord-fixture",
   "bytes": 350,
   "sha256": "637c6f9c03f39a90baaf4a8937d1837e0d2cebfe2804e7bffc360b3c78fe3f82"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_named.chord",
   "type": "chord-fixture",
   "bytes": 350,
   "sha256": "32df4af3a0c0c0b4d9f920fe93e00f34d57f4a29bf51871493918b3894c76f9d"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_quorum_bare.chord",
   "type": "chord-fixture",
   "bytes": 358,
   "sha256": "afa7a326c4b32405f8ba9869a9b77a3cd207eedce3532b7f016f521b1209ec61"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_quorum_paren.chord",
   "type": "chord-fixture",
   "bytes": 364,
   "sha256": "050fe945ed3219e679f103ee7f8474e29fc7dd4774732c29ee1f5bd81d83a81b"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/strategy-samples/strategy_quorum_underscore.chord",
   "type": "chord-fixture",
   "bytes": 378,
   "sha256": "ad25f6ddcb587d40b09d7d4bee25950bceb17cbde26bbca0a928ddba77b40841"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D1-VALIDATION-LAYER-EVIDENCE-REPORT.md",
   "type": "document",
   "bytes": 7169,
   "sha256": "f5bfe616f827d74807edd6048debd717a7c3840925f9637bae25e0efafa815d3"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D2-HISTORICAL-FIXTURE-TEST-CONTRACT-COMPARISON.md",
   "type": "document",
   "bytes": 10205,
   "sha256": "708ed499e1cf7a68efb92cbaedfdc5092f84444978a92ed336ad4e4a16ca3da5"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D3-VALIDATION-LAYER-CORRECTIVE-DISPOSITION.md",
   "type": "document",
   "bytes": 8780,
   "sha256": "5ebe07505c7585086e3b44f97d4559dc02006ba8893cb9830e45ce7b814e8bdb"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D4-GOLDEN-FINGERPRINT-ATTRIBUTION-REPORT.md",
   "type": "document",
   "bytes": 6598,
   "sha256": "337ca2a5669d9bcbeee3b7c92a7b1218ecb5ad573bfcf7cff0b515f609b55d39"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D5-FINGERPRINT-CORRECTIVE-DISPOSITION.md",
   "type": "document",
   "bytes": 6539,
   "sha256": "01a02b7f29a25e71a7a5cf595d3c398a8e9b9c82f1e14634992136369b0eb407"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D6-COMBINED-REGRESSION-PRESERVATION-IMPACT-MATRIX.md",
   "type": "document",
   "bytes": 5613,
   "sha256": "4f4d962279e48f8301f990470ab4e416fb94c1084b3067b9848284ab49b10dda"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/D7-AUTHORITY-DECISION-BRIEFING.md",
   "type": "document",
   "bytes": 5883,
   "sha256": "e0c0771afb48e7084b0fb2f12c484cac198899d0bb938fe62003b9b6e6062a38"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01/DECISION-PACKAGE.md",
   "type": "document",
   "bytes": 67620,
   "sha256": "78a9fa493de6e02f6c1c91c38e237c4225103690310e675c923e6dba1a153c29"
  },
  {
   "path": "fugue:work/AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01/AUDIT-PACKAGE.md",
   "type": "document",
   "bytes": 67542,
   "sha256": "c83db0a0a0cbd43ea36f7d965920609ee452631e2519dd89b50c70a6e10b7ce5"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/.DS_Store",
   "type": "unknown",
   "bytes": 10244,
   "sha256": "9c4c2990fc818343be5d1381a8f2b561026c794eec062bf87e5267f3d0d3f5ab"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RA-TAX-2-COMMISSION-01.draft.md",
   "type": "document",
   "bytes": 6070,
   "sha256": "0c698b28d73021ff028394182bf70a41383fff7e7c561754e378bb91bb7b65d0"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-01/D-REAL-CHO-1-verification-findings.md",
   "type": "document",
   "bytes": 7584,
   "sha256": "259edd7a1d6399f03bfc47a66debdb875e7cfe293799d16a17365ba4767422a9"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-01/D-REAL-CHO-2-substrate-reconciliation-plan.md",
   "type": "document",
   "bytes": 7801,
   "sha256": "d02fde00aa3470cbc271645f90ece9ec7921a140bbbdcdacc46947ea109f34fe"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-01/D-REAL-CHO-3-reconciled-substrate.md",
   "type": "document",
   "bytes": 7816,
   "sha256": "a68a1d309be2c3d99dca583e7879947acbb6ac23ded043c32b58b231e04e945a"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-01/D-REAL-CHO-4-validation-report.md",
   "type": "document",
   "bytes": 6747,
   "sha256": "dae7a089dd3d5b088cca3399812fc03169f005aa21e8e084e218f09e0f29fb8f"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-02/D-REAL-CHO-10-identity-exceptions-implementation-report.md",
   "type": "document",
   "bytes": 16716,
   "sha256": "42933d9da1dbe4dc06148f16eca9d8f6de01935ef09af34a6a5f4707f3f5bffb"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-02/D-REAL-CHO-5-identity-migration-design.md",
   "type": "document",
   "bytes": 33311,
   "sha256": "a6979e91f8013d842991261e4e043e771779f8021fddf75a0812c0d6797eca3e"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-02/D-REAL-CHO-6-implementation-changes.md",
   "type": "document",
   "bytes": 18671,
   "sha256": "ad6499466ed952d7777a7a530acae282f85c228a25d150533ef838071c96784e"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-02/D-REAL-CHO-7-compatibility-assessment.md",
   "type": "document",
   "bytes": 8809,
   "sha256": "9911306139f026a224962a327cc620edb04db5f5b60b0bf24fda3494339a7523"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-02/D-REAL-CHO-8-validation-report.md",
   "type": "document",
   "bytes": 11165,
   "sha256": "f190d1083d173006559935f21b2b86089fae4f18037dcb25334d5343dae6d3f1"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-02/D-REAL-CHO-9-identity-exceptions-disposition-package.md",
   "type": "document",
   "bytes": 49325,
   "sha256": "bee3f85ac743aa3de96d549dcdfdb8a02b0e8b46ed54b05a8878f34e43afa17f"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/D-REAL-CHO-11-admission-surface-inventory.md",
   "type": "document",
   "bytes": 17487,
   "sha256": "76894426cbc5b71cbd79ca148ccee2295bb0d6969878a23c4b91c8d8f84018b3"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/D-REAL-CHO-12-relabel-design.md",
   "type": "document",
   "bytes": 10950,
   "sha256": "9376757a0a8042e0a1c0d9ba29415e88cc593f596129bdba36b2209c2585e0da"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/D-REAL-CHO-13-implementation-changes.md",
   "type": "document",
   "bytes": 10680,
   "sha256": "76e18e5c9bfade7180837fceeb0d672c64d35b93ff4eebe3a14d1cbe2f29f393"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/D-REAL-CHO-14-validation-report.md",
   "type": "document",
   "bytes": 9096,
   "sha256": "8ef7084c54f5b4b9feeb3cb8877a556625e15616f88ddfe3b49547e5a4fcc42c"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/D-REAL-CHO-15-conformance-position.md",
   "type": "document",
   "bytes": 8202,
   "sha256": "8424e1154b71498257ff8d73d87fa8bb28f071587d5e824613eb41db0509d317"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/rename_pass.py",
   "type": "python-script",
   "bytes": 6255,
   "sha256": "2f0f08d0ded7d7f4cbd5c1616025cd9dca168e1e35349191cb8648e5ebe73847"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-03/xm8-refreeze-REAL-CHO-03.py",
   "type": "python-script",
   "bytes": 4385,
   "sha256": "39df3294a0a09133c60e6a1e862f570c5afab98277082c7500ce7967016854a8"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-04/D-REAL-CHO-16-addressability-design.md",
   "type": "document",
   "bytes": 10580,
   "sha256": "e94d53d5a21f08ee95dc2300b4a66ca88c961ec25146af921e1a28ade8752d84"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-04/D-REAL-CHO-17-designation-model.md",
   "type": "document",
   "bytes": 10304,
   "sha256": "6e3f78a404310ba1915150ff9b53f93792870c94f5962f1fa1a29935ecab5e22"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-04/D-REAL-CHO-18-implementation-changes.md",
   "type": "document",
   "bytes": 7977,
   "sha256": "19437991c94e2b716a11d61faa786dc36a94ffe7f937e914888b75142b089710"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-04/D-REAL-CHO-19-validation-report.md",
   "type": "document",
   "bytes": 7464,
   "sha256": "2c5c38cd40bec0d3ce6f8fe5f152e1f92cbcef20a6c49bb5fa923ae97cc96c3d"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-04/D-REAL-CHO-20-conformance-position.md",
   "type": "document",
   "bytes": 12049,
   "sha256": "402bfaa0e51442dfb95ed8c3eb434a7e768607096ec2dcd2a03859790b001ea1"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-CHO-04/xm8-refreeze-REAL-CHO-04.py",
   "type": "python-script",
   "bytes": 4365,
   "sha256": "c537591c32eb3a0c30765665fbba185f7cc054baa62e62aa10d9cfa494f04316"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-01/D-REAL-LAT-1-implementation-design.md",
   "type": "document",
   "bytes": 13466,
   "sha256": "c4398a14d0b1904450c2f2cbbb6e3f3568a32045b869549857ed134f01914539"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-01/D-REAL-LAT-2-implementation-changes.md",
   "type": "document",
   "bytes": 12007,
   "sha256": "85c299950b979b7c6ad91f59adf38fa094af8bb16ae91cb4ad4e8cec79381291"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-01/D-REAL-LAT-3-validation-report.md",
   "type": "document",
   "bytes": 8603,
   "sha256": "dbfc40536f0819f5fa938fc1e7cd8a433a651d556b1e1041f1d1fd9542a8650b"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-01/D-REAL-LAT-4-conformance-position.md",
   "type": "document",
   "bytes": 9032,
   "sha256": "daf5ccd96b1dac178d6108e83e8062f779dfd4364f9770e421b0f934a9a906a8"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-02/D-REAL-LAT-5-pipeline-realisation-design.md",
   "type": "document",
   "bytes": 18962,
   "sha256": "5f340632fc8ebece23fd4fb81bcb06fcb890053b7f399cec44ea4f3520ab90f5"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-02/D-REAL-LAT-6-implementation-changes.md",
   "type": "document",
   "bytes": 6997,
   "sha256": "322883b66b36a08f966f11e5fa4f1ab26ea13d38d0f5a1dbe02b81727e13bd0a"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-02/D-REAL-LAT-7-validation-report.md",
   "type": "document",
   "bytes": 7241,
   "sha256": "f9d8c31b78921a6bb7170fe60b1059fcc74631ac20056e88adc62980fa339cad"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-03/D-REAL-LAT-10-implementation-changes.md",
   "type": "document",
   "bytes": 10631,
   "sha256": "37c9df0d8e18593c62fd01e63fb6795c994308c6e6e0c860c05f098b2c2a66f3"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-03/D-REAL-LAT-11-validation-report.md",
   "type": "document",
   "bytes": 7362,
   "sha256": "476979d6ddebb3c3a7b65c62226862ae99c4e8ac542b16be7844e5180bd21d66"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-03/D-REAL-LAT-12-conformance-position.md",
   "type": "document",
   "bytes": 9510,
   "sha256": "9576824d18700f1512335fa2949e976460192c7c9de049e18e6b625cc5320abb"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-03/D-REAL-LAT-8-trust-layer-design.md",
   "type": "document",
   "bytes": 13478,
   "sha256": "e9545d4877a7fac537cb9d02bc78240b12e952e2556d5ff4308334d8a4164277"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-03/D-REAL-LAT-9-provenance-chain-design.md",
   "type": "document",
   "bytes": 11549,
   "sha256": "ff8a53e43a978f571288a2d5a3e4623e451b8c8b4874775cbeffce4ba5dbaf2d"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-04/D-REAL-LAT-13-registry-seam-design.md",
   "type": "document",
   "bytes": 15103,
   "sha256": "d1eb7f2fc05bea8da3f62fda356f5fcdbf211235fc6a1f35a8639b2b009ef0e7"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-04/D-REAL-LAT-14-resolution-model.md",
   "type": "document",
   "bytes": 8866,
   "sha256": "cadc10f9311ae1ce7e4fb9251e9d378c8ebd55730d8cb78f40197badb58953eb"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-04/D-REAL-LAT-15-behavioural-delta-analysis.md",
   "type": "document",
   "bytes": 12547,
   "sha256": "68aec967bcd9e60a5201293472629efb7f82ec8e7402097f4da013333a6195fe"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-04/D-REAL-LAT-16-implementation-changes.md",
   "type": "document",
   "bytes": 8853,
   "sha256": "279621f8c06cd97885e81ad07ff9fa1b737540be6ff0a5f99c8e73ecf39375ca"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-04/D-REAL-LAT-17-validation-report.md",
   "type": "document",
   "bytes": 5945,
   "sha256": "81557823f80970b8544a6c7e638c8a9e726d8ce31134c9118deca1b5336bee18"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/REAL-LAT-04/D-REAL-LAT-18-conformance-position.md",
   "type": "document",
   "bytes": 9751,
   "sha256": "97d7dad9a6a3a2015fb0dd2959f6cbd296b197e217bde1d56b8dbae4c92a5e42"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/D-RVR-CHO-1-operational-validation-evidence.md",
   "type": "document",
   "bytes": 23567,
   "sha256": "f7f15b9b5701498565dfb5bd9ed351cfca1d6a5bf383edef135d0687ed059c9e"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/artifact_cli_registry_inspect.json",
   "type": "json-data",
   "bytes": 7745,
   "sha256": "7ea8f555fef9468be8538f4810f5bbeaa06b20819002430e48e978dbb0118505"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/artifact_cli_registry_inspect.stderr.txt",
   "type": "text-data",
   "bytes": 0,
   "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_a_substrate_and_runtime.py",
   "type": "python-script",
   "bytes": 14254,
   "sha256": "d788dc157f846a793722fc2c345dac3328343625300922df81ae6c9ec9fd786c"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_b_inspector.py",
   "type": "python-script",
   "bytes": 8008,
   "sha256": "4b93cef93748b4ac80e1ecf3f494d412af8903f276d82fa254162213531dd39e"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_c_impossibility.py",
   "type": "python-script",
   "bytes": 5342,
   "sha256": "08c1d0f8694f2c408ff1e62d8b7f4bb32bd311e00dbae4096396128774610cdc"
  },
  {
   "path": "fugue:work/REGISTRY-ARCHITECTURE/RVR-REAL-LAT-01/D-RVR-LAT-1-operational-validation-evidence.md",
   "type": "document",
   "bytes": 12850,
   "sha256": "b96e6fb3d77c3b447e72d40cf44102a655e6d79e90a4ac9c097c269c21a7a29e"
  },
  {
   "path": "fugue:work/WS3-COMMISSIONING-INPUTS/WS3-COMMISSIONING-INPUTS-01.md",
   "type": "document",
   "bytes": 9096,
   "sha256": "f641a9d076c192497c02b73014d9c2984fa43b65b756f119094a1c7e2fe8ba56"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0107-memory-layer-separation.md",
   "type": "document",
   "bytes": 7574,
   "sha256": "87c1db73396ef087d87a85fcd7d0635d3a31ef557bfbace0fbed7bbc3cd60382"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0108-execution-memory-contract.md",
   "type": "document",
   "bytes": 7302,
   "sha256": "acc8e02a2e9975e659170c52210a2d377d2f642a3274527f3b26d5e35e72adce"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0109-provider-memory-contract.md",
   "type": "document",
   "bytes": 7465,
   "sha256": "8e7a87c2793c7c43c25c6c31d645a6c8be992861dca9beaae9d5c780bcd13bc5"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0110-memory-boundary-layer.md",
   "type": "document",
   "bytes": 8591,
   "sha256": "f9d5d5b56e9910df49e6248fb22f817562f43b8d8631a47cd24a2e64a72ced83"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0111-identity-carriage-model.md",
   "type": "document",
   "bytes": 7740,
   "sha256": "73e419422269e0f0cea9bce1650776cb4667eb70168ac2d80e8ede29d6aa60ea"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0112-memory-space-topology.md",
   "type": "document",
   "bytes": 11790,
   "sha256": "cc4743c2b2c7af1ce3859e306f5352b55f5eb736ffb7fd3775c4f0c312cfc9bf"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0113-memory-lifecycle-persistence-recovery-model.md",
   "type": "document",
   "bytes": 14959,
   "sha256": "12b7496ad89ea528cc2828b97d0cf2f7f74906463bca514986398a9925acfd58"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0114-memory-provider-capability-model.md",
   "type": "document",
   "bytes": 15700,
   "sha256": "a9d0241976cfb7ad4e3f0dd5a8482bab7382aacd3bf8b21437dbf84dfeb906cf"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations-quality-review.md",
   "type": "document",
   "bytes": 13782,
   "sha256": "2e5938caeebda89dabc65d427ec0c511c9ba5b76dfc495361496ffd175aae1e0"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations-readiness-determination.md",
   "type": "document",
   "bytes": 7735,
   "sha256": "64ff47d6160b87e8e313b661ae2477d2d95e6af1a6c159775e384dff5ffbfc07"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0115-knowledge-ontology-stewardship-foundations.md",
   "type": "document",
   "bytes": 23395,
   "sha256": "5a61eb589949ec5b8b5be734059fb6e9f40bfd1dfbf28d03573d3fb4369d818c"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0117-knowledge-assertion-model-quality-review.md",
   "type": "document",
   "bytes": 13250,
   "sha256": "97add64ab431bb790a1d9d4bc1ec4bbcb5491c49576b986ac9c4a2392f60e1b3"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0117-knowledge-assertion-model-readiness-determination.md",
   "type": "document",
   "bytes": 10209,
   "sha256": "0d22530847e898e3c70655b0f308a971cb70a80e28f5403643d60f86018d18d1"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0117-knowledge-assertion-model.md",
   "type": "document",
   "bytes": 25209,
   "sha256": "52ae4c8b609a9e2998a34b4fd533e926718ac039eb8746893cf34f4c8b1a0e38"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles-quality-review.md",
   "type": "document",
   "bytes": 13726,
   "sha256": "168f21acbb8f75ed622647f36a0606c0020175d4f985530e50143607b80726b9"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles-readiness-determination.md",
   "type": "document",
   "bytes": 13591,
   "sha256": "0e922c955debb3cff57ef0817b1f4750ff25fbc0be1e950aed1663e787eda15d"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles.md",
   "type": "document",
   "bytes": 39036,
   "sha256": "370e1e18b57e0cc0c8acb2038c3d86797a16b2d9411ebf4f698487474c0826b0"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0119-relationship-model-quality-review.md",
   "type": "document",
   "bytes": 11829,
   "sha256": "97e061f3349cfae719dbd26598b5d2d209c50a5226a06c06c0e97e8e50bdcf21"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0119-relationship-model-readiness-determination.md",
   "type": "document",
   "bytes": 18105,
   "sha256": "ae69ca272e63ff7edf06893a0c9f351a92b84f5bf88c096b91159d03edecc1ca"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0119-relationship-model.md",
   "type": "document",
   "bytes": 48587,
   "sha256": "bd52ae189dd71aa1d4f425eb1b9a767ef3dce0d7afd33b05cd504800a86469f1"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0120-relationship-vocabulary-quality-review.md",
   "type": "document",
   "bytes": 14265,
   "sha256": "25ba5006ecab663e0fd4e37ad3aad84c7d974823706e3fa29521b742d001c522"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0120-relationship-vocabulary-readiness-determination.md",
   "type": "document",
   "bytes": 18699,
   "sha256": "b99d6f41ec222ffa1b77cee44e8c93a304b348d75b81466d9eeb9da3793c5b96"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0120-relationship-vocabulary.md",
   "type": "document",
   "bytes": 39003,
   "sha256": "c75e7970a45614be59cec318e6d475d6bac3cf6320ab6c3d246d9a2320671b12"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0121-relationship-aggregates-quality-review.md",
   "type": "document",
   "bytes": 20857,
   "sha256": "877912895e74f3d6c70d92fb79d6fd441e4fddea933450c10df852a8dbd1fcc2"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0121-relationship-aggregates-readiness-determination.md",
   "type": "document",
   "bytes": 16670,
   "sha256": "da458a875eb346c822550bd17d0b596f69623078b6db79961fb1673766e695cb"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0121-relationship-aggregates.md",
   "type": "document",
   "bytes": 79720,
   "sha256": "29d318f6604aff61ceb77f810daa236226d059ecebbef65e87fa06b7eb7e1757"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0121-relationship-storage-representation-quality-review.md",
   "type": "document",
   "bytes": 18786,
   "sha256": "4155b73aae36f1e8d46b5452f07f81a5092d0dacbec1de596e7046c2656552be"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0121-relationship-storage-representation-readiness-determination.md",
   "type": "document",
   "bytes": 18199,
   "sha256": "4790fe13bf56d9c2c98662256ec401d75e5d46af5db1dc6266b4de1ad3de2e44"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0121-relationship-storage-representation.md",
   "type": "document",
   "bytes": 44710,
   "sha256": "13f7d7a9e9b21547d9f187cc836607fcb79343b490eb2abf9263cdae930bd752"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0122-perspective-and-lens-registry-model-quality-review.md",
   "type": "document",
   "bytes": 13973,
   "sha256": "f0bd96c96b60b4ce2a10b247724b9affe15cdba7abd3c26c141c43e961a864d2"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0122-perspective-and-lens-registry-model-readiness-determination.md",
   "type": "document",
   "bytes": 18993,
   "sha256": "ab877b6dd2f821df42bedf6787a4512c26caa6e258225e0f47db7b0ea230231e"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0122-perspective-and-lens-registry-model.md",
   "type": "document",
   "bytes": 40956,
   "sha256": "b7a857910eb75d11eb310f2addbc1715ebfb50405329cecf9f5e396a2fa1aae3"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0123-engram-model-quality-review.md",
   "type": "document",
   "bytes": 9904,
   "sha256": "39f268f98c385dfd9fac86ae025a66c534b10f52c97f3a5e94b53f0624eb0269"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0123-engram-model-readiness-determination.md",
   "type": "document",
   "bytes": 13412,
   "sha256": "56b8ee29a3c3623102635865cd0b225236ce982cdaabc1b1100fd10ffbcf7582"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0123-engram-model.md",
   "type": "document",
   "bytes": 43496,
   "sha256": "e72ba9f9377a39b1af8e9310f880174e6bb8de0966ac490659cdb52767e2d399"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0124-understanding-model-quality-review.md",
   "type": "document",
   "bytes": 12317,
   "sha256": "50f020b9bfac0258521bd4fd5d206dcdb22b7eb2364de72d4eff9aa2ed239bd5"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0124-understanding-model-readiness-determination.md",
   "type": "document",
   "bytes": 14429,
   "sha256": "b9f198bf534795522cc9c380deabd07a0c50c968763695e9674e763afbb909bd"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0124-understanding-model.md",
   "type": "document",
   "bytes": 54109,
   "sha256": "bff1397698f6b138f445cceb2ed68854a8a6d465a69d8a163d342011ceccbfea"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0126-governance-stewardship-model-quality-review.md",
   "type": "document",
   "bytes": 14499,
   "sha256": "251dbf2af913d2f885e74c5cd1f45697cdf8da8b6aa648d7e5719a5699646e3a"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0126-governance-stewardship-model-readiness-determination.md",
   "type": "document",
   "bytes": 19427,
   "sha256": "c6c1614f384a29296df0e51881d4ca5a05c7c150852b57f517902190f17e49b6"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0126-governance-stewardship-model.md",
   "type": "document",
   "bytes": 58326,
   "sha256": "52ce9652d670a23d9b71b3886bcaa03bb428a32039c0a5338723d92c19dd5682"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0128-collection-model-quality-review.md",
   "type": "document",
   "bytes": 13841,
   "sha256": "c52a92fb57c4e8bce7fb134b505fe83ffee0c53cafb860bb70c7bbdc86188765"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0128-collection-model-readiness-determination.md",
   "type": "document",
   "bytes": 23229,
   "sha256": "d77997346340d21b67d506f770ee190514f0855623e05ab72b861188d9011756"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0128-collection-model.md",
   "type": "document",
   "bytes": 61197,
   "sha256": "5ad2e963e6848987a944b6c8ea15e3a5ce00149d1235abe167d5ee9959385d10"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0130-discovery-model-quality-review.md",
   "type": "document",
   "bytes": 13307,
   "sha256": "9a2803ccb4a5c1955a0b2e568b1ce5abb9a8f13b8d0bc6f67ac2758153dfac77"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0130-discovery-model-readiness-determination.md",
   "type": "document",
   "bytes": 28555,
   "sha256": "9851643998010567684c0f98ee1d8c7da11e42a885a6773601b8b850dfe019a0"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0130-discovery-model.md",
   "type": "document",
   "bytes": 65918,
   "sha256": "1316263cc85b0243aad0d5bfa88055e0a4ce3526dd93348ad0bc1d6abb4903e9"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0131-discovery-context-model-quality-review.md",
   "type": "document",
   "bytes": 16150,
   "sha256": "e3a2ca8cfd3737df9a6fc9b070e52b03cffa7ae2f7a832c1f08342862916fe55"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0131-discovery-context-model-readiness-determination.md",
   "type": "document",
   "bytes": 35715,
   "sha256": "4b69e89ac875896244288990fa6a4f0f3adc6d92bed460f5c01a844489fea8ae"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0131-discovery-context-model.md",
   "type": "document",
   "bytes": 67324,
   "sha256": "19a5aa638b962490c8bc60b4dbb05294fd29c584254af7d5407e56bea3fed650"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0132-discovery-ranking-strategy-model-quality-review.md",
   "type": "document",
   "bytes": 17737,
   "sha256": "0c4453adcc673282c9ff2f5c34b07d865d9dde92b31092215364e06080ee72e0"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0132-discovery-ranking-strategy-model-readiness-determination.md",
   "type": "document",
   "bytes": 25359,
   "sha256": "831400bd9a9bfc213b8ed2f90dcf0f35829c7f0b772a9b1fde2c75c0ffb104d1"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0132-discovery-ranking-strategy-model.md",
   "type": "document",
   "bytes": 63821,
   "sha256": "28934c8b0d6215dd4ccb1a539df84e77d9c7349c5d23da2f4a32fe961dd37c50"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0134-distributed-discovery-model-quality-review.md",
   "type": "document",
   "bytes": 26078,
   "sha256": "cc9b0804a02b5c642d8573305c1689daf209e6d7fcebd2f8a3c7b48510d7c39d"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0134-distributed-discovery-model-readiness-determination.md",
   "type": "document",
   "bytes": 7602,
   "sha256": "093b6bbccefbe0f3e12b4ada7fa9aa48ddca5bde401dd9b854ed849a4af34343"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0134-distributed-discovery-model.md",
   "type": "document",
   "bytes": 79364,
   "sha256": "13f5ec65aa5c7fcdc134778d293be3cfdffcc07d91f18f37d6ea48466723fd62"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0135-federated-discovery-exchange-model-quality-review.md",
   "type": "document",
   "bytes": 35280,
   "sha256": "128572112ad4328f51f1daadf3468d31b4a91e13e8827e9ad41569ecf6aaca8a"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0135-federated-discovery-exchange-model-readiness-determination.md",
   "type": "document",
   "bytes": 18830,
   "sha256": "cc8cafc09057ae79d6c778b2ca4ca917e2da1c57c8b22648b4be8837a09e0ec9"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0135-federated-discovery-exchange-model.md",
   "type": "document",
   "bytes": 83065,
   "sha256": "8ac92f081ce59b924c424a778f1f64a441259d405967a59ed53ca82d06caf091"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0136-discovery-analytics-model-quality-review.md",
   "type": "document",
   "bytes": 27527,
   "sha256": "9d8155ac363f29c6af3a4a3efa3b71a33d722fecec175b05e6dcc5448cfb3314"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0136-discovery-analytics-model-readiness-determination.md",
   "type": "document",
   "bytes": 19615,
   "sha256": "1b165e7bf4fd575f068fc1eff7e53f31f5ebd322fb212ce61afca035ec851be7"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0136-discovery-analytics-model.md",
   "type": "document",
   "bytes": 79255,
   "sha256": "95fd32101ec60fc8f5c5deaadd03a6536a222260a6915416502b0f1a88a99612"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0137-mesh-re-evaluation-and-contradiction-model-quality-review.md",
   "type": "document",
   "bytes": 26606,
   "sha256": "7dee79e132b11f79be3c1345ac3f19bc618af1cd4233c933fed21b5bcbf330bd"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0137-mesh-re-evaluation-and-contradiction-model-readiness-determination.md",
   "type": "document",
   "bytes": 31282,
   "sha256": "3acfec7c6854d47a3b2056f83068106e9d569cd8e66f8236129d5bb86bdb5f31"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0137-mesh-re-evaluation-and-contradiction-model.md",
   "type": "document",
   "bytes": 91629,
   "sha256": "7065d3a92c717ed7cb0668b2c58c51af5f7cfe9418aa296ab8c85d60b9ec336c"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0139-visibility-model-quality-review.md",
   "type": "document",
   "bytes": 38113,
   "sha256": "1d70b4da4db1e69053ed4f5e35a28e03f0eeef98326718c6d34e4f5184de9c62"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0139-visibility-model-readiness-determination.md",
   "type": "document",
   "bytes": 38283,
   "sha256": "a7d7ed154ccc92cf6a022efa2ac1de95f65eb44108abd573d29dc3913680d4cf"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0139-visibility-model.md",
   "type": "document",
   "bytes": 84599,
   "sha256": "b8409aa045c626654abf7892b60acb2d63b2314cca57e9d80a4c520e06a01599"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model-quality-review.md",
   "type": "document",
   "bytes": 34070,
   "sha256": "8edbb8ab90e374346e40980cd3502efe03ae7643626fd7b1d1fede34bba31cc4"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model-readiness-determination.md",
   "type": "document",
   "bytes": 19799,
   "sha256": "4c1e9066e63b8260a9a783fa6093c2afdd952f72a34c1b534a6a3a6818f45f91"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0140-federation-trust-and-governance-alignment-model.md",
   "type": "document",
   "bytes": 76647,
   "sha256": "54977e07fbf4f9ca7fb3c7cc66629160d376b0a5603e48224a35c93fb5a0cf5e"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0141-bridge-lattice-pattern-quality-review.md",
   "type": "document",
   "bytes": 28972,
   "sha256": "9ca7220fc9742a519695279bc20485e29492dea5fbd8e1ab97128c4bdfc8ab20"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0141-bridge-lattice-pattern-readiness-determination.md",
   "type": "document",
   "bytes": 22347,
   "sha256": "7a7ef1a09cdd8fd777e3285b3294eca6dd22b3b4e111cc02780225f48eeaa971"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0141-bridge-lattice-pattern.md",
   "type": "document",
   "bytes": 78838,
   "sha256": "88e3367006506802e3d22ce77bc7a146593523344b881d796bcd0de431136717"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering-quality-review.md",
   "type": "document",
   "bytes": 31718,
   "sha256": "41cfb14bcbd4b0e540dd7b862b0e47a30ce86a4f845c1ab4118774f7dd50644d"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering-readiness-determination.md",
   "type": "document",
   "bytes": 27740,
   "sha256": "028e8d486632e67f767b84b77afe4382122ad30732fc7ac77abf80d98a49621b"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0143-knowledge-lifecycle-and-storage-tiering.md",
   "type": "document",
   "bytes": 83457,
   "sha256": "b629926943a371392e3751945d2577d5e36459343cea15cb005ad6f5d21cc412"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery-quality-review.md",
   "type": "document",
   "bytes": 43930,
   "sha256": "82bb5c9ac9b4fd8f246ef482091c3fe07924ed64221d7c8e147731b44261bb19"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery-readiness-determination.md",
   "type": "document",
   "bytes": 20278,
   "sha256": "b9c29ff6cf7063c9a435d6057f06dffaf192d3068dbefa735c515bf59a6f0f93"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0144-preservation-snapshot-backup-and-recovery.md",
   "type": "document",
   "bytes": 97592,
   "sha256": "11ae7220a5f6705bc64784c0cbe410bb07b2ad796e38b57e9a1c18ea3fd46734"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0145-operational-governance-and-knowledge-health-quality-review.md",
   "type": "document",
   "bytes": 48662,
   "sha256": "e7b66b312307ec0d8db6acc941d6ea3f2400c23ba46ec19aa670cffa84c662f4"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0145-operational-governance-and-knowledge-health-readiness-determination.md",
   "type": "document",
   "bytes": 21899,
   "sha256": "740b8c7931acb7ad8ec4ebaf4d47bb0199a85f7979cab56a9111f1a2c4d0345d"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0145-operational-governance-and-knowledge-health.md",
   "type": "document",
   "bytes": 101156,
   "sha256": "cfdf4f8b7fbb5d061e6cdc9fb0e05492f899af6236a4c75fd7bed5f0d7cda805"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0146-operator-surface-consolidation-analysis-package.md",
   "type": "document",
   "bytes": 6858,
   "sha256": "ab07450c4c12b5ada2ecc22d2dadcf0a36b9eb88d565da7afb645673939ead06"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness-quality-review.md",
   "type": "document",
   "bytes": 9315,
   "sha256": "c5a067d3480b64b64a04ef011047a93211d27d5054645a17783d895c6643a29f"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness.md",
   "type": "document",
   "bytes": 16702,
   "sha256": "de57e025ec7d4f41c0218e797defc59475008a460664fdc9d65888a9c6f5c937"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0146-operator-surface-consolidation-into-sutarti-draft-r1.md",
   "type": "document",
   "bytes": 14758,
   "sha256": "626c6d84737b6bb21232b78fd6af96ba7f1149f8e0bba765fccb4c6c543e42a7"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0149-governance-framework-implementation-form-quality-review.md",
   "type": "document",
   "bytes": 44470,
   "sha256": "c4c007c94716c7e2c1c2c50947e5bfe3d70383cb40fa371d9d7672234136a7f0"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0149-governance-framework-implementation-form-readiness-determination.md",
   "type": "document",
   "bytes": 30475,
   "sha256": "437c6f593a174abdd90241e3cc38bd09843e15244b9639f3854730910e2e7fa1"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0149-governance-framework-implementation-form-remediation-report.md",
   "type": "document",
   "bytes": 18872,
   "sha256": "c0629b1a8c995668c36850cbfc0abfd2222416b435e2709c8efcca8df9af90bf"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0149-governance-framework-implementation-form.md",
   "type": "document",
   "bytes": 108339,
   "sha256": "3c726c4def882e9fde45bc4381d1cd5d90fbe70d760b8ddba0e88e71183f65d9"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0150-canonical-lattice-object-schema-quality-review.md",
   "type": "document",
   "bytes": 28749,
   "sha256": "516ae57e71dae879074a5c8cd610f7a32fc563aaefe422e50d7275f22b6efbb3"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0150-canonical-lattice-object-schema-readiness-determination.md",
   "type": "document",
   "bytes": 16438,
   "sha256": "f424b310969f66f582d3968554f3b96d6c5f2fdfff72c265e4737faeefb243b5"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0150-canonical-lattice-object-schema-remediation-report.md",
   "type": "document",
   "bytes": 9402,
   "sha256": "c8e224bbe95458da115b477506c61c121c5bb0b46d41d29a05e97217abacb860"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0150-canonical-lattice-object-schema.md",
   "type": "document",
   "bytes": 70466,
   "sha256": "5040a110cf83bc07e19739cea44580f65ef2ef48dca22fa89b12273a4c09409f"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0151-registry-identity-model-analysis-package.md",
   "type": "document",
   "bytes": 29779,
   "sha256": "636fd88b4068fef10f3c5db8c25adc648e6ed9a6062a0f7315b40b3feb85158f"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0151-registry-identity-model-discovery-package.md",
   "type": "document",
   "bytes": 25550,
   "sha256": "ae5fd6cdf600d309ce362fd424a2f1654dbe67dc8b987710ae5afc1a3c0116ca"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0152-registry-addressability-model-analysis-package.md",
   "type": "document",
   "bytes": 52351,
   "sha256": "338194dd3c921ef7354e89be758e1dcb28ffd11d0f2804d6c698d4d42f7a20ed"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0152-registry-addressability-model-discovery-package.md",
   "type": "document",
   "bytes": 52828,
   "sha256": "8c36be58a6675f0999acd9fcc2e55437d350f5c4ef2655c033cc8d91e53fdba3"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0153-registry-resolution-model-analysis-package.md",
   "type": "document",
   "bytes": 42533,
   "sha256": "42bc67a778554a0e5c628f031b5db8a77dc2545e7113bad8f88775e137fef895"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0153-registry-resolution-model-discovery-package.md",
   "type": "document",
   "bytes": 32205,
   "sha256": "044e54a4a072f5d2d81afbd1c9ce6aee963f271d38c158b74454f059eece22dc"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0154-resolution-overlay-reconciliation-analysis-package.md",
   "type": "document",
   "bytes": 24784,
   "sha256": "cc5e517d32364c42e2c481e2014bb4dc39d347965a992f2b67cd2d2e929ab21c"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0154-resolution-overlay-reconciliation-discovery-package.md",
   "type": "document",
   "bytes": 24020,
   "sha256": "267009d91eb3afc05c1d22b006ede4b81f324ce3676f79bb94f5a9044100dd41"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0155-federation-architecture-model-analysis-package.md",
   "type": "document",
   "bytes": 24743,
   "sha256": "474b056c943cdedea6f0b1f31d06819a060a392b42f88b69da00775d7c904fec"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0155-federation-architecture-model-discovery-package.md",
   "type": "document",
   "bytes": 28655,
   "sha256": "a6d079d91dfc75771b304056428f5d2aa51ea6d491f3a6493286e88ce892d907"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0156-registry-discovery-model-analysis-package.md",
   "type": "document",
   "bytes": 31948,
   "sha256": "98eab9502a04d6ff401b996c2efa6f1ffba29501bee8204d089db67b7d2fac19"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0156-registry-discovery-model-discovery-package.md",
   "type": "document",
   "bytes": 31337,
   "sha256": "0bbe96c88fcd007d6818d2ea619d074f7b308a7be2fab620eaaad6846ae561d5"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0157-registry-trust-and-provenance-model-analysis-package.md",
   "type": "document",
   "bytes": 31572,
   "sha256": "2b04c1177adc57d6c53b3ca71b3216ceb5e58348f7baae5fc7cf1df8397985d7"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0157-registry-trust-and-provenance-model-discovery-package.md",
   "type": "document",
   "bytes": 40199,
   "sha256": "f6a235b2ffba409e5c79914dff03fd3435a10b1d9bd18975345ad7a6609a0d42"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0158-registry-family-governance-model-analysis-package.md",
   "type": "document",
   "bytes": 29755,
   "sha256": "2aef7fb328ce2c15fed6dff439f4abe408b12e6abee5a713bf4ecba868abd634"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0158-registry-family-governance-model-discovery-package.md",
   "type": "document",
   "bytes": 27066,
   "sha256": "6cc35dd76e6a3dcdf2d6ac8c993d5d6063db023a068362589729a2c237dfc37c"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0159-registry-family-federation-model-analysis-package.md",
   "type": "document",
   "bytes": 22663,
   "sha256": "b426b2fd8c9f9ee5bdf8bc18e23c79b2676d86e328f552d447c2dd96d2563762"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0159-registry-family-federation-model-discovery-package.md",
   "type": "document",
   "bytes": 22469,
   "sha256": "49c5fb81100ca152567ad9e2991bac8847e642f23370feb699db896352e573a1"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0160-registry-implementation-assessment-analysis-package.md",
   "type": "document",
   "bytes": 35313,
   "sha256": "1daaf085e61638c5e14898b753349e58c1d28d1d56c5885a48bd28fd21463776"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0160-registry-implementation-assessment-conformance-report.md",
   "type": "document",
   "bytes": 22924,
   "sha256": "b049f638385706124693c2041649221aebd59490d249b37bd51ca5a2fed20f49"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0160-registry-implementation-assessment-discovery-package.md",
   "type": "document",
   "bytes": 35523,
   "sha256": "b7868163b6083fda4c6021a73dcd072a426432b4d7389a9d9fc87ee8b1a6ca02"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0161-registry-conformance-pathways-chorais-pathway.md",
   "type": "document",
   "bytes": 27808,
   "sha256": "60adace8d08f779678fc5e1fabef72a54996c6683cd602f030def50f3440ea7e"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0161-registry-conformance-pathways-conformance-model.md",
   "type": "document",
   "bytes": 23044,
   "sha256": "6989a1f3594adba98817e6de9eaf6b4551ea089916d90bb49e758b4a48126605"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0161-registry-conformance-pathways-lattice-pathway.md",
   "type": "document",
   "bytes": 19465,
   "sha256": "e81bf61261f4a08168218f281ebc6754867d9b6b300c74cea4321d3ae5169e08"
  },
  {
   "path": "fugue:work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery-lifecycle-guidance.md",
   "type": "document",
   "bytes": 5762,
   "sha256": "344af6942486e96fe39ab147ab30a80eb25e32e63e2e93f34fb65ff995b0898e"
  },
  {
   "path": "fugue:work/adr-candidates/DF-A-distributed-fabric-foundations-quality-review.md",
   "type": "document",
   "bytes": 43299,
   "sha256": "7867a73c671137ee58f03efe3dcf4130be357bf4df94a61524e1d9f2620c0699"
  },
  {
   "path": "fugue:work/adr-candidates/DF-A-distributed-fabric-foundations-readiness-determination.md",
   "type": "document",
   "bytes": 22944,
   "sha256": "a9ac847fea3b50a52a6a3d139b6701aea8832a24e7c28d2c80f876a481f77ff0"
  },
  {
   "path": "fugue:work/adr-candidates/DF-A-distributed-fabric-foundations.md",
   "type": "document",
   "bytes": 95054,
   "sha256": "7dc3efc0fd1f5e94c06486824a4c044d94016b42a48cc0bbcd630a74da795098"
  },
  {
   "path": "fugue:work/adr-candidates/DF-B-node-and-mesh-membership-model-quality-review.md",
   "type": "document",
   "bytes": 46464,
   "sha256": "fc9ae8f4a105757111c78fab7f27591e956179bc6098508b30ec51fdcb107363"
  },
  {
   "path": "fugue:work/adr-candidates/DF-B-node-and-mesh-membership-model-readiness-determination.md",
   "type": "document",
   "bytes": 26058,
   "sha256": "81f900b4ad6164b2d512add70296ffce0315d2085b12a13e5511ca53953bdda4"
  },
  {
   "path": "fugue:work/adr-candidates/DF-B-node-and-mesh-membership-model-remediation-report.md",
   "type": "document",
   "bytes": 9276,
   "sha256": "e768f4a5ae4b7d097a11671f8260ec2fa6b9da3a504efe64f8db9eeea8927beb"
  },
  {
   "path": "fugue:work/adr-candidates/DF-B-node-and-mesh-membership-model-review-validation-check.md",
   "type": "document",
   "bytes": 11814,
   "sha256": "48061066f709c3ca4baa9f467088d75c6b8ba4b73c2c7ac247a1ec77cd372b40"
  },
  {
   "path": "fugue:work/adr-candidates/DF-B-node-and-mesh-membership-model.md",
   "type": "document",
   "bytes": 112112,
   "sha256": "d78acd149b3fbccdbc0d9ae2651fc8606a552984f7c79ddc5190d21c3f4e3167"
  },
  {
   "path": "fugue:work/adr-candidates/DF-C-placement-policy-framework-quality-review.md",
   "type": "document",
   "bytes": 62868,
   "sha256": "3d6377a9fcece75985079fac6e0614b83134ca384858a6f21cc560d2d6e3d23b"
  },
  {
   "path": "fugue:work/adr-candidates/DF-C-placement-policy-framework-readiness-determination.md",
   "type": "document",
   "bytes": 39357,
   "sha256": "28499935406818ca48342612144721252d5daa46941931b5b374eb4b9135b946"
  },
  {
   "path": "fugue:work/adr-candidates/DF-C-placement-policy-framework.md",
   "type": "document",
   "bytes": 110399,
   "sha256": "bce95e1e617a7ce74a5d0de11475ded5c88be98c95df3dfa6bdaf42daedcc57c"
  },
  {
   "path": "fugue:work/adr-candidates/README.md",
   "type": "document",
   "bytes": 5973,
   "sha256": "4c60b9ba52b5247cc820e75c61be2e192f0d641fdf26710196b538faaff4f850"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-01-adr-candidate-register.md",
   "type": "document",
   "bytes": 88793,
   "sha256": "fe818d3008c522f1010b660fdc60a310a874e3dfe3e78373e41b91b4341d4f6f"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-02-adr-clustering.md",
   "type": "document",
   "bytes": 21012,
   "sha256": "de2d55bf9b8ea66b0be2128e1f43a17c2d87fb0b45d53581ecae27b1da083729"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-03-adr-dependency-graph.md",
   "type": "document",
   "bytes": 11068,
   "sha256": "45cc7789dfb2beb2ae748f47c134b8d4586a6e75de8b498337258194d64fbeff"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md",
   "type": "document",
   "bytes": 11912,
   "sha256": "f6302f4f9c37acf6642acdc13011c04d2cb6e1e4eb2c98144e99f08f82b4c88e"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-05-architectural-understanding-review.md",
   "type": "document",
   "bytes": 8882,
   "sha256": "e1f8f8bd57dd027a30b6845cec60694ccb3ea0076834742c5f8cea390ffef48a"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-06-register-reconciliation-2026-11.md",
   "type": "document",
   "bytes": 12905,
   "sha256": "b4a9252e872b71f8ee9f2613f2489490c3947613ecb5184acd6015c449ff54bf"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-07-second-implementation-feasibility-assessment-2026-11.md",
   "type": "document",
   "bytes": 52040,
   "sha256": "4774e639555a3e12ddb35bd9c5da0b69d9ae76474253a18dea7f4561879be0db"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-08-platform-architecture-readiness-report-2026-11.md",
   "type": "document",
   "bytes": 29962,
   "sha256": "6f85c9b20075a75768294e3a0aa94bdbf620ece25f1c9dcb8f4232fea562e158"
  },
  {
   "path": "fugue:work/adr-extraction/ECOS-F-09-tranche-a-readiness-baseline-2026-11.md",
   "type": "document",
   "bytes": 6180,
   "sha256": "c29e072db17c665df35122db9d6114218672fa4a03283477097b82f3e76fbe62"
  },
  {
   "path": "fugue:work/adr-extraction/README.md",
   "type": "document",
   "bytes": 3496,
   "sha256": "46cb57fba884fbc078624cb476c833cee78cff35e900ff86637fbf7e175205e1"
  },
  {
   "path": "fugue:work/adr-extraction/canonical-contract-register.md",
   "type": "document",
   "bytes": 6350,
   "sha256": "e6d3fb67a9949f50bd9c4004ce289555ddeaa7af835e6a9cd5dc428d17cbcbda"
  },
  {
   "path": "fugue:work/tmp-wsb5-preserve/propagate.py",
   "type": "python-script",
   "bytes": 11569,
   "sha256": "b7a89c2ad3ece6cd549839d9fc8132405b19c83fdc0ed662e2b3a7ece770dea7"
  },
  {
   "path": "fugue:work/tranche-candidates/.DS_Store",
   "type": "unknown",
   "bytes": 10244,
   "sha256": "404e6e5b767c12f9d904f6ad608a6e64f0c68f22f11eaa312c5772c6373120e4"
  },
  {
   "path": "fugue:work/tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md",
   "type": "document",
   "bytes": 11311,
   "sha256": "f94f65aeaaa4257221c602412023675cc4b74a2921b4c0929d6dcdb5b82f0e84"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/.DS_Store",
   "type": "unknown",
   "bytes": 47108,
   "sha256": "cd3cca2dfea1f1c533b20d3f6ebfc7b0aa57a3e3565441450f61362ecbe16621"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/AUTHORITY-ECOS-F-15-PLANNING-RECONCILIATION-01.md",
   "type": "document",
   "bytes": 40818,
   "sha256": "af89cda76331cd5a71efd01f9340cadbb637657b3e17574adc0665461f8c9a9c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BLOCKERS-01-remaining-blockers-assessment.md",
   "type": "document",
   "bytes": 7040,
   "sha256": "6a97ac3552781adc72e1f27b64ad4fe0e1cc9207d97d2088c3937f8c7248679a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BUILD-REALISATION-01-BR-D1-build-inventory.md",
   "type": "document",
   "bytes": 2896,
   "sha256": "a42fa64d85e67477da28f1274d0fc9eeae9f6f99b02a50e44f7556b0f5d842d1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BUILD-REALISATION-01-BR-D2-config-surface-inventory.md",
   "type": "document",
   "bytes": 3936,
   "sha256": "7757ac390fef5f7a773789fa08a336e8575082695ff43dc9612688039c3eeb41"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BUILD-REALISATION-01-BR-D3-makefile-and-build-process.md",
   "type": "document",
   "bytes": 2215,
   "sha256": "cac4e35ccd846f7cf2226afba061fa4213dce18fed2056190c315f995cb81e33"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BUILD-REALISATION-01-BR-D4-developer-reproduction-guide.md",
   "type": "document",
   "bytes": 2319,
   "sha256": "4eb852b5d48a3688c5b815b527cd62a244ef5920251934dc911c7a0b1fdb0401"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BUILD-REALISATION-01-BR-D5-operational-packaging-review.md",
   "type": "document",
   "bytes": 2766,
   "sha256": "147441f9ccc8c88a14a49f17a0bca20565aa58db5a9c2fd361815a7014fe0196"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-BUILD-REALISATION-01-BR-D6-third-party-build-validation.md",
   "type": "document",
   "bytes": 4874,
   "sha256": "bb27b32d74475a8ca77bc975125f589b7f7a75c849c4ded15fb59e7f21767415"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CC-01-control-corpus-index.md",
   "type": "document",
   "bytes": 21817,
   "sha256": "1218eab2839558b0089cd141221296aa8121a9bccea79cab03f85efe35e3b152"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CEM-D1-coverage-evidence-matrix.md",
   "type": "document",
   "bytes": 19334,
   "sha256": "203c8a5ffe158077567fe0e4c7d519a18fcc6cf0e670270dd4e5cd3e89f298ec"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CEM-D2-lineage-gaps-report.md",
   "type": "document",
   "bytes": 4556,
   "sha256": "6fce27090b6814f75f67abb86af02e0e52c106a4e275215a2c331d20539aca92"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CEM-D3-documentation-generation-readiness-assessment.md",
   "type": "document",
   "bytes": 3932,
   "sha256": "f993856eb8813a49d031634e5bf6868a4146f53577a515831a7be972b3235fa2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CEM-all.md",
   "type": "document",
   "bytes": 27822,
   "sha256": "4ca3c3823bc989e3f6b3594c5253f769105791a423a26c1a6299adc2e24811aa"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CLOSURE-READINESS-01-completion-readiness-review.md",
   "type": "document",
   "bytes": 16807,
   "sha256": "2c948ce5b5be7b624bf9f64efb02de4a45af083c68f800e73b90dadc4978b4da"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CLOSURE-READINESS-02-posture-review-closure-readiness-assessment.md",
   "type": "document",
   "bytes": 18735,
   "sha256": "9a9a852c9bac801d8d7fbbc4805548dd05dea3eea9beceac8138d1dcab95aba5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-CONFIDENCE-FAMILY-REGISTRY-01-registry-review.md",
   "type": "document",
   "bytes": 25264,
   "sha256": "cda766a7a8599ab16df5cbeb3a6fcca2e0becc9b3cb797ea34de60f67405fe3c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-A1-D1-descriptor-schema-specification.md",
   "type": "document",
   "bytes": 7255,
   "sha256": "da22dbe3f9f1a3b9fb7ed57df64210fa0dd710bc645336c04aa742de3a7175b2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-A1-D2-descriptor-validation-rules.md",
   "type": "document",
   "bytes": 5184,
   "sha256": "1bce5ec132a88334b866f5a86ad13ae04cfd35008d25f263dbba270f9f3c0883"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-A1-D3-descriptor-evolution-policy.md",
   "type": "document",
   "bytes": 5697,
   "sha256": "0c1c3fb0f9df5a9415eb1589f45a8055683a6cb3a3fea80d40aab070db6f0f40"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-A1-D4-descriptor-journal-mapping.md",
   "type": "document",
   "bytes": 6491,
   "sha256": "f150ae1665c37ceb98ff39132682fab93d3636ef115c8f4cbccca4e739754f65"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-A1-D5-descriptor-coverage-model.md",
   "type": "document",
   "bytes": 6616,
   "sha256": "d20232c25fd71d8146c3885c8dc719622687768d1d8b04fc09f34e494fe93355"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-A1-D6-descriptor-realisation-verification-report.md",
   "type": "document",
   "bytes": 17879,
   "sha256": "5a27125f0ee6a13b4cc0be6a8da5137813d19299e8ac6763d4067baefb13950e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-D2-runtime-journal-mapping.md",
   "type": "document",
   "bytes": 7448,
   "sha256": "b7b007e4fb0cf51ee149a2f485ea1d21e0be87635f896a7f526d291896683e89"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-D3-digest-replay-specification.md",
   "type": "document",
   "bytes": 5528,
   "sha256": "109ec3d01c8574775ca9884750fa13beb5306a8a3e1fec303fc6cd824e46e4d3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-D4-independent-reviewer-walkthrough.md",
   "type": "document",
   "bytes": 4811,
   "sha256": "488bed8145ea10a006275225ee04babe55c2f7ec1215f3494c37ed2766e92f82"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-D5-exk1-readiness-report.md",
   "type": "document",
   "bytes": 5532,
   "sha256": "231f027faeae03abcf823bf2699223f88ec809ec28f05272befda8d21edfa21d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-H1-D6-runtime-citation-traceability-review.md",
   "type": "document",
   "bytes": 10387,
   "sha256": "ff258029dc74494cecae4b17f2f3cacd49aa916c0dc868513e8be764dc0f5dd5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PCX-D7-CLOSURE-01-R1-closure-completion.md",
   "type": "document",
   "bytes": 8371,
   "sha256": "fde035671ec19a4baf8aa814137b34bb90a540553beedd8308708a741aab63ff"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PCX-D7-CLOSURE-01-perspective-conditioning-closure-assessment.md",
   "type": "document",
   "bytes": 7597,
   "sha256": "7e03e98654340f65ad3bce2cd73cc6e6c405a180461639af6dd6de97938461e1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PCX-D7-historical-comparison-report.md",
   "type": "document",
   "bytes": 15655,
   "sha256": "9fe2ca94d2e38acf44993e616a33a29b2a2b0e0a253e1ae101bb1b51ad68aaf4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PE-D1-perspective-execution-model.md",
   "type": "document",
   "bytes": 3883,
   "sha256": "a316cf244ccdfa73203c882399363c99fa5297dae22073a8031543730be3262b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PE-D2-perspective-selection-rules.md",
   "type": "document",
   "bytes": 3756,
   "sha256": "cc16a524189fd4541504b5f1a24f8f0d108ef90742b6621f628afdeb1058a2cc"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PE-D3-per-perspective-journal-model.md",
   "type": "document",
   "bytes": 3509,
   "sha256": "26a5339b617eba54a8d042fc090c6c00db064f92295adda5e04b71019eccdf73"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PE-D4-comparative-replay-model.md",
   "type": "document",
   "bytes": 3482,
   "sha256": "83448c032bada4d3f65911ba03e1256e1714681526682f05bf4d995e7a67c968"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PE-D5-perspective-difference-report.md",
   "type": "document",
   "bytes": 4728,
   "sha256": "f7fa95e9d4ded5f1cbb8ef60ab5526f6506e8a2a8477a49bc113a9841993f6ad"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PE-D6-perspective-execution-verification-report.md",
   "type": "document",
   "bytes": 7027,
   "sha256": "b8241cddf0c493722ddbd24e2d77aa7e71852d6ce31167b36f11b6b106c631e5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PLAN-01-execution-plan.md",
   "type": "document",
   "bytes": 21589,
   "sha256": "b8e17c31bd819e8d45b0bb6c51abbb05415780f5782614a6111fc97bff072975"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PLAN-02-execution-sequencing-review.md",
   "type": "document",
   "bytes": 16653,
   "sha256": "53503f1bc3f271cc5e058bf9cd15e67f940cc0081f83f33cb50ddc20f9e35626"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-POSTURE-REVIEW-PR-D1-o1-o3-final-classification-review.md",
   "type": "document",
   "bytes": 13508,
   "sha256": "8a5c3f9ef07592144fc3699908da7b1a685ec8de94d0491a1378a977624ffd7d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-POSTURE-REVIEW-PR-D2-runtime-robustness-design.md",
   "type": "document",
   "bytes": 9206,
   "sha256": "8e4a8f5bf24877b483334c28fce96a0b980eb512e3c22742c5f363206703d299"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-POSTURE-REVIEW-PR-D3-execution-salt-evaluation.md",
   "type": "document",
   "bytes": 4444,
   "sha256": "d76240a701c25268b608d67251656d1da9bb2dc31887a543274a7d8a7de1de76"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-POSTURE-REVIEW-PR-D4-failure-recovery-posture.md",
   "type": "document",
   "bytes": 7459,
   "sha256": "03fe18020e8c9888ba0c9076523699394beda70d04893b4d3bf4fe1f4284e4ef"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-POSTURE-REVIEW-PR-D5-comparative-analysis.md",
   "type": "document",
   "bytes": 5705,
   "sha256": "ba8e598090f259f4a2928f21b58d7ca8f8155d30108c70ab18e960314a4e75b5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-POSTURE-REVIEW-PR-D6-acceptance-recommendation.md",
   "type": "document",
   "bytes": 3364,
   "sha256": "cc44edb46e22fb2b782985e0dc736cdbf37442659c6ba79e32b7e4cb9f6fa56a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-PRE-S10-REMEDIATION-01-remediation-sweep.md",
   "type": "document",
   "bytes": 7627,
   "sha256": "97119ffe90ff3bb25e775ff5f6659133d241de889bb88f3df6a3c046a0458bff"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RA-01-runtime-architecture-note.md",
   "type": "document",
   "bytes": 9450,
   "sha256": "d819cc0f78e42ad47da04396a497f2fee16945d9855beab59e7bbb4b02c5139e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-REGISTER-ACT-01-REVIEW-01-perspective-interpretation-review.md",
   "type": "document",
   "bytes": 17705,
   "sha256": "138c09682fa4f9e81ab49afa7ddc3d4b11061804b8a03d440d7698975faba139"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-REGISTER-ACT-01-perspective-interpretation-vocabulary-review.md",
   "type": "document",
   "bytes": 9184,
   "sha256": "63655bc2bdedeaa5b4be93cb7d51477f27fee703281c410ac30b19453732dc05"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-REGISTER-ACT-02-confidence-family-registry.md",
   "type": "document",
   "bytes": 13648,
   "sha256": "1c31c0d2ef89a3839e25848c0a6e7ccd9c768da0f78e2c926260f173594fb326"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RISK-01-DETERMINATION-A-realisation-evidence.md",
   "type": "document",
   "bytes": 3586,
   "sha256": "bd094ce0969168d6583258f9287c76a63d75d09e50181c85940ebbdf99775b32"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RISK-01-remaining-risks-open-items-register.md",
   "type": "document",
   "bytes": 16079,
   "sha256": "5b0d537312345346b8d1601ffa79ee7cb8b337ceffdba39aaa9de20066e3a3ab"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RV-01-runtime-stage-realisation-matrix.md",
   "type": "document",
   "bytes": 12137,
   "sha256": "8188bea13ddf9d3e02a9ed804740e294682e5dabe4e662a81bf5e3caa6a911c2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RV-02-workstream-realisation-matrix.md",
   "type": "document",
   "bytes": 10738,
   "sha256": "69746ca17475ed582affc9b67c62f2711da0e2470dd65c29a0a5d8fa01196227"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RV-03-intent-vs-realisation-matrix.md",
   "type": "document",
   "bytes": 11246,
   "sha256": "a6a1c50d857850aeee19bcd54b44275e6d3adb7b8d654f7b9324b6987e200251"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RV-04-negative-capability-matrix.md",
   "type": "document",
   "bytes": 11276,
   "sha256": "8b9e97799c92493eb71b074dc03f96258d0a4b02c5e32c629ed4ae94a1888da4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-RV-05-emergent-architecture-review.md",
   "type": "document",
   "bytes": 20016,
   "sha256": "78e203ea7ace8e49dd7511c703f2f2fef4f5f0517018902b014c8839140a7da6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S10-DEC-LIVE-COMPARISON-01.md",
   "type": "document",
   "bytes": 19966,
   "sha256": "c49f95abc9ca7e8a6ac0df9a52b2fdb00d7742166661f5467164a2d0500adb75"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S10-DEC-comparative-review-and-verification.md",
   "type": "document",
   "bytes": 11506,
   "sha256": "a2f02d633a8370edad3e1ab480cf8d3d288db048fb8dc5e909e6c25ab1294a40"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S10-DEC-conflict-uncertainty-governance-analysis.md",
   "type": "document",
   "bytes": 12839,
   "sha256": "eb672e3370ef86b46233cc94b3ff473bfee0342e1e92edeb0570b1690c1eda0a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S10-DEC-decision-corpus-execution-evidence.md",
   "type": "document",
   "bytes": 16387,
   "sha256": "9703432d93cd8af1e4dd04b942511b9407da9f53713282187d386248fede5869"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S10-DEC-decision-trade-off-analysis.md",
   "type": "document",
   "bytes": 11336,
   "sha256": "6f539fcd9670d36304cf80ed42b16759d0c3c5519087c1747fea29a3850345f9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L1-self-demonstration-corpus.md",
   "type": "document",
   "bytes": 11007,
   "sha256": "eb77ce9992b4070b9ddbf5cc9d88b6bc0d83629ab2b3472fd5bed5dc27a3f4c0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L2-capability-explanation-analysis.md",
   "type": "document",
   "bytes": 6431,
   "sha256": "9ecaf0be3e5cdbd1dd67e458bb3aecfe9a26964821a5bb4daf0c23fb7fe73bf6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L3-governance-boundary-analysis.md",
   "type": "document",
   "bytes": 4568,
   "sha256": "dbfa79e6f76492aa94081c1099c1615323d815f1c28509298ea0f3778c97c830"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L4-failure-handling-analysis.md",
   "type": "document",
   "bytes": 4979,
   "sha256": "29cb6fd2abd109d19d0955acdeadf59fc7a28cd339a880d5a689e1f45e6dbd9a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L5-comparative-review.md",
   "type": "document",
   "bytes": 4738,
   "sha256": "710ec0cccb7a7fb62284dd1b10bdafdb99a9bdcd929df61c633b23424e6ab3fb"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L6-verification-report.md",
   "type": "document",
   "bytes": 7870,
   "sha256": "bf32bf8b2950cb8bebd27401b77e9702021d1b594c8a695bbfb9c4f63c695611"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L7-canonical-example-assessment.md",
   "type": "document",
   "bytes": 3645,
   "sha256": "5979e4af38849c005a5b3071440953dcd166556eea1b5e1a2980cc7bb74b2cb7"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L8-architecture-explanation-extract.md",
   "type": "document",
   "bytes": 5115,
   "sha256": "1974dd7bd5f0d227cd2b67d06b041e2dd0ab795dd5c9e8afa6a46e62e0d63855"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-L9-governance-explanation-extract.md",
   "type": "document",
   "bytes": 4388,
   "sha256": "d008bb1785359b64aa5b9516fb3bafb053d15e4a3fc80856b01fd0d09d0c4111"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-LIVE-D1-focused-self-description-analysis.md",
   "type": "document",
   "bytes": 11445,
   "sha256": "f08d7fdb960b54184f31b50f339fa2da6a39bb8cd3c1d0f934877be5a7f3f11c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-LIVE-D2-capability-accuracy-matrix.md",
   "type": "document",
   "bytes": 5694,
   "sha256": "9a1b7fe7ba7e13776cb82db4ed1af92ccc4dd96cc1a83b047103dac7030b309f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-LIVE-D3-boundary-accuracy-matrix.md",
   "type": "document",
   "bytes": 4898,
   "sha256": "ebfeb5f2b850e2e54e60608193cd991ebe46440b9543e00301ec977a6e273c5d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S11-LIVE-D4-acceptance-recommendation.md",
   "type": "document",
   "bytes": 5282,
   "sha256": "769547753595181a06358e90389774b275ad929e822e9b67b2818f35dfed2bef"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-D1-capability-coverage-ledger.md",
   "type": "document",
   "bytes": 13569,
   "sha256": "fbc24c877fdb548332e8627bea5f09f24d9cce3325a5c1da06ce6bc06c87393d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-D2-evidence-density-matrix.md",
   "type": "document",
   "bytes": 6778,
   "sha256": "4e5da8b6132616e40140bfbba6d20a9fbf9b51a9dafa9379cdb6a24a6fea2b46"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-D3-coverage-gap-assessment.md",
   "type": "document",
   "bytes": 6009,
   "sha256": "31450eaaecbc93d88bcc337d074470fba79973e9a15807d7bd86e9ac43cc434e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-D4-canonical-corpus-assessment.md",
   "type": "document",
   "bytes": 5252,
   "sha256": "e6ba37850ed3f9f89ab2c2017a106099fae347089d30edb1fcb262b0e3bd14cd"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-D5-user-journey-coverage-review.md",
   "type": "document",
   "bytes": 3789,
   "sha256": "62c51c3f166784de2852bc00676bd372ce3cb05dc680d94f8d0b9392bdc3c9d4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-D6-coverage-validation-report.md",
   "type": "document",
   "bytes": 9211,
   "sha256": "d5708c0e842fdc4283f2612fa9afc487f4fbe658ea60ca681da86356c1fc271c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S12-CV-all.md",
   "type": "document",
   "bytes": 44608,
   "sha256": "4448488dc09555d106a61231608ae46672ef80446b24bbc6c708a5af3fa0fcd5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D1-final-realisation-ledger.md",
   "type": "document",
   "bytes": 11975,
   "sha256": "52c8852f52226c4ff10e41d1177803a97fe93cbaeaefe10b4dfd92acc5480c57"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D2-open-item-register.md",
   "type": "document",
   "bytes": 9533,
   "sha256": "2942be631385face9ac34c7eab4ab9b46c167d4b07fd0e93e031bcf29da6938d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D3-carry-forward-register.md",
   "type": "document",
   "bytes": 4663,
   "sha256": "34163b163d2f98ebc501e04b300d352f5d527a2ead01ba0092246efe1eb7c267"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D4-programme-risk-register.md",
   "type": "document",
   "bytes": 4030,
   "sha256": "1d8d071b2150e21e4a8bab712af67f10658bef6eb2a5afd7bd298cd652116f18"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D5-closure-assessment.md",
   "type": "document",
   "bytes": 4336,
   "sha256": "25b19ec4ecdbf0a4339e5d4a533eadbdfb717efae4d2666e18375a368a92d19f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D6-final-realisation-report.md",
   "type": "document",
   "bytes": 8516,
   "sha256": "c794247997c3c0f50bef553a73dc6ac28f44fb7142bf07b53c4a471170649373"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D7-canonical-corpus-register.md",
   "type": "document",
   "bytes": 5751,
   "sha256": "ffbe52dce76a6436fc87b51711d1d808ccf33ba7e3985806ffe14af0ebf8e783"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D8-programme-legacy-pack.md",
   "type": "document",
   "bytes": 9298,
   "sha256": "f198fab8ff0add4a42667a170546704a744accdf5b5c7299a74c2d1afc3097d2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S4-EX-K1-execution-evidence.md",
   "type": "document",
   "bytes": 16506,
   "sha256": "435c98d5ea1690d5fb0cd2c22de86d4a983f50a1c40c6f892e91ecc1921499bc"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S5-SUN-execution-evidence-addendum-01.md",
   "type": "document",
   "bytes": 9849,
   "sha256": "6dcf669cc428b16b35fe88fc302085b8be1e003bbe4e66a5095747b43d3e1528"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S5-SUN-execution-evidence.md",
   "type": "document",
   "bytes": 23735,
   "sha256": "8bd8adf27d5ebfdc2f0206a8df2347977e256dcfed982cef9accb5134e47869e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6-EX-P5-LIVE-COMPARISON-01.md",
   "type": "document",
   "bytes": 14460,
   "sha256": "b0320f9fb7c30ffa773499a4efa88d5aeffbc1fbde6585ef5b85b3faeb23d35f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6-EX-P5-execution-evidence.md",
   "type": "document",
   "bytes": 16937,
   "sha256": "cd64f9547699aaa4690e48257c8f642bc5b534649d6dd7d64b80216bf8ef5c41"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6A-PH-philosophy-track-comparative-analysis.md",
   "type": "document",
   "bytes": 8656,
   "sha256": "620f3118988fb4918f8fbda1cb29d78585c8b69f67fda337bcc70e56a64069de"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6A-PH-philosophy-track-execution-evidence.md",
   "type": "document",
   "bytes": 15766,
   "sha256": "c3210f7fb8ed1a6e9f7913f536deb497245ba98aba04254806fe5e60a7a57032"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6A-PH-philosophy-track-live-comparative-analysis.md",
   "type": "document",
   "bytes": 7535,
   "sha256": "9ab6e7fefcf5263afefd37a2b6d07b0d5cc963cc9c5df3bdfc57dd36ed84dc4a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6A-PH-philosophy-track-live-execution-evidence.md",
   "type": "document",
   "bytes": 10210,
   "sha256": "d21f5eea38327023ed8b49a158a06ce9974400aec8993e60f51dd1a21bd53999"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6A-PH-philosophy-track-live-verification-report.md",
   "type": "document",
   "bytes": 3922,
   "sha256": "08f373e0856bc9c99a238b36740bab59f51c79bfc7f752949f3ec31ac4c63734"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S6A-PH-philosophy-track-verification-report.md",
   "type": "document",
   "bytes": 6685,
   "sha256": "adc062620752cf3130f09493d40d7a0f8e17f613567fc2dda2863c6f6ca1048a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S7-BC-belief-contradiction-comparative-analysis.md",
   "type": "document",
   "bytes": 7248,
   "sha256": "f964c4582526c5db1f7b6d3aad9f7179e9e17ab68b9001b2ca69e9a03d9ae378"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S7-BC-belief-contradiction-execution-evidence.md",
   "type": "document",
   "bytes": 7387,
   "sha256": "6dd69c01233648c1a22010222ea010cc6abd7b78da31e4e9406fc560d73f5841"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S7-BC-belief-contradiction-verification-report.md",
   "type": "document",
   "bytes": 4539,
   "sha256": "263b1e41a8ee2c82350b2e367a4d8a97d0ac7bd963ccf14ba23437a326138586"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S7-EVIDENCE-SUMMARY-01-corpus-evidence-summary.md",
   "type": "document",
   "bytes": 14241,
   "sha256": "5573eaf69e2e8af6afec93307f442353df977c6655e1be36cd53ec490c38dade"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-fallacy-corpus-execution-evidence.md",
   "type": "document",
   "bytes": 15139,
   "sha256": "3b2f9a4e2a743a34393964790ac71566c01e82eb0cf75b603811c12cfc040df6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-fallacy-coverage-matrix-and-comparative-analysis.md",
   "type": "document",
   "bytes": 14782,
   "sha256": "ac3802acb4cdd9f6c45c16b3c8fa6767c72f14c1fc6c85bfc8c15cf9aa49a172"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-live-comparison-01.md",
   "type": "document",
   "bytes": 10421,
   "sha256": "ec81e0e856c54dea58f5d01cd6f997a1fc07937bd6e015b85e83f97e0c57d0a3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-live-execution-evidence.md",
   "type": "document",
   "bytes": 13308,
   "sha256": "690dbd71960c18ba51e101e7d13c2e26e681984f9b96f8bc6d720fc941455169"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-live-scoring-report.md",
   "type": "document",
   "bytes": 16166,
   "sha256": "da0c06a9a6365d169fd18628b5e68cc8302b373c290064e2770820f5bef00285"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-perspective-lens-divergence-analysis.md",
   "type": "document",
   "bytes": 9054,
   "sha256": "9b30061f4e6d11f6c1903bf04287eaf41c91e8101ec62248c0cacbe863028952"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-S9-FAL-verification-report.md",
   "type": "document",
   "bytes": 7710,
   "sha256": "50ee66746e8fbbee41590e1cdb06f5e4923a652bc3e03d44c7f94e88d22296c7"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM-INDEX-acceptance-recommendation.md",
   "type": "document",
   "bytes": 5281,
   "sha256": "cdf49207120540a28cb2e83d0b7f8498efd44b5e1efca33a91428d88c369eefb"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM1-capability-realisation-matrix.md",
   "type": "document",
   "bytes": 18525,
   "sha256": "af168a8ebc63f3e7329e24d06dfe47a2e25710d2b449641e8b509589620826d0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM2-journal-replay-trace-matrix.md",
   "type": "document",
   "bytes": 8004,
   "sha256": "548b5dcbf8243abef9a8c20865945aa05e55c2c3beb1d3a249173ec3b78f9cca"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM3-canonical-example-matrix.md",
   "type": "document",
   "bytes": 6995,
   "sha256": "9faaa8d4a88a6abb08c065ad447fb94c0c6c592e5ade6609f87372df2c4d7a84"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM4-documentation-matrix.md",
   "type": "document",
   "bytes": 6294,
   "sha256": "17a1683235ad7bbe3552b54e0f7b137a8daf230f0c8bb59759f67aac2cacd58f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM5-coverage-gap-matrix.md",
   "type": "document",
   "bytes": 6612,
   "sha256": "06e9ce09263a79738f62dc71f6e321bbf9dde0c2ba232be897256b02fe847f6d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY-MATRIX-01-RTM6-user-journey-matrix.md",
   "type": "document",
   "bytes": 7955,
   "sha256": "7925bef00f19e4f6beb078ea85f458e595c568bd54c219e047e399f6bb74884e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/LRV/LRV-TRACEABILITY_MATRIX-ALL.md",
   "type": "document",
   "bytes": 59666,
   "sha256": "6343b8980c53dbffe3ffe4c4e29c997f4e2f3fdc85102c9f057e87e9763756fd"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-A-D1/WS-A-D1-mutability-law-determination-pack.md",
   "type": "document",
   "bytes": 48274,
   "sha256": "2bbc4a04522da3f745239002ca7cf496bd1ba524b6df42ccb625b70bd7d8fa6e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-A-D13/WS-A-D13-confidence-behaviour-determination-pack.md",
   "type": "document",
   "bytes": 39833,
   "sha256": "3491eae0f9c7bb4e80641b2a1c3cb43a80a8982a47eca234cbf4db9010201333"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-A-D3/WS-A-D3-signal-class-determination-pack.md",
   "type": "document",
   "bytes": 37610,
   "sha256": "c21b54b6f52e4b3e2576854d2182e3e9891df89ca1780094493443b4848b82c0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/DG-03-understanding-event-determination-pack.md",
   "type": "document",
   "bytes": 14602,
   "sha256": "a9520185e9d0a44b9290d09ccbb061a4c66e43822f853ba4e563bb6e211673e3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/DG-04-derived-assertion-determination-pack.md",
   "type": "document",
   "bytes": 15771,
   "sha256": "ae766f21627a5a41556dbf1bab184b795992782f90c0a2196f9de7f94456fc86"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/DG-08-identity-attribution-determination-pack.md",
   "type": "document",
   "bytes": 14796,
   "sha256": "e45d315e530984933757f1804d76a42230d5ac9d46d6c0d38d8a54502df951e2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1-all-deliverables.md",
   "type": "document",
   "bytes": 35093,
   "sha256": "0d2774c848d1d20d9e5fe821c62c47d0ccd7797f3f1c875d464fc51ac570a77b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-foundations-commission-draft.md",
   "type": "document",
   "bytes": 12405,
   "sha256": "5c894d26701204455e520a0fe54e4e6bc9598ca2541746fa79b21244c2077de5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/WS-B-1-D1-confidence-computation-model.md",
   "type": "document",
   "bytes": 10256,
   "sha256": "a092ca76165fd1c9b8883c75c67510e9361636999a4933b66edf07c4de044b99"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/WS-B-1-D2-confidence-evolution-model.md",
   "type": "document",
   "bytes": 7767,
   "sha256": "5c996c1cba0102843cbdf47f6e6143debaae1159e3645ab634b56b5fa730d9b3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/WS-B-1-D3-confidence-threshold-model.md",
   "type": "document",
   "bytes": 5707,
   "sha256": "797a80ab4166002dcc1bca33784a8ae86bd022c46d37e4aca0c71b004592071d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/WS-B-1-D4-confidence-representation-audit.md",
   "type": "document",
   "bytes": 8710,
   "sha256": "1993621166a45130c57fcc47915908be565049f032a7e4f573adc19261fd5595"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/WS-B-1-D5-confidence-formalisation-report.md",
   "type": "document",
   "bytes": 5390,
   "sha256": "023e4de1f05fbb8b3e5371e20272d6ee70fc817351fe2b1ef43aa370dfa193c1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-C/DG-06-perspective-semantics-determination-pack.md",
   "type": "document",
   "bytes": 43406,
   "sha256": "026eb29dcf2e63a3e735929b402fa81514840f4a4d02047c55d5ca1a71f41a8a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-C/DG-07-lens-semantics-determination-pack.md",
   "type": "document",
   "bytes": 32612,
   "sha256": "ce646c057b561ba7c10104dad77d0fe3ffad688501aadf96fa3481394e5ad1af"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-C/DG-09-visibility-determination-pack.md",
   "type": "document",
   "bytes": 30746,
   "sha256": "aeed350a03de11b564c5f83fa7f7b4356f644c63a1b3d61559aea663dc44ef7f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-C/DG-10-understanding-runtime-determination-pack.md",
   "type": "document",
   "bytes": 61483,
   "sha256": "f8490a870855a82850682e0ba016f2f949c9a8652515db01ad74a0261d621fb4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D1-signal-family-registry.md",
   "type": "document",
   "bytes": 7811,
   "sha256": "de9f83949231cddbb7b1e491b74ff34287f2e458ec683535091f7d31d67bc0ef"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D2-family-outcome-matrix.md",
   "type": "document",
   "bytes": 5627,
   "sha256": "7b30d5536fbd1da3605daac95b5cf0752e49cbc98a28204c0f4aab8803f4dab0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D3-retention-class-registry.md",
   "type": "document",
   "bytes": 5455,
   "sha256": "659c17dc49269782371d64e1bd14f6bb96110d308d35ac4228a766283da6bcca"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D4-replay-guarantee-registry.md",
   "type": "document",
   "bytes": 5271,
   "sha256": "0e545e374fb55adbd317463559cd9aa7e57ba109f28f5fa206b8ef94dbd93dd9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D5-handler-contract-registry.md",
   "type": "document",
   "bytes": 7084,
   "sha256": "8689cbcd04bd00671b28707b37593314b74e0a47d0c41692d6d423b7ac54cdaf"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D6-conformance-verification-report.md",
   "type": "document",
   "bytes": 9246,
   "sha256": "bbd018e84ec9dc9b1267d246db4744ba6024d968f7396f8deaded7fbdaa49ecb"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/E1-R-D1-signal-family-contract-review.md",
   "type": "document",
   "bytes": 5124,
   "sha256": "2765e99726536bbdee6f1831b75757cc6f85258436edd4351db53cbc8ff71d7f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/E1-R-D2-outcome-classification-review.md",
   "type": "document",
   "bytes": 4411,
   "sha256": "26fb8c2f8a674f3aef7dad257d39f934f122711e2e6336d0945e2d1b4c978e0d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/E1-R-D3-retention-replay-review.md",
   "type": "document",
   "bytes": 8200,
   "sha256": "04b039fddf63634de3a1483a8b2150989fee000f16c2810ae85094af1f418207"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/E1-R-D4-handler-contract-review.md",
   "type": "document",
   "bytes": 6323,
   "sha256": "bce1ac9488b000e49b45eee8dccc12fa8c18ae990cf229fa16e1ee8e495b8603"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/E1-R-D5-conformance-assessment.md",
   "type": "document",
   "bytes": 5055,
   "sha256": "3fa69c3c51088e6a4f02283364394d17cf0f19c45f4c1e566eaa68b0fa9f2c27"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-1-REVIEW/E1-R-D6-authority-recommendation.md",
   "type": "document",
   "bytes": 4882,
   "sha256": "232e15f67519c69ac1fa93e01cdcff8ff78a10689af278f7c1b3aeb24c13b230"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2/WS-E-2-D1-handler-registration-framework.md",
   "type": "document",
   "bytes": 7291,
   "sha256": "04b933e09298d72242a8a6dc1f1e9192143ed955a7d35d5fdac98965bc040e6e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2/WS-E-2-D2-family-conformance-engine.md",
   "type": "document",
   "bytes": 5327,
   "sha256": "e4120e7741e834bb2f7823152800db84f91e2497ea396faa52597fa334490c91"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2/WS-E-2-D3-dispatch-ledger-provider.md",
   "type": "document",
   "bytes": 6359,
   "sha256": "c27c4da4f10b69150960c8144f19e283582cf3d9acff6997e6e4c7ba99cbd6ef"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2/WS-E-2-D4-dead-letter-handler.md",
   "type": "document",
   "bytes": 5606,
   "sha256": "a50ac483c1450eac7a35033cedf2de45b6b4368a7acffaa87debcdbfae0d05d3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2/WS-E-2-D5-replay-retention-enforcement.md",
   "type": "document",
   "bytes": 6582,
   "sha256": "88e062b5ae0c0595ecf8022fc14dc9bcfde501b1dbe0b8017ede389ff2a2647f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2/WS-E-2-D6-handler-verification-report.md",
   "type": "document",
   "bytes": 9582,
   "sha256": "61bc6a79c281f860bb2497dda9c3ef98d03c5aca36fdd5e3d94c8b6731f14ab2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/E2-R-D1-handler-framework-review.md",
   "type": "document",
   "bytes": 5043,
   "sha256": "94098a76f05e2eb938c8e6dfe511c9e7ec64c2b3e31b4422cc50bd7523dd1001"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/E2-R-D2-family-conformance-review.md",
   "type": "document",
   "bytes": 4330,
   "sha256": "4ff303723ffa6e5eed904b34a86e836b9e0fc0a7af476d3bbbecc78b3cc4fda9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/E2-R-D3-replay-retention-review.md",
   "type": "document",
   "bytes": 5873,
   "sha256": "615a3f52bbe3eedff329ff47c51d9ebb335ace44fac4614b7116f0125144aa8a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/E2-R-D4-dispatch-ledger-review.md",
   "type": "document",
   "bytes": 5149,
   "sha256": "726be53ff7f9ec61fbc4122c9643c223c4ec78cd4d4fe776d967750a50ce3993"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/E2-R-D5-dead-letter-review.md",
   "type": "document",
   "bytes": 4413,
   "sha256": "35db8b4de98cff93b002ff051628d0d89acb5cbb130642452abac6c3ba39b21e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-2-REVIEW/E2-R-D6-authority-recommendation.md",
   "type": "document",
   "bytes": 8307,
   "sha256": "93baa5243d21559766d78991e3262a2f097576c58767494edd41ec3aa44ce868"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3/WS-E-3-D1-review-candidate-production-model.md",
   "type": "document",
   "bytes": 7727,
   "sha256": "6a53722a36e93f8dc0875563f5fddef0f1f728c370c1be6eae1034c9de81d627"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3/WS-E-3-D2-candidate-eligibility-rules.md",
   "type": "document",
   "bytes": 4773,
   "sha256": "ccbe43dda269bc3df073e1b1f86eaf6b28dbce4cc6585550a7c35f3d45932fc8"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3/WS-E-3-D3-candidate-governance-intake-rules.md",
   "type": "document",
   "bytes": 4303,
   "sha256": "b34bf326916d513fffa71968dbe71641ff9387ff4f9513043c4a028de6c715fb"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3/WS-E-3-D4-candidate-replay-model.md",
   "type": "document",
   "bytes": 5079,
   "sha256": "34638b7e76a41bb7a812e2c413f249fd0408bec3ad2630dad34f19f882b98a08"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3/WS-E-3-D5-review-candidate-audit-report.md",
   "type": "document",
   "bytes": 3376,
   "sha256": "23759274b3297cf3a2e2e4ad7e29906eac47d3e88b83591454cc8760d65e165a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3/WS-E-3-D6-review-candidate-verification-report.md",
   "type": "document",
   "bytes": 9630,
   "sha256": "1db48d6b532c9ffafda0eb8ca714979b08e0d2c8018b49924101be72c5578fe0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-R-D1-candidate-production-review.md",
   "type": "document",
   "bytes": 9051,
   "sha256": "17a62fb3ea5f91d86da3eacf987f8bb1c189ee7c2f97f38b785176653d3c8acd"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-R-D2-replay-review.md",
   "type": "document",
   "bytes": 5418,
   "sha256": "2b93712a9d0c42d9a3b4049fac53be9a6238faa4f37a99ea6691ff7a446d102d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-R-D3-audit-review.md",
   "type": "document",
   "bytes": 5218,
   "sha256": "d37058f49c1f59e6aa570f09f00dbe384e51dc4ac2f985917e9e3eebf6a0012d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-R-D4-governance-boundary-review.md",
   "type": "document",
   "bytes": 7784,
   "sha256": "20c23f1e491be502f897d3a4b4d2169dea07c1e86db6f95c9ce3e40fb0142d0a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-R-D5-conformance-assessment.md",
   "type": "document",
   "bytes": 7461,
   "sha256": "a175543b441d8c3fedb92f1198e89043734b9f38f8a6a267317f7241b49a55ae"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-R-D6-authority-recommendation.md",
   "type": "document",
   "bytes": 6271,
   "sha256": "1872e67bdc1d2673d9b9c06c347e87cf4870ac61ee37f09cb50ea292edd15dc3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-3-REVIEW/E3-Review-all.md",
   "type": "document",
   "bytes": 41203,
   "sha256": "ba17628076024330adffdd24e57eabd5242a79c9b8ae99d7bf4f227e6184289d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E-4-D1-reevaluation-trigger-catalogue.md",
   "type": "document",
   "bytes": 5808,
   "sha256": "6fbe39b981b8a716d6e2b0b31c5a3ae9b1f765e1f9c917c984cb71bdae150e07"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E-4-D2-reevaluation-candidate-model.md",
   "type": "document",
   "bytes": 4613,
   "sha256": "e9429447808d6850887f2ac1f2b6a43db28045174b260466dfffeda0d0b703cf"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E-4-D3-eligibility-determination-rules.md",
   "type": "document",
   "bytes": 6303,
   "sha256": "c221fd44deb35fddd06a79949500fd1696e822259126efcb94f9bb41ab85e023"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E-4-D4-reevaluation-replay-model.md",
   "type": "document",
   "bytes": 5373,
   "sha256": "2e67159ee17288d9fd49a9af9e428eca10fd46986e44da6fe1fa5c47eee4c053"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E-4-D5-reevaluation-audit-report.md",
   "type": "document",
   "bytes": 4674,
   "sha256": "8a43777f3a17119c6018de8eb13c8622fd559fff559eb370942ef6080d4251cb"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E-4-D6-reevaluation-verification-report.md",
   "type": "document",
   "bytes": 9147,
   "sha256": "53fa235f866ccb71ef4dd7095bea89f7af5f0081fd91a1f9d032d5efc1277ac2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-4/WS-E4-All-Deliverables.md",
   "type": "document",
   "bytes": 35918,
   "sha256": "d1581e7a72ec4f4ed2d5149f6350c36e4f02a48dd63a0289f379801dc4b765f5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E-5-D1-maturity-evidence-model.md",
   "type": "document",
   "bytes": 6256,
   "sha256": "3e8689e7bbde537a650dc5ea905c5be69291aa7b7227e2262173872e8e120d5c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E-5-D2-maturity-candidate-model.md",
   "type": "document",
   "bytes": 6034,
   "sha256": "e51f3e9c9a21bb4a619a9feecda1c497bcaa928692714a2400c2237a9981a874"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E-5-D3-maturity-replay-model.md",
   "type": "document",
   "bytes": 4480,
   "sha256": "d24a5077f712137e6b02a939d821c673976d68c9651756ac0cf47df40b8e7795"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E-5-D4-maturity-audit-report.md",
   "type": "document",
   "bytes": 4993,
   "sha256": "2ae204718eee2702da697427770d5422ac5698e07081240bc2f32dad9a506d42"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E-5-D5-maturity-verification-report.md",
   "type": "document",
   "bytes": 7833,
   "sha256": "ade612dda3ac7907078dace25f2bd639f8e5e62fd28cb285174ca8a312fd9e82"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E-5-D6-maturity-readiness-report.md",
   "type": "document",
   "bytes": 7595,
   "sha256": "c3ef262e9b6ab4f0f55811f963a4f067f43f389a516744303a3008613c31582f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5/WS-E5-All-Deliverables.md",
   "type": "document",
   "bytes": 37191,
   "sha256": "0e6bab34d91c6a59485c405a2946b43d43966934d909ec8714fecb882f318e68"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-D1-maturity-evidence-review.md",
   "type": "document",
   "bytes": 7483,
   "sha256": "128b0d5fe495975ff39cb3b58bedb1535a2b15475ad91e18fb1bf2e592516a85"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-D2-maturity-candidate-review.md",
   "type": "document",
   "bytes": 6233,
   "sha256": "c07a7f837684c8dbce686b34772ffca80f2e420865356e08821286f31b9b3347"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-D3-replay-review.md",
   "type": "document",
   "bytes": 6181,
   "sha256": "239d0812601a301e388ba535975098b7a0c5848266de8994d62f11313644486d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-D4-audit-review.md",
   "type": "document",
   "bytes": 4624,
   "sha256": "b5b9ee37673ee0aad0c20eb483dfaa6dc468a258037c41c37b3f9d74515b85d7"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-D5-governance-boundary-review.md",
   "type": "document",
   "bytes": 7010,
   "sha256": "df81cd48948f765978ed45f3a7f2b642b5c75bd7fe6dcc2e506cbcd042c13b8a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-D6-authority-recommendation.md",
   "type": "document",
   "bytes": 9531,
   "sha256": "ba432fcdcfb36b1e29d21819e1109ed65e92f09a2f77a2cb1d210df51b02d38f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-R-TM-01-acceptance-traceability-matrix.md",
   "type": "document",
   "bytes": 5169,
   "sha256": "1164f4a646185362a91b625102a98a86392196ea00c58992b92234c610a2b440"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-5-REVIEW/E5-Review-all.md",
   "type": "document",
   "bytes": 46231,
   "sha256": "661361a9739d9e98cae1d265ce4c74a309bd1d1de25ca726e35974e9eee07cfe"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/E6-Deliverables-all.md",
   "type": "document",
   "bytes": 59303,
   "sha256": "a177c290f54c2b8f3814e117a5864221a580bd66840530d7e7c41957edc30744"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D1-candidate-consequence-matrix.md",
   "type": "document",
   "bytes": 4698,
   "sha256": "65c8b37d6697e14c3903282b8e0878fcf3a623a80260d0a327b2d7634230328b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D10-execution-concurrency-matrix.md",
   "type": "document",
   "bytes": 5426,
   "sha256": "7f993293379f792cb370ccb6ff2430a327a4a4450503e4ac8e31c287529a4e44"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D2-promotion-policy-matrix.md",
   "type": "document",
   "bytes": 4297,
   "sha256": "48452758f922b48e279d34cd2a2d5e0780940599b173075d556c04bd0aa0edca"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D3-governance-decision-model.md",
   "type": "document",
   "bytes": 5627,
   "sha256": "09ace3586f86fb8c176201413e78ff4640a5c4b5b5f22c1f8fa50574dc831910"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D4-decision-execution-model.md",
   "type": "document",
   "bytes": 6784,
   "sha256": "7235df3107c1f7b4cec08d92cd43311c2b25a4b3966fd5939477957e28f3434a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D5-execution-replay-model.md",
   "type": "document",
   "bytes": 5220,
   "sha256": "26b57c9817990aa2d86496d9ab0d01eaff607a93eae5f175ef7f51e9d61167a6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D6-execution-audit-report.md",
   "type": "document",
   "bytes": 4463,
   "sha256": "ebbb9e000b1d9a5fa806b26a33622444537b3a601c7c41ded04dce394a1e77ff"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D7-decision-execution-verification-report.md",
   "type": "document",
   "bytes": 5690,
   "sha256": "6f2f099ed16afa5a75405b693d044b513bee171608d71ee9c835fb87be0ac66f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D8-promotion-classification-matrix.md",
   "type": "document",
   "bytes": 4617,
   "sha256": "124de2c5af65a153bf7268084f360e83ffd10004890717d9b3d0a7fbbdeb22e4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E-6-D9-compensation-matrix.md",
   "type": "document",
   "bytes": 6489,
   "sha256": "f8b7d9a8049387a2503342d355cbd2e3b4bc1fbc7c1de8703429f00b2ae39aad"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6/WS-E6-TM-01-acceptance-traceability-matrix.md",
   "type": "document",
   "bytes": 5992,
   "sha256": "3d931ed45275bb2d9d2b46810d988ca34a40714a9f249608f42281aa607007a2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-R-D1-matrices-review.md",
   "type": "document",
   "bytes": 8369,
   "sha256": "89e66f121b84c9d1759b30324725ebcb36e098d7751753e9d7d02a47ce4e535c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-R-D2-decision-execution-review.md",
   "type": "document",
   "bytes": 7122,
   "sha256": "11123dcf7c096220ee622383bad17cd6f1e297262ac22e254c7f22ce21ed0541"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-R-D3-replay-audit-review.md",
   "type": "document",
   "bytes": 5576,
   "sha256": "c23c3cfb87bfd62a78cebf38ffc3874baf83a5d77cbeda83a0e3e30d9bc59c5e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-R-D4-traceability-gates-review.md",
   "type": "document",
   "bytes": 9063,
   "sha256": "9641842defc84f80bd553d498fba6228e7bc1ce7c967525dd58ee981f89536e1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-R-D5-review-questions-vr.md",
   "type": "document",
   "bytes": 10778,
   "sha256": "62953e25afd08f769a2f143c3d13a22dd7de685601cc1ff5d72e24a9966305a6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-R-D6-recommendation.md",
   "type": "document",
   "bytes": 6535,
   "sha256": "bdcba0cbf8d3aa7f86fe9395fd85c6c6d4954ce111baf499e5c45eaeba83dd46"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-6-REVIEW/E6-Review-all.md",
   "type": "document",
   "bytes": 4173,
   "sha256": "26fcd11c267802cf787a72dc6293159ee4dd56f34f04a895fe8c39b400caa05b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/E7-Deliverables-all.md",
   "type": "document",
   "bytes": 38446,
   "sha256": "99caf57cedecc54fe7c7d66c94185518594bc41f1e47fe59fc5574b1f4ddd49f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D1-replay-request-model.md",
   "type": "document",
   "bytes": 5559,
   "sha256": "9bb0f61abe24e5e43247d53e25b6e9a2c863610e033804024c9bfedc25a63acf"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D2-replay-dispatch-model.md",
   "type": "document",
   "bytes": 4451,
   "sha256": "277ae7ade1213c79fcbed4beef02f32d68a721a4bc9ba81d7c99619410b49755"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D3-replay-outcome-assignment-model.md",
   "type": "document",
   "bytes": 4931,
   "sha256": "1c7ae47e49b6354ba8619a58671c58e732d2d5b340005b7445092c65f025ccd4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D4-replay-lifecycle-model.md",
   "type": "document",
   "bytes": 3719,
   "sha256": "34ce8e341f75a14315f59ee06b8989abce6b91813b29cdd7a7a147e2bcf8bc9d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D5-replay-audit-report.md",
   "type": "document",
   "bytes": 4277,
   "sha256": "3f7c853eb8e65c4a946bea1ced155bc9e9bb4881aa95e6386d7cb8275b686eb3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D6-replay-verification-report.md",
   "type": "document",
   "bytes": 5433,
   "sha256": "5dc1a294a7c991f05e8b3010baf28aae6d1fc6b6f5e997e38a7f3cc489606434"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E-7-D7-replay-outcome-catalogue.md",
   "type": "document",
   "bytes": 5182,
   "sha256": "a910be64a85dbdc062833e2a8ee8a7c5723626e0453ec2069b9092dd30a3f0df"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7/WS-E7-TM-01-acceptance-traceability-matrix.md",
   "type": "document",
   "bytes": 4894,
   "sha256": "ad06637cb160330707728a5b1a7afed3c5d45354dfb00a6edc197d802765ae7c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-R-D1-request-dispatch-review.md",
   "type": "document",
   "bytes": 6362,
   "sha256": "37e30a8d61790e9c7f1456850cf09fc5cab6467d9eb1046d75cff8a055f1bdc9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-R-D2-assignment-lifecycle-review.md",
   "type": "document",
   "bytes": 6393,
   "sha256": "df34538ead89cf1edfbcb3e4216e2bedb7ebc59ac5a7e908d1538197d10eef08"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-R-D3-audit-verification-review.md",
   "type": "document",
   "bytes": 6393,
   "sha256": "c2a2e6cb8cf84a14f3ea6b06344665ba67a832f8e67c8ebbc87c3fc37eed12a6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-R-D4-catalogue-traceability-gates-review.md",
   "type": "document",
   "bytes": 7539,
   "sha256": "86db17da36ba1759ec12c45eb0c01d70a98385001add02afb6f047afcdd3f675"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-R-D5-review-questions-vr.md",
   "type": "document",
   "bytes": 11291,
   "sha256": "4edcf24ac4d48baf59a48045f224f082a81ca270c815a279d6995d28e21e853c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-R-D6-recommendation.md",
   "type": "document",
   "bytes": 7650,
   "sha256": "0c92a16027b94e56350e729962177134ab359f6792c63481666081d00fc32d2d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-7-REVIEW/E7-Review-all.md",
   "type": "document",
   "bytes": 4937,
   "sha256": "215304ac69a385037754339dbb9b942c1e03fc4ac09d4ea53f45956815a40cb1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/E8-Deliverables-all.md",
   "type": "document",
   "bytes": 32090,
   "sha256": "dc0b88cff7adb48b0bc41cafa1090fb7f7bd33f87253d445570448be858361c3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D1-discovery-classification-model.md",
   "type": "document",
   "bytes": 5038,
   "sha256": "ddc2c37f354052989cb754c731c175011205d1880e38656b94b3c4c45e04bd62"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D2-discovery-candidate-model.md",
   "type": "document",
   "bytes": 6037,
   "sha256": "0d8121eee98c5e158534e97a12167ff9311e90ada8d7c8eed99aad77ca63caf7"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D3-discovery-replay-model.md",
   "type": "document",
   "bytes": 4354,
   "sha256": "39af217625d6401c9c5503703a4780b099c3490fea0e34cc3701bc5d8fcd9b39"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D4-discovery-audit-report.md",
   "type": "document",
   "bytes": 3362,
   "sha256": "32679ba2912e2d0c07db321787e2c8d194cf485fd35865d361bc3628e809b647"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D5-discovery-explanation-model.md",
   "type": "document",
   "bytes": 2736,
   "sha256": "6e8425f5a3c29b2471b29d80d06cfd73b97f6328da071b6e6e1f876687fc4509"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D6-discovery-verification-report.md",
   "type": "document",
   "bytes": 7202,
   "sha256": "6acc84dd493fed0afc8fce5ffd82582f990495f63f0276608f960edbcfb5ee68"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8/WS-E-8-D7-discovery-catalogue.md",
   "type": "document",
   "bytes": 3361,
   "sha256": "de084b1d5daa5c1b862ccaaa8a0c3d969334ecbfde8740bb514dbad2772e9889"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-R-D1-classification-candidate-review.md",
   "type": "document",
   "bytes": 7990,
   "sha256": "53e96ecbb8922d2b8a53266f5c1b7db386a47f4629edd177873d105911c3e06c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-R-D2-replay-audit-review.md",
   "type": "document",
   "bytes": 7918,
   "sha256": "da20351245ef086bbeb1115dacaf414723e61f5c527cee6e6d9581d8761d6348"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-R-D3-explanation-verification-review.md",
   "type": "document",
   "bytes": 6450,
   "sha256": "3354e7d046bef8a434bef4c8dfb6fc7eb0fe3b0e5b28506f32a53c595b9d67f9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-R-D4-catalogue-review.md",
   "type": "document",
   "bytes": 4023,
   "sha256": "7ed69d07e31178261c3a2ac1c7174c94f57b35aa125a68c9e6f3c99de99429a0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-R-D5-review-questions-vr.md",
   "type": "document",
   "bytes": 13143,
   "sha256": "4d7ac89fa41203a50d8fe0fbfb8f81723333f1d25416ba47eb0f74346a97ccac"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-R-D6-recommendation.md",
   "type": "document",
   "bytes": 13487,
   "sha256": "f709c5749063c11407d0cee19eef4b01e33c5f01bd9373910cb27a5ca0caaf8e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-8-REVIEW/E8-Review-all.md",
   "type": "document",
   "bytes": 5614,
   "sha256": "5bf7070f83ffe819092a5236a1f1a07d2fb7f7dc6bd7aa15f4c510af974ee2b7"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-D1-counterexample-catalogue.md",
   "type": "document",
   "bytes": 7991,
   "sha256": "2b7a33ecfd250d4265a922e2d457c681997a32ebebcbe9d2c212460893233c0d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-D2-universal-chain-assessment.md",
   "type": "document",
   "bytes": 7696,
   "sha256": "20d7a5010b0d69ec2424a6126d25515e5a1d438160a3b3f25086686aca00fe0c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-D3-signal-family-outcome-matrix.md",
   "type": "document",
   "bytes": 5849,
   "sha256": "2104550432278ba2624891b7c86a3bbb5cf07b1403a8e66b3e75b922d091469f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-D4-handler-outcome-matrix.md",
   "type": "document",
   "bytes": 5670,
   "sha256": "b2547317f40f5de8297d2714b690ed0cd3c87b267d0baa9a5b39ba4fb32b72c9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-D5-revised-behaviour-model.md",
   "type": "document",
   "bytes": 5856,
   "sha256": "09da56a5d651bd326c4e2505bffb4eea1543a2482c273ddd48df399c1d7090df"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-D6-scope-impact-assessment.md",
   "type": "document",
   "bytes": 5641,
   "sha256": "8e74cda5c91e557f3fda91a936e13827b6041e6341293dd4f3a006c63b081317"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-AC/AC-all-deliverables.md",
   "type": "document",
   "bytes": 38703,
   "sha256": "40857d78b808fbed02f765b378569f779c019a8b2e17e5008cfee4b48032b85d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-BR/BR-D1-current-model-assessment.md",
   "type": "document",
   "bytes": 3796,
   "sha256": "69d79064616e5ef13899b5d6bd8b7612c36f2ba86a5e5471c594c5af711151ed"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-BR/BR-D2-behavioural-outcome-classification.md",
   "type": "document",
   "bytes": 3743,
   "sha256": "d642ed21ed23ed4bb812b3f37769f76630312a4630656bd7991405137a9aab43"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-BR/BR-D3-candidate-necessity-analysis.md",
   "type": "document",
   "bytes": 2782,
   "sha256": "53b5aed52c60d114316610916ae7b0e6bf45e02fed9004083acbce23509d5b0b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-BR/BR-D4-governance-necessity-analysis.md",
   "type": "document",
   "bytes": 3583,
   "sha256": "7c41a9270318fed2fbcba2e85c09c705f565ead9cfd71ef52374ed4e8c94635e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-BR/BR-D5-recommended-canonical-behaviour-chain.md",
   "type": "document",
   "bytes": 4087,
   "sha256": "f2b16fe9fce34a625bd5de593f93681d5e20f4d086ed13b937c386f4a330d0a1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-BR/BR-all-deliverables.md",
   "type": "document",
   "bytes": 17991,
   "sha256": "67b8ba6211586c4045f56f798a807324fbe73dcb78b77dd9bf860025f7570b7e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-CLOSURE-REVIEW/WS-E-CR-D1-evolution-capability-matrix.md",
   "type": "document",
   "bytes": 8153,
   "sha256": "36bb852881180172613871624502d5b1ca170b196b36572d4b4529a6fbe90e34"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-CLOSURE-REVIEW/WS-E-CR-D2-behaviour-family-realisation-matrix.md",
   "type": "document",
   "bytes": 7820,
   "sha256": "d5d17491cb02c574a6f395286b478a7b1987594633d8c551bf361787b0d06525"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-CLOSURE-REVIEW/WS-E-CR-D3-remaining-behaviour-concerns-register.md",
   "type": "document",
   "bytes": 6671,
   "sha256": "4f1d933589d6f8188ebdffd6caf00f95030247acd8e5f660a1074d8c286d6974"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-CLOSURE-REVIEW/WS-E-CR-D4-closure-assessment.md",
   "type": "document",
   "bytes": 10138,
   "sha256": "9d19583ea4a137446161b4a4c9d9b41fe2ec0a111ac5b697b34eda5a0a2a652a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-CLOSURE-REVIEW/WS-E-CR-D5-authority-recommendation.md",
   "type": "document",
   "bytes": 6381,
   "sha256": "5fca1779933999dfb4c4f4efdb3a1b3e45f798b53fc21f881b4448ba8313dff1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-CLOSURE-REVIEW/WS-E-CR-all.md",
   "type": "document",
   "bytes": 5083,
   "sha256": "b821c8aebc47ab216ade0809e532b7aca7154db52b97c8d6fb387837429427bd"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-RT/RT-all-deliverables.md",
   "type": "document",
   "bytes": 29610,
   "sha256": "fcb1883ec6e0330cf35b8bef989cd36c5ef9d0b4cbc1534cd516b87cc4c4a9ca"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-RT/WS-E-RT-D1-retention-policy-architecture.md",
   "type": "document",
   "bytes": 6931,
   "sha256": "97744919ed814eb6d83a8138d09f3e2e96f6ed9735926f1fca96a6935f6542c6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-RT/WS-E-RT-D2-replay-guarantee-matrix.md",
   "type": "document",
   "bytes": 6234,
   "sha256": "adf13a0003c3693075431b02e2cd8ee1c7e179e2ab45cace74325f9f8156f41a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-RT/WS-E-RT-D3-signal-provider-architecture-assessment.md",
   "type": "document",
   "bytes": 5460,
   "sha256": "5832b1c128ecce6c8624cf55a263608b53f5ca7f2cc6a30446f9f24bdc667a9b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-RT/WS-E-RT-D4-durable-vs-transient-classification.md",
   "type": "document",
   "bytes": 5790,
   "sha256": "7c8afb077f5ea99f61b546655b9c2329cf891ac5105a4d7e4c748cb8d9ec3ca6"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-RT/WS-E-RT-D5-recommended-retention-replay-model.md",
   "type": "document",
   "bytes": 5195,
   "sha256": "3e3541dfffa05f80a74425ed6d3fbf59ecc1649c47f3291dddaff3864f5be301"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/AMENDMENT-REGISTER-APPLICATION.md",
   "type": "document",
   "bytes": 3006,
   "sha256": "d25f26610c36e8243324307e7cd8534172913fd163fa450db7878ddb274b46c7"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D1-signal-family-inventory.md",
   "type": "document",
   "bytes": 11737,
   "sha256": "afa6e47a3765b3852cb4c5c93a309f654aaa981912f25b63ba5effdab09832d8"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D2-behaviour-flow-matrix.md",
   "type": "document",
   "bytes": 7800,
   "sha256": "bd78b014ee306b81aaa6c7088d7efd3e87ad1d91fd9d8c09b792a627b307efed"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D3-signal-type-catalogue.md",
   "type": "document",
   "bytes": 9201,
   "sha256": "d93e61d770ee8bf2f9b344bc457bec591261903d2d84df9ccbf18e9fa3ade99e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D4-handler-signature-catalogue.md",
   "type": "document",
   "bytes": 8336,
   "sha256": "389d7d3800c85cbd68646a9d7e36b0ba0b9387479854c801bacdcb757b227b99"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D5-evolution-ownership-matrix.md",
   "type": "document",
   "bytes": 5297,
   "sha256": "efbf24eaf2c963b6aba10b95d057af65ed795539023d722f03001a65afbb1d33"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D6-replay-audit-requirements.md",
   "type": "document",
   "bytes": 8003,
   "sha256": "f76f3883811b738d35cc7b5584d02a1d1892b1da7edaa8497fccf2d309898400"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D7-recommended-scope.md",
   "type": "document",
   "bytes": 7177,
   "sha256": "f98b088c06b1cf8e6b8ace1718b4a3b0cb7d04559c92f22934601e286c7abd8c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-D8-recommended-roadmap.md",
   "type": "document",
   "bytes": 6590,
   "sha256": "2c6df2d4f31a500a5ab4b3a848bff0101114f96198ff2581cb7226f3a7e6c559"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-allreports.md",
   "type": "document",
   "bytes": 75133,
   "sha256": "e846912be61f761d44cd94b1fa2f820116e626f6027011d6895a0d2ef9b7825c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-15/WS-E-SR/WS-E-SR-review-report.md",
   "type": "document",
   "bytes": 24091,
   "sha256": "39bee25f2ff7f9dd6cbe88c975d1198edb0a92db888ccbe47ce0d6806501e496"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/.DS_Store",
   "type": "unknown",
   "bytes": 10244,
   "sha256": "79b799f91d08105691a0e948ed8ab6d4d3a1b5d8ffdb7d98a17734822997131b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/registry-refresh-451.py",
   "type": "python-script",
   "bytes": 8185,
   "sha256": "6c21c871d78e61ef402006c07062973fd90f8c1ad671a99742c09241ecc456ed"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/CE-ALL_DELIVERABLES.md",
   "type": "document",
   "bytes": 30020,
   "sha256": "04c6488a7ac4088b7c83b76b05129d070ce217b4de7c64ffbd6db0a3359aff92"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/CE-D1-execution-plane-coverage-matrix.md",
   "type": "document",
   "bytes": 6807,
   "sha256": "a698074deb8e1e23f7c11f98adc3d652c57aab88701738a0d288e5d1c57bc281"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/CE-D2-coverage-gap-review.md",
   "type": "document",
   "bytes": 5456,
   "sha256": "4868ef4bcf47bacf295d442a12a0846c719d1067cb94c4c736a873dd7c14beca"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/CE-D3-canonical-example-expansion-plan.md",
   "type": "document",
   "bytes": 6277,
   "sha256": "e49d75942f2070a4b59793d0a67769efc0b1073d5fe066a809f1d67dcbde2514"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/CE-D4-documentation-lineage-enhancement.md",
   "type": "document",
   "bytes": 6779,
   "sha256": "0ce8e3829f2efc4570e54271bb0c9e3c190f2c32230784b9268419928993b32a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/CE-D5-future-agent-documentation-readiness.md",
   "type": "document",
   "bytes": 4701,
   "sha256": "3767d2ba3c97f9d4c7df74fa7c8d4bcaac02102999ee2c513db9ab54850fa4cb"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LRV2-D1-operational-understanding-descriptor-set.md",
   "type": "document",
   "bytes": 13744,
   "sha256": "df74eb5c8fd30f0719e3a8ad3122bb89d35bcfca4c0b1e1101369406788b7622"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LRV2-D2-operational-scenario-corpus.md",
   "type": "document",
   "bytes": 15172,
   "sha256": "b219623e329fc746915954d3ac0991b34418fcac0f3113066d01c7db3f499047"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LRV2-D9-operational-realisation-crosswalk.md",
   "type": "document",
   "bytes": 12592,
   "sha256": "d2a1c0eede1d6ac7c5123fedd42d30e1bb8ecdbeeffd02d5756484d910cd6485"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-ALL-DELIVERABLES.md",
   "type": "document",
   "bytes": 54255,
   "sha256": "1c867de398468687134738992c157438485d4ea2d33ec80dd060a3bd832f14a0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-D1-lens-inventory.md",
   "type": "document",
   "bytes": 7849,
   "sha256": "dae8e95d6a45f3bdcd34c56d2cca456ab3e4f3cfbfaf7787cf6894c1cd7be52d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-D2-lens-behaviour-matrix.md",
   "type": "document",
   "bytes": 12299,
   "sha256": "44ea7f0b14a201cdfadcda7e58a115ec45c207cbdcde9d4b6d91839698b50d16"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-D3-lens-influence-analysis.md",
   "type": "document",
   "bytes": 6937,
   "sha256": "722f101900f66083b0905a46e84104e4048f4fde7b7faadce6efec4953862387"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-D4-lens-conflict-analysis.md",
   "type": "document",
   "bytes": 8277,
   "sha256": "3c07dfd29a8962641188bf16ac325a79289281f1a2636d9b97374b183ae0946d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-D5-lens-coverage-assessment.md",
   "type": "document",
   "bytes": 9915,
   "sha256": "984832e6d223c7ab7a6b93340b899d559d18c851aa4aa6642a8b6099d69a0129"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-D6-lens-determination-report.md",
   "type": "document",
   "bytes": 8978,
   "sha256": "132e57c8a40a083d550b4287b7f40ea1b966db74e5161f56fa346182180caaae"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV-realisation-scope-determination.md",
   "type": "document",
   "bytes": 7014,
   "sha256": "959107ff8222dc38efccf5fb538cff28d6e868b3b145a0261c6583f04e37e8bf"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/LV02-execution-plan.md",
   "type": "document",
   "bytes": 10895,
   "sha256": "9847730036530a4dac3493977226b7a5fe7316ef03d3cc54b849b2608562928d"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-G1-multi-perspective-grounding-report.md",
   "type": "document",
   "bytes": 10108,
   "sha256": "c9ca9b47dcb648a00ea25a8a8ce7446fc5652dbf63f782d14e3f6eb2310f7415"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-RL-D1-perspective-set-realisation-review.md",
   "type": "document",
   "bytes": 15233,
   "sha256": "c9585f654e6490a4da257200a7973c559adfb2d24d390cda229ab53f18348d12"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-RL-D2-conflict-strategy-review.md",
   "type": "document",
   "bytes": 9476,
   "sha256": "8646165228a1a673b8eee2b58c316489dab4573bcd2faaec357c5a07b470d1b0"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-RL-D3-perspective-attribution-matrix.md",
   "type": "document",
   "bytes": 10009,
   "sha256": "3c6d6e51903818001681e7ba00cff8f600daa365507bdb481f9eda5ad0d98998"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-RL-D4-replay-validation-report.md",
   "type": "document",
   "bytes": 6774,
   "sha256": "4e35cab262502b96bbb91fd2f89bdd2dfc3436a25980a67e68cf750bf7e0761f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-RL-D5-realisation-determination.md",
   "type": "document",
   "bytes": 9330,
   "sha256": "babd3de2e3ce26021312271c3d9b12e47ddfcb5825022bfb22db42986681167f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/MPV-RL-all-deliverables.md",
   "type": "document",
   "bytes": 50846,
   "sha256": "70f6cedc647ed3613a4a1675790dde49815d0f83cb147963c093c5597f8440d1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D1-operational-understanding-ledger.md",
   "type": "document",
   "bytes": 6588,
   "sha256": "286e80833eb94338a563ea559c026d75fb42ebd83eacad22fe40a0c6531a1a78"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D2-operational-transition-summary.md",
   "type": "document",
   "bytes": 6784,
   "sha256": "f0c87211f94b3bf81c5914f1451b78160f71f49456668c29b2ac6f7462f81f62"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D3-foundation-continuity-assessment.md",
   "type": "document",
   "bytes": 5267,
   "sha256": "b2f5c3eac0935c81b47d60d2d0bc2a8827dbeaa63fd2cf9c71c32bb6726576fd"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D4-operational-risk-gap-register.md",
   "type": "document",
   "bytes": 5158,
   "sha256": "1e5cbcea6b0815e2715e1a68869b4d5424c9433734b77f7695f681bb649a47d4"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D5-ws-g-readiness-assessment.md",
   "type": "document",
   "bytes": 6697,
   "sha256": "c458d92b68f21d667e874a0a4bc52087c6ef777df3b4ad34c12f8740cec58e52"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D6-ws-s-readiness-assessment.md",
   "type": "document",
   "bytes": 4435,
   "sha256": "ae6a0d331754288920425dea27fc0c0e111bbd11d571a177b91b0614164b6fde"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-D7-operational-determination.md",
   "type": "document",
   "bytes": 6810,
   "sha256": "0ee4d64dc544bae57d367bbb4291137d59083fea4de37b2adb4ecb2fa27a2260"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-R1-assessment-resumption-lens-corpus-integration.md",
   "type": "document",
   "bytes": 15421,
   "sha256": "de5e7adc3190b85ee677c2ea98d82b95fb5496c1037e7287f22c64b20229a033"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-R2-assessment-resumption-multi-perspective-capability-substance-integration.md",
   "type": "document",
   "bytes": 18656,
   "sha256": "3ad8226c495197197148f8276f665aef236ead34c77b4feb83e31f96bace1176"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-all-deliverables.md",
   "type": "document",
   "bytes": 78388,
   "sha256": "f38b99c68602d0f71289f9e57407d366eb9eb66ebc9b8b9378ffaa4bcb142057"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/OA-assessment-01-held-status-note.md",
   "type": "document",
   "bytes": 2518,
   "sha256": "7b0bd3c4fa7c8539bfe075cce74704b13af4701a96d6395b137adc372b22008f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-D1-current-lens-behaviour-analysis.md",
   "type": "document",
   "bytes": 7432,
   "sha256": "469223a9ef157e661a840afec430f3573e9cf45b7a926d5610b9ea1c53ab2f4a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-D2-lens-runtime-placement-review.md",
   "type": "document",
   "bytes": 8908,
   "sha256": "72105114362d8ffb7d6d711453f83fbaf27ab25cca20a05608078a4a5b8249f3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-D4-vocabulary-differential-evidence.md",
   "type": "document",
   "bytes": 7837,
   "sha256": "5f144e0cb4bf24f645cc445368b6187b5010434c746e3f32f3656f27fd541c7c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-D5-traceability-update.md",
   "type": "document",
   "bytes": 4387,
   "sha256": "15aa01e5f5f2ff13635352e3345e555d1ef9185299d18d9bccf7784615cd0bf8"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-D6-acceptance-recommendation.md",
   "type": "document",
   "bytes": 6117,
   "sha256": "8b8445f357d6527a14fce325f7f9ce5be6ff93c18b1b5ac60022eb7228214514"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-L1-lens-trace-report.md",
   "type": "document",
   "bytes": 5417,
   "sha256": "b05c6a84ee00163b16ec8a3ce11d933efd462186a7d3325ab657c2a765b300e8"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-O1-operational-surface-validation.md",
   "type": "document",
   "bytes": 6813,
   "sha256": "f1ff6d0bc122cb37a2cc9fb9be9f477d1ee24fb7f3525c6f345c46f30f6bbb6f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL1-P1-perspective-trace-report.md",
   "type": "document",
   "bytes": 5224,
   "sha256": "97c028cb81744a350e8173804cf2e29d8cd3a2c2a83e0894da53298dc9fa6dab"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-D1-lens-conditioning-analysis.md",
   "type": "document",
   "bytes": 15934,
   "sha256": "4ddc00c27453c22afad5e83585b536b77752d9599b78a3e50fa84d0a71c5edf1"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-D2-runtime-placement-analysis.md",
   "type": "document",
   "bytes": 11755,
   "sha256": "020ab05af79ee22276dcce24c0c70eb9a829fb15d28fd5db433c168e7ea635e9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-D3-conditioning-realisation.md",
   "type": "document",
   "bytes": 14679,
   "sha256": "f869b29bd9a50505ea0f0aa3d2dbc39498367175eea106a2796f1a5bc76360c8"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-D4-deterministic-differential-evidence.md",
   "type": "document",
   "bytes": 19736,
   "sha256": "b3e8466cd55f1a2e4695cf9099b6279a73ef0a78079bbd73b44d70a650988d16"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-D5-live-lens-validation-evidence.md",
   "type": "document",
   "bytes": 28006,
   "sha256": "64bd33c51340ce6818938cbc11f5dac78c5334224d8b60e0647cc46714771d59"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-D6-acceptance-recommendation.md",
   "type": "document",
   "bytes": 12304,
   "sha256": "e4f5aec11b38c3902aad65ea5e449996609b515118e801ac37e8f30c63e3f1a3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL2-all-deliverables.md",
   "type": "document",
   "bytes": 102414,
   "sha256": "3854d7d78b2f9cad40b146d099ba65fdaf19b2b2ee4ec310bac9fc6f3a1c2d40"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL3-D1-stack-carriage-analysis.md",
   "type": "document",
   "bytes": 10555,
   "sha256": "decda8e086ccc05bd3c972496663e7b08f80cdf55946c9f2e017423cc48d6464"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL3-D2A-composition-assessment.md",
   "type": "document",
   "bytes": 6439,
   "sha256": "2811462aeb038ffe094892b92dd13288b49bd40ee3eb6075079b2ed685bab006"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL3-D2B-ordering-assessment.md",
   "type": "document",
   "bytes": 5976,
   "sha256": "215e2d95e04c2bf3e9d37d0774454fb20ba6e7210b729f7bc59cf0f3980cc037"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL3-D2C-conflict-assessment.md",
   "type": "document",
   "bytes": 7108,
   "sha256": "5d782a450ee680576d5f89ba8aa5e82805f745e089662e8e2e25696a2fa45dc2"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL3-D2D-runtime-placement-confirmation.md",
   "type": "document",
   "bytes": 5672,
   "sha256": "d243bfaf1e2fe8fc9187c8391aa1daace0da98557423822874ca1f82d19406d9"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/RL3-D2E-realisation-determination.md",
   "type": "document",
   "bytes": 9964,
   "sha256": "2c8722373beac9c30abc99480edb18cf984223ef0eee7fb6e96ccecdd633b370"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-D1-capability-substance-matrix.md",
   "type": "document",
   "bytes": 14858,
   "sha256": "0c38b3e1ff5beea1049326b5534ede4d45973470379f83f0494bc2c1ee919e3e"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-D2-dormant-capability-register.md",
   "type": "document",
   "bytes": 4626,
   "sha256": "5a980ff9e8033f12fae2953ae5b69a73de41ab0637ab64ec2ad67be7a0da1a3b"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-D3-structurally-only-capability-register.md",
   "type": "document",
   "bytes": 4632,
   "sha256": "51ffd5d69910a1f68376eb60344574bae7ba723c3c9597d5bbab67e23c393e5c"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-D4-influence-verification-matrix.md",
   "type": "document",
   "bytes": 6951,
   "sha256": "135b1a7612757bae25128b183785815bd78f28b520504bc2261a0a5bda7a9d24"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-D5-coverage-expansion-recommendations.md",
   "type": "document",
   "bytes": 4677,
   "sha256": "9c1418ce64d7286d14cc960261ec77e1d52345a88ba4b8674d9722fe3cbbe791"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-D6-final-capability-substance-report.md",
   "type": "document",
   "bytes": 5848,
   "sha256": "b31591952b90f2fc19b8c28ac3fecc73944e98e351606e1b70cdeab5ac5ed98f"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/LRV2/SA-all-deliverables.md",
   "type": "document",
   "bytes": 41622,
   "sha256": "433dc89860a8add03347056d42f5a535c301108500f60d72e22e205af33ec0d5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D1-service-inventory.md",
   "type": "document",
   "bytes": 20526,
   "sha256": "ac394724aea2e553dc5128443fb4f0737bb94a7c8e9dc9080c907418e2eb6e2a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D2-stewardship-matrix.md",
   "type": "document",
   "bytes": 9247,
   "sha256": "2845577fb1a7b2df80127e0830df091f432f426b4c73de642926cfcea78e5993"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D3-distributed-fabric-model.md",
   "type": "document",
   "bytes": 10009,
   "sha256": "2f1ded67d7f9bf12e12a72705e15939a8b0cf659d37bff583b8c94670677a381"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D4-knowledge-exchange-matrix.md",
   "type": "document",
   "bytes": 10239,
   "sha256": "9ace52a1dd216005033ee31c9d5c11445b7e574ff8b350d99df5c29b6dcaf4c5"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D5-operational-governance-model.md",
   "type": "document",
   "bytes": 7742,
   "sha256": "51c3b8f003fddee3ca3d8b653c131b3f465f78ef2b8aea49bc91347c366d3215"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D6-cross-service-replay-recovery-analysis.md",
   "type": "document",
   "bytes": 7591,
   "sha256": "711056c28a16369f2ff8b4bfcd793e040a9f85057b1dc6374ff461a371319c40"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D7-reference-service-fabric-assessment.md",
   "type": "document",
   "bytes": 8864,
   "sha256": "e3d908c5d6cd3a7469043195bea9c007b90cab87512752440be2705e07750ea3"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-D8-wsf-final-validation-report.md",
   "type": "document",
   "bytes": 16229,
   "sha256": "b18de43ea13b69755cf6fed4658896c3e02933b697a380443f468dd7a7fd4078"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-16/WSF/WSF-all-opening-deliverables.md",
   "type": "document",
   "bytes": 90447,
   "sha256": "1452ff202863dabe0c2654c01655ab629533c31d11303760e3067ca682f58580"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-17/map-fix-452.py",
   "type": "python-script",
   "bytes": 3914,
   "sha256": "f3782f087228579d6d7e6b4dd16df8cb4465133634f587a65e90c5222b93f97a"
  },
  {
   "path": "fugue:work/tranche-candidates/ECOS-F-17/registry-refresh-452.py",
   "type": "python-script",
   "bytes": 9706,
   "sha256": "4e0095cf49cc143cb4dc038a98373ce60ff23ba2a82b2241be973b335d46f623"
  }
 ]
}# WR-D2 — Artefact Inventory and Digest Manifest (human-readable summary)

Generated 2026-12-15 by Executor Zed under AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (read-only). Per-file digests in WR-D2-ARTEFACT-INVENTORY-MANIFEST-01.json (956-file per-file population, excluding __pycache__ — see WR-D9).

| Directory (top-level entry) | Files | Bytes | Directory digest (SHA-256 over sorted path+file-digest lines) |
|---|---|---|---|
| `.DS_Store/` | 1 | 49156 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/` | 1 | 46442 | `b343aad355c8f5c8ca3d95ad40f4b2d057e108b5a462556421047147a6527f7f` |
| `AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01/` | 1 | 8492 | `75e3708acd1db82fc6c1272256ab74e9b9cbf46f9f4670d081e77974062b8fca` |
| `AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/` | 11 | 53633 | `afecd79cf00234f5cebbaf5b112413210f3b594d1abebaa4b08de1dcf73cf3a0` |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/` | 11 | 106438 | `d3c484c35c5f9788a421d6f10b99a2ba127064c3e54661978622c00ad5e25ea6` |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/` | 1 | 10840 | `00c45b772ceda73f2cff5e3ad964ceaa8e400b9514e72648ea25a057cb54b63a` |
| `AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/` | 20 | 96818 | `fba963af871833f748349a9a68c87a91dbdfcc583fd897a00a6e3ef15fdf276e` |
| `AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/` | 21 | 60216 | `a4a82928c573bbc52d1a49ce7d43afa39f72d817b15e37a3c24be111e424abe1` |
| `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/` | 12 | 151898 | `05ca2b211fe8f211a12752daeb5695c35fdfbf48b43bcc1b9f04b6662fb7a43c` |
| `AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/` | 7 | 76261 | `c334688615915cd041224abdaab50fd0fdb70496053ec474d5089630a66a9c72` |
| `AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/` | 17 | 167758 | `85cdcd71138aeff37503b964608a3b207f396f18ba35ca19915a48f4460ae322` |
| `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/` | 31 | 1341103 | `6749ccb4fc8bf9ae0675a0d4f548e93afe2598507a8c31d5730e668db3123463` |
| `AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/` | 5 | 72599 | `51437425a943d79947e9fe7d8bd857b9ade28b2c50771576e3937c3c600c0d55` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01/` | 1 | 20234 | `61a823bb3826465d832a919eb3b5892f64e4f6c629d94bf65f0fee4952566b25` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/` | 35 | 717394 | `9cf0e515586911fa9d956ac616b05d0a97a9a6491311d55c5c679f364b6185b1` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01/` | 1 | 58234 | `2dba0d38c07c8c0f5aa0023f65901dcb0b8afb087b564a4609c7a80cef05b9db` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/` | 13 | 65077 | `8ef93b563b4cf5457581778962184c7040f2b995a540af5d0264cd41c496bb30` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01/` | 2 | 14197 | `09b2548abe531ecfbe063b1951b0e35ab155a6337e1c569e9a1ccaa5ef089c42` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/` | 11 | 37470 | `80c98dfd8938863816d7805e8bd4e5730b08580d7d84f4734a90a6c95b9f8656` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/` | 14 | 70713 | `00995ffab7eb5f4e0cfc090220db8b3cb871bda9c5f673233259f062286983cb` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/` | 10 | 57494 | `05476b912e59998d64687928d06d06d23fe66cb6f479e029d779f59445fbdbd6` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01/` | 1 | 11041 | `a173639a65c1a991943a622dfc003c3516b577a48dec540593890805d304732c` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/` | 26 | 146629 | `42fec9d99254d2c0a76211ec2397b17d5882e4b5c95c45f742629194496082c9` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/` | 12 | 71474 | `f4e831b55ebf7d31c8d7b4e4606a81467ac3c60b1278f90a5d4bf343d1158b49` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/` | 32 | 221522 | `215bb43c61a681e305b535ddc70b846e651f54c579c8ec61e1ee6e62edb91724` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/` | 18 | 361652 | `56d69a0f0b77af444f4e4e73e606a53b4dc17705b33868ec8d834393a40fe603` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01/` | 4 | 39535 | `038a48cc33599e23bece16c7bbd90ed73c65b8033cebd0d55198edc70181d6ed` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/` | 7 | 17592 | `1c730e7c35f5270da237410724465a508f6191669f14ebf8ee35676ce64d93e0` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01/` | 1 | 10332 | `b42a96db9074cbfe5c5f0dc4a4a77aad2b40f3abd3a50b8efb1846e6081393d3` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/` | 3 | 91794 | `46d81994bf565ee5388c95673763496f2e7e3aad70a2ea08ff44888be9a7535f` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` | 8 | 35437 | `9b1d6a8aaf60c488f5012d23c721692ea966cfbaa3dcf7be6f441267ac4b6686` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/` | 49 | 503670 | `d883063640fcf8ad11caeb0d1e901523a99cd8856b8245f7e9dfcf798ed7b69f` |
| `AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/` | 7 | 50787 | `6c9728c386b05c82561242b1a3afdeb28684108972420749a01f9c1b487c63fb` |
| `AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01/` | 1 | 67620 | `7ad1afe1a69abd37c669bb5d383758bd2bf9b3f32beda1d62eeb89d4eff34aaa` |
| `AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01/` | 1 | 67542 | `08ae36bc47e44316f5008e153acf6bc4a53dd5e3439a8a2fee3146f6fe57d1da` |
| `README.md/` | 1 | 2345 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `REGISTRY-ARCHITECTURE/` | 50 | 565722 | `bde7efdb9434970877fb61db24a1572a7f457509e7c225d5347ddd5c5f84d734` |
| `WS3-COMMISSIONING-INPUTS/` | 1 | 9096 | `ec9177bc0693c9e3b668b8be5047e573531dac447576e6a029043a444b457c24` |
| `adr-candidates/` | 132 | 4465469 | `ef46cf43ad933abcef353431ea548c1001b5d0d90aec23308e50c0e9930972be` |
| `adr-extraction/` | 11 | 252600 | `906c1794b6bcf726b9416ac92b94f7a0959a8d98ce1bd6ed122f0bd57bce5989` |
| `semantic-matrix-capture.txt/` | 1 | 58334 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tmp-wsb5-preserve/` | 1 | 11569 | `d724556213c14996120c5e535625b685a6b31e626123349902d5ace1cc59a1c6` |
| `tranche-candidates/` | 361 | 4140044 | `7210fc5627d21e1c06008384c95e5cb64b9a244bfbfd5f71a2aff519b84d4044` |

Root-level files:

| File | Bytes | SHA-256 |
|---|---|---|
| `fugue:work/.DS_Store` | 49156 | `93472da5ab5a21f83e2dd03c3106d07de37ac3ada5900032aa01df6064543394` |
| `fugue:work/README.md` | 2345 | `8fe91cbc2eccc15eccfbc4bab2dba3bf5d7bf17f98269c43a17fcd9145316d6b` |
| `fugue:work/semantic-matrix-capture.txt` | 58334 | `3c9f125c596132c8df4a4697325871d1cc1292e53502a551d96e0135e1584dfb` |

Repeat-generation note: the directory digest is the SHA-256 of the sorted `"<path> <file-sha256>"` line set for each top-level entry; recomputable byte-exactly from the JSON manifest (WR-18).
# WR-D3 — Programme, Tranche and Commission Ownership Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§6)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Scope:** All 43 top-level entries of `.fugue/work/` plus 3 root files (population per WR-D2).
**Method:** Ownership determined from live state domains (`.fugue/state/`), the programme registry (`.fugue/programmes/INDEX.md`), programme-history records and commission identifiers — **not from filenames alone** (Commission §6).

## 1. Registry facts applied

| Programme | Registry state | State domain | Bearing on work estate |
|---|---|---|---|
| CHORAIS-MVP-ER | OPEN · ACTIVE-TRANCHE (CHORAIS-MVP-ER-01); WS-1, WS-3, WS-4 CLOSED; WS-5 unopened | `.fugue/state/CHORAIS-MVP-ER/` | Owner of the majority of commission directories |
| ECOS | OPEN · ACTIVE (ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations, opened 2026-12-10) | `.fugue/state/ecos/` | Owner of ECOS-F tranche-candidate and extraction material |
| REGISTRY-ARCHITECTURE | **FORMALLY CLOSED 2026-11-26** (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01); residual streams F3/A1/A4/Q1/RQ-D-3 independent | `.fugue/state/REGISTRY-ARCHITECTURE/` | Its work-directory material is owned by the closed programme's records; transfer requires owner-governance authority |

## 2. Ownership matrix — CHORAIS-MVP-ER-01 commission directories

All rows below are owned by **Programme: CHORAIS-MVP-ER, Tranche: CHORAIS-MVP-ER-01**. Commission status reflects the authoritative programme-history record for each instrument.

| Work directory | Originating commission / instrument | Status |
|---|---|---|
| `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/` | Pre-ER-01 MVP destination assessment (authority-side precedent) | COMPLETED (superseded by ER-01 charter) |
| `AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01/` | Aggregate XM8 six-entry preservation | COMPLETED · EXECUTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01/` | C-7a named-aggregate correction | COMPLETED · CORRECTED & ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/` | CAND-0162 ADR quality review (ADR-D1..D10) | COMPLETED · CONSUMED BY RATIFICATION |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/` | CAND-0162 ratification disposition (D-1..D-7) | COMPLETED · RATIFIED (ADR-0162 promoted) |
| `AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01/` | Chord fixture corpus preservation | COMPLETED · PRESERVED |
| `AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/` | Fixture limitations resolution | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/` | ECOS-J documentation future-concern commission | COMPLETED · CONCERN PRESERVED (ECOS-J destination) |
| `AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/` | MVP residual-concerns register commission (D1..D7) | COMPLETED (authoritative register lives in `.fugue/state/CHORAIS-MVP-ER/`) |
| `AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/` | RC-FCP-1 aggregate-strategy realisation | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/` | RC-WS4-6 Level-S timeout-language realisation | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/` | Thirteen standing-pauses review | COMPLETED · 13 RETAIN · 0 LIFT · 0 NARROW |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01/` | WS-1 certified-surface determination | COMPLETED · WS-1 CLOSED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/` | WS-1 execution implementation | COMPLETED · WS-1 CLOSED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01/` | WS-1 implementation readiness | COMPLETED · WS-1 CLOSED |
| `AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01/` | WS-1 pre-implementation decisions | COMPLETED · WS-1 CLOSED |
| `AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01/` | WS-1 semantic-realisation audit | COMPLETED · WS-1 CLOSED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01/` | WS3-A final acceptance / WS3-B issue | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01/` | WS3-A binding realisation | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01/` | WS3-B join-result binding | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/` | WS3-C interpolator realisation | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01/` | WS-3 closure assessment (CL-D1..D10) | COMPLETED · CONSUMED BY CLOSURE |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01/` | WS-3 closure disposition | COMPLETED · WS-3 CLOSED 2026-12-15 |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01/` | WS-3 data-flow & binding realisation (design D1–D14) | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01/` | WS-3 design acceptance / architecture ratification | COMPLETED · RATIFIED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/` | WS3-D completion hardening (H1/H2) | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01/` | WS3-D hardening acceptance / CLI ratification (H3/H4) | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/` | WS3-D memory, persistence & output realisation | COMPLETED · ACCEPTED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01/` | WS-3 FCQR currency & preservation (7 concerns) | COMPLETED · 7/7 RECORDED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01/` | WS-3 transition & XM8 deferral | COMPLETED |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/` | Consolidated XM8 re-freeze (execution record; pre-edit manifest copy) | COMPLETED · EXECUTED · PRESERVATION-CRITICAL |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` | XM8 re-freeze preparation (XM8-D1..D8) | COMPLETED · READY FOR RE-FREEZE |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01/` | WS-4 parallelism & coordination | COMPLETED · WS-4 CLOSED |
| `AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01/` | XM8 blocker-evidence commission | COMPLETED |

## 3. Ownership matrix — non-MVP / cross-programme populations

| Work entry | Authoritative owner | Owner state | Ownership basis |
|---|---|---|---|
| `REGISTRY-ARCHITECTURE/` (50 files) | REGISTRY-ARCHITECTURE (programme **FORMALLY CLOSED**) | `.fugue/state/REGISTRY-ARCHITECTURE/` | Programme-scoped commission material (195 citations across authoritative surfaces) |
| `adr-extraction/` | ECOS (ECOS-F-01..09 material) | `.fugue/state/ecos/` | ECOS-F extraction campaign |
| `tranche-candidates/ECOS-F-15/` | ECOS (ECOS-F:15 — CLOSED 2026-12-07) | ECOS-F history | Tranche-candidate/working material |
| `tranche-candidates/ECOS-F-16/` | ECOS (ECOS-F:16 — CLOSED 2026-12-10) | ECOS-F history | Tranche-candidate/working material |
| `tranche-candidates/ECOS-F-17/` | **ECOS — ACTIVE** (ECOS-F:17 opened 2026-12-10) | `.fugue/state/ecos/active-tranche.md` | Registry-refresh/map-fix scripts adjacent to the live tranche |
| `tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` | DEMO-ALIGNMENT (candidate only; tranche not observed as opened) | `.fugue/state/DEMO-ALIGNMENT/` (candidate) | Mini-tranche candidate document |
| `semantic-matrix-capture.txt` | ECOS (ECOS-F:5:1 registry invariant corpus, rev 11) | ECOS-F history | Reproducibility corpus |
| `tmp-wsb5-preserve/` | ECOS (ECOS-F:13 WS-B-5 preservation script) | ECOS-F history · WS-B-5 PRESERVED 2026-12-04 | Legacy preservation helper |

## 4. Governance surfaces inside the work estate

| Entry | Owner | Note |
|---|---|---|
| `README.md` (root) | Project work surface (AS-T2-D1, PWA-1..PWA-8) | Governance source document — retains in place by definition |
| `adr-candidates/` | Project ADR surface (CM-1..CM-5, AS-T2-D1) | Specialised lifecycle; project-owned, independent of programme liveness |
| `.DS_Store` (root) | none (macOS artefact) | No governance ownership |

## 5. Findings

**O-1:** Every MVP commission directory resolves to a recorded, closed commission under CHORAIS-MVP-ER-01; no MVP directory is orphaned or misattributed.
**O-2:** `tranche-candidates/ECOS-F-17/` belongs to the **currently active ECOS-F:17 tranche** — it is active working material for another programme, not a retirement candidate (Commission §8 mandatory restriction respected).
**O-3:** `REGISTRY-ARCHITECTURE/` is owned by a **formally closed** programme; ownership remains with that programme's records and any transfer requires owner-governance authority — the closure is not bypassed and not reopened by any proposal here.
**O-4:** Two MVP entries (`MVP-RESIDUAL-CONCERNS-REGISTER-01/`, `WS3-COMMISSIONING-INPUTS/`) hold material whose **authoritative versions live elsewhere** (state register; consumed commissioning inputs) — they are flagged for W-G classification in WR-D4.
# WR-D4 — Completed, Active and Deferred Work Classification

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§5, §7)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Classification model:** Commission §5 (W-A…W-I). Labels are **assessment labels only**, not new Fugue lifecycle states. Method: populations were inspected via WR-D2 inventory + WR-D3 ownership verification + targeted file inspection; no file was classified from its filename alone.

## 1. Population-level classification (43 top-level entries)

| Entry | Class | Rationale (verified) |
|---|---|---|
| `README.md` (root) | **W-C** | Governance source document of the work surface itself (AS-T2-D1); authoritative in place |
| `.DS_Store` (root) | **W-H** | macOS artefact; no governance or evidence value |
| 30 × `AUTHORITY-CHORAIS-MVP-ER-01-*` commission dirs | **W-B** | Completed, accepted execution/verification evidence of closed commissions (WS-1, WS-3, WS-4 all CLOSED; per-commission detail WR-D3 §2) |
| `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/` | **W-G** | Pre-ER-01 authority-side assessment, superseded by the ER-01 charter; 3 citations retain historical value |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/` | **W-C** | Binding Authority disposition (working copy); authoritative copy in programme history |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/` | **W-D** | ADR-lifecycle record — candidate review/revision history that ADR-0162 ratification required be preserved (CM lifecycle) |
| `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/` | **W-D** | Future-concern lifecycle deliverables (ECOS-J destination preserved) |
| `AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/` | **W-G** | Commission deliverables D1..D7 only; authoritative register lives in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01/` | **W-C** | Binding closure disposition (working copy) |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01/` | **W-B** | Completed transition/deferral record |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/` | **W-B + W-F** | Executed re-freeze record; contains `manifest-pre-edit-copy-01.json` — preservation-critical reproducibility material |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` | **W-B + W-F** | Preparation evidence XM8-D1..D8 with digest-matrix data |
| `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/` | **W-B + W-F** | Realisation evidence; `baseline/` holds a full source-tree snapshot |
| `WS3-COMMISSIONING-INPUTS/` | **W-G** | Commissioning inputs consumed by the now-closed WS-3; 1 citation |
| `REGISTRY-ARCHITECTURE/` | **W-E** (+ W-G exception, §2) | Material of a FORMALLY CLOSED programme; owner-governance transfer required |
| `adr-candidates/` | **W-D** | Specialised ADR lifecycle surface (CM-1..CM-5); project-owned, active population |
| `adr-extraction/` | **W-E** | ECOS-F-01..09 extraction material |
| `tranche-candidates/ECOS-F-15/` | **W-E** | ECOS-F:15 (closed) candidate/working material |
| `tranche-candidates/ECOS-F-16/` | **W-E** | ECOS-F:16 (closed) candidate/working material |
| `tranche-candidates/ECOS-F-17/` | **W-A / W-E** | Material adjacent to the **ACTIVE** ECOS-F:17 tranche — retain; classification finalisation belongs to ECOS owner |
| `tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` | **W-E / W-I** | DEMO-ALIGNMENT mini-tranche candidate; owner verification pending |
| `semantic-matrix-capture.txt` | **W-E + W-F** | ECOS-F:5:1 registry invariant corpus (rev 11) — reproducibility material |
| `tmp-wsb5-preserve/` | **W-H** (ECOS-owned) | WS-B-5 helper script; WS-B-5 PRESERVED 2026-12-04; single citation |
| `THIS COMMISSION DIR` (`AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01/`) | **W-A** | Open commission deliverables (this package) |

## 2. Per-file exceptions within classified populations

| File / sub-path | Class | Rationale |
|---|---|---|
| `REGISTRY-ARCHITECTURE/RA-TAX-2-COMMISSION-01.draft.md` | **W-G** | Draft superseded by the programme's formal closure; 49 sibling files remain W-E |
| `WS3-D-MEMORY-.../probes/__pycache__/` (2 bytecode files) | **W-H** | Regenerable bytecode; no evidence value |
| `tmp-wsb5-preserve/propagate.py` | **W-H** | ECOS-F:13 helper; superseded by the executed WS-B-5 preservation package |
| `WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json` | **W-F** (within W-B dir) | Pre-edit manifest copy cited by the re-freeze act — must never be retired |
| `RC-WS4-6-.../baseline/` (full source-tree snapshot) | **W-F** (within W-B dir) | Regression baseline snapshot — retain under any archival act |

## 3. Population totals by class (top-level entries)

| Class | Count | Meaning |
|---|---|---|
| W-A ACTIVE WORK | 1 | This commission's deliverables (+ ECOS-F-17 material co-classed) |
| W-B COMPLETED EXECUTION EVIDENCE | 33 | Closed MVP commissions |
| W-C AUTHORITY/GOVERNANCE RECORD | 3 | README + two binding dispositions (working copies) |
| W-D SPECIALISED LIFECYCLE RECORD | 4 | adr-candidates, CAND-0162 review, ECOS-J concern, (XM8 W-F subsets) |
| W-E CROSS-PROGRAMME MATERIAL | 8 | REGISTRY-ARCHITECTURE, adr-extraction, tranche-candidates ×3, DEMO candidate, semantic corpus, tmp-wsb5 |
| W-F REPRODUCIBILITY MATERIAL | — | Sub-classes inside W-B dirs (see §2) |
| W-G DUPLICATED/SUPERSEDED | 3 | destination-assessment, MVP-register commission copy, WS3-COMMISSIONING-INPUTS, RA draft |
| W-H RETIREMENT CANDIDATE | 3 | .DS_Store, __pycache__, tmp-wsb5-preserve |
| W-I OWNERSHIP UNRESOLVED | 1 | DEMO-AL-MINI-1 (owner verification pending) |

## 4. Deferred classifications

- **DEMO-AL-MINI-1** (W-I): proposed owner DEMO-ALIGNMENT state domain exists; final owner confirmation held for the cross-programme act (WR-D11 D-ACT-2).
- **ECOS-F-17** (W-A/W-E): ECOS-F:17 is live; this assessment records RETAIN IN WORK and defers final disposition to ECOS owner governance (no retirement proposed).
# WR-D5 — Historical Preservation and Evidence-Dependency Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§7)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Method:** each completed commission assessed against the §7 checklist: formal acceptance, workstream closure, citation by Authority dispositions, reproduction necessity, authoritative historical copy, reference-breakage risk, digest/manifest need, lifecycle permission (per WR-D1 F1: none granted).

## 1. Checklist results by commission population

| Commission population | Formally accepted | Workstream closed | Cited by Authority dispositions | Needed to reproduce acceptance | Authoritative history copy exists | Move breaks references | Digest required | Lifecycle permits relocation |
|---|---|---|---|---|---|---|---|---|
| WS-1 family (5 dirs) | YES | WS-1 CLOSED | YES (WS-1 closure instruments) | Partially (evidence corpus) | Dispositions only | YES (1–9 citations each) | Yes — via WR-D2 manifest | NO — after-act only |
| WS-3 family (13 dirs) | YES | WS-3 CLOSED 2026-12-15 | YES (closure confirmation; XM8 final digest `0cb17142…` recorded) | YES (XM8 re-freeze chain, closure assessment, hardening evidence) | Dispositions only | YES | Yes — XM8 pre-edit copy + WR-D2 | NO — after-act only |
| WS-4 family (1 dir, 49 files) | YES | WS-4 CLOSED | YES | Partially (baseline snapshot in `RC-WS4-6/`) | Dispositions only | YES | Yes — via WR-D2 | NO — after-act only |
| C-7a correction | YES | n/a (corrective) | YES (aggregate-strategy instruments) | YES (correction chain) | Dispositions only | YES | Yes | NO — after-act only |
| RC-FCP-1 realisation | YES | n/a (residual commission) | YES | YES (aggregate-strategy evidence) | Dispositions only | YES | Yes | NO — after-act only |
| XM8 populations (4 dirs) | YES | WS-3-preserved | YES (re-freeze act; lockdown evidence) | **YES — critical** (pre-edit manifest copy, digest matrices, execution record) | Execution record in history; working copies cited | YES | **Yes — manifest-adjacent** | NO — after-act only |
| Fixture-corpus populations (2 dirs) | YES | WS-3-preserved | YES (Chord sanity evidence) | YES (fixture corpus reproduction) | Dispositions only | YES | Yes | NO — after-act only |
| Standing-pauses review | YES | WS-3-consumed | YES (13 RETAIN · 0 LIFT recorded) | Partially | Disposition text in history | YES (matrix evidence) | Yes | NO — after-act only |
| CAND-0162 populations (2 dirs) | YES | ADR-0162 PROMOTED | YES (ratification disposition; ADR-0162-GOVERNANCE-01) | YES (candidate review/revision history preservation requirement) | ADR-0162 promoted in `docs/adr/`; disposition in history | YES (ADR lifecycle references) | Yes | NO — ADR lifecycle governs, after-act only |
| MVP residual register commission | YES | n/a | YES (register referenced by FCQR act) | Partially | **Authoritative register in `.fugue/state/`** (working dir holds D1..D7 deliverables) | YES (1+ citations) | Yes | NO — after-act only |
| ECOS-J documentation concern commission | YES | n/a | YES (future-concern record) | NO (concern record is the durable artefact) | Concern record in `.fugue/future/` | YES | Yes | NO — after-act only |
| Standing-pauses review (destination assessment) | superseded | pre-ER | 3 citations | NO | Disposition in history | YES | Yes | NO — after-act only |

## 2. §7 preferred principle applied

**Preserve authoritative evidence before considering removal from working state.** For every W-B population:

1. The **authoritative disposition text** already exists in `.fugue/history/CHORAIS-MVP-ER/programme-history/` — the work directories hold the **evidence corpus** those dispositions cite (WR-D1 F3).
2. A **summary does not replace the corpus**: the Commission's principle is honoured — no consolidation digest is proposed as a substitute for any evidence file.
3. The WR-D2 inventory (954 files, per-file SHA-256, per-directory digests) provides the **digest manifest** any future archival act can cite as the preservation baseline.
4. The **XM8 populations are preservation-critical**: `WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json` is the recoverable pre-edit manifest copy required by the re-freeze act's §6 execution-authority conditions. It must be preserved in full fidelity under any future act.

## 3. Move-breakage exposure

Reference density per WR-D8: every MVP population cited 1–9×; `REGISTRY-ARCHITECTURE/` 195×; `adr-candidates/` 103×; `tranche-candidates/` 95×; `adr-extraction/` 30×; `WS3-COMMISSIONING-INPUTS/` 1×; `tmp-wsb5-preserve/` 1×. **No population is unreferenced** — any relocation requires the reference-migration plan of WR-D8 §3 before execution.

## 4. Preservation conclusions

- P-1: All MVP evidence populations are **PRESERVE-IN-HISTORY candidates**, achievable only via the consolidated archival act (WR-D11 D-ACT-1) with reference mapping.
- P-2: No population may be retired; only three individually-justified W-H candidates exist (WR-D9).
- P-3: The XM8 pre-edit manifest copy and the RC-WS4-6 baseline snapshot are **non-negotiable retention** items regardless of archival scope.
- P-4: No evidence file is at risk while the estate remains in place — the safe default (WR-D12) imposes no urgency.
# WR-D6 — ADR and Future-Concern Lifecycle Reconciliation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§9)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Governing rules:** `.fugue/work/adr-candidates/README.md` (CM-1..CM-5, AS-T2-D1); Fugue ADR lifecycle skills; `.fugue/future/fcqr/` conventions; Commission §9 mandatory protection.

## 1. ADR candidate surface (`adr-candidates/`, 132 files, 103 citations)

- **Classification: W-D — RETAIN IN WORK, FOLLOW SPECIALISED LIFECYCLE.**
- The surface is project-owned (PWA-2/PWA-7); its contents' lifecycle is **independent of programme liveness** — closing WS-3 or archiving MVP commissions confers no permission over this directory.
- Commission §9 binding restriction honoured: **no ADR candidate is promoted, relocated or retired through ordinary work-directory cleanup.** No proposal in this package touches candidate states (DRAFT/ACCEPTED/DEFERRED/REJECTED), numbering (CM-1..CM-5) or promotion mechanics.
- CAND-0162 status: **already consumed and promoted** as ADR-0162 through the established lifecycle; its **review and revision history** (WR-D3: `CAND-0162-ADR-QUALITY-REVIEW-01/` and `CAND-0162-RATIFICATION-DISPOSITION-01/`) is required to remain traceable by the ratification disposition's §15 recording direction. Those two directories are classified W-D/W-C respectively and are proposed for **PRESERVE IN HISTORY with reference mapping** only, never deletion.
- CM-5 note: candidates' evidence chains cite `adr-candidates/` paths; any future relocation of that directory would break 103 citations — this package proposes **no relocation** of `adr-candidates/` (RETAIN IN WORK).

## 2. Future-concern surfaces

### 2.1 MVP residual-concerns register
- Authoritative register: `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (state domain — authoritative).
- Work-directory `AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/` holds the commission's D1..D7 deliverables only — classified W-G, proposed PRESERVE IN HISTORY; **the state register is not touched by this assessment**.
- **No concern is closed, merged or reassigned by this package** (Commission §6; FCQR-AC-09/10 discipline).

### 2.2 FCQR / `.fugue/future/` reconciliation
- The WS-3 FCQR currency act recorded all seven missing dedicated entries (7/7, FCQR-AC-01..12 PASS). That act's deliverables (`WS3-FCQR-CURRENCY-AND-PRESERVATION-01/`, 7 files) are W-B — evidence of the recording, not the concern records themselves.
- The ECOS-J documentation concern commission (`ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/`, 12 files) is **W-D**: its deliverables preserve the essential developer-documentation concern whose implementation destination remains ECOS-J. **No ECOS-J commissioning is authorised** and none is proposed.
- RC-WS3D-1 (Runtime Resilience, ADR-0162 basis): preserved OPEN, destination unchanged. This assessment creates **no** new concern record and modifies no existing one.

### 2.3 Cross-check against Commission §7 obligations

| Requirement | Result |
|---|---|
| Existing identifiers preserved | YES — no identifier touched |
| Duplicate/conflicting destinations identified | NONE found between MVP register, FCQR records and future/ holdings |
| ECOS-J documentation ownership preserved | YES — concern remains OPEN, ECOS-J destination |
| Runtime Resilience ownership preserved | YES — RC-WS3D-1 OPEN, separate tranche destination |
| Historical GOV/DX/RC lineages preserved | YES — no lineage modified |
| Currency corrections recommended | NONE — records verified current as of 2026-12-15 |

## 3. Conclusions

- FC-1: `adr-candidates/` and the two CAND-0162 evidence directories are **FOLLOW SPECIALISED LIFECYCLE / PRESERVE IN HISTORY** items; the ADR surface itself stays where CM rules put it.
- FC-2: All future-concern records are current; no concern lifecycle was entered by this assessment beyond read-only verification.
- FC-3: Any future relocation of ADR- or concern-cited evidence must pass through the same PWA-6 after-act mechanism with explicit ADR/FCQR reference mapping.
# WR-D7 — Cross-Programme Placement Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§8)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Mandatory restrictions applied (§8):** no closed programme reopened; no uncommissioned tranche treated as active merely because its artefacts exist; every proposed destination supported by an existing authoritative ownership record.

## 1. Placement assessment by cross-programme population

| Population | Files | Owner of record | Proposed destination (existing Fugue location) | Authority requirement | Risk |
|---|---|---|---|---|---|
| `REGISTRY-ARCHITECTURE/` | 50 | REGISTRY-ARCHITECTURE (**FORMALLY CLOSED 2026-11-26**) | Its programme-history records under `.fugue/history/REGISTRY-ARCHITECTURE/` — via the closed programme's own governance | **Owner-governance act** (D-ACT-2); the 195 citations must be reference-mapped | Incorrect treatment could either reopen closed-programme questions or orphan its working corpus |
| `adr-extraction/` | 11 | ECOS (ECOS-F:01..09 material) | ECOS-F programme history (Tranche-1..9 records) | Transfer act with ECOS owner approval (D-ACT-2) | Low — historical material, 30 citations |
| `tranche-candidates/ECOS-F-15/` | — | ECOS (F:15 CLOSED 2026-12-07) | ECOS-F Tranche-15 records | Transfer act (D-ACT-2) | Low |
| `tranche-candidates/ECOS-F-16/` | — | ECOS (F:16 CLOSED 2026-12-10) | ECOS-F Tranche-16 records | Transfer act (D-ACT-2) | Low |
| `tranche-candidates/ECOS-F-17/` | 2 | **ECOS — ECOS-F:17 ACTIVE (opened 2026-12-10)** | **RETAIN IN WORK** — active working material of the live tranche; final disposition belongs to ECOS owner governance | None proposed by this assessment | High if mishandled — do not retire or transfer while F:17 is live |
| `tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` | 1 | DEMO-ALIGNMENT (candidate; tranche not observed opened) | RETAIN pending owner confirmation | Hold for clarification (D-ACT-2 rider) | Low |
| `semantic-matrix-capture.txt` | 1 | ECOS (ECOS-F:5:1 invariant corpus, rev 11) | ECOS-F Tranche-5 reproducibility records — preserve with digest | Transfer act (D-ACT-2) | Medium — corpus cited as reproducibility evidence |
| `tmp-wsb5-preserve/` | 1 | ECOS (ECOS-F:13, WS-B-5 PRESERVED 2026-12-04) | Retire candidate — see WR-D9 | Retirement act (D-ACT-3) | Low — single citation, superseded helper |

## 2. MVP-owned populations — placement within CHORAIS-MVP-ER

All 34 MVP commission directories belong to CHORAIS-MVP-ER-01 (WR-D3 §2). Their proposed destination — **for the Authority to decide**, not this assessment to execute — is the programme-history preservation mechanism used for accepted commissions. The placement matrix is consolidated in WR-D10.

## 3. §8 restriction verification

| Restriction | Verification |
|---|---|
| No closed programme reopened | REGISTRY-ARCHITECTURE remains CLOSED; proposals route through its records, not its "activity" |
| No uncommissioned tranche treated as active | DEMO-AL-MINI-1 remains a **candidate** (W-I pending owner confirmation); ECOS-F-17 treated as active **because the ECOS state domain records it as active**, not because its files exist |
| No programme-closure bypass via working directory | No proposal moves anything *into* any programme's working state; every proposed destination is an existing history/state location |
| Destination supported by ownership record | Every row's owner verified against `.fugue/state/` domains and `.fugue/programmes/INDEX.md` |

## 4. Conclusions

- XP-1: All cross-programme populations route through a **single consolidated transfer act** (D-ACT-2) with owner approval per programme — not dozens of separate proposals (per the Authority's stated preference).
- XP-2: `tranche-candidates/ECOS-F-17/` is the one population this assessment explicitly **holds out of scope for any action** — it is live ECOS working material.
- XP-3: REGISTRY-ARCHITECTURE transfer is the highest-citation (195×) move in the estate and therefore requires the fullest reference-mapping treatment of any population (WR-D8 §3).
{
 "AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01": {
  "citing_records": 3,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/assessment/ASSESSMENT-PACKAGE.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-charter.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01": {
  "citing_records": 5,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md",
   "docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01": {
  "citing_records": 8,
  "cited_files_sample": [
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01\u2014ADDENDUM-ADR-0162-GOVERNANCE-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-FINAL-ACCEPTANCE-DISPOSITION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01": {
  "citing_records": 3,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01": {
  "citing_records": 8,
  "cited_files_sample": [
   ".fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01-ADDENDUM-DOC-MATRIX-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01": {
  "citing_records": 1,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01": {
  "citing_records": 6,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01": {
  "citing_records": 1,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01": {
  "citing_records": 6,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-charter.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01.md",
   ".fugue/programmes/INDEX.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01": {
  "citing_records": 9,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-ACCEPTANCE-DISPOSITION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01": {
  "citing_records": 2,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01.md",
   ".fugue/programmes/INDEX.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01": {
  "citing_records": 6,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-IMPLEMENTATION-ISSUE-DISPOSITION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md",
   "docs/examples-matrix.md",
   "docs/tutorials-matrix.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01": {
  "citing_records": 7,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01": {
  "citing_records": 7,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md",
   "docs/examples-matrix.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01": {
  "citing_records": 5,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md",
   "docs/examples-matrix.md",
   "docs/tutorials-matrix.md",
   "docs/walkthrough-matrix.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01": {
  "citing_records": 1,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01": {
  "citing_records": 3,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-CONFIRMATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01": {
  "citing_records": 7,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md",
   "docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01": {
  "citing_records": 9,
  "cited_files_sample": [
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01": {
  "citing_records": 5,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md",
   "docs/examples-matrix.md",
   "docs/tutorials-matrix.md",
   "docs/walkthrough-matrix.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01": {
  "citing_records": 7,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01": {
  "citing_records": 6,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01": {
  "citing_records": 2,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01": {
  "citing_records": 3,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01.md",
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01": {
  "citing_records": 2,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01.md",
   ".fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01": {
  "citing_records": 6,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01": {
  "citing_records": 2,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01": {
  "citing_records": 3,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-charter.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01.md"
  ]
 },
 "AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01": {
  "citing_records": 4,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/audit/AUDIT-PACKAGE.md",
   ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-charter.md",
   ".fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01.md"
  ]
 },
 "REGISTRY-ARCHITECTURE": {
  "citing_records": 195,
  "cited_files_sample": [
   ".fugue/future/fcqr/FCQR-CURRENT-STATE-AUTHORITY-RECEIPT.md",
   ".fugue/future/fcqr/FCQR-REFRESH-01-REVIEW.md",
   ".fugue/future/fcqr/INDEX.md",
   ".fugue/future/future-concern-register.md",
   ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/assessment/ASSESSMENT-PACKAGE.md"
  ]
 },
 "WS3-COMMISSIONING-INPUTS": {
  "citing_records": 1,
  "cited_files_sample": [
   ".fugue/state/CHORAIS-MVP-ER/active-tranche.md"
  ]
 },
 "adr-candidates": {
  "citing_records": 103,
  "cited_files_sample": [
   ".fugue/future/future-concern-register.md",
   ".fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md",
   ".fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/state/active-tranche.md",
   ".fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/state/initial-decor.md",
   ".fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/state/startup-report.md"
  ]
 },
 "adr-extraction": {
  "citing_records": 30,
  "cited_files_sample": [
   ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-TRANCHE-A-charter.md",
   ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-A/DECOR.md",
   "docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md",
   "docs/adr/ADR-0116-knowledge-assertion-model.md",
   "docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md"
  ]
 },
 "tmp-wsb5-preserve": {
  "citing_records": 1,
  "cited_files_sample": [
   ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-15-Understanding-Realisation/session-log.md"
  ]
 },
 "tranche-candidates": {
  "citing_records": 95,
  "cited_files_sample": [
   ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/audit/AUDIT-PACKAGE.md",
   ".fugue/history/ECOS-ecosystem-expansion/AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md",
   ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-02.md",
   ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03.md",
   ".fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-B-2-PRESERVATION-RECEIPT-01.md"
  ]
 }
}# WR-D8 — Reference Integrity and Migration Impact Report

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§12)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Data:** `WR-D8-reference-counts-01.json` (mechanical citation counts per top-level directory across `.fugue/history/`, `.fugue/state/`, `.fugue/future/`, `.fugue/programmes/`, `docs/`).

## 1. Measured citation counts

| Top-level entry | Citations | Interpretation |
|---|---|---|
| `REGISTRY-ARCHITECTURE/` | 195 | Highest-density population; deeply woven into authoritative records |
| `adr-candidates/` | 103 | ADR lifecycle citations (candidates, promotion records, dispositions) |
| `tranche-candidates/` | 95 | ECOS-F candidate/tranche references |
| `adr-extraction/` | 30 | ECOS-F extraction citations |
| MVP commission dirs (each) | 1–9 | Every MVP population is cited at least once |
| `WS3-COMMISSIONING-INPUTS/` | 1 | Consumed inputs; single citation |
| `tmp-wsb5-preserve/` | 1 | Single legacy citation |
| `semantic-matrix-capture.txt` | (ECOS-cited) | Reproducibility corpus citation |
| `README.md`, `.DS_Store` | — | Governance surface / artefact |

**Finding R-1 (matches WR-D1 F4):** No population is unreferenced. Every relocation therefore invalidates at least one citation unless mapping is provided.

## 2. Reference classes observed

| Class | Examples | Breakage mode |
|---|---|---|
| Relative-path references from history/state records | `../work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-*/…` | Move changes resolution path silently |
| Programme-history links | closure dispositions citing evidence corpora | Evidence chains become unverifiable |
| ADR references | candidate history, promotion evidence | CM-lifecycle traceability broken |
| FCQR references | concern records citing commission deliverables | Closure criteria lose their evidence |
| Digest references | WR-D2 directory digests; XM8 manifest digests | Digest re-verification becomes impossible at old paths |
| Test/script dependencies | parser baselines, fixture scripts in evidence dirs | Reproduction of accepted results fails |

## 3. Mandatory reference-migration plan (for any future move)

Any relocation act SHALL include, per affected population:

1. **Frozen inventory citation** — cite WR-D2 manifest digest for the population as the preservation baseline.
2. **Reference inventory** — enumerate every citing record (mechanically derivable from the WR-D8 JSON).
3. **Redirect mapping** — an additive, attributable mapping file (old path → new path) placed at an authorised location; historical documents are **not rewritten** (Commission §12).
4. **Digest re-verification** — post-move recompute of population digests proving content immutability (WR-18 repeatability).
5. **Spot verification** — a sample of citations re-resolved through the mapping.

Historical documents SHALL NOT be edited merely to repair paths; the mapping mechanism is the authorised repair.

## 4. Inventory-baseline staleness observation

`.fugue/work.txt` (the Commission §4 inventory baseline, repo-level, **outside** `.fugue/work/`) records "97 directories, 951 files"; observed 2026-12-15: 43 top-level entries / 954 files + `__pycache__` (2 bytecode files). Drift is fully explained by post-snapshot commission directories (WS3-XM8-REFREEZE, WS3-FCQR, WS3-CLOSURE-DISPOSITION, this commission's dir). Recorded as observation F6/WR-D1 — **not modified by this assessment** and not treated as a conflict.

## 5. Conclusions

- RI-1: No move can be executed safely without the §3 mapping discipline; this is why every action in WR-D11 is **after-act** with mapping as a precondition.
- RI-2: REGISTRY-ARCHITECTURE (195×) and adr-candidates (103×) are the two populations where relocation risk is highest; the former routes through D-ACT-2, the latter is proposed **RETAIN IN WORK** with no move at all.
- RI-3: Reference integrity is currently intact — nothing has moved, nothing is broken (WR-14 verified).
# WR-D9 — Reproducibility and Retirement Candidate Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§10)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Mandatory condition applied (§10):** no artefact retired merely because it appears temporary. Each candidate below was checked against accepted evidence, open future concerns, regression baselines, ADRs, preservation obligations and historical Authority records.

## 1. RETAIN — reproducibility material (non-negotiable)

| Artefact | Dependency established | Retention basis |
|---|---|---|
| `WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json` | Cited by the re-freeze act's §6 execution-authority conditions | Recoverable pre-edit manifest copy — the rollback anchor of the XM8 preservation act |
| `WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` digest matrices | XM8-D1..D8 authoritative evidence | Digest reconciliation chain |
| `RC-WS4-6-.../baseline/` full source-tree snapshot | WS-4 regression baseline | Reproducing accepted WS-4 results |
| Parser baselines / fixture corpora in fixture-corpus dirs | Chord sanity (141/141) evidence | Regression baselines |
| Sanity logs, probe outputs in WS3-D realisation dirs | System Probe execution evidence | Evidence reproduction |
| `semantic-matrix-capture.txt` | ECOS-F:5:1 invariant corpus (rev 11) | Reproducibility corpus cited by ECOS records |
| `adr-candidates/` scripts and evidence | CM lifecycle | Specialised lifecycle |
| `tranche-candidates/ECOS-F-17/` scripts (map-fix-452.py, registry-refresh-452.py) | **ACTIVE ECOS-F:17** working material | No retirement while the tranche is live |
| `README.md` (work surface governance) | AS-T2-D1 / PWA rules | Governance source |
| `.fugue/work.txt` (repo-level) | Commission §4 inventory baseline | Historical snapshot; untouched |

## 2. Retirement candidates — individually justified

| Candidate | Check against §10 obligations | Justification | Risk if retired | Required act |
|---|---|---|---|---|
| `WS3-D-MEMORY-.../probes/__pycache__/` (2 bytecode files, excluded from WR-D2 per-file population) | Not cited by any accepted evidence, concern, baseline, ADR or record | Regenerable CPython bytecode caches; excluded from the inventory by generation rule | None — regenerated on next interpreter run | Retirement act (D-ACT-3); even this requires explicit Authority permission per PWA-6 |
| `.DS_Store` (work root, 49,156 bytes) | Not cited anywhere | macOS Finder artefact; no governance or evidence content | None | Retirement act (D-ACT-3) |
| `tmp-wsb5-preserve/propagate.py` (1 citation) | Single citation located and reviewed; WS-B-5 PRESERVED 2026-12-04 with its own preservation package | Helper superseded by the executed WS-B-5 preservation package | Low — the preserved package is the authoritative record | Retirement act (D-ACT-3), routed with ECOS owner notification |
| `REGISTRY-ARCHITECTURE/RA-TAX-2-COMMISSION-01.draft.md` | Draft superseded by programme's formal closure | Superseded draft (W-G); sibling 49 files remain preserve-class | Low — closure record supersedes it | Not proposed for deletion — proposed for **archive with mapping** under D-ACT-2; deletion would require a separate determination |

## 3. §10 checklist verification per candidate

| Candidate | Accepted-evidence dependency | Open-concern dependency | Regression baseline | ADR dependency | Preservation obligation | Historical record |
|---|---|---|---|---|---|---|
| `__pycache__/` ×2 | none | none | none | none | none | none |
| `.DS_Store` | none | none | none | none | none | none |
| `tmp-wsb5-preserve/` | superseded | none | none | none | superseded by executed package | single legacy citation documented |
| RA-TAX-2 draft | superseded | none | none | none | closure record authoritative | draft retained via archive-mapping proposal |

## 4. Reconstructible-output screening

Other generated-looking material (probe outputs, sanity logs, capture files) was screened and **retained**: each is cited by an accepted-evidence chain or constitutes the only recorded capture of an execution (e.g. semantic-matrix-capture.txt rev 11). None qualifies as "duplicate generated files" or "unreferenced cache artefacts".

## 5. Conclusions

- RR-1: Exactly **three** retirement candidates exist, each individually justified; none may be retired without the explicit retirement act (D-ACT-3).
- RR-2: The estate's reproducibility spine (XM8 pre-edit copy, baselines, fixture corpora, invariant corpus) is fully identified and will be explicitly protected in any archival act.
- RR-3: Total retirement opportunity is ~62 KB of the 14,484,273-byte estate — this assessment is about governance clarity, not space recovery.
