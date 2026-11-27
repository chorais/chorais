# ECOS-F Post-Closure Realignment Report — ECOS-REALIGNMENT-01

**Record ID:** ECOS-F-post-closure-realignment-report-01 (ECOS-REALIGNMENT-01)
**Filed:** 2026-11-27
**Filed by:** Executor (ZED) — analysis and programme-realignment recording act
**Programme:** ECOS (ECOS-ecosystem-expansion) — OPEN · DORMANT (`PROGRAMME-DORMANCY-ECOS-01`, 2026-11-22)
**Anchored on:** ECOS-F (CLOSED at ECOS-F:7, CP-4/M-5 achieved and validated) · REGISTRY-ARCHITECTURE (FORMALLY CLOSED 2026-11-26) · ALPHA-DEMO and DEMO-ALIGNMENT (HISTORICAL, COMPLETE · CLOSED)

**Classification:** Executor recording act. Additive new record; amends no existing
record; creates no governance, resolves no questions, opens no work, grants no
authority, supersedes nothing. The body is executor synthesis of filed programme
records plus direct repository evidence, produced under an explicit user commission
to analyse and realign ECOS against the certified post-closure state. Analysis and
recommendation sections are **authority decision inputs only** — every disposition
they propose requires a recorded Authority act. Settled doctrine is reproduced by
reference, never reinterpreted.

**Primary evidence consumed (consume by reference; not reproduced here):**

- `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/ECOS-F-7-tranche-closure-determination.md` (**ACT**)
- `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/closure-record.md` (**CR**)
- `ECOS-F/ECOS-F-authority-brief-remaining-programme-interpretation.md` (**BRIEF** — interpretive guidance, not authority direction)
- `ECOS-F/ECOS-F-post-closure-strategic-assessment.md` (**PCSA** — recommendation artefact, predates ECOS-F:7)
- `../programme-map.md` (**PMAP**), `../programme-debt-register.md` (**PDR**), `../programme-charter.md` (**PCH**)
- `../../state/ecos/programme-dormancy.md` (**DORM** — live Priority-1 marker)
- `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md` (**RA-CLOSURE**)
- `.../AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01.md` (**RA-CLOS-REV**)
- `.../AUTHORITY-REAL-LAT-FINAL-REVIEW-01.md` (**LAT-FINAL**), `.../AUTHORITY-REAL-CHO-FINAL-REVIEW-01.md` (**CHO-FINAL**)
- `.../REGISTRY-ARCHITECTURE-CORPUS-SUMMARY.md` (**CORPUS**)
- `.fugue/history/REGISTRY-ARCHITECTURE/ECOS-F-RESTART-BRIEFING-01.md` (**RBRIEF** — executor recording act, 2026-11-26)
- `docs/adr/ADR-0151` (Identity), `ADR-0152` (Addressability), `ADR-0154` (Admission Governance), `ADR-0156` (Discovery), `ADR-0157` (Trust & Provenance); adopted corpus ADR-0151..ADR-0159
- D-CON-1/2/3 conformance models (`.fugue/work/adr-candidates/CAND-0161-registry-conformance-pathways-*.md`)
- `.fugue/history/ALPHA-DEMO/ALPHA-DEMO-PROGRAMME-REVIEW.md` (**AD-REV**), `programme-history/AUTHORITY-PROGRAMME-REVIEW-ALPHA-DEMO-01.md` (**AD-DET**), `programme-history/AUTHORITY-PROGRAMME-CLOSURE-ALPHA-DEMO.md` (**AD-CLOSE**), `programme-charter.md` (**AD-CH**), `ALPHA-DEMO-4-REVIEW.md` (**AL4-REV**)
- `.fugue/history/DEMO-ALIGNMENT/programme-history/AUTHORITY-AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01.md` (**DA-DET**)
- `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` (**FCQR-CS**), `AUTHORITY-AD-FCQR-OPEN-01.md` (**FCQR-OPEN**), `FCQR-1-PRIORITISATION-REVIEW.md` (**FCQR-PR**)
- Direct repository evidence: git state of `/Users/calum.shaw-mackay/dev/chorais`, `/Users/calum.shaw-mackay/dev/lattice`, `/Users/calum.shaw-mackay/dev/fugue`, `/Users/calum.shaw-mackay/dev/tree-sitter-chord` (2026-11-27)

---

# 1. Executive Reopening Assessment

## 1.1 Certified baseline position

```text
ECOS programme        OPEN · DORMANT (DORM L15–20; dormancy act CT-1 +
                      ECOS-F:7 closure determination, 2026-11-22)
ECOS-F                CLOSED at ECOS-F:7 — CP-4 ACHIEVED AND VALIDATED;
                      M-5 ACHIEVED AND VALIDATED; :7:0–:7:5 CLOSED;
                      :7:V-01 VALIDATED WITH OBSERVATIONS, ACCEPTED & CLOSED
                      (ACT L229–276; CR §Work-Unit Chain L74–84)
ECOS-F:8..F:13        NEVER OPENED — projected sequence superseded as
                      derivative artefacts (CT-1, DORM L47–50); ECOS-F:8
                      explicitly "AVAILABLE FOR FUTURE REACTIVATION BY
                      AUTHORITY ACT" (ACT L260–276)
ECOS-G / ECOS-H / I   NOT OPENED — dormant successor topology, charters
                      not generated (PMAP §3 L42–51; CR L170)
REGISTRY-ARCHITECTURE FORMALLY CLOSED 2026-11-26 (RA-CLOSURE §9,
                      effectual upon issue); Track A Lattice COMPLETE/
                      CLOSED/FINAL REVIEWED/PRESERVED (68f3ae61);
                      Track B Chorais COMPLETE/CLOSED/FINAL REVIEWED/
                      PRESERVED (c588f9b7) (RA-CLOSURE §2–§3)
ALPHA-DEMO            HISTORICAL — MISSION ACHIEVED; 12/12 success criteria;
                      9/9 deliverable domains (AD-DET §2–§3)
DEMO-ALIGNMENT        HISTORICAL — MISSION ACHIEVED; CC-1..CC-7 SATISFIED;
                      ALPHA READINESS = READY as formal terminal state
                      (DA-DET §2, §8, §16)
FCQR                  OPEN · ACTIVE · AUTHORITATIVE (FCQR-CS §1; 29 OPEN ·
                      2 CLOSED as of 2026-11-25)
XM8 freeze            RE-FROZEN 2026-11-25, digest c9561e06…, lockdown
                      green (FCQR-CS §5) — supersedes ECOS register §E3
                      residual (see §8.3)
```

**Confidence Score: 92 — HIGH.** Every position above is stated in a Priority-1 or
Priority-2 artefact read in full or via targeted locator; no meaningful
contradiction exists among them except the stale registry row reported at §8.2
(resolved by the Registry R-4 precedence rule, state domain wins).

## 1.2 Reopening assessment

**The reopening question is ripe, and the reopening path is well-defined.**

- **Fact:** ECOS dormancy exit is exclusively DORMANT → OPEN · INTER-TRANCHE via a
  restart authority act consuming `programme-dormancy.md` and citing which restart
  condition holds with evidence (DORM §Restart pathway; Governance Core §9 FM-M5;
  no DORMANT → ACTIVE-TRANCHE edge exists).
