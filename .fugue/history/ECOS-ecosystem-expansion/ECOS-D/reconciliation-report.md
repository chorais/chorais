# ECOS-D — Tranche Reconciliation Report

```text
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
DECOR anchor:   DECOR-ECOS.4 (ECOS-D Tranche Activation) — ACTIVE
Date:           2026-10-22
Skill:          fugue-reconcile v1.0 (real run — not Rehearsal Mode), bound by
                fugue-governance v1.5
Commissioning:  Authority directive 2026-10-22 (verbatim, session-log §7):
                "Proceed to tranche synthesis, recommendations, and final
                disposition work."
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Report location: .fugue/history/ECOS-ecosystem-expansion/ECOS-D/reconciliation-report.md
                (tranche records location per opening interview Q10; verified
                non-existent before creation — never overwritten)
Status:         RECONCILIATION COMPLETE — closure/ratification remain separate,
                unexercised tech-lead authority decisions (fundamental rule 4)
```

---

## 1. Reconciliation Readiness Summary

Readiness verified before any disposition was taken (Phase 1):

| Check | Result | Evidence |
|---|---|---|
| Fugue initialised; startup state present and recent | PASS | `.fugue/fugue-config.yaml` (initialised: true); `.fugue/state/startup-report.md` (2026-10-21, ECOS-D opening session) |
| Active tranche marker exists, `Status: ACTIVE`, names ECOS-D | PASS | `.fugue/state/active-tranche.md` §Status/§Tranche |
| Session log and DECOR present in programme records | PASS | `session-log.md` (§1–§7 read in full); `DECOR.md` (read in full, L1–218) |
| All charter work units discoverable and terminal | PASS | Seven units ECOS-D:1…:7, all `Status: COMPLETE` (unit records §0 headers; session-log §6 table) |
| All referenced work-unit records exist | PASS | Seven records in this directory (listed §Evidence Sources) |
| Required evidence artefacts exist | PASS | 13 `.{log,xml}` pairs under `tests/results/ECOS/ECOS-D/` (directory verified 2026-10-22) |
| Working-state mirrors agree with promoted records | PASS | `.fugue/state/tranche-decor.md` §Exit Expectations verified verbatim against `DECOR.md` §Exit Expectations |
| `reconciliation-report.md` does not already exist | PASS | Tranche-directory listing 2026-10-22 — absent |
| Unresolved tranche contradictions | NONE | Contradiction sweep performed (§12 note): the dated suite postures (9575P §6-close → 9585P post-:5; XM8 77F/28P combined at :6 close → 78F post-:5) are recorded dated supersessions, not conflicts |

Readiness verifies the tranche may be reconciled; it does not perform reconciliation.

## 2. Charter Assessment — what did the tranche intend to achieve?

Consumed charter of record: `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md`, **APPROVED WITH AMENDMENTS** under AD-ECOS-D-CHARTER-01 (2026-10-21; Amendments A-1…A-3 incorporated) — TIER-1 provenance (DECOR §Charter Evaluation Event, L12–19).

The tranche intended to (charter §3–§4, §6; `TRANCHE_OPEN_SUMMARY.md` §Purpose; `DECOR.md` §Mandate and Scope L115–118):

1. **Close the capability gap between classified plugin-ecosystem knowledge and formalised plugin architecture** — formalise and validate plugin architecture for the ECOS ecosystem against the ratified ECOS-C baseline (ADR-0095–0100 + DESIGN-01–05), such that downstream tranches (ECOS-E…I) and plugin authors consume recorded artefacts rather than reconstructing plugin intent from code and history (charter §11 Strategic Success; `DECOR.md` §Exit Expectations L212).
2. **Consume the ratified baseline, never re-litigate it** (charter §7; Activation Grant BOUNDARIES).
3. **Determine on evidence whether foundational plugin-substrate implementation is required to validate the architecture** — architecture-led (D-R2), with implementation subordinate and provider delivery outside the primary mission (D-R2 + Authority Clarification; Activation Grant MANDATE).
4. **Execute the adopted §A1 debt item** — CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (D-R3), under the certified-surface authority gate and the deterministic-path byte-identity precedent.
5. **Handle the XM8 S7 stale pin** (handling only; freeze discipline unchanged; programme-close owns reconciliation).
6. **Realise the re-scoped C-2 provenance remainder as substrate architecture** (D-R4).
7. **Respect the 1st-Pass boundary** — ECOS-I holds the 2nd Pass (charter §13 Scope risk; `TRANCHE_OPEN_SUMMARY.md` §Out of Scope).

Charter obligations mapped to commissioning: the seven candidate scope items (charter §6) were commissioned through DECOR-ECOS.4 as the work-unit frame ECOS-D:1…:7, **accepted unamended by the ECOS-D Activation Grant** (`DECOR.md` §Activation Record L45); no candidate item was auto-commissioned by opening (D-R1).

## 3. DECOR Intent Assessment — which motivating concerns were resolved?

Phase 3A: per DECOR item — motivating concern, intended outcome, linked units/evidence, concern status. **Work Performed ≠ Concern Resolved** is assessed explicitly per row.

