# RESTART-BASELINE-01
## ECOS Restart Baseline — ECOS-F:POST-7-RESTART (Phase 1)

> Tranche: ECOS-F:POST-7-RESTART · Commission: RESTART-ECOS-01 · Date: 2026-11-27
> Status: FILED — restart baseline of record for the ECOS restart.
> Every posture below is validated against a recorded locator. Nothing in
> this record amends doctrine, ADRs or certified behaviour.

---

## 1. ECOS-F closure posture — VALIDATED

| Item | Posture | Evidence locator |
|---|---|---|
| ECOS-F:7 closure | CLOSED 2026-11-22; ECOS-F:7:0–:7:5 CLOSED; :7:5 CERTIFIED; :7:V-01 VALIDATED WITH OBSERVATIONS, ACCEPTED & CLOSED (observations V-F-1..V-F-5 non-blocking) | `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/ECOS-F-7-tranche-closure-determination.md` (ACT); `closure-record.md` (CR) |
| ECOS-F closure | ECOS-F CLOSED (ECOS-F:1..:7 all CLOSED); closure position upheld by CT-1-RECONCILIATION-DETERMINATION (2026-11-22) | ACT §Programme Position; CT-1 verbatim in `.fugue/history/ALPHA-DEMO/programme-charter.md` §3–§4 |
| CP-4 | ACHIEVED AND VALIDATED (Knowledge Execution Certification, CP4-C1..CP4-C8 all CERTIFIED PASS, zero component failures; independently validated — four fresh SD-1 chains, 0 blockers, 0 material findings, 0 sustained challenges) | ACT Final Determination; CR §Certification; :7:5 CP-4 certification reports; :7:V-01 validation reports (same directory) |
| M-5 | ACHIEVED AND VALIDATED — Knowledge Evolves Under Governance | ACT Final Determination; CR §Milestone Review (PASS) |
| Independent validation | COMPLETE — ECOS-F:7:V-01 independent validation accepted and closed; repository truth verified under independent challenge | ACT; CR §Validation |
| Certification estate | 42 fixtures, 22 seeds, 3 corpus runners; SD-1 restart chain 11 phases; three-provider agreement (Filesystem, SQLite, PostgreSQL); verification posture 21 packages PASS fresh (`-count=1`); `registergen -verify` PASS; `behaviourgen -verify` PASS (Register Revision 11 unchanged at closure) | CR §Capability Summary; superseded prior-tranche copy `ECOS-F/state/prior-tranche-ECOS-F-7-superseded.md` |
| Dormancy at closure | ECOS PROGRAMME DORMANT upon :7 closure — no active ECOS tranche/work units/milestone execution; dormancy ≠ abandoned/superseded/retired/closed; ECOS-F:8 available for future reactivation by authority act | ACT §Dormancy determination; DORM (preserved copy) |
| Standing pauses | Thirteen ECOS-F standing pauses UNLIFTED, carried through dormancy | ACT §Programme Position |
| Governance in force at closure | Doctrines D-1..D-7 (incl. Assessment Never Grants); P-CON-01..P-CON-07; ADR-RX-01; O-R10; DP-7 claim boundary; B1–B9; Register Revision 11 governing | DORM §Governance position |
| Owed item from :7 | RE-EVALUATE execution machinery deliberately deferred to ECOS-F:9 (WHAT/HOW separation) | CR §Capability Summary; prior-tranche |
| ECOS-F Part-II planning baseline | ECOS-F-P-01 ratified: D-1 tranche table (F:8 Understanding Services … F:13 Integration, Hardening & Certification → CP-F); D-2 milestones M-6..M-9 | `ECOS-F/ECOS-F-P-01-acceptance-determination-and-programme-definition-ratification.md` D-1/D-2 |
| Interpretive baselines (NOT authority direction) | `ECOS-F-authority-brief-remaining-programme-interpretation.md` (five-track structure; BRIEF); `ECOS-F-post-closure-strategic-assessment.md` (pre-:7; OP-1..OP-16 absent/deferred) | Both files, ECOS-F/ (self-declared classification) |
| Dormant successor topology | ECOS-G (data & flow providers) / ECOS-H (identity & trust providers) / ECOS-I (plugin second pass; deps ECOS-E..H) — NOT OPENED, charters not generated | `ECOS-ecosystem-expansion/programme-map.md` §3, §5 |

## 2. Registry Architecture closure posture — VALIDATED (normative)