- **Fact:** Restart condition **R2 does not hold.** The ALPHA-DEMO closure records
  made no ECOS-reactivation selection: the 2026-11-23 Closure Act determined "NO
  SUCCESSOR REQUIRED" (AD-CLOSE §Closure Determination); the 2026-11-25 Programme
  Review Determination routed ECOS reactivation as open planning item FC-5, "ECOS
  Reactivation Decisions (ECOS DORMANT)", authority-reserved (AD-REV §4.5, §5.4).
  The FCQR confirms: "G-7 ECOS Reactivation = invalid as work grouping (ECOS
  remains OPEN · DORMANT)" (FCQR-CS §4).
- **Inference:** The available restart bases are therefore **R1** (a recorded
  authority act directly directs ECOS reactivation) or **R3** (an authority
  determination establishes that remaining ECOS-scope work is required and cannot
  be consumed by any other open programme). This report supplies the R3/R1 evidence
  base (Sections 4–6) but exercises neither.
- **Fact:** The material preconditions for productive reopening now exist that did
  not exist at dormancy: the registry architecture is realised, certified and
  preserved (RBRIEF §1); the Alpha estate proved the platform demonstrable and
  operationally viable (AD-DET §2; DA-DET §16); the successor-concern population
  is catalogued and owned by the FCQR (FCQR-OPEN §Register Determination).

**Assessment:** ECOS should be **reopened** — not remain dormant, and not be
replaced by a new programme — with a single integration-first realignment tranche
open under a narrowed authority scope. Reasoning: the dormant successor topology
(ECOS-G/H/I) and the projected ECOS-F:8..F:13 sequence both remain the recorded
governance vehicles for ECOS-scope work; no other open programme can consume that
scope (FCQR successor initiatives SI-1..SI-4 cover distributed runtime,
demonstration evolution, governance debt and DX — none covers understanding
services, repository operations, provider expansion, or programme-level
certification); and reopening ECOS preserves the recorded lineage posture
(ECOS → HITL-4 → GOV → RC, AD-1; DORM L36) without executing it. Confidence in
this recommendation: **72 — MEDIUM** (evidence-complete for the state, inference
for the recommendation; assumptions listed at §8.4).

## 1.3 What changed since dormancy (material)

Three material developments postdate the dormancy marker (2026-11-22) and one
postdates it substantially:

1. **REGISTRY-ARCHITECTURE completed and closed** (2026-11-25/26) — the identity,
   versioning, addressability, admission, provenance, trust and seam questions
   ECOS-lineage work previously had to leave open are answered, implemented,
   certified and preserved (RBRIEF §1, §5).
2. **ALPHA-DEMO + DEMO-ALIGNMENT completed and closed** (2026-11-23/25) — the
   platform was demonstrated end-to-end, audited for truthfulness, and assessed
   ALPHA READINESS = READY (AD-DET §2; DA-DET §8/§16).
3. **The FCQR was opened and the XM8 estate re-frozen** (2026-11-25) — the
   successor-concern population (FC-1..FC-9, DA-FC-01..19) now lives in one
   authoritative register (FCQR-OPEN §Register Determination), and the XM8 hash
   reconciliation carried in the dormancy marker's residual-risk list (DORM
   §Unresolved populations) was resolved by AD-XM8-REFREEZE-01 (FCQR-CS §2, §5).
4. **A Chord editor-tooling repository appeared** (`tree-sitter-chord`, commits
   all dated 2026-11-24) outside both preserved commits — classified at §2.4;
   commissioning status Unknown.

---

# 2. Current-State Delta Analysis

## 2.1 Estate freeze verification (baseline precondition)

```text
chorais   branch main, HEAD == c588f9b7f21243fb3e15dc7464d3b52accf715db
          (preserved commit); zero commits after it (git log, 2026-11-27)
lattice   branch main, HEAD == 68f3ae61f70977a72ae80aa5e1a515fb2a293db3
          (preserved commit); zero commits after it; clean tree (git status)
fugue     Fugue Orchestration Method v2.4 specification repo; last activity
          2026-04-22..27; no activity in the window — no governance significance
tree-sitter-chord  tree-sitter grammar + Zed extension for the Chord language;
          11 commits, all 2026-11-24; clean tree; grammar rev pinned db3e1be
```