| DECOR concern | Intended outcome | Linked work / evidence | Concern status |
|---|---|---|---|
| O4 posture — one ratified plugin architecture (1st Pass) | Recorded formalisation posture aligned to the ECOS-C baseline | :1 contract model (ASSESSED); :2 dependency semantics; :3 advertisement census; :4 intake architecture; :7 provenance boundary — all recorded with real-wired validation | **Partially satisfied** — the formalisation estate is recorded and ASSESSED; ADR ratification (the "ratified" clause) remains an authority act (interview Q11) |
| O7 / AC2 — entry debt consumed; every §A row explicitly dispositioned | §A1 dispositioned, never silently carried; execution outcome recorded | D-R3 ADOPT (opening) + ECOS-D:5 executed under AD-ECOS-D-5-CS-01 + accepted 2026-10-22 (session-log §7); register §A1 row updated at this reconciliation (§10) | **Satisfied** |
| §A1 capability gap — "installed deterministic reachability evidenced" but no operator-invocable provider execution | Operator-facing installed-CLI provider invocation wired | :5 §12 implementation + real-wired validation (10P; zero provider-path mocks) + byte-identity verification | **Satisfied** (execution accepted; operational capability assessment recommended — §Capability Assessment Determination) |
| C-2 concern (K.5-Q3) — envelope exits receive provenance tags without stripping | Substrate concern: boundary architecture, ownership, integration, provenance-boundary definition | :7 §5 P-1–P-3 recorded; real-wired characterisation (27P incl. K.5 suite) | **Partially satisfied** — the architecture is recorded and the gap executably characterised; the P-4 unification is specified, not performed (deferred by authority — §Routing row 5) |
| U-C1-2 — installed plugin-category population | Census as contract input | :1 §4.7 + §7 (real-wired); recommendation recorded, not enacted | **Satisfied at workspace scope**; ecosystem scope recorded UNKNOWN → routed (§Routing row 1) |
| U-C3-2 — chord dependency-grammar survey | Grammar census toward dependency semantics | :2 §4.2 — answered YES (typed identity-referencing grammar exists); DE-1…DE-5 recorded | **Satisfied by census**; closure recommendation awaits authority (§Routing row 3) |
| U-C2-3 — capability-advertisement consumer/producer set | Enumeration as contract input | :3 §4.1–§4.4 — fully enumerated; two residuals recorded UNKNOWN | **Satisfied** (enumeration complete); closure recommendation + UNKNOWN bounds await authority (§Routing row 2) |
| U-C4-2 — fallback-only registry population | Census + intake architecture | :4 §4.3–§4.4 + §7 (real-wired); FB-1…FB-5 recorded | **Satisfied by census**; closure recommendation awaits authority (§Routing row 4) |
| XM8 S7 stale pin (§E1) — stale fabricated-surface assertion | Three-part amendment per WU-3E §4.8; discipline unchanged | :6 §5 applied; before/after evidenced (1F/24P → 25P/0F; combined 78F/27P → 77F/28P) | **Resolved** (pin corrected; XM8 freeze discipline untouched; register §E1 row note remains a recorded reconciliation-time action — §Routing row 9) |
| AC4 — no new first-class registry systems where consolidation suffices | Formalisation consumes existing surfaces | :1 §9 (registration is registry-side, ADR-0097 F9); :4 §5 P-1; :7 §5 P-2 (no new owner) | **Maintained** |
| AC3 — governance integrated end-to-end | Pauses in force; certified-surface work carries its own authority event; xm8 breaks loud | A1 (no pauses lifted); AD-ECOS-D-5-CS-01 recorded before :5 implementation; XM8 +1 drift surfaced loudly (:5 §12.5) and routed to programme-close | **Maintained** |
| AC7 — honest boundaries on the truth scale | No capability claim promoted; ASSESSED-not-ratified posture held | Every unit record footer; §5 models ASSESSED throughout | **Maintained** |
| P-S4–P-S8 disciplines (D-R5); DP-7 boundary (D-R6) | Standing rules in force | Honoured per unit-record constraint blocks; DP-7-labelled decisions recorded (:5 §12.3) | **Maintained** |

## 4. Work Unit Reconciliation Summary — did completed units achieve their stated outcomes?

Phase 2A per-unit review (charter linkage, DECOR linkage, expected vs delivered outputs, evidence sufficiency, open decisions). Dispositions in §6.

| Unit | Stated outcome (DECOR-ECOS.4 frame) | Charter/DECOR alignment | Evidence sufficiency | Open decisions |
|---|---|---|---|---|
| ECOS-D:1 Plugin contract & registration-surface formalisation | Ratified-or-assessed model of what a plugin is/may inject/crosses + registration surfaces; U-C1-2 census | Aligned — charter §6 items 1–2, §10 R-1; DECOR frame row :1 | §4 census with locators; §5 model ASSESSED; §7 real-wired 4P (first execution against a genuinely installed distribution); results artefact present | U-C1-2 recommendation (authority); PG-1…PG-10 → plugin-architecture ADR; ADR promotion (authority) |
| ECOS-D:2 Dependency-expression semantics (1st Pass) | TR-9 consumed; U-C3-2 census; three-channel semantics; **no query language or resolver** | Aligned — charter §6 item 3, §10 R-2; hard boundary honoured | §4.2 census (grammar/AST/IR/builder/emitter); 82P validation across four suites; results artefact present | U-C3-2 recommendation (authority); DE-1…DE-5 → ADR |
| ECOS-D:3 Capability advertisement & consumer census | `required_tool_capabilities` producer/consumer set as contract input | Aligned — charter §6 item 4, §10 R-3 | §4.1–§4.6 full enumeration; 9P validation; results artefact present | U-C2-3 recommendation + CA-2's two UNKNOWN bounds (authority); CA-1…CA-6 → ADR |
| ECOS-D:4 Plugin-injected registry intake & fallback census | `extra_registries` + `get_entry` fallback population; H1 intake path | Aligned — charter §6 item 5, §10 R-4; DESIGN-05 row 1 | §4 census; §7 real-wired (shared artefact with :1); FB-1…FB-5 recorded | U-C4-2 recommendation (authority); FB register → ADR; intake decision P-4(a)/(b) named for the ADR |
| ECOS-D:5 §A1 execution — CLI Mode B transport wiring | Transport wiring + operator-facing installed-CLI provider invocation, under the certified-surface gate, byte-identity, real-wired discipline | Aligned — charter §6 item 6; D-R3 ADOPT; AD-ECOS-D-5-CS-01 authorisations 1–5 all evidenced | §12 implementation; §12.4 validation matrix (real-wired 10P; regression chain 118P/2S; unitsuite 9585P/1S/0F; byte-identity); results artefacts ×3 | XM8 +1 drift → programme-close (§Routing row 6); G-2 register action performed at this reconciliation (§10) |
| ECOS-D:6 XM8 S7 stale-pin handling | Three-part WU-3E §4.8 amendment; handling only; no refreeze | Aligned — charter §6 item 7, §12 row 7; WU-3E §4.8 option (a) | §4 before/after (S7 1F/24P → 25P/0F; combined 78F/27P → 77F/28P); §5 amendment applied; pin-safety verified | §E1 register-row disposition note (programme-record governance — §Routing row 9) |
| ECOS-D:7 C-2 substrate integration & provenance-boundary architecture | Boundary architecture, ownership, substrate integration, provenance-boundary definition; **not** feature/provider/cloud work | Aligned — D-R4 RE-SCOPE; charter §12 row 1 | §4 census; §5 architecture ASSESSED; §7 real-wired characterisation 27P (incl. K.5 25P) | P-4 unification — deferred by authority (timing decision, non-blocking; §Routing row 5) |