| Item | Posture | Evidence locator |
|---|---|---|
| Programme closure | REGISTRY-ARCHITECTURE **FORMALLY CLOSED** 2026-11-26 — COMPLETE and CLOSED; both tracks COMPLETE/CLOSED/FINAL REVIEWED; no acceptance debt, no validation debt, no commissioned work open | `REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md` (EFFECTUAL UPON ISSUE); `-CLOSURE-REVIEW-01.md` |
| Final reviews | AUTHORITY-REAL-LAT-FINAL-REVIEW-01 (Lattice); AUTHORITY-REAL-CHO-FINAL-REVIEW-01 (Chorais) | programme-history/ (verbatim) |
| Preservation | Certified realised architecture preserved: **Chorais c588f9b7f21243fb3e15dc7464d3b52accf715db** (PC-0..PC-4 outputs, corpus, governance records); **Lattice 68f3ae61f70977a72ae80aa5e1a515fb2a293db3** (PL-1..PL-5 outputs, fixtures, validation suites) — verified by exact hash in the closure determination | CLOSURE-01 §8/§verification; state marker `state/REGISTRY-ARCHITECTURE/active-tranche.md` (regeneration note) |
| Adopted corpus | **ADR-0151** (Identity) · **ADR-0152** (Addressability) · **ADR-0154** (Admission Governance) · **ADR-0156** (Discovery) · **ADR-0157** (Trust & Provenance) · ADR-0153, ADR-0155, ADR-0158, ADR-0159 — normative, immutable absent a further authority act | CLOSURE-01; corpus at `docs/adr/` (Chorais/Lattice estates); D-CON catalogue |
| Conformance models | **D-CON-1** (registry conformance pathways; stage gates G-1..G-5; CR-1..CR-9 incl. CR-5 provenance monotonicity, CR-8 versioned contract changes, CR-9 authorised-behavioural-delta / conformant-by-absence classification) · **D-CON-2** · **D-CON-3** | `.fugue/work/adr-candidates/CAND-0161-registry-conformance-pathways-*.md` |
| Register revision | Contract register Revision 11 → **12** with full regeneration during RA; **Revision 11 remains supported for old-revision conformance exercise** | RA session-log §26 |
| Deliberately unrealised | No discovery runtime; no federation runtime; no family constructs — recorded exclusions, not omissions | RA-CLOSURE-REVIEW §5; RBRIEF §3 #11/#12 |
| Routed forward from RA | F3 (entry-point version carrier gap); A1 (Scena run-ID semantics); A4 (versionless invocation); Q1 (loader/discovery security-gate naming); RQ-D-3 (XM8 pinning of new modules) — independent governance streams, not closure blockers | CLOSURE-01 (state marker regeneration note); RBRIEF §4 |
| Certified surfaces summary | Canonical identity triple `namespace/name@version` (ADR-0151); identity-first addressability with locator/designation/reference tiers (ADR-0152); named admission pipeline Construct → Ingest → Validate → Arbitrate → Coerce (ADR-0154); Trust Layer A / Layer B structural separation, trust local and never propagated (ADR-0157); provenance PR-1..PR-6 carriage floor (ADR-0157 D-4..D-6); Registry Seam owns runtime resolution/arbitration/typed failures/fail-closed (ADR-0152 D-H; RA-CLOSURE §6) | Corpus ADRs as cited |

## 3. Alpha Demonstration + Demo Alignment closure posture — VALIDATED

| Item | Posture | Evidence locator |
|---|---|---|
| ALPHA-DEMO | HISTORICAL — MISSION ACHIEVED · COMPLETE · CLOSED · RETIRED (2026-11-25); tranches 1–3 CLOSED; post-closure ALPHA-DEMO:4 (Chord Assembly Graph Runtime Execution Enablement) ACCEPTED; 9/9 deliverable domains DELIVERED | AD-ALPHA-DEMO-PROGRAMME-REVIEW-01 (verbatim: `ALPHA-DEMO/programme-history/AUTHORITY-PROGRAMME-REVIEW-ALPHA-DEMO-01.md`) |
| DEMO-ALIGNMENT | HISTORICAL — MISSION ACHIEVED · COMPLETE · CLOSED · RETIRED (2026-11-25); O-1..O-6 ACHIEVED; CC-1..CC-7 SATISFIED | AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 (verbatim: `DEMO-ALIGNMENT/programme-history/`) |
| ALPHA READINESS | = READY, adopted as the formal terminal state | AD-AL5-WP2-REVIEW-01; DEMO-ALIGNMENT retired row (INDEX CLOSED · RETIRED) |
| Demonstrated capabilities relevant to ECOS | Governed runtime execution path with deterministic replay (`chorais run`, Chord assembly graph); operator/developer/end-user surfaces live but **demonstration-grade** ("shall not be interpreted as completion of the owning programme"); single-node truthfully bounded | AD-REV §2 AD-SC-3/4/11/12; AD-CH §6 AP-2/AP-6, §7 exclusions; AL4-REV §3.3 |
| Demo routing | FC-1..FC-9 + DA-FC-01..19 routed to FCQR; none owned by ECOS | AD-REV §7/§11; FCQR-CURRENT-STATE |

