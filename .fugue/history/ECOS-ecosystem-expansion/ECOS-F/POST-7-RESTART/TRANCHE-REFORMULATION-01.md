# TRANCHE-REFORMULATION-01
## ECOS-F Part-II Tranche Reformulation & Architectural Reconciliation — ECOS-F:POST-7-RESTART (Phases 3 + 5)

> Tranche: ECOS-F:POST-7-RESTART · Commission: RESTART-ECOS-01 · Date: 2026-11-27
> Status: FILED — authority-ready reformulated scopes for every unopened
> tranche. **No tranche is opened by this record.** Every revised scope is
> a draft for Authority selection; the Authority commissions or amends.
> Normative inputs: ADR-0151/0152/0154/0156/0157/0158/0159; D-CON-1/2/3;
> RA closure records. No reinterpretation permitted.

---

## 1. Verdict summary

| Tranche | Verdict | One-line basis |
|---|---|---|
| ECOS-F:8 Understanding Services | **SUBSTANTIAL REVISION** | Substrate consumed changed beneath it (certified discovery/seam/admission/provenance); integration-first re-scope required |
| ECOS-F:9 Runtime & Lifecycle Services | **SUBSTANTIAL REVISION** | Governed execution + deterministic replay demonstrated (demo); RE-EVALUATE still owed; distributed-runtime scope must not duplicate FCQR SI-1 |
| ECOS-F:10 Platform Surfaces | **SUBSTANTIAL REVISION** | Demo-grade surfaces exist ("not completion of the owning programme"); core platform work (deployment/auth/secrets/packaging) remains; polish split off to external streams |
| ECOS-F:11 Advanced Repository Capabilities | **MINOR REVISION** | OP-1..OP-16 unchanged and still absent; add provenance-monotonicity (CR-5) and contract-versioning (CR-8) constraints |
| ECOS-F:12 Deferred / Pause-Lifted Capabilities | **UNCHANGED** | Conditional by construction; pause-gated; no planning delta |
| ECOS-F:13 Integration, Hardening & Certification | **SUBSTANTIAL REVISION** | CP-F must certify against the RA corpus and D-CON models, not re-derive conformance |

No tranche is SUPERSEDED. F:12's optional non-materialisation posture
(P-OPP-04) stands.

## 2. Phase 3 — architectural reconciliation (A–E per tranche)

Classification vocabulary (commission): **A** consumes certified
architecture unchanged · **B** requires re-scope · **C** contains obsolete
assumptions · **D** contains unresolved doctrine contact · **E** contains
concerns requiring Authority review.

| Tranche | A | B | C | D | E |
|---|---|---|---|---|---|
| F:8 | ✓ (consumes certified discovery/seam/admission/provenance) | ✓ (integration-first re-scope) | ✓ (Rev-11 surfaces; store-seam admission as the ingestion model; TRUST-USE-DECISION as the whole trust model) | ✓ (C-1, C-2 contacts — reconciled, routed in ECOS-CON-ADM-01/DIS-01) | ✓ (R-2/R-3 layer-classification questions; understanding provider ownership) |
| F:9 | ✓ (Registry Seam resolution; typed failures; fail-closed) | ✓ (runtime scope re-bounded; demo-proven capabilities not rebuilt) | ✓ (no-governed-execution-path assumption; distributed discovery as unbounded) | — (no unresolved contact) | ✓ (RE-EVALUATE placement; SI-1 coordination) |
| F:10 | ✓ (certified surfaces for anything touching admission/trust/identity) | ✓ (platform core vs demo polish split) | ✓ (no-external-surfaces assumption) | — | ✓ (auth/secrets/deployment = governance-significant authority, BRIEF watch item) |
| F:11 | ✓ (certified Store seam unchanged) | minor | — | — | — |
| F:12 | ✓ (none — conditional) | — | — | — | ✓ (pause lifts are authority acts) |
| F:13 | ✓ (D-CON-1 G-1..G-5, CR-1..CR-9 as the discipline) | ✓ (CP-F re-based onto corpus conformance) | ✓ (ECOS-internal conformance machinery assumption) | — | ✓ (corpus-freeze interaction: any new architecture finding must route, not amend) |