All seven units are terminal `Status: COMPLETE`; every unit's validation evidence is present under `tests/results/ECOS/ECOS-D/`; every open decision is routed (§7) or recorded as awaiting authority (§Open Decisions). No work-unit-level open decision remains with the executor.

## 5. Declared-Work Inventory

Built from the DECOR (authoritative), the session log, the charter of record, and the open summary — evidence-priority order. Every row cites `path + locator`.

| # | Declared item | Source (path + locator) |
|---|---|---|
| W-1…W-7 | Work units ECOS-D:1…:7 | `DECOR.md` §Commissioned work-unit frame (L123–131); `session-log.md` §6 (rows + postscripts); unit records ×7 (this directory) |
| G-1…G-7 | Governance rulings D-R1…D-R6 + the D-R2 Authority Clarification | `DECOR.md` §Governance Rulings (L51–69); `session-log.md` §2; `.fugue/state/active-tranche.md` §Governance rulings |
| R-1…R-7 | Routed DECOR items (§A1→:5; C-2→:7; P-S4–P-S8; DP-7; XM8 S7→:6; U-C1-2/U-C2-3/U-C3-2/U-C4-2→:1/:3/:2/:4; ratified-baseline consumption) | `DECOR.md` §Routed DECOR Items (L162–172) |
| O-1…O-11 | Inherited-obligation dispositions (§A1; §A2/DP-7; §A3/P-S; §A4; §A5; XM8 S7; C-2; P-5/P-8; P-6; `inheritance_sanity.py`; `_diag_golden.py`) | `DECOR.md` §Programme Alignment, inherited obligations paragraph (L149) |
| D-1…D-8 | Declared deliverables (contract model; dependency-semantics record; capability census record; intake census record; §A1 execution outcome; S7 handling record; provenance-boundary record; ADRs/design/architecture artefacts where approved) | `TRANCHE_OPEN_SUMMARY.md` §Expected Deliverables (L39–48) |
| E-1…E-3 | Exit expectations (Strategic Success; Capability Success; Governance) | `DECOR.md` §Exit Expectations (L208–214); charter §11 |
| RC-1 | This reconciliation work unit (tranche-level) | Authority directive 2026-10-22 (`session-log.md` §7); deliverables → this report + `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` |

## 6. Disposition Table

Five-state reconcile taxonomy (Phase 3). Every disposition cites recorded evidence (`path + locator`); absence of evidence is never treated as acceptance (`fugue-reconcile` anti-hallucination additions). Recorded acceptance rulings exist for **ECOS-D:5 only** (verbatim, 2026-10-22, `session-log.md` §7); no unit-level acceptance rulings were recorded for ECOS-D:1–:4/:6/:7, whose outputs are complete and whose evidenced remainders (gap registers, U-C recommendations, deferred successor acts, and closure-review acceptance per `DECOR.md` §Exit Expectations "each commissioned unit closes with a recorded, accepted artefact") are routed in §7 — the ECOS-C precedent (`ECOS-C/reconciliation-report.md` §6.1, §21) recorded work-unit acceptance via verbatim reconciliation grants; none were issued for these six units, and none is invented here.

### 6.1 Work units (7 declared; 7 dispositioned)