## 4. FCQR, XM8 and register-revision posture — VALIDATED

| Item | Posture | Evidence locator |
|---|---|---|
| FCQR | OPEN · ACTIVE · AUTHORITATIVE; 29 OPEN / 2 CLOSED | `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` §2 |
| XM8 | Re-frozen 2026-11-25, digest **c9561e06…** — resolves ECOS debt-register §E3 (XM8 hash reconciliation, freeze event expected at programme closure) and DA-FC-17 | FCQR-CS §2 (DA-FC-17 CLOSED), §5 |
| Highest active FCQR item | P1 = DA-FC-14 (`sutarti/cli/client.py:35` `_error_payload` recursion — never trigger/fix without authority), then DA-FC-18, DA-FC-15 | FCQR-CS §3 |
| ECOS reactivation in FCQR | "G-7 ECOS Reactivation" recorded **invalid as a work grouping** — reactivation is an ECOS-authority matter, not an FCQR work item | FCQR-CS §4 |
| Register revision | Rev 12 generation baseline for successor work; Rev 11 supported for conformance exercise only | RA session-log §26 |
| ECOS debt register §E3 | RESOLVED by the executed re-freeze (recorded by citation; the preserved dormancy copy is not mutated) | ECOS programme-debt-register §E3; FCQR-CS §5 |

## 5. Dormancy and restart posture — VALIDATED

| Item | Posture | Evidence locator |
|---|---|---|
| Dormancy record | PROGRAMME-DORMANCY-ECOS-01 (2026-11-22) retired from live state and preserved verbatim at `ECOS-ecosystem-expansion/PROGRAMME-DORMANCY-ECOS-01.md` (records act owed since dormancy — discharged by this restart) | Restart record §1 |
| Restart act | PROGRAMME-RESTART-ECOS-01 (2026-11-27) — DORMANT → OPEN · INTER-TRANCHE; R1 HOLD (direct authority direction), R3 HOLD (remaining ECOS-scope work required, unconsumable elsewhere — realignment report §4); R2 recorded NOT the basis | `ECOS-ecosystem-expansion/PROGRAMME-RESTART-ECOS-01.md` §2 |
| Post-restart state | OPEN · ACTIVE-TRANCHE — ECOS-F:POST-7-RESTART opened under the same commission | `.fugue/state/ecos/active-tranche.md` |
| Residual from dormancy resolved | "Lattice Tranche 7:1 uncommitted working state" — subsumed by the RA preservation (Lattice estate committed at 68f3ae61) | DORM §Residual; CLOSURE-01 §8 |
| Successor topology | ECOS-G/H/I remain NOT OPENED; topology amendments require recorded authority | programme-map §5 |

## 6. Certified capability inventory at restart (Phase 1 output 1)

Consumed exactly as realised; no reinterpretation:

1. **Identity** — canonical triple `namespace/name@version`; fail-closed
   version handling; conformance semantic, never syntactic (ADR-0151).
2. **Addressability** — identity-first resolution; locator / designation /
   reference tiers; designation references authority, never confers it
   (ADR-0152).
3. **Admission** — named pipeline Construct → Ingest → Validate →
   Arbitrate → Coerce; pre-resolution; never constructs candidate sets,
   selects, consults authority, or invokes capability (ADR-0154).
4. **Trust** — Layer A (authority trust, admission concern) and Layer B
   (use-posture evaluation, INV-2-owned) structurally separate; trust is a
   local evaluation posture, never propagated, never cached (ADR-0157).
5. **Provenance** — PR-1..PR-6 six-element chain; travels with records,
   never becomes trust; carriage floor in requirement form (ADR-0157
   D-4..D-6).
6. **Resolution** — Registry Seam owns runtime resolution, arbitration,
   typed failures, fail-closed behaviour (ADR-0152 D-H; RA-CLOSURE §6).
7. **Discovery (separation doctrine)** — discovery separated from
   admission; candidate knowledge construction, visibility substrate,
   expressions; discovery runtime deliberately unrealised in the RA
   estates (ADR-0156; RA-CLOSURE-REVIEW §5).
8. **ECOS-F:1..:7 estate** — realised structure (43/43 classes), executable
   semantics, discovery & query surfaces (`internal/discovery`,
   `internal/query` — ECOS-F:6), assessment runtime (B-11), determination
   runtime, persistence & status-evolution via the certified Store seam,
   evolution-candidate consumption (seven-gate fail-closed), certification
   corpus (42 fixtures / 22 seeds), CP-1..CP-4 floors, doctrines D-1..D-7.
9. **Demonstration estate** — governed runtime execution with deterministic
   replay; operator/developer/end-user surfaces (demonstration-grade);
   single-node bounded.

## 7. Certified behavioural guarantees at restart (Phase 1 output 2)