Doctrine contacts C-1 (admission), C-2 (discovery), C-3 (trust) were
formally recorded in Phase 4 (`ECOS-CON-ADM-01`, `ECOS-CON-DIS-01`,
`ECOS-CON-TRUST-01`) — classified, mapped, traced, routed, **no behaviour
changed**.

## 3. Reformulated scopes (drafts — not mandates)

### 3.1 ECOS-F:8 — Understanding Services on the Certified Registry Architecture (SUBSTANTIAL REVISION)

- **Revised scope**: first Understanding Artefact class consuming (i) certified
  discovery candidate sets, (ii) Registry Seam resolution, (iii) the named
  admission pipeline for artefact admission (per ECOS-CON-ADM-01 mapping),
  (iv) PR-1..PR-6 provenance carriage; Deterministic Replay and Engram
  Boundaries as closure-critical concerns; narrow charter boundaries
  (BRIEF watch item). Prerequisites: Phase 4 reconciliation records
  consumed as charter constraints; R-2/R-3 layer questions answered or
  ruled moot by Authority.
- **Dependency graph**: ECOS-F:7 (closed baseline) → ECOS-F:POST-7-RESTART
  (this tranche) → **ECOS-F:8** → (ECOS-F:9 consumption of understanding
  outputs). Consumes Lattice estate at preservation commit 68f3ae61.
- **Revised closure criteria**: understanding artefact class deterministic,
  grant-free, provenance-carried, admitted through the mapped admission
  surface; M-6 achieved; tranche certification extended from CP-4; D-CON-1
  realisation-activity traceability complete (CR-4/CR-8).
- **Revised authority constraints**: corpus freeze; no discovery grammar
  (ADR-0156 D-10); no designation-vocabulary amendment; doctrine contact
  routes to Authority and pauses (CR-3); Rev 12 generation baseline.
- **Revised non-objectives**: no discovery runtime construction; no
  provider onboarding; no interpretation produced by discovery; no
  discovery expressions persisted as references.

### 3.2 ECOS-F:9 — Runtime & Lifecycle Services (SUBSTANTIAL REVISION)

- **Revised scope**: **RE-EVALUATE engine** (owed from :7:3 — implement or
  formally re-route; Authority decision); lifecycle machinery (stimulus,
  scheduling, projections) consuming the demonstrated governed execution
  path rather than rebuilding one; SI-1 boundary: no distributed-runtime
  work (single-node posture stands; DA-FC-03/04 owned by the future
  Distributed Runtime Programme).
- **Dependency graph**: ECOS-F:8 (understanding inputs) → **ECOS-F:9**;
  consumes FCQR SI-1 as a boundary, not a scope.
- **Revised closure criteria**: RE-EVALUATE disposition recorded and
  executed; lifecycle machinery operational on the certified seam; M-7
  achieved; explicit acceptance boundaries recorded (BRIEF watch item —
  scope-aggregation risk).
- **Revised authority constraints**: A1/A4 Scena classifications are prior
  recorded positions, not open questions; no runtime-level trust caching;
  no federation runtime.
- **Revised non-objectives**: no distributed runtime; no mesh propagation;
  no scheduler-driven trust decisions.

### 3.3 ECOS-F:10 — Platform Surfaces (SUBSTANTIAL REVISION)

- **Revised scope**: platform core that demonstrably does not exist —
  deployment posture, configuration, authentication, secrets, packaging,
  topology invariance — consuming certified surfaces for anything touching
  admission/trust/identity; demo-grade surfaces (operator/developer/
  end-user) consumed as existing, not rebuilt; external-surface polish
  (FC-2, FC-4, SI-4) explicitly out.
- **Dependency graph**: ECOS-F:9 → **ECOS-F:10**.
- **Revised closure criteria**: platform consumable (M-8) on a
  production-grade posture; auth/secrets/deployment each carry an explicit
  authority ruling before implementation (governance-significant authority
  — BRIEF L257–261).
- **Revised authority constraints**: external delivery authority-reserved
  (FC-2); XM8 pinning of new modules requires an RQ-D-3 ruling; no
  registry-authority expansion (surfaces never grant themselves
  admission/resolution/trust powers).
- **Revised non-objectives**: no demo polish; no productisation; no
  networked demonstration (DA-FC-15).

### 3.4 ECOS-F:11 — Advanced Repository Capabilities (MINOR REVISION)