| Item | State | Evidence (path + locator) |
|---|---|---|
| ECOS-D:1 | **PARTIAL-RECORDED** | Outputs complete: `ECOS-D-1-…FORMALISATION.md` §4–§7 (census + ASSESSED model + real-wired 4P); `ECOS-D-1-4-real-wired-plugin-substrate-testrun.{log,xml}`; `session-log.md` §6. Remainder evidenced: §8 U-C1-2 recommendation (authority disposition owed; ecosystem scope UNKNOWN); §6 PG-1…PG-10 → plugin-architecture ADR; artefact acceptance at closure review (`DECOR.md` §Exit Expectations L213) |
| ECOS-D:2 | **PARTIAL-RECORDED** | Outputs complete: `ECOS-D-2-…SEMANTICS.md` §4–§7 (U-C3-2 answered YES; 82P); `ECOS-D-2-dependency-semantics-validation.{log,xml}`. Remainder evidenced: §8 U-C3-2 recommendation (authority); §6 DE-1…DE-5 → ADR; acceptance at closure review |
| ECOS-D:3 | **PARTIAL-RECORDED** | Outputs complete: `ECOS-D-3-…CENSUS.md` §4–§7 (enumeration complete; 9P); `ECOS-D-3-capability-advertisement-validation.{log,xml}`. Remainder evidenced: §8 U-C2-3 recommendation + §4.4/§8 CA-2's two recorded UNKNOWNs; §6 CA-1…CA-6 → ADR; acceptance at closure review |
| ECOS-D:4 | **PARTIAL-RECORDED** | Outputs complete: `ECOS-D-4-…CENSUS.md` §4–§7 (U-C4-2 answered; real-wired); shared results artefact. Remainder evidenced: §8 U-C4-2 recommendation (authority); §6 FB-1…FB-5 → ADR; §5 P-4 intake decision named for the ADR; acceptance at closure review |
| ECOS-D:5 | **RECORDED** | Acceptance ruling verbatim (figurativelycthulhu, Tech Lead, 2026-10-22): "ECOS-D:5 — Accepted. Implementation and validation objectives satisfied." (`session-log.md` §7); implementation outcome `ECOS-D-5-…WIRING.md` §12; validation §12.4 (real-wired 10P; byte-identity; regression chain 118P/2S; unitsuite 9585P/1S/0F); `ECOS-D-5-provider-transport-real-wired.{log,xml}`, `ECOS-D-5-regression-chain.{log,xml}`, `ECOS-D-5-unitsuite-after.{log,xml}`; certified-surface gate satisfied by AD-ECOS-D-5-CS-01. Recorded consequences routed, not outstanding work: XM8 +1 drift → programme-close (§12.5; §Routing row 6); G-2 register action performed at this reconciliation (§10) |
| ECOS-D:6 | **PARTIAL-RECORDED** | Outputs complete: `ECOS-D-6-…HANDLING.md` §4–§5 (amendment applied; before/after evidenced); `ECOS-D-6-*.{log,xml}` ×4 pairs. Remainder evidenced: §6 — "the programme debt register §E row E1 … row's disposition to RESOLVED occurs through normal programme-record governance at reconciliation" (proposed in this report, not performed — §Routing row 9); acceptance at closure review |
| ECOS-D:7 | **PARTIAL-RECORDED** | Outputs complete: `ECOS-D-7-…ARCHITECTURE.md` §4–§7 (architecture ASSESSED; characterisation 27P incl. K.5 25P); `ECOS-D-7-provenance-boundary-characterisation.{log,xml}`. Remainder evidenced: §5 P-4/§8 — the P-4 unification is specified and **deferred by recorded authority** ("P-4 timing remains an Authority decision and is not a blocker to advancement of the tranche", 2026-10-22, `session-log.md` §7); PB-1…PB-3 → ADR; acceptance at closure review |

### 6.2 Routed DECOR items (7 declared; 7 dispositioned)

| DECOR row (L162–172) | Item | State | Evidence |
|---|---|---|---|
| Row 1 | §A1 → ECOS-D:5 (Adopted, D-R3) | **RECORDED** | D-R3 (`DECOR.md` L55); :5 §12 executed + accepted 2026-10-22 (`session-log.md` §7); register §A1 row updated (§10) |
| Row 2 | C-2 remainder → ECOS-D:7 (Re-scoped, D-R4) | **RECORDED** | D-R4 (`DECOR.md` L56); :7 §5/§7 executed as the re-scoped substrate concern; the deferred P-4 successor act is routed separately (§Routing row 5) — the routing item itself (re-scope + substrate architecture) is fully recorded |
| Row 3 | P-S4–P-S8 → standing tranche rules (Re-adopted, D-R5) | **RECORDED** | D-R5 (`DECOR.md` L57); honoured per unit-record constraint blocks (all seven records §Constraints honored) |
| Row 4 | DP-7 → standing boundary (Re-affirmed unchanged, D-R6) | **RECORDED** | D-R6 (`DECOR.md` L58); held throughout — DP-7-labelled decisions recorded (:5 §12.3); no unknown closed unilaterally (session-log §6 postscript) |
| Row 5 | XM8 S7 → ECOS-D:6 (in charter mandate) | **RECORDED** | :6 §5 applied + evidenced; discipline unchanged; combined baseline delta exact (78F/27P → 77F/28P) |
| Row 6 | U-C1-2/U-C2-3/U-C3-2/U-C4-2 → :1/:3/:2/:4 (charter candidates) | **RECORDED** | All four censuses executed with evidence; recommendations recorded, not enacted (per-unit §8) — the routed items (carry-as-candidates → commissioned) are complete; the unknowns' closure awaits authority (§Routing rows 1–4) |
| Row 7 | Ratified baseline ADR-0095–0100 + DESIGN-01–05 consumed as binding | **RECORDED** | Consumed, never re-litigated: unit-record baseline-consumption blocks (:1 §1; :2 §1/§3; :3 §3; :4 §3; :7 §2.5); DECOR §Non-Goals |

### 6.3 Inherited-obligation dispositions (11 declared; 11 dispositioned)

Source: `DECOR.md` §Programme Alignment, inherited-obligations paragraph (L149). Rows overlapping §6.2 are dispositioned against their own declared source and marked.