- **Fail-closed everywhere:** identity resolution, admission, trust
  evaluation, seam resolution and Store-seam persistence deny rather than
  default; denials persist nothing; round-trip byte-identity enforced.
- **Engines propose, governance decides:** assessment/proposal artefacts
  carry zero grant paths (Assessment Never Grants; Discovery Never
  Grants; Query Never Grants).
- **Trust never cached, evaluated at use** (INV-2-owned, Layer B);
  restart-stable and provider-stable.
- **Provenance monotonicity:** provenance chains extend, never rewrite
  (D-CON-1 CR-5).
- **Determinism:** proposal/assessment artefacts deterministic and
  provider-independent; deterministic replay demonstrated end-to-end.
- **Contract change discipline:** versioned contract changes only
  (D-CON-1 CR-8); conformance exercised per D-CON-1 stage gates.
- **Single-sourcing:** admission single-sourced per ADR-0154 D-1; one
  resolution path per Registry Seam.

## 8. Settled constraints (Phase 1 output 3)

1. Corpus freeze: ADR-0151..ADR-0159 immutable; new architecture work
   requires separate commission.
2. D-CON-1 stage discipline: all successor implementation commissions are
   Realisation Activities tracing to D-CON-1 and the relevant pathway
   document (RA session-log §24).
3. D-CON-2 / D-CON-3 conformance models in force as certified.
4. Thirteen ECOS-F standing pauses unlifted; P-CON-01..07 binding.
5. Doctrines D-1..D-7 in force (Schema ≠ Governance; Engines Propose;
   Trust Never Cached; Visibility Evaluated At Access; Discovery Never
   Grants; Query Never Grants; Assessment Never Grants).
6. Register Revision 12 generation baseline; Rev 11 conformance-only.
7. XM8 freeze digest c9561e06…; new modules require a separate pinning
   ruling (RQ-D-3 stream).
8. DP-7 claim boundary; O-R10 binding; ADR-RX-01 in force.
9. ECOS-G/H/I dormant; opening requires recorded authority (PDR;
   programme-map §5).
10. ECOS owns none of the FCQR catalogue (FCQR register determination).

## 9. Open routed concerns entering the restart (Phase 1 output 4)

Consumed by reference from the certified estate; ownership reviewed in
Phase 7 (`SUCCESSOR-BOUNDARY-REVIEW-01.md`):

| Concern | Routed from | Current owner posture |
|---|---|---|
| F3 entry-point version carrier gap | RA-CLOSURE §4; LAT-FINAL §6 | Independent stream, no active owner |
| A1 Scena run-ID semantics; A4 versionless invocation | RA-CLOSURE §4 | Independent stream, no active owner |
| Q1 loader/discovery security-gate naming | CHO-FINAL §6 | Optional future doctrine act |
| RQ-D-3 XM8 pinning of new modules | CHO-FINAL §6 | Optional operational follow-up |
| Families ADR Wave 3 (PL-6/PC-9; ED-29/ED-30 residue) | RBRIEF §4 | Not commissioned |
| FCQR SI-1..SI-4 (distributed runtime; external delivery; DX; presence) | FCQR-CS | Successor initiatives, external programmes |
| ECOS reconciliation contacts C-1/C-2/C-3 | Realignment report §3.2 | Consumed by this tranche (Phase 4 records) |
| XM8 §E3 | ECOS debt register | RESOLVED (re-freeze executed) |

## 10. Dormant successor topology (Phase 1 output 5)

- **ECOS-G — Provider Expansion: Data & Flow** (database connectivity;
  interpolators; pipes; deps ECOS-D): NOT OPENED, charter not generated.
- **ECOS-H — Provider Expansion: Identity & Trust** (authentication;
  identity; service accounts / "on behalf of"; deps ECOS-D): NOT OPENED.
- **ECOS-I — Plugin Formalisation, Second Pass** (capture protocol/interface
  evolution from ECOS-E..H; re-pin plugin architecture; deps ECOS-E..H all
  closed): NOT OPENED — residual purpose narrowed by the RA corpus
  (identity/admission/trust/provenance surfaces already re-pinned at
  programme level).
- Lineage posture preserved: ECOS → HITL-4 → GOV → RC (AD-1) — recorded,
  not executed.

## 11. Baseline statement

The certified baseline is **RESTART-READY**: ECOS-F:7 closure posture,
Registry Architecture closure posture, Alpha Demo closure posture and
FCQR posture are mutually consistent, all locators verified, and no
contradiction between the certified corpus and the ECOS-F capability
estate remains unresolved at baseline level — the three known doctrine
contact points (C-1 admission, C-2 discovery, C-3 trust) are reconciliation
contacts, not conflicts, and are formally recorded in Phase 4 without
behaviour change.

*End of RESTART-BASELINE-01.*