- **Revised scope**: OP-1, OP-2, OP-4, OP-5 + general enumeration +
  registry mode + repository operations on the certified Store seam —
  unchanged from planning; **added constraints**: D-CON-1 CR-5 provenance
  monotonicity (chains extend, never rewrite) and CR-8 versioned contract
  change only; Rev 12 baseline.
- **Dependency graph**: parallel-capable after the first post-restart
  tranche (DECOR P-EXT-03) → **ECOS-F:11**.
- **Revised closure criteria**: OP family realised, fixtured
  ("new semantics cost fixtures, not providers"), three-provider
  equivalence maintained.
- **Revised authority constraints / non-objectives**: no in-place semantic
  swaps; no unversioned contract change; no provider-set expansion
  (ECOS-G scope).

### 3.5 ECOS-F:12 — Deferred / Pause-Lifted Capabilities (UNCHANGED)

- Scope, dependencies, closure criteria, constraints: unchanged
  (conditional on recorded pause lifts; concurrency, sharding, snapshot
  runtime, identity, B-13). "Conditionally Activated, not Probably Never
  Needed" (BRIEF L332–344). P-OPP-04 permits programme completion without
  materialisation.

### 3.6 ECOS-F:13 — Integration, Hardening & Certification (SUBSTANTIAL REVISION)

- **Revised scope**: cross-family integration; whole-register conformance;
  **CP-F** — now defined as certification against the RA corpus
  (ADR-0151..0159) and D-CON-1/2/3 conformance models, consuming the
  certified validation machinery rather than re-deriving conformance;
  programme repository truth; final validation; programme completion act.
- **Dependency graph**: all ECOS-F tranches → **ECOS-F:13** → CP-F.
- **Revised closure criteria**: CP-F achieved and validated; M-9; all
  tranche claims true simultaneously (BRIEF L368–380); programme
  completion.
- **Revised authority constraints**: corpus freeze — any conformance gap
  discovered routes to Authority; it never amends the corpus; D-CON-1
  G-1..G-5 stage gates govern realisation sequence.
- **Revised non-objectives**: no new architecture activity; no doctrine
  amendment.

## 4. Objective disposition mapping (Phase 4 of the realignment vocabulary)

| Objective area | Disposition codes | Reading |
|---|---|---|
| Understanding services (F:8) | 2 partially satisfied · 4 integration · 5 new capability · 6 authority commissioning | Substrate exists; understanding artefacts do not |
| Execution services (F:9) | 2 · 4 · 5 · 6 | RE-EVALUATE concrete owed item; execution path demonstrated |
| Lifecycle services (F:9) | 5 · 6 | New capability on certified seam |
| Platform surfaces (F:10) | 2 · 4 · 6 + 7 (polish → FC-2/FC-4/SI-4) | Demo-grade exists; core remains |
| Repository operations (F:11) | 5 · 6 | Pure new-capability work |
| Ecosystem expansion (ECOS-G/H/I) | 4 · 5 · 6 · 7 | Own charters; G after C-1 pattern established; H late (doctrine-collision risk); I narrowed by corpus |
| Deferred capability streams (F:12) | 6 | Pause-gated only |
| Provider onboarding (ECOS-G) | 7 → ECOS-G | Excluded from ECOS-F entirely |
| Integration & certification (F:13) | 2 · 4 · 5 · 6 | Machinery exists in corpus; CP-F is the ECOS-F act |

## 5. Registry-consumption constraints inherited by every reformulated scope

Per `ECOS-F-post-closure-realignment-report-01.md` §3.1 (consumed by
reference) and the Phase 4 records: identity `namespace/name@version`
unchanged; addressability via locator/designation/reference; admission via
the mapped pipeline (ECOS-CON-ADM-01); trust Layer-B-only consumption
(ECOS-CON-TRUST-01); provenance PR-1..PR-6 carriage with CR-5 monotonicity;
resolution exclusively via the Registry Seam; discovery via ADR-0156 layer
classification (ECOS-CON-DIS-01). No successor scope duplicates, bypasses
or partially reimplements any of these — and where historical ECOS surfaces
sit close to a corpus surface, the Phase 4 records are the classification
of record.

*End of TRANCHE-REFORMULATION-01.*