| Obligation | Recorded disposition (DECOR L149) | State | Evidence |
|---|---|---|---|
| §A1 | → adopted (D-R3) | **RECORDED** | As §6.2 row 1 + register row update (§10) |
| §A2 (DP-7) | → re-affirmed (D-R6) | **RECORDED** | As §6.2 row 4 |
| §A3 (P-S re-adoption) | → re-adopted (D-R5) | **RECORDED** | As §6.2 row 3 |
| §A4 | → already satisfied (RESOLVED at creation) | **RECORDED** | `programme-debt-register.md` §A row A4 |
| §A5 (suite-green concern) | → carried as concern; ownership remains B1/B2 | **DEFERRED** | `programme-debt-register.md` §A row A5; ECOS-D posture: unitsuite green (9585P/1S/0F post-:5); known-red baseline tracked; XM8 residuals programme-close owned (`ECOS-D-5-…WIRING.md` §12.5) |
| XM8 S7 | → in scope as ECOS-D:6 (handling only) | **RECORDED** | As §6.2 row 5 |
| C-2 remainder | → re-scoped into ECOS-D:7 (D-R4) | **RECORDED** | As §6.2 row 2 |
| P-5/P-8 | → out of scope (DX Programme) | **DEFERRED** | `DECOR.md` L149/L154; register destination unchanged; not absorbed (no ECOS-D work performed on them) |
| P-6 | → out of scope (ECOS-E) | **DEFERRED** | `DECOR.md` L149/L154; ECOS-E owns the versioning stubs (`TRANCHE_OPEN_SUMMARY.md` §Follow-On) |
| `inheritance_sanity.py` | → out of scope (standing successor input; RET-1 doctrine) | **DEFERRED** | `DECOR.md` L149/L155; retirement doctrine untouched |
| `_diag_golden.py` | → out of scope (programme-level discretion) | **DEFERRED** | `DECOR.md` L149; no successor routing created |

### 6.4 Governance rulings

D-R1…D-R6 and the D-R2 Authority Clarification: **recorded and binding**; accepted by the ECOS-D Activation Grant ("Authority accepts D-R1 through D-R6. Authority further adopts the D-R2 clarification…", `DECOR.md` §Activation Record), re-confirmed by AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 (§D-R Confirmation), unchanged by this reconciliation. Not counted in the five-state table (ECOS-C report §6.3 pattern).

### 6.5 Totals

**Work units: 1 RECORDED / 6 PARTIAL-RECORDED / 0 UNRECORDED / 0 UNDECLARED / 0 DEFERRED.**
**Routed DECOR rows: 7 RECORDED / 0 DEFERRED.**
**Inherited-obligation dispositions: 7 RECORDED / 4 DEFERRED.**
**Combined: 15 RECORDED / 6 PARTIAL-RECORDED / 0 UNRECORDED / 0 UNDECLARED / 4 DEFERRED — 25 items dispositioned, every row cited.**

The six PARTIAL-RECORDED units are **complete as executed work**; their evidenced remainders are recorded governance/successor components (authority dispositions of recorded recommendations, gap registers awaiting a ratifying ADR, deferred successor acts, and closure-review acceptance) — none is missing execution, and none was upgraded to RECORDED without an acceptance ruling.

## 7. Routing Table

Deferred and open items routed to recorded destinations (Phase 4). Destinations are established by recorded evidence; **0 UNKNOWN destinations**.

| Remainder | Evidence (path + locator) | Destination | Basis |
|---|---|---|---|
| U-C1-2 closure (workspace scope) + ecosystem-scope UNKNOWN carry | `ECOS-D-1-…FORMALISATION.md` §8 (recommendation "recorded, not closed here") | Tech-lead disposition at the ECOS-D closure review; ecosystem scope as a recorded unknown attached to the plugin-architecture ADR | Unit recommendation (DP-7: closure is an authority act); recommendation never enacted by the executor |
| U-C2-3 closure + CA-2 UNKNOWN bounds | `ECOS-D-3-…CENSUS.md` §8, §4.4 | Tech-lead disposition at closure review; CA-2 bounds attached to the plugin-architecture ADR | Unit recommendation; bounds "genuinely unlocated, not unexamined" |
| U-C3-2 closure + DE-1…DE-5 carry | `ECOS-D-2-…SEMANTICS.md` §8, §6 | Tech-lead disposition at closure review; gaps attached to the plugin-architecture ADR | Unit recommendation; census complete within the no-resolver boundary |
| U-C4-2 closure + FB-1…FB-5 carry + intake decision P-4(a)/(b) | `ECOS-D-4-…CENSUS.md` §8, §6, §5 P-4 | Tech-lead disposition at closure review; gaps + the (a)/(b) intake decision attached to the plugin-architecture ADR | Unit recommendation; P-4 names "the decision the ADR must take" |
| ECOS-D:7 P-4 — `strip_injected_values` unification at the three envelope exits (assembly/cluster/scena) | `ECOS-D-7-…ARCHITECTURE.md` §5 P-4, §8 (specified; regression bar recorded); authority verbatim 2026-10-22: "P-4 timing remains an Authority decision and is not a blocker to advancement of the tranche" (`session-log.md` §7) | Authority decision on timing — executable within ECOS-D on authority direction, or as the lead substrate item of the ECOS-I 2nd Pass (`:7` §5 P-4) | Recorded authority statement (2026-10-22); :7 §8 — "the unification act belongs to authority"; NOT enacted (deferral is not permission) |
| XM8 +1 drift (`chorais/runtime/persona_executor.py` P7 pin) | `ECOS-D-5-…WIRING.md` §12.5 (78F = 77 Expected-Freeze-Event + 1; manifest/digest verified untouched); standing discipline (register §C C5; A1 "XM8 discipline remains IN FORCE") | Programme-close freeze event (consolidated authority-owned re-freeze) | Standing XM8 discipline — no tranche-level refreeze; ECOS-D non-goal (`DECOR.md` L155); surfaced to authority |
| Contract-gap registers PG-1…PG-10 / DE-1…DE-5 / CA-1…CA-6 / FB-1…FB-5 | Unit records §6 ×4; recommendations §8–§9 ×4 | Plugin-architecture ADR stream (successor obligation) | Recorded per unit: "the contract gaps … are the natural successor obligations for any ratifying ADR" (:1 §8); DESIGN-05 changes-are-authority-acts |
| CA-2's two recorded UNKNOWNs (`ProviderCapabilityEnvelope` population; provider-path admissibility wiring site) | `ECOS-D-3-…CENSUS.md` §4.4, §8 | Plugin-architecture ADR (recorded open bounds on the advertisement model's evidenced coverage) | Unit recommendation ("exactly as ADR-0095 carries U-C2-1") |
| Debt-register §E row E1 disposition note | `ECOS-D-6-…HANDLING.md` §6 (remediation applied + evidenced; row disposition "occurs through normal programme-record governance at reconciliation") | Programme-record governance at the ECOS-D closure review | Recorded reconciliation-time action (:6 §6); **proposed here, not performed** (mandate-bounded — outside the recorded G-2 action) |
| Unit-artefact acceptance for ECOS-D:1–:4, :6, :7 | `DECOR.md` §Exit Expectations L213 ("each commissioned unit … closes with a recorded, accepted artefact"); charter §11 Capability Success | Closure review (tech-lead authority) | Reconcile never accepts (fundamental rule 4); no acceptance rulings recorded for these six units (ECOS-C §21 grant pattern not exercised here) |
| Plugin-architecture ADR drafting + ratification | Unit records §5 (ASSESSED models); interview Q11 (opening grants analysis/formalisation/architecture formation — not ADR approval) | Protected-area approval process (authority) | `.fugue/fugue-config.yaml` §protected.approval_required (`docs/adr/`); Q11 expectations |
| ECOS-E…I consumption of the plugin surface | `TRANCHE_OPEN_SUMMARY.md` §Follow-On; `DECOR.md` §Exit Expectations L212 | Successor tranches ECOS-E/F/G/H (provider expansion), then ECOS-I (2nd Pass) | Recorded frame (`programme-map.md` §3; tranche-map topology) |