**Fact:** Both certified estates are frozen exactly at their preservation commits.
The restart baseline check demanded by RBRIEF §6 ("confirm working state matches
the preserved commits before any change") **passes on the committed estate**. The
chorais working tree additionally carries uncommitted closure-administration and
ephemera (§2.3).

## 2.2 Post-closure development inventory and classification

| # | Finding | Evidence | Classification |
|---|---|---|---|
| D-1 | Closure administration records: `AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md` filed; RA session-log §43 (preservation directive execution, Chorais `c588f9b7`, 467 files) and §44 (closure determination recording) appended; `active-tranche.md` regenerated to FORMALLY CLOSED | RA session-log §43–§44; `.fugue/state/REGISTRY-ARCHITECTURE/active-tranche.md` L3–23 | **No governance significance** — closure determination classifies these as "Closure Administration Records requiring no further preservation action" (session-log §44.1) |
| D-2 | `ECOS-F-RESTART-BRIEFING-01.md` filed 2026-11-26 under REGISTRY-ARCHITECTURE programme record — restart onboarding brief for ECOS-lineage work | RBRIEF L1–15 | **No governance significance** — self-declared executor recording act; materially it is forward evidence that a restart scoping was anticipated (§6 of that brief) |
| D-3 | Lattice `internal/fabric` package (deterministic DOT rendering of the persisted knowledge fabric) created 2026-11-23 for ALPHA-DEMO:2 demonstration visualisation; commit `f46fc39` predates preservation `68f3ae61` | lattice git log; `internal/fabric/fabric.go` doc comment | **Integration of prior capability** — visualisation of the ECOS-F:6/7 persisted fabric; accepted into the certified state by the preservation act |
| D-4 | Chorais ALPHA-era runtime extensions inside the preserved commit: governed CLI token mechanism, `chorais run` evidence parity (Chord assembly-graph runtime execution enablement, ALPHA-DEMO:4), X9 enforcement logging alignment, telemetry/performance presentation surfaces, Sutarti operator API (`sutarti/web/api.py` ~25 routes + `/ws/live`) | chorais git log (`010f08d0`, `95897a97`, `a212ec26`, 2026-11-24/25); AD-REV §2 AD-SC-4 | **Existing capability extension** — certified within `c588f9b7`; no post-closure behaviour |
| D-5 | FCQR opened authoritative (2026-11-25) with 31 numbered items + §B family; XM8 re-freeze executed (AD-XM8-REFREEZE-01 → close, digest `c9561e06…`) | FCQR-CS §1–§5 | **New operational practice** (governance) — the successor-concern population now has a single owning register; XM8 residual in the ECOS dormancy marker is resolved (§8.3) |
| D-6 | `tree-sitter-chord` repository (Chord grammar + Zed editor extension, MIT) — first appearance 2026-11-24, entirely outside both preserved commits | repo git log (11 commits, all 11-24); `extension.toml` grammar rev `db3e1be` | **New capability** (developer tooling surface for the Chord language consumed by chorais `chord/`) — commissioning under a governance act **Unknown**; route at §8.2 |
| D-6a | `tree-sitter-chord` relationship to certified estate: pure tooling; no runtime, no registry semantics, no identity/admission surface | repo README; no `.fugue/` records in repo | **No architectural consequence** if it remains tooling-only; governance significance limited to commissioning provenance |
| D-7 | Chorais working-tree uncommitted material: closure-admin records (D-1), rebuilt SvelteKit immutable chunks and named ephemera (`AUDIT_SUMMARY.txt`, `uv.lock`, `_diag_golden.py`, etc.) | git status (42 entries); session-log §43.2 exclusions | **No governance significance** — SvelteKit chunks and ephemera explicitly excluded from preservation by §43.2; `uv.lock` final disposition formally open (§43.2 "the Authority may direct otherwise") |
| D-8 | `graphify-out/` directory present at chorais root, unexamined | directory listing | **Unknown** — provenance and content unverified |
| D-9 | No post-preservation commits or new code files in either estate; no new providers, services, CLIs or execution pathways | git log/status both repos | Confirms the window is governance-closed, not code-active |

**Aggregate:** between ECOS-F closure and this report, **no uncertified code
entered either certified estate**. All capability movement in the window was
either inside the certified preserved commits (D-3, D-4), governance-record
activity (D-1, D-2, D-5), or external tooling (D-6).

## 2.3 Registry Architecture re-basing of the ECOS estate (architectural delta)

**Fact:** During REGISTRY-ARCHITECTURE, the Lattice contract register moved
**Register Revision 11 → 12** with full regeneration, "revision 11 remains
supported for old-revision conformance exercise" (RA session-log §26, L3513–3517).

**Delta:** the ECOS-F dormancy position records "REGISTER REVISION 11 UNCHANGED"
(ACT L278–295). The certified estate now generates revision 12; revision 11 is a
supported conformance posture, not the current generation target. **Consequence
for successor work:** ECOS successor charters must consume the revision-12
register and its generated contracts; they must not assume revision-11 surfaces
as the working baseline. This is an accepted, documented transition — not a
conflict — but it is the single largest mechanical delta an ECOS restart will
meet first.

## 2.4 Delta against ECOS-F assumptions (Phase 3)

| ECOS-F assumption/plan | Status | Evidence & reasoning |
|---|---|---|
| Remaining work proceeds as linear F:7→F:13 on the ECOS-F estate | **Superseded (structure)** — RA re-based identity/admission/trust/provenance/resolution onto certified surfaces underneath the ECOS estate; remaining work is now consumption-first (RBRIEF §5) | BRIEF L49–66 (five-track structure) remains directionally valid; the substrate beneath it changed |
| Register Revision 11 as the governing register | **Superseded by RA** — revision 12 generated; rev 11 supported for conformance only | RA session-log §26 L3513–3517; ACT L278–295 |
| ECOS-F store-seam admission policy (layer-1 validation, identity assignment, duplicate rejection) as the admission model | **Partially superseded by RA** — ADR-0154's named pipeline (Construct→Ingest→Validate→Arbitrate→Coerce) is the certified admission doctrine; the ECOS-F store-seam policy predates it and must be reconciled, not patched | `ECOS-F-7-2-d2-persistence-report.md` L24–25 vs ADR-0154 §D-1/D-2 |
| TRUST-USE-DECISION trust consumption certified at CP4-C3 as the trust model | **Confirmed and extended by RA** — use-time, never-cached trust was validated by ECOS-F:7 and is now expressed as Layer B (use-posture evaluation) under ADR-0157, with Layer A (authority trust) added as a distinct admission concern | CR §Historical Determination L106–119; ADR-0157 §D-1/D-2/D-3 |
| Provider architecture deferred — "no successor may assume a standard strategy exists"; understanding provider framework unowned (F9-FC6) | **Confirmed still open** — RA built no provider framework; ALPHA-DEMO used one provider within DP-7 | `ECOS-F-ACA-11-...review.md` §O1 R-2; AD-REV §2 AD-SC-3; DP-7 boundary (PDR §A2) |
| Runtime/deployment architecture deferred (ADR-0115 N:3; F10-OQ3) | **Partially superseded by Alpha Demo** — a governed runtime execution path with deterministic replay is demonstrated (`chorais run`, Chord assembly graph); deployment/distributed runtime remains deferred (single-node truthfully bounded) | AL4-REV §3.3; AD-REV §3.3 (single-node bound); AD-CH §7 exclusions |
| ECOS-F:10 Platform Surfaces (external surfaces, packaging, operator posture) as future ECOS work | **Partially satisfied by Alpha Demo** — operator/developer/end-user surfaces exist and remain live, but explicitly demonstration-grade, "shall not be interpreted as completion of the owning programme" | AD-REV §2 AD-SC-4/11/12; AD-CH §6 AP-2/AP-6 |
| ECOS-F:6 discovery/query runtime as the discovery model | **Tension requiring reconciliation (route, do not resolve)** — ADR-0156 separates discovery from admission and the RA estates deliberately realise no discovery runtime; the ECOS-F:6 discovery/query runtime (`internal/discovery`, `internal/query`) predates the corpus | ADR-0156 §D-1/D-5; CHO-FINAL §4 F-CHO-FINAL-6; lattice `internal/discovery`, `internal/query` (ECOS-F:6:2/6:3 packages) |
| Persistence provider set (Filesystem/SQLite/PostgreSQL) stable; "new semantics cost fixtures, not providers" | **Confirmed** — revalidated by RA preservation and unchanged since | PCSA L412–414; RBRIEF §1 validation baselines |
| OP-1..OP-16 (update, delete, query, transactions, etc.) absent/deferred, non-implied | **Confirmed still absent** — no post-closure development touched them | PCSA L128–142; estate freeze §2.1 |
| Knowledge Corpus construction outside ECOS-F scope (P-CON-03) | **Confirmed** — nothing in the window constructs it | PDR §C / DECOR P-CON-03 |
| XM8 hash reconciliation outstanding (register §E3, freeze event expected at programme closure) | **Resolved post-dormancy** — consolidated re-freeze executed 2026-11-25 (was the recorded recommended disposition) | PDR §E3; FCQR-CS §2 (DA-FC-17 CLOSED), §5 |
| "Agent architecture" as an ECOS-F planning concern | **Unknown** — no ECOS-F record states an agent-architecture assumption; no post-closure record introduces one | Agent-1 search: no matches across ECOS-F estate |

**Phase 3.E — ECOS planning expected capability that now already exists:**
ECOS-F:10 Platform Surfaces (operator/external surfaces — partially, demo-grade);
ECOS-F:9 runtime services (governed execution path, deterministic replay —
demonstrated); ECOS-F:6 discovery/query (certified and in active use by the demo
fabric); ECOS-G's "database connectivity" (three certified persistence providers
exist — but ECOS-G's scope is *provider expansion*, a different concern).
None of these satisfies its owning objective; each shifts its objective toward
integration rather than green-field build.

---

# 3. Registry Consumption Assessment

Treat Registry Architecture as fixed. The certified surfaces and their consumption
contracts (CORPUS; ADR-0151/0152/0154/0156/0157; D-CON-1..3) are:

```text
Identity        canonical triple namespace/name@version; fail-closed version
                handling; conformance is semantic, never syntactic
                (ADR-0151 D-1/D-4/D-8)
Addressability  identity-first resolution; locator/designation/reference tiers;
                designation references authority, never confers it
                (ADR-0152 D-A/D-D/D-J)
Admission       named pipeline Construct → Ingest → Validate → Arbitrate →
                Coerce; pre-resolution; never constructs candidate sets,
                selects, consults authority, or invokes capability
                (ADR-0154 D-1/D-2)
Trust           Layer A (authority trust, admission) and Layer B (use-posture,
                INV-2-owned) structurally separate; trust is a local evaluation
                posture, never propagated (ADR-0157 D-1/D-2/D-3/D-7)
Provenance      PR-1..PR-6 six-element chain; travels with records, never
                becomes trust; carriage floor in requirement form (ADR-0157
                D-4/D-5/D-6)
Resolution      Registry Seam owns runtime resolution, arbitration, typed
                failures, fail-closed behaviour (RA-CLOSURE §6; ADR-0152 D-H)
Deliberately    no discovery runtime; no federation runtime; no family
unrealised      constructs (RA-CLOS-REV §5; RBRIEF §3 #11/#12)
```

## 3.1 How successor ECOS work must consume (per surface)

| ECOS successor concern | Must consume | Must not do |
|---|---|---|
| Provider onboarding (ECOS-G: data & flow) | Admission pipeline for every provider artefact; canonical identity for every provider record; provenance PR-1..PR-6 carriage on records crossing domains | Parallel ingestion paths; identity fabrication; silent defaults on absent versions |
| Identity & trust providers (ECOS-H) | ADR-0151 identity semantics unchanged; Layer A/Layer B as they exist; designation vocabulary closed set (six Authority Class seed values, C1..C5, amendment-gated) | Any widening of designation sets; any trust propagation; any aliasing of service-account identity |
| Understanding services (ECOS-F:8) | Discovery per ADR-0156 (candidate sets only; visibility substrate consumed, never constructed); Registry Seam for resolution of candidates | Discovery expressions persisted as references; discovery granting anything; interpretation produced by discovery |
| Runtime & lifecycle (ECOS-F:9) | Registry Seam for every registry-mode resolution; typed failures; fail-closed arbitration | Ad hoc refusal strings; fallback resolution; fail-open for convenience |
| Platform surfaces (ECOS-F:10) | Existing certified surfaces for anything touching admission/trust/identity; XM8 pinning discipline for new modules (RQ-D-3) | Registry-authority expansion — surfaces granting themselves admission/resolution/trust powers |
| Repository operations (ECOS-F:11) | Certified Store seam; D-CON-1 CR-5 provenance monotonicity; CR-8 versioned contract changes | In-place semantic swaps; unversioned contract change |
| Integration & certification (ECOS-F:13) | D-CON-1 stage gates G-1..G-5 and CR-1..CR-9 as the realisation-activity discipline | Re-deriving conformance criteria outside D-CON-1 |

This table is the operationalisation of RBRIEF §5: "New behaviour should consume
existing implementations … Do not fork parallel mechanisms" (L186–190) and the
D-CON-1 traceability rule that "all future implementation commissions SHALL trace
to D-CON-1 and the relevant pathway document, commissioned as Realisation
Activities (not Architecture Activities)" (RA session-log §24 L3255–3263).

## 3.2 Areas of duplication, bypass or partial reimplementation (identified)

| # | Area | Nature of the risk | Disposition |
|---|---|---|---|
| C-1 | **ECOS-F store-seam admission policy vs ADR-0154 pipeline** | The ECOS-F:7 certified admission policy (layer-1 validation, identity assignment, duplicate rejection riding the Store seam) predates and is narrower than the certified named pipeline. Successor work that extends admission on the ECOS pattern risks forking a parallel ingestion path — an explicit red flag (RBRIEF §7 "Bypassing the named admission pipeline") | **Route as reconciliation concern (ECOS-CON-ADM-01).** No code change without a commission. The reconciliation should map store-seam stages onto Construct/Ingest/Validate/Arbitrate/Coerce and classify deltas as authorised-behavioural-delta or conformant-by-absence per D-CON-1 CR-9 |
| C-2 | **ECOS-F:6 discovery/query runtime vs ADR-0156 separation** | `internal/discovery` and `internal/query` exist in Lattice from ECOS-F:6; ADR-0156's discovery layer (candidate knowledge construction, visibility substrate, expressions) is deliberately unrealised in the RA estates. These are different layers (registry discovery vs corpus query), but the vocabulary collision invites accidental coupling — exactly what ADR-0156 §D-1 prohibits discovery from doing | **Route as boundary-classification concern (ECOS-CON-DIS-01).** Successor charters touching discovery must classify every existing surface against ADR-0156's layer model before extending anything |
| C-3 | **ECOS-F TRUST-USE-DECISION vs Layer A/Layer B** | ECOS-F:7 certified trust consumption (CP4-C3) before ADR-0157's two-layer model existed. Successor trust work must map assessment-time trust consumption to Layer B and leave Layer A as the admission concern; "Layer A neither consumes nor produces Layer B outcomes" | **Route as mapping note within ECOS-CON-ADM-01.** No semantic change proposed; mapping only |
| C-4 | **Register revision 11 artefacts vs revision-12 register** | ECOS-F-era artefacts and fixtures referencing revision 11 | **No action needed beyond consumption rule:** revision 11 remains supported for conformance exercise (session-log §26); successor work generates against revision 12 |
| C-5 | **Scena run-ID / versionless invocation (A1/A4)** | ECOS runtime work touching Scena consumption would re-enter exactly the questions RA routed forward | **Already routed** — consume the RA routing (RA-CLOSURE §4; RBRIEF §4); ECOS successor work touching Scena must treat A1/A4 as prior recorded positions, not open questions |
| C-6 | **Provenance on knowledge artefacts** | ECOS-F determination/evolution artefacts carry provenance through the Store seam; ADR-0157 D-5 carriage floor (six-element chain answerable at receiving domain, else FF-9) is now the certified carriage model | **Consume** PR-1..PR-6 as the carriage model for any new artefact class; provenance chains only extend (D-CON-1 CR-5) |

## 3.3 Consolidation paths (recommendations, no acts)

1. **Single admission surface:** any successor tranche that touches ingestion of
   new artefact classes should begin with the C-1 reconciliation mapping as its
   first deliverable, so that all later provider/understanding work lands on one
   admission implementation (ADR-0154 D-1 "single-sourced").
2. **One resolution path:** all registry-mode resolution in successor work goes
   through `internal/registryseam/`; the A1/A4 Scena classifications are the
   recorded vocabulary for any run-ID/invocation-target question.
3. **One discovery vocabulary:** adopt ADR-0156's layer model as the classification
   scheme for the existing ECOS-F:6 discovery/query surfaces (C-2) before any
   understanding-services work extends them.
4. **One traceability spine:** successor realisation activities trace to D-CON-1
   and the relevant pathway document (CR-4/CR-8), inheriting the corpus rather
   than re-documenting it.

---

# 4. Remaining Objective Mapping

Disposition vocabulary (per commission): 1 Already satisfied · 2 Partially
satisfied · 3 Superseded · 4 Requires integration work · 5 Requires new capability
work · 6 Requires authority commissioning · 7 Better suited to ECOS-G/H/I /
separate programme. A finding may carry several codes.

## 4.1 Projected ECOS-F sequence (F:8–F:13)

| Area | Recorded scope (BRIEF) | Status at 2026-11-27 | Disposition |
|---|---|---|---|
| **ECOS-F:8 Understanding Services** | IA-05, B-10, R-2; first tranche producing Understanding Artefacts; Deterministic Replay and Engram Boundaries closure-critical (BRIEF L150–193) | Not opened. Discovery/query certified (M-4) and exercised by the demo fabric; understanding artefacts do not exist; understanding provider architecture unowned | **2, 4, 5** — partially satisfied substrate; integration work to consume certified discovery/seam/admission; new capability for understanding artefacts themselves. **Recommended first reopening tranche (§5)** |
| **ECOS-F:9 Runtime & Lifecycle Services** | Runtime services, lifecycle, stimulus, projections, scheduling, distributed discovery, operational execution; RE-EVALUATE engine deferred from :7:3 (BRIEF L195–224; CR L115–116) | Not opened. Governed runtime execution + deterministic replay demonstrated (demo); RE-EVALUATE engine still owed; distributed discovery bounded single-node | **2, 4, 5, 6** — RE-EVALUATE is a concrete owed item; broader runtime scope overlaps FCQR SI-1 (Distributed Runtime, DA-FC-03/04) which awaits its own commission — coordinate, do not duplicate |
| **ECOS-F:10 Platform Surfaces** | Configuration, deployment, platform shape, topology invariance, authentication, secrets, external surfaces, packaging (BRIEF L226–261) | Not opened. Operator/developer/end-user surfaces exist, demonstration-grade and "live today" (AD-REV §2.1); deployment/auth/secrets/packaging untouched; external delivery authority-reserved (FC-2) | **2, 4, 6, 7** — external-surface polish belongs to product/DX streams (FC-2, FC-4, SI-4); deployment/auth/secrets remain ECOS-F:10 with governance-significant authority concerns (BRIEF L257–261) |
| **ECOS-F:11 Advanced Repository Capabilities** | OP-1, OP-2, OP-4, OP-5, general enumeration, registry mode, repository operations; "the Repository Operations Authority for the entire platform" (BRIEF L263–294; C7 EX-5/6/7) | Not opened; OP-1..OP-16 confirmed absent | **5, 6** — pure new-capability work; parallel option after T1 (DECOR P-EXT-03) |
| **ECOS-F:12 Deferred / Pause-Lifted Capabilities** | Concurrency, sharding, snapshot runtime, identity, B-13; materialises only on recorded pause lift (BRIEF L296–344; DECOR P-EXT-03/P-OPP-04) | Conditional; all thirteen standing pauses unlifted (ACT L278–295) | **6 only** — cannot be scheduled without pause-lift authority acts; "Conditionally Activated, not Probably Never Needed" (BRIEF L332–344) |
| **ECOS-F:13 Integration, Hardening & Certification** | Cross-family integration, whole-register conformance, CP-F, programme repository truth, final validation, programme completion (BRIEF L346–380) | Not opened. Partially pre-absorbed: RA performed integration/certification of the registry-architecture surfaces and demonstrated whole-estate validation gates; ECOS-F programme-level CP-F does not exist | **2, 4, 5, 6** — the RA corpus and D-CON models provide the certification machinery; CP-F remains an ECOS-F programme-completion act |

## 4.2 Dormant successor topology (ECOS-G/H/I)

| Tranche | Recorded scope (PMAP §3 L42–51) | Status | Disposition |
|---|---|---|---|
| **ECOS-G** — Provider Expansion: Data & Flow | Database connectivity; interpolators; pipes; deps ECOS-D | Not opened; charter not generated | **4, 5, 6, 7** — requires its own charter; MUST consume the admission pipeline + identity + provenance (§3.1); database-connectivity substrate already exists (three certified persistence providers) but provider *expansion* is new capability. Sequencing: after the admission reconciliation (C-1) is commissioned, not before |
| **ECOS-H** — Provider Expansion: Identity & Trust | Authentication & identity; service accounts / "on behalf of"; deps ECOS-D | Not opened | **4, 5, 6, 7** — highest doctrine-collision risk of the topology (identity and trust are the most settled surfaces in the corpus); requires an explicit consume-only charter posture and probably a pre-charter doctrine-impact review. Sequence late |
| **ECOS-I** — Plugin Formalisation, Second Pass | Capture protocol/interface evolution from ECOS-E..H, resolve deltas, re-pin plugin architecture as frozen surface; deps ECOS-E..H all closed | Not opened | **3 (partially superseded), 6, 7** — the RA corpus (ADR-0151..0159, FROZEN) already re-pinned the identity/addressability/admission/trust/provenance/family surfaces; ECOS-I's residual purpose is the *provider/plugin* interface delta from ECOS-G/H, so it remains valid but narrower than originally framed, and is strictly downstream of G/H |

## 4.3 Work moved to successor governance streams (not ECOS)

| Item | Recorded destination |
|---|---|
| F3 entry-point version carrier gap | Separate architecture/realisation governance stream (LAT-FINAL §6; RA-CLOSURE §4) |
| A1 Scena run-ID semantics; A4 versionless invocation | Resolution/consultation work, routed forward (RA-CLOSURE §4) |
| Q1 loader/discovery security-gate naming | Optional future doctrine act (CHO-FINAL §6) |
| RQ-D-3 XM8 pinning of new modules | Optional operational follow-up (CHO-FINAL §6) |
| ED-29/ED-30 residue → Families ADR scope | ADR-FAM-01/02 Wave 3, not commissioned (RBRIEF §4) |
| FC-1 Lattice Distributed-Fabric Evolution | Future Lattice Programme (FCQR Stream F) |
| FC-2 External Demonstration Delivery | Product Strategy (FCQR Stream F) |
| FC-3 Presence Experience Expansion | Presence Roadmap |
| FC-4 DX Maturation | DX Programme (SI-4) |
| DA-FC-03/04 distributed runtime, MeshPropagation | Future Distributed Runtime Programme / Runtime Architecture Review (SI-1) |
| DA-FC-14 `_error_payload` recursion | Runtime Hardening — highest active FCQR item (FCQR-CS §3) |
| DA-FC-15/16/17/18 | Demonstration Programme / Governance Monitoring / **CLOSED (XM8 re-freeze executed)** / Architecture Authority |
| B1..B17 legacy §B items | Unchanged external owners (PDR §B) |

**ECOS owns none of the FCQR catalogue** (FCQR-OPEN §Register Determination).
ECOS reactivation itself is FC-5, routed to the ECOS Authority — i.e. the act of
reading this report and deciding is the FC-5 disposition event.

---

# 5. Successor Tranche Recommendation

## 5.A Recommended programme posture

**Reopen ECOS** via a single restart authority act (restoring OPEN · INTER-TRANCHE
per FM-M5; `PROGRAMME-RESTART-ECOS-01`), then open **one** tranche: a revised,
integration-first **ECOS-F:8** — *Understanding Services on the Certified Registry
Architecture* — under a narrowed authority scope.

Why this shape:

- ECOS-F:8 is the recorded reactivation point: "ECOS-F:8 AVAILABLE FOR FUTURE
  REACTIVATION BY AUTHORITY ACT" (ACT L260–276) and the dormancy marker's stated
  successor posture (DORM §Reason, "remaining tranche topology … and potential
  reactivation remain live authority options").
- The highest-value and lowest-risk remaining work is consumption of the certified
  surfaces (RBRIEF §5); understanding services sit directly on the certified
  discovery/seam/admission machinery and produce the first *new* artefact class
  since ECOS-F:7 — the cleanest possible exercise of the consumption contract
  before provider expansion (ECOS-G) multiplies artefact classes.
- Opening ECOS-G or ECOS-H first would run provider expansion through the
  unreconciled admission mapping (C-1) — the exact bypass risk the corpus
  prohibits. Opening a *new* successor programme would duplicate recorded ECOS
  topology and orphan the ECOS-F programme-completion track (F:13/CP-F).

Alternatives considered and rejected: *remain dormant* (leaves owed items —
RE-EVALUATE engine, CP-F — ungoverned while every other stream advances past
ECOS); *open ECOS-G first* (premature before C-1 reconciliation; ECOS-G's own
dependency structure doesn't require it); *new successor programme* (loses the
recorded topology and lineage posture without evidence of need).

## 5.B Recommended authority scope (for the restart act + tranche commission)

1. Restart act consumes `programme-dormancy.md`, cites R1 (direct authority
   direction) and/or R3 (remaining ECOS-scope work required and unconsumable
   elsewhere — evidence: §4 of this report), records `PROGRAMME-RESTART-ECOS-01`,
   destination OPEN · INTER-TRANCHE.
2. Tranche scope: **consume-only integration** on the certified surfaces plus the
   understanding-services capability itself; every realisation activity traces to
   D-CON-1 (Realisation Activities, not Architecture Activities).
3. Standing posture carried unchanged: thirteen ECOS-F standing pauses (DECOR
   P-CON-01); P-CON-02..P-CON-07; ADR-RX-01; XM8 freeze at digest `c9561e06…`
   (re-frozen 2026-11-25 — successor work pins new modules only via a separate
   ruling per RQ-D-3); O-R10 binding; DP-7 claim boundary; B1–B9; certified-corpus
   freeze (ADR-0151..0159 — new architecture work requires separate commission).
4. Authority grants explicitly reserved to the Authority: any doctrine contact
   (CR-3: route to Authority and pause); any designation-vocabulary amendment
   (C2); any pause lift; any ADR-0154 D-10 migration item (OB-2/OB-4/OB-7).

## 5.C Recommended tranche objectives

1. **Baseline verification** — confirm estates at preservation commits; re-run
   accepted validation gates on the untouched estate (Lattice `go test ./...`,
   `registergen -verify`, `behaviourgen -verify`; Chorais unit/golden/pipeline/
   registry-inspection suites) so later deltas are attributable (RBRIEF §6).
2. **Registry-consumption reconciliation record** — produce the C-1/C-2/C-3
   mapping (store-seam admission ↔ named pipeline; discovery/query surfaces ↔
   ADR-0156 layers; trust consumption ↔ Layer A/B) as a routed, evidence-cited
   reconciliation record; classify every delta as authorised-behavioural-delta,
   conformant-by-absence, or route-to-Authority. No behaviour change in this
   objective.
3. **Understanding-services foundation** — the first Understanding Artefact class
   consuming certified discovery candidate sets + Registry Seam resolution +
   admission pipeline + PR-1..PR-6 provenance carriage, within the narrow charter
   boundaries the BRIEF advises (L184–193); Deterministic Replay and Engram
   Boundaries treated as closure-critical concerns per BRIEF L162–182.
4. **RE-EVALUATE engine disposition** — the engine deliberately deferred from
   ECOS-F:7:3 to ECOS-F:9 (CR L115–116): either implement within this tranche's
   scope if the Authority widens it, or record a formal re-route to the reopened
   ECOS-F:9 posture. (Decision input for the Authority; not self-assigned.)
5. **Housekeeping receipts** — record the resolution of dormancy-marker residual
   XM8 reconciliation (superseded by the executed re-freeze), promote the dormancy
   marker copy (owed records act, FC-6), and refresh the programme registry rows
   (§8.2) as part of the restart act.

## 5.D Explicit non-objectives

- No redesign, amendment or reinterpretation of identity, versioning,
  addressability, admission, provenance, trust, or seam resolution (certified,
  immutable per commission).
- No discovery expression grammar, no visibility-policy grammar, no discovery
  runtime construction beyond the existing ECOS-F:6 surfaces' classification
  (ADR-0156 D-5/D-10 route grammar to future authority acts).
- No federation runtime, no family constructs, no cross-domain resolution
  (RA corpus exclusions; PL-6/PC-9 family pathway stages uncommissioned).
- No trust propagation in any form; no remote verdict satisfying local evaluation.
- No identity aliases, no silent defaults, no designation-vocabulary widening.
- No provider onboarding (ECOS-G scope) in this tranche.
- No productisation, DX maturation, external demonstration delivery, networked
  demonstration (FC-2/FC-3/FC-4/DA-FC-15 — own streams).
- No distributed-runtime work (SI-1 owns DA-FC-03/04; single-node Lattice posture
  stands).
- No OP-1..OP-16 persistence expansion (ECOS-F:11 scope).
- No standing-pause lifts; no frozen-corpus edits; no historical-record mutation
  (additive discipline only).

## 5.E Governance boundaries

- ECOS-F:8..F:13 projections from the 2026-11-20 interpretive brief are planning
  baselines, not live work items; only the tranche opened by authority act is live
  (RBRIEF §7 red flag).
- All new implementation is Realisation Activity tracing to D-CON-1 CR-1..CR-9
  (session-log §24; D-CON-1 §5/§6).
- Concerns discovered during work are routed (existing surface → limitation →
  routed concern), never patched around doctrine (RBRIEF §8.5; commission rule).
- ECOS-G/H/I remain NOT OPENED; topology amendments require recorded authority
  (PMAP §5).
- FCQR items are not ECOS-owned; ECOS draws from the register but dispositions
  belong to successor authorities (FCQR-OPEN §Register Determination).

## 5.F Commission candidates (for Authority selection)

| Candidate | Purpose | Depends on |
|---|---|---|
| K-1 Restart act (`PROGRAMME-RESTART-ECOS-01`) | Restore OPEN · INTER-TRANCHE; acknowledge re-freeze + FCQR posture | Nothing — immediately available |
| K-2 ECOS-F:8 tranche commission (revised charter: integration-first) | Open the recommended tranche | K-1 |
| K-3 Admission-reconciliation mini-commission (C-1 mapping) | Produce the reconciliation record before any provider/understanding ingestion work | K-2 (or standalone within K-2 as objective 2) |
| K-4 ECOS-G charter generation | Data & flow provider expansion | C-1 reconciliation + ECOS-F:8 pattern established |
| K-5 ECOS-H charter generation (with pre-charter doctrine-impact review) | Identity & trust provider expansion | ECOS-G closure (per deps) |
| K-6 Families ADR Wave 3 commission (ADR-FAM-01/02 pathway stages PL-6/PC-9) | Family governance/federation realisation | Separate authority; independent of ECOS tranche sequence |
| K-7 ECOS-F:11 charter (repository operations) | OP-1..OP-16 family | Parallel option after first tranche (DECOR P-EXT-03) |

---

# 6. Authority Decision Inputs

Decisions the Authority owns, with the evidence each rests on:

1. **Reopen ECOS or remain dormant?** — Dormant leaves owed items (RE-EVALUATE
   engine, CP-F, F:8–F:13) ungoverned; reopening has a defined, cheap path (K-1 +
   K-2). R2 does not hold (§1.2); use R1 and/or R3. Evidence: DORM §Restart
   conditions; ACT §Successor Recommendation (ALPHA-DEMO was a separate-programme
   recommendation that "shall not implicitly alter … the dormant state of ECOS",
   ACT L297–312); FCQR-CS §4 (G-7 invalid as work grouping).
2. **If reopening: ECOS-F:8-first vs ECOS-G-first?** — §5.A reasoning; C-1
   reconciliation sequencing argument (§3.2, §5.F).
3. **RE-EVALUATE engine: into F:8 or re-route to F:9?** — deferred by :7:3 (CR
   L115–116); the only ECOS-F work item explicitly owed to a specific successor
   tranche.
4. **XM8 pinning posture for new modules** — RQ-D-3 optional hardening; freeze
   digest current at `c9561e06…` (FCQR-CS §5).
5. **Stale registry row repair** — REGISTRY-ARCHITECTURE row in
   `.fugue/programmes/INDEX.md` still shows OPEN · ACTIVE-TRANCHE (RA-TAX:2,
   refresh 50) against a state domain recording FORMALLY CLOSED; R-4: state domain
   wins; a registry refresh under R-2 is owed at the next state-changing act.
6. **Dormancy-marker promoted copy** — promotion "pending as a records act"
   (DORM L6–7; owed per OI-2/FC-6).
7. **`tree-sitter-chord` commissioning status** — Unknown; if it was uncommissioned
   work, it needs either a ratifying note or routing as an independent tooling
   stream (§8.2).
8. **`uv.lock` and working-tree ephemera disposition** — §43.2 left final
   disposition to the Authority.
9. **A1/A4/F3/Q1 stream ownership** — which authority adopts each routed stream
   (currently owned by no active programme).
10. **Whether F:12 pauses are ever lifted** — determines whether ECOS-F:12
    materialises or ECOS completes without it (P-OPP-04 permits the latter).

---

# 7. Proposed Opening Commission Draft

> **DRAFT — NOT ISSUED — NOT APPROVED.** This draft is a planning artefact for
> Authority consideration. It grants nothing, opens nothing, and has no effect
> until issued and recorded as an authority determination. Wording is the
> executor's proposal; the Authority may amend or reject any part.

```text
PROPOSED AUTHORITY DETERMINATION — DRAFT
ID: [AUTHORITY-ECOS-RESTART-01] (numbering by Authority)

1. PROGRAMME: ECOS (ECOS-ecosystem-expansion)

2. ACTION: Programme Restart (FM-M5 DORMANT → OPEN · INTER-TRANCHE)

3. AUTHORITY BASIS: Programme Authority, acting on:
   (a) restart condition R1 — direct authority direction, and
   (b) restart condition R3 — evidence that remaining ECOS-scope work
       (understanding services; runtime & lifecycle owed item RE-EVALUATE;
       advanced repository capabilities; programme-level certification CP-F;
       dormant provider-expansion topology ECOS-G/H/I) is required and is
       not consumable by any other open programme (evidence: ECOS-F-post-
       closure-realignment-report-01 §4; FCQR successor initiatives SI-1..SI-4
       do not cover this scope).

4. DORMANCY RECORD CONSUMED: .fugue/state/ecos/programme-dormancy.md
   (PROGRAMME-DORMANCY-ECOS-01, 2026-11-22). Marker retired verbatim to
   programme records per FM-M5; PROGRAMME-RESTART-ECOS-01 recorded.

5. STATE ACKNOWLEDGED SINCE DORMANCY:
   - REGISTRY-ARCHITECTURE FORMALLY CLOSED 2026-11-26; certified realised
     architecture preserved (Chorais c588f9b7; Lattice 68f3ae61); adopted
     corpus ADR-0151..ADR-0159; D-CON-1/2/3 conformance models.
   - ALPHA-DEMO and DEMO-ALIGNMENT HISTORICAL; ALPHA READINESS = READY.
   - FCQR OPEN · ACTIVE · AUTHORITATIVE; XM8 re-frozen (digest c9561e06…).
   - ECOS register §E3 (XM8 hash reconciliation) resolved by the executed
     re-freeze; dormancy-marker residual updated by citation, not mutation.

6. GOVERNANCE IN FORCE (unchanged): thirteen ECOS-F standing pauses (DECOR
   P-CON-01); P-CON-02..07; ADR-RX-01; O-R10; DP-7 claim boundary; B1–B9;
   certified-corpus freeze (ADR-0151..ADR-0159); D-CON-1 stage discipline
   CR-1..CR-9; additive-records discipline.

7. NEXT CONSTITUTIONAL DECISION: reserved to the Authority — selection and
   opening of the first tranche (recommended: ECOS-F:8, revised integration-
   first charter per ECOS-F-post-closure-realignment-report-01 §5). No
   tranche opens by this restart act alone.

8. EXPLICIT NON-AUTHORISATIONS: no doctrine contact; no designation-vocabulary
   amendment; no pause lift; no discovery/federation runtime; no trust
   propagation; no identity aliases or silent defaults; no provider onboarding;
   no ECOS-G/H/I opening.

9. RECORDS ACTS DIRECTED (additive): registry refresh of the REGISTRY-
   ARCHITECTURE row (R-4 discrepancy noted); promotion copy of the ECOS
   dormancy marker (FC-6) executed at this act.
```

---

# 8. Risk and Governance Review

## 8.1 Risks to a reopening

| Risk | Assessment | Mitigation recorded in this report |
|---|---|---|
| Doctrine collision (successor work redesigning certified surfaces) | Highest-severity risk; the corpus prohibits exactly this | §5.D non-objectives; §5.E boundaries; D-CON-1 CR-3 route-and-pause; RBRIEF §7 red-flag list |
| Admission-path forking via legacy ECOS-F store-seam pattern (C-1) | Likely first encountered | Objective 2 reconciliation-before-extension sequencing |
| Discovery vocabulary confusion (C-2) | Medium | Boundary classification before extension |
| Scope-aggregation risk in F:9-style tranches | Recorded warning (BRIEF L218–224) | First tranche deliberately narrow (F:8, integration-first) |
| Stale projections treated as live work | Recorded red flag (RBRIEF §7) | §5.E boundary; only authority-opened tranche is live |
| Register-revision mismatch (rev 11 artefacts vs rev 12 generation) | Mechanical, bounded | §2.3 consumption rule; rev 11 supported for conformance |
| Suite-green residual (18,929 tests; Batch-M R2 / fastlane R3) | Pre-existing, not on demonstration or certified paths | Carried owners unchanged (PDR §A5/§B1/§B2); not ECOS-owned |
| Carried runtime defect DA-FC-14 (`sutarti/cli/client.py:35`) | Highest active FCQR item; "never trigger; never fix without authority" (FCQR-CS §3) | Outside ECOS scope; owning stream is Runtime Hardening |

## 8.2 Conflicts and discrepancies surfaced (per §5 Contradiction Handling)

```text
Conflict Detected — Registry row vs state domain (administrative)
Source A: .fugue/programmes/INDEX.md OPEN · ACTIVE-TRANCHE section (refresh 50,
          2026-11-25: REGISTRY-ARCHITECTURE active tranche RA-TAX:2)
Source B: .fugue/state/REGISTRY-ARCHITECTURE/active-tranche.md (Status:
          PROGRAMME FORMALLY CLOSED — AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01)
Reason: closure acts of 2026-11-26 postdate the last registry refresh; the
        registry write point (R-2) was not exercised at closure.
Resolution Status: Unresolved (administrative). Per R-4 the state domain is
        correct; this report consumes the state domain. A registry refresh is
        proposed at the next state-changing act (§6 item 5; §7 draft §9).
Confidence Impact: none on programme state (precedence rule resolves it);
        -0 otherwise.
```

```text
Conflict Detected — Dormancy-marker residual vs executed re-freeze (stale, not
contradictory)
Source A: .fugue/state/ecos/programme-dormancy.md §Unresolved populations
          ("XM8 hash reconciliation (register §E3, Expected Freeze Event at
          programme closure)")
Source B: .fugue/future/fcqr/FCQR-CURRENT-STATE.md §2/§5 (DA-FC-17 CLOSED;
          XM8 re-frozen 2026-11-25, digest c9561e06…)
Reason: the dormancy marker (2026-11-22) predates the re-freeze authority act
        (2026-11-25). The marker is a recording act and was correctly not
        mutated post-dormancy; the re-freeze supersedes the residual by later
        recorded authority.
Resolution Status: Resolved by later authority act (supersession by citation).
        The restart act should acknowledge it (draft §5). Confidence Impact: 0.
```

```text
Unknown — tree-sitter-chord commissioning provenance
Evidence: 11 commits 2026-11-24; no .fugue records in the repo; no matching
commission found in the governance material surveyed.
Resolution Status: Unresolved — routed to Authority (§6 item 7). No code,
identity, admission, trust or resolution surface is implicated; the risk is
confined to governance provenance of a tooling artefact.
```

## 8.3 Governance posture checks (mandatory rules compliance)

- No certified architecture redesigned; no settled ADR reopened — this report
  consumes them by reference only.
- No discovery runtime semantics, federation runtime semantics, trust
  propagation, new identity semantics, or identity aliases proposed anywhere.
- Fail-closed behaviour nowhere weakened; every limitation found is routed as a
  concern (C-1..C-6, §6 items), never patched around doctrine.
- All cited commits and adopted ADRs treated as normative.

## 8.4 Assumptions supporting the MEDIUM-confidence recommendation

1. That the recorded ECOS-G/H/I topology remains the Authority's preferred
   vehicle for provider expansion (it is the only recorded topology; PMAP §5
   allows amendment by authority).
2. That no authority act between 2026-11-25 and 2026-11-27 has consumed the ECOS
   dormancy record (none found in `.fugue/` surveys of 2026-11-26/27 activity).
3. That FCQR successor initiatives SI-1..SI-4 do not absorb understanding-services
   or repository-operations scope (their recorded scopes do not).
4. That ALPHA-DEMO's FC-5 routing intends the ECOS Authority decision to be
   informed by analysis of this kind (the routing names the destination, not the
   evidence base).

---

# 9. Conclusion

**What work already exists (do not rebuild):**

- The entire registry architecture: identity (canonical triple, fail-closed),
  addressability (locator/designation/reference), admission (named pipeline),
  trust (Layer A/B), provenance (PR-1..PR-6), Registry Seam resolution —
  realised, certified and preserved across Lattice `68f3ae61` and Chorais
  `c588f9b7` (RA-CLOSURE §2–§6; RBRIEF §2).
- The ECOS-F knowledge estate: register (rev 12 generated, rev 11 supported),
  43-class domain model, 259 invariants, three certified persistence providers,
  semantic engine, discovery/query (M-4), knowledge execution with governance
  doctrines D-1..D-7 (CR §Work-Unit Chain; ACT §Programme Position).
- Platform demonstration substrate: governed Chord execution, deterministic
  replay, operator/developer/end-user surfaces, runbook, evidence chain —
  ALPHA READINESS = READY (AD-DET §2; DA-DET §16).
- Governance machinery: D-CON-1/2/3 conformance pathways, FCQR, programme
  registry, XM8 freeze at `c9561e06…`.

**What work remains (ECOS-scope, ungoverned while dormant):** understanding
services (F:8), the owed RE-EVALUATE engine (F:9), deployment/authentication/
secrets/packaging platform surfaces (F:10 core), repository operations OP-1..OP-16
(F:11), conditional pause-lifted capabilities (F:12), programme-level certification
CP-F and whole-register conformance (F:13), provider expansion (ECOS-G/H/I), and
the admission/discovery/trust reconciliation mappings (C-1..C-3).

**What moved to successor governance streams (not ECOS):** F3 version carriers;
A1/A4 Scena semantics; Q1 doctrine naming; RQ-D-3 XM8 pinning option; Families
ADR Wave 3; distributed runtime (SI-1); demonstration evolution (SI-2); governance
debt bundle (SI-3); DX maturation (SI-4); external delivery (product strategy);
Lattice fabric evolution; presence expansion; XM8 re-freeze (**executed**);
CAND-0146 promotion; `_error_payload` hardening.

**Minimum authority action required to safely reopen execution:**

1. Issue the restart act consuming `programme-dormancy.md` under R1/R3
   (`PROGRAMME-RESTART-ECOS-01`) — restoring OPEN · INTER-TRANCHE, acknowledging
   the post-dormancy certified state (RA closure, Alpha readiness, FCQR, XM8
   re-freeze), directing the two additive records acts (registry row refresh;
   dormancy-marker copy promotion), and reserving the next constitutional
   decision.
2. Then — and only then — select and commission the first tranche (recommended:
   revised, integration-first ECOS-F:8) with an explicit consume-only authority
   scope, the reconciliation objective, and the non-objectives of §5.D.

No execution work of any kind occurs before act (1). Nothing in this report
executes, opens, or amends anything.

---

END OF REPORT