**Routing check performed (negative finding):** the handback question "does the C-2 remainder have a debt-register row needing the same reconciliation-time update as §A1?" — **No.** `programme-debt-register.md` was read in full (L1–99): §A (A1–A5), §B (B1–B18), §C (C1–C6), §D (R1–R5), §E (E1–E10) contain no C-2 row. The C-2 remainder's authoritative records are `ECOS-B/SUCCESSOR_INPUTS.md` §1 row 1 and the charter §12 row 1 (both **protected** ECOS-B/ECOS-C records — never modified by this skill); its consumption is recorded in ECOS-D's own `DECOR.md` (D-R4; Routed Items row 2) and the :7 record. No further programme-record action is available or required.

## 8. UNDECLARED Findings

**None.** Sweep performed over all recorded outputs (Phase 3 UNDECLARED class):

- The four code artefacts and three test artefacts of ECOS-D:5 (`chorais/runtime/delegated_provider.py`; `chorais/cli/provider_transport.py`; `persona_executor.py`; `cognition_integration.py` modifications; `test_ecosd5_provider_transport_real_wired.py`; dated test-pin supersessions) trace to the declared :5 frame + D-R2 clarification + AD-ECOS-D-5-CS-01 authorisations 1–5 + the Authority Direction (`session-log.md` §7; :5 §12).
- The XM8 +1 drift is the **recorded authorised consequence** of the :5 substrate extraction (pinned file necessarily modified), surfaced loudly and routed — a recorded consequence of declared work, not scope drift (:5 §12.5).
- The ECOS-D:6 S7 amendment is the declared unit's commissioned act (WU-3E §4.8 routing; charter §6 item 7).
- The `--model` parser flag and loud gates fall within the declared "operator-facing installed-CLI provider invocation" scope (AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 §ECOS-D:5 Authority; :5 §12.1/§12.3).
- No recorded output exists that no declared item covers; no scope drift surfaced.

## 9. Reconciliation Actions Performed

Governance actions executed by this reconciliation (recorded here so nothing is silent):

1. **G-2 — debt-register §A1 row update (performed).** The register row now records the D-R3 ADOPT execution disposition (ECOS-D opening, DECOR-ECOS.4), the ECOS-D:5 execution under AD-ECOS-D-5-CS-01, and the 2026-10-22 acceptance — exactly the reconciliation-time programme-record action recorded at `ECOS-D-5-…WIRING.md` §4.6 (drift item G-2) and §12.6. Basis: programme-record mutability while ECOS-D is open, reflecting ECOS-D's recorded outputs (Governance Core §9); register precedent of recording authority acts taken elsewhere (Notes 5–6; footer). A Register Note 7 records the action. **No other register row was changed.**
2. **C-2 register-row check (performed; negative finding).** No C-2 row exists in the register (§7 note above); no action possible or required.
3. **§E1 row disposition note (NOT performed — proposed).** Recorded reconciliation-time action per :6 §6; performing it exceeds this run's recorded mandate (the G-2 action is the one :5 assigns to reconciliation). Routed to closure review (§Routing row 9).
4. **Capability-assessment recommendation generated** — `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` (this directory); determination in §Capability Assessment Determination below.

## 10. Open Decisions

Phase 2A open-decision review — open decisions are not failures; each is classified:

| # | Decision | Owner | Status |
|---|---|---|---|
| 1 | U-C1-2 closure (workspace scope) + ecosystem-scope carry | Tech lead | **Still open** — recommendation recorded (:1 §8); never enacted (DP-7) |
| 2 | U-C2-3 closure + CA-2 bounds | Tech lead | **Still open** — recommendation recorded (:3 §8) |
| 3 | U-C3-2 closure + DE carry | Tech lead | **Still open** — recommendation recorded (:2 §8) |
| 4 | U-C4-2 closure + FB carry + intake (a)/(b) | Tech lead | **Still open** — recommendation recorded (:4 §8) |
| 5 | ECOS-D:7 P-4 unification timing | Tech lead (authority) | **Deferred appropriately** — verbatim authority statement 2026-10-22 (`session-log.md` §7); non-blocking |
| 6 | XM8 +1 drift refreeze | Programme-close (authority-owned) | **Deferred appropriately** — standing discipline; :5 §12.5 |
| 7 | Debt-register §E1 disposition note | Tech lead / programme-record governance | **Still open** — proposed by this report (:6 §6 basis) |
| 8 | Unit-artefact acceptance ×6 (:1–:4, :6, :7) | Tech lead (closure review) | **Still open** — the six PARTIAL-RECORDED remainders (§6.1) |
| 9 | Plugin-architecture ADR drafting + ratification | Authority (protected-area process) | **Still open** — successor obligation; models are ASSESSED only |
| 10 | Capability assessment conduct | Authority | **Still open** — recommended (§Capability Assessment Determination) |

None of these is resolved silently; none was upgraded, closed, or enacted by the executor.

## 11. Observable Risks

| # | Risk | Evidence | Posture |
|---|---|---|---|
| 1 | **XM8 drift accumulation** — lockdown census now 78F (77 Expected-Freeze-Event + the :5 `persona_executor.py` P7 drift); further pinned-file work in successor tranches accumulates unless the programme-close re-freeze lands | `ECOS-D-5-…WIRING.md` §12.5; register §C C5; :6 §4.3 | Recorded; programme-close owned; breaks stay loud |
| 2 | **Ecosystem-scope UNKNOWN** — installed plugin-category population outside this workspace is unobserved; ecosystem claims would exceed evidence | :1 §4.7, §8 | Recorded unknown; routed to the ADR |
| 3 | **CA-2 unpopulated enforcement inputs** — `ProviderCapabilityEnvelope` has zero construction sites; provider-path admissibility wiring site unlocated; the advertisement model's coverage is bounded by these unknowns | :3 §4.4, §8 | Recorded unknowns; routed to the ADR |
| 4 | **Fallback-synthesis observability gaps** — fallback-only plugin categories get invisible enumeration (`list_entries` → `[]`), hardcoded identity fields, and dropped provenance markers | :4 §4.4, §6 FB-2/3/4 (real-wired) | Characterised; ADR intake decision pending |
| 5 | **Provenance-boundary asymmetry is live** — injected values survive assembly/cluster/scena envelope exits until P-4 executes | :7 §4.3, §5 P-4, §7 (executable characterisation) | Bounded, characterised, deferred by authority; golden-corpus blast radius recorded |
| 6 | **Baseline-drift dependency risk** — plugin formalisation must not drift from the ratified ADR-0095–0100 baseline; any baseline change is an authority act in a dedicated ADR | Charter §13; DECOR §Non-Goals | Consumed-not-re-litigated posture held end-to-end |
| 7 | **1st-Pass boundary** — the formalisation estate is ASSESSED, not ratified; consumption of these models as ratified architecture before the ADR would exceed the recorded posture | Charter §13 Scope risk; unit footers | AC7 held; ECOS-I owns the 2nd Pass |
| 8 | **Capability-advertisement divergence** — four incompatible `capabilities()` shapes and two disjoint catalogues bound what plugin authors can rely on | :3 §4.3, §4.6, §6 CA-3/CA-4 | Recorded; ADR input |

## 12. Methodology Observations

Observations only — no FM entry is dispositioned or promoted by reconciliation:

- **FM-M1 (Executive Summary Layer):** `TRANCHE_OPEN_SUMMARY.md` present, current, and consistent with the authoritative records; its non-authoritative posture is respected throughout this report (precedence: authoritative records govern).
- **FM-M2 (Canonical Work Item Identifiers):** `ECOS-D:1…:7` used canonically across DECOR, session log, unit records, and this report; historical-style labels absent (no legacy aliases needed — first-generation canonical use).
- **FM-M3 (Authority Context Capture):** captured at the ECOS-D opening (`DECOR.md` §Authority Context; `session-log.md` §5), recorded as informational and non-authoritative; its substance was independently converted through normal governance processes (D-R2/D-R3/D-R4 + the activation clarification) — the ratified mechanism operated as recorded.
- **Session-log hygiene:** append-only discipline held (§1–§8, no renumbering); dated supersession posture for suite postures kept chronology unambiguous.

## 13. Capability Assessment Determination (Phase 7)

**Determination: capability assessment is REQUIRED.** Basis: ECOS-D's objectives included **runtime behaviour and capability creation**, realised by ECOS-D:5 — a shared delegated-provider substrate, a CLI Mode B transport boundary, and operator-facing installed-provider invocation, validated real-wired and accepted (`ECOS-D-5-…WIRING.md` §12; `session-log.md` §7). This meets the Phase 7 mandatory triggers ("tranche objectives involve operational capability / runtime behaviour / capability creation rather than artefact creation").

Per Phase 7 prohibitions: **no capability conclusions are drawn and no capability outcomes are inferred** — not in this report, not in the recommendation. The recommendation identifying capability areas, strategic objectives, and unresolved questions is generated at `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` (this directory) and recorded here as the reconciliation's capability-assessment output. Conduct of the assessment remains a separate authority decision.

## 14. Confidence Assessment

```text
Confidence Score: 100 (arithmetic 105, capped at the scale maximum)
Confidence Level: HIGH
```

Arithmetic (reconcile-specific signals applied **once per category** on top of the core framework):

```text
Base (core framework):            80  — HIGH band entered: explicit evidence exists;
                                        multiple authoritative artefacts agree (DECOR,
                                        session log, seven unit records, thirteen
                                        results pairs, governance acts); no meaningful
                                        contradiction detected; current state directly
                                        stated in the records.
+10  Deferred items routed to
     evidence-backed destinations     — P-4 (verbatim authority basis), XM8 +1
                                        (standing discipline), U-C ×4 (recorded
                                        recommendations), E1 (:6 §6), gap registers
                                        (unit recommendations), acceptance ×6 (DECOR
                                        §Exit Expectations) — 0 UNKNOWN destinations.
+10  Session log, validation reports,
     and test results mutually
     consistent                       — verified per unit; dated suite postures
                                        reconcile chronologically (9575→9585; 77F/28P
                                        combined → 78F post-:5) with no conflicting
                                        acceptance rulings.
+5   Working-state mirrors agree with
     promoted programme records       — tranche-decor.md §Exit Expectations verified
                                        verbatim against DECOR.md; active-tranche.md
                                        agrees with the session log.
                                    ────
= 105  → capped at 100 (scale maximum). Level: HIGH.
```

**Signal not applied — stated openly:** the "+20 (all declared items RECORDED with acceptance rulings)" category is **not** satisfied and was not applied: recorded unit-level acceptance rulings exist for ECOS-D:5 only (2026-10-22, verbatim). For ECOS-D:1–:4/:6/:7 no acceptance ruling is recorded, and per the anti-hallucination rules ("never upgrade an absence into acceptance") those units are dispositioned PARTIAL-RECORDED with evidenced remainders rather than RECORDED. This mirrors the ECOS-C precedent, where work-unit RECORDED status rested on verbatim reconciliation grants (`ECOS-C/reconciliation-report.md` §6.1, §21) — grants not issued in this run.

**Negative signals — none:** no UNRECORDED declared items; no UNDECLARED outputs; no declared validation work missing its `tests/results/ECOS/ECOS-D/` artefacts (13 pairs verified present); no UNKNOWN routing destinations; no conflicting acceptance rulings between session log and reports.

**Decoupling rule (Governance Core):** this score measures **evidence sufficiency only**. It does not make ECOS-D ready for closure — closure/ratification are separate tech-lead authority decisions, and the six PARTIAL-RECORDED acceptance remainders are precisely what the closure review owns.

Uncertainty classification:

```text
Tranche identity & active state:   KNOWN   (active-tranche.md; session-log §1; DECOR header)
Declared-inventory completeness:   KNOWN   (DECOR read in full; session-log §1–§8;
                                            charter §6/§10/§11/§12; open summary)
Per-item dispositions:             KNOWN   (cited per row, §6)
Routing destinations:              KNOWN   (evidence-backed; 0 UNKNOWN)
Closure posture:                   KNOWN   (open — authority not yet exercised)
```

## 15. Evidence Sources Examined

Priority-ordered (Governance Core evidence ladder); all read this session:

1. **Explicit Fugue state:** `.fugue/state/active-tranche.md` (full); `.fugue/state/tranche-decor.md` (§Exit Expectations mirror check); `.fugue/state/tranche-map.md` (full); `.fugue/state/startup-report.md` (full); tranche-directory listing; `.fugue/state/` reconciliation-report absence check.
2. **Tranche artefacts:** `ECOS-D/DECOR.md` (full, L1–218); `ECOS-D/session-log.md` (full §1–§7 + appended §7/§8); `ECOS-D/TRANCHE_OPEN_SUMMARY.md` (full); unit records ×7 (:1, :2, :3, :4, :6, :7 full; :5 §4.6/§6/§7/§8/§11/§12 targeted full-section reads); `ECOS-C/reconciliation-report.md` (§4, §6, §21 — precedent reads).
3. **Decision records:** `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` (§5–§14); `programme-debt-register.md` (full, L1–99, incl. the §A1 row update performed).
4. **Configuration:** `.fugue/fugue-config.yaml` (full); `.fugue/codebase-guide.md` (full).
5. **Repository signals:** `tests/results/ECOS/ECOS-D/` listing (13 `.{log,xml}` pairs verified).
6. **Governance acts (cited via records):** AD-ECOS-D-CHARTER-01; ECOS-D Activation Grant; AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01; AD-ECOS-D-5-CS-01; the 2026-10-22 acceptance + synthesis directive (`session-log.md` §7).

## 16. Reconciliation Verdict

```text
RECONCILIATION COMPLETE — ECOS-D (DECOR-ECOS.4)

Dispositions:  15 RECORDED / 6 PARTIAL-RECORDED / 0 UNRECORDED /
               0 UNDECLARED / 4 DEFERRED  (25 items, all cited)
Routing:       12 rows routed — 0 UNKNOWN destinations
Open items:    10 (§10) — all owned by recorded authority destinations;
               none resolvable by the executor
Observable risks: 8 (§11) — all recorded with evidence and posture
Capability assessment: REQUIRED — recommendation generated
               (BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md); not conducted
Confidence:    100 (HIGH; arithmetic 105 capped; evidence-sufficiency only)
```

**Verdict.** ECOS-D's declared work and its recorded programme outputs tell the same story. All seven commissioned units executed to terminal COMPLETE state with real-wired validation evidence; the §A1 debt item was dispositioned at opening (D-R3), executed under its own certified-surface authority event, and accepted by authority (2026-10-22); the ratified baseline was consumed without re-litigation; the P-S/DP-7 disciplines held end-to-end; no scope drift, no silent carries, and no paused work was performed. Six units carry evidenced remainders — recorded recommendations awaiting authority disposition, contract-gap registers awaiting the plugin-architecture ADR, the authority-deferred P-4 unification, and closure-review acceptance — all routed with 0 UNKNOWN destinations.

**Closure posture: evidence prepared.** This report is the evidence half of closure. **Closure, certification, and ratification remain separate, unexercised tech-lead authority decisions** (fugue-reconcile fundamental rule 4); nothing in this report closes, certifies, or ratifies anything. The closure review owns: the six unit-artefact acceptances, the four U-C dispositions, the §E1 register note, P-4 timing (already recorded as an authority decision), the XM8 +1 freeze event, and the capability-assessment conduct decision.

---

*Reconciliation performed 2026-10-22 by fugue-reconcile v1.0 (real run) under the authority directive of 2026-10-22 (`session-log.md` §7), bound by fugue-governance v1.5. Programme record of the active tranche — mutable while ECOS-D remains open; protected on ratification.*