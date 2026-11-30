# DECOR — ECOS-F:10 Platform Surfaces

> DECOR anchor: **DECOR-ECOS.F-10 (ECOS-F:10 Tranche Activation)**
> Tranche: ECOS-F:10 · Programme: ECOS (ECOS-ecosystem-expansion)
> Opened 2026-11-30 under **AUTHORITY-ECOS-F-10-OPENING-01** (EFFECTUAL
> UPON ISSUE). Charter baseline: the opening determination is the mandate
> — provenance **TIER-3**; this tranche's opening record (session-log.md)
> is the charter-of-record (no successor charter was left by ECOS-F:9 —
> lifecycle gap). Five-section DECOR per the Fugue DECOR model; no
> category omitted. This DECOR does not open work units and does not lift
> pauses.

---

## 1. Design

**Mandate.** Establish the operational platform surfaces required for
governed operation of the already-certified capability estate — defining
and realising Deployment, Configuration, Authentication, Secrets,
Packaging and related operational surfaces (act §3). The tranche is not
responsible for creating new reasoning capability (act §3). The validated
capability estate — Understanding (F:8, M-6 ACHIEVED), RE-EVALUATE and
Lifecycle (`ecos/reeval`, `ecos/lifecycle`; F:9, M-7 ACHIEVED) — is
consumed, not redefined (act §6; F10-R-1 required response).

**Governing question (act §4).** "Can the validated capability estate be
safely deployed, configured, operated and governed?"

**Scope (at activation).** The mandate objectives TO-1..TO-7 (act §5):
operational deployment model (TO-1); configuration model (TO-2);
secrets-handling requirements (TO-3); authentication and operational
trust boundaries (TO-4); packaging and distribution requirements (TO-5);
operator-facing platform surfaces (TO-6); preservation of all certified
architectural boundaries established by F:8 and F:9 (TO-7). **No work
unit is commissioned by the opening act** — ECOS-F:10:0 is NOT OPENED;
successor work units (including any opening/scope-definition review unit)
are PROPOSED, NONE OPENED, pending Authority commissioning.

> Update 2026-11-30: AUTHORITY-ECOS-F-10-0-COMMISSION-01 commissioned
> ECOS-F:10:0 — Platform Surface Definition Review — OPEN FOR EXECUTION
> (review only, no implementation authorised); the "no work unit
> commissioned" posture above records the superseded opening-act state.

**Exit expectations.** The opening review activities to be commissioned
by the Authority define the authoritative scope, boundaries, work-unit
structure and the final milestone wording. Expected milestone: **M-8
Platform Operational Readiness** (act §9) — final milestone definition
remains an F:10 responsibility and is NOT established by the opening
act. Eventual tranche closure follows the programme pattern
(specification → realisation → certification → independent validation →
closure act) and is an Authority act; this tranche does not close itself.

**Programme outcomes supported.** The M-8 "operational realisation"
pathway of the ECOS-F completion route (PATH-01 §1 F:10 line; the
programme transition "Capability Realisation → Operational Realisation",
act §10); consumption of the F:8 → F:9 → F:10 mandatory sequence;
preservation of the five-track BRIEF programme shape converging at F:13
(F:10 platform surfaces, F:11 advanced repository operations, F:12
conditional — Foundational Completion Review Domain, F:13 convergence);
CP4-C1..CP4-C8 floor preservation via TO-7.

### Non-Goals

- No re-opening of Understanding (act §6).
- No re-opening of Re-Evaluation (act §6).
- No re-opening of Lifecycle (act §6).
- No modification of M-6 (act §6).
- No modification of M-7 (act §6).
- No creation of distributed execution (act §6; SI-1 boundary — DA-FC-03/04
  route to a future Distributed Runtime Programme).
- No lifting of F:12 pauses; no realisation of F:12 candidate
  capabilities — Identity, Snapshot Runtime, Sub-Lattice Realisation;
  interactions may be identified but not realised (act §6, §8).
- No revisiting of CP-4 conclusions (act §6).
- No new reasoning capability (act §3).
- No trust persistence/propagation in any operational design (use-time
  evaluation only — ECOS-CON-TRUST-01 lineage; F10-R-2 required
  response: secrets protect operation, secrets do not create trust).

## 2. Extensions

**Work streams authorised at activation.**

| Work unit | Scope | Source |
|---|---|---|
| None | No work unit is commissioned by AUTHORITY-ECOS-F-10-OPENING-01; the tranche is opened with mandate, objectives and risk register only | Opening act (§10 opens the tranche; no work-unit commission) |
| ECOS-F:10:0 (candidate) | Opening/scope-definition review — PROPOSED, NOT OPENED; to be commissioned by the Authority | Inherited (programme pattern precedent: each F:9.. successor tranche began with an opening review unit) |
| ECOS-F:10:0 | Platform Surface Definition Review — scope/boundary/milestone definition (D-1..D-8; Q1..Q8; review only, no implementation) | Authorised — AUTHORITY-ECOS-F-10-0-COMMISSION-01 Determination ("OPEN FOR EXECUTION") |

> Update 2026-11-30: AUTHORITY-ECOS-F-10-0-COMMISSION-01 commissioned
> ECOS-F:10:0 — OPEN FOR EXECUTION; the "None" row above records the
> superseded opening-act posture.
>
> Update 2026-11-30 (execution): ECOS-F:10:0 executed same day —
> review-only, read-only; D-1..D-8 + execution record filed;
> AC-10-0-1..10 self-assessed PASS 10/10, SC-1..5 MET 5/5;
> REGENERATION GATE PASS; posture EXECUTED — AWAITING AUTHORITY
> REVIEW.
>
> Update 2026-11-30 (acceptance): AUTHORITY-ECOS-F-10-0-REVIEW-01 —
> ECOS-F:10:0 **COMPLETE · ACCEPTED**; AD-2..AD-10 adopt the PS
> taxonomy, I/E/PB boundary estate, C/S/X model, X-1..X-9 catalogue,
> F:10/F:12 matrix, operator model, risk register F10-R-1..R-10,
> refined M-8 direction (incl. M8-11/M8-12 — milestone NOT ratified,
> RV-1) and tranche structure :10:1..:10:5 + :10:V-01; reservations
> RV-1..RV-5 standing; :10:1 Boundary Ratification next (PROPOSED,
> NOT OPENED).
>
> Update 2026-11-30: AUTHORITY-ECOS-F-10-1-COMMISSION-01 commissioned
> ECOS-F:10:1 — Boundary Ratification — OPEN FOR EXECUTION (ratification
> scope only; no executable surface).
>
> Update 2026-11-30 (execution): ECOS-F:10:1 executed same day —
> D-1..D-6 + execution record filed; RATIFY all (0 AMEND / 0 REJECT);
> RV-1..RV-5 dispositioned (SP-3/SP-4 strengthened); M-8 candidate
> verbatim from :10:0 D-7 §2; M8-1..M8-12 ratified incl. mandatory
> M8-11/M8-12; EV-10-B/X/I/O evidence architecture; :10:2 READY WITH
> CONDITIONS (RC-1..RC-4). AC-10-1-1..8 PASS 8/8, SC-1..5 MET 5/5;
> lattice clean at ed01f50 (F:9 estate committed — F10-R-5 precondition
> cleared); REGENERATION GATE PASS; :10:1 EXECUTED — AWAITING AUTHORITY
> REVIEW (AUTHORITY-ECOS-F-10-1-REVIEW-01 next).
>
> Update 2026-11-30 (acceptance): AUTHORITY-ECOS-F-10-1-REVIEW-01 issued
> same day — :10:1 COMPLETE · ACCEPTED (AD-1); boundary estate ratified
> (AD-2..AD-8: PS-1..PS-8 incl. PS-6/PS-8 permanent; PB-2..PB-5
> Cornerstone Boundary Constraints; C/S/X; X-1..X-9 normative;
> F10-R-1..R-10; operator estate); M-8 RATIFIED unchanged (AD-9) with
> M8-1..M8-12 official acceptance model (AD-10) and M8-11/M8-12
> mandatory (AD-11); EV-10-B/X/I/O + VT-10-1..8 adopted (AD-12);
> RV-1 CLOSED, RV-3→SP-3 and RV-4→SP-4 STRENGTHENED, RV-2/RV-5 CARRIED
> (RD-1..RD-5); F:10 READY for specification (AD-13).
>
> Update 2026-11-30 (commission + execution): ECOS-F:10:2 — Platform
> Surface Specification — commissioned by the Authority's direct
> execution directive following the review SD-1 (no separate commission
> document; basis recorded) and executed same day — D-1 configuration
> spec, D-2 packaging/distribution spec (SP-3 discharged, RT-1..RT-9),
> D-3 deployment spec (SI-1 preserved), D-4 authentication/secrets spec
> (PB-2/PB-3 cornerstones), D-5 operations/observability spec (SP-4
> discharged, OBS-1..2), D-6 verification obligations (DX-1..9,
> VT-10-1..8, M8-1..12 producers), D-7 certification readiness model
> (CR-G1..G8) + execution record; specification-only; no implementation;
> :10:2 EXECUTED — AWAITING AUTHORITY REVIEW.
>
> Update 2026-11-30 (acceptance): AUTHORITY-ECOS-F-10-2-REVIEW-01 issued
> — :10:2 COMPLETE · ACCEPTED (AD-1); D-1..D-7 ratified (AD-2..AD-8);
> SP-3 and SP-4 fully discharged at specification level (AD-9/AD-10);
> specification estate complete and constitutionally consistent (AD-11);
> PB-2..PB-5 unweakened, future deviations from the cornerstone estate
> are constitutional findings (RF-10); :10:3 may proceed without further
> architectural discovery (RF-16).
>
> Update 2026-11-30 (commission + execution): AUTHORITY-ECOS-F-10-3-
> COMMISSION-01 issued — :10:3 Surface Realisation, the tranche's first
> implementation work unit. Executed same day: PS-1..PS-8 realised in
> lattice/internal/platform/ in the mandated sequence (configuration →
> packaging/distribution → deployment → authentication/secrets →
> operations/observability) with SP-3 (RT-1..RT-9) and SP-4
> (NonAssessmentMarker, refused-at-emission) discharged at realisation
> level; D-1..D-7 + execution record filed (D-6 28-entry traceability
> matrix); behavioural corpus 16 tests; go build/vet PASS, uncached
> go test ./... PASS (30 packages), REGENERATION GATE PASS; estate
> committed at 56a7f2f ("ECOS-F-10 surface realisation"); restrictions
> observed — no doctrine modification, no F:12, no distributed
> execution, no identity architecture, no SI-1 modification, no
> governance-equivalent records, no certified-surface bypass; D-7
> determination READY for :10:4 (observations O-10:1 RT-6-before-RT-7
> ordering, O-10:2 fixture commit pinning — non-blocking); :10:3
> EXECUTED — AWAITING AUTHORITY REVIEW (AUTHORITY-ECOS-F-10-3-REVIEW-01
> next).
>
> Update 2026-11-30 (acceptance): AUTHORITY-ECOS-F-10-3-REVIEW-01 issued
> — :10:3 COMPLETE · ACCEPTED (AD-1); D-1..D-7 accepted (AD-2..AD-6);
> SP-3 and SP-4 successfully realised (AD-7); realised surface estate
> ready for formal verification activity (AD-8); corpus found no
> governance mutation, authority mutation, identity introduction,
> topology introduction, certified-surface bypass or replay
> recomputation (RF-18).
>
> Update 2026-11-30 (commission + execution): AUTHORITY-ECOS-F-10-4-
> COMMISSION-01 issued — :10:4 Verification and Behavioural Evidence.
> Executed same day: EV-10 corpora complete — golden G-1..G-7
> demonstrated; dark DX-1..DX-9 all fail closed (M8-12 aggregate 9/9;
> DX-5 gate-based per the ratified rule); integration I-1..I-5
> demonstrated (I-1 digest-invariance spine via transient verification
> harness, deleted after execution, tree clean); operational O-1..O-4
> demonstrated (PB-11 held); VT-10-1..8 assessed — 8 PASS, 0 FAIL,
> 0 FINDING; M8-1..M8-9, M8-11, M8-12 VERIFIED implementation-grade
> (M8-11 zero grant propagation aggregate; M8-12 mandatory gate),
> M8-10 NOT VALIDATED readiness-only — M-8 UNACHIEVED until :10:V-01;
> CR-G1..CR-G8 all satisfied (HN-1..HN-3 identification-only refresh;
> digest-depth limitation FCQR-9-01 lineage carried for :10:5
> recording); go build/vet PASS, uncached go test ./... PASS (30
> packages; corpus 16/16), REGENERATION GATE PASS empty diff at 56a7f2f;
> verification-only — no implementation or specification modified, no
> new requirements, no new milestone conditions, no F:12, no pause
> lifted; :10:4 EXECUTED — AWAITING AUTHORITY REVIEW
> (AUTHORITY-ECOS-F-10-4-REVIEW-01 next).
>
> Update 2026-11-30 (acceptance + commission + execution):
> AUTHORITY-ECOS-F-10-4-REVIEW-01 issued — ECOS-F:10:4 COMPLETE ·
> ACCEPTED (AD-1): D-1..D-4 accepted as governing EV-10-B/X/I/O estates
> (AD-2..AD-5), D-5 accepted with VT-10-1..8 all PASS — 8 PASS, 0 FAIL,
> 0 FINDING (AD-6); verification complete, certification entry
> determined (AD-7..AD-8); M8-10 pending validation — M-8 UNACHIEVED
> until :10:V-01 (RF-19, Implemented ≠ Validated).
> AUTHORITY-ECOS-F-10-5-COMMISSION-01 issued — :10:5 Certification —
> and executed same day: certification estate assembled without
> modification from the accepted :10:4 corpora (SP-3 provenance;
> assembly re-verification build/vet/uncached suite/REGENERATION GATE
> PASS at 56a7f2f); M8-1..M8-9, M8-11, M8-12 CERTIFIED
> implementation-grade, M8-10 NOT VALIDATED readiness-only; CP4-C1..
> CP4-C8 re-demonstrated platform-plane; 0 blocker findings;
> limitations FL-1..FL-5 declared (FL-1 digest-depth FCQR-9-01
> lineage); CR-G1..CR-G8 re-examined — certification COMPLETE, ready
> for independent validation; validation handoff H-1..H-12 assembled;
> ecos/platform registration posture recorded candidate-only (decision
> point DP-1, no Register mutation); :10:5 EXECUTED — AWAITING
> AUTHORITY REVIEW (AUTHORITY-ECOS-F-10-5-REVIEW-01 next).
> Update 2026-11-30 (acceptance + commission + execution):
> AUTHORITY-ECOS-F-10-5-REVIEW-01 issued — ECOS-F:10:5 COMPLETE ·
> ACCEPTED (AD-1..AD-10): submission accepted; certification estate
> accepted with CR-G1..CR-G8 COMPLETE at certification grade (RF-3);
> evidence sufficiency SUFFICIENT across EV-10-B/X/I/O (RF-4);
> validator-readiness READY (RF-5); CP-4 PRESERVED, no additional
> certification family introduced, CP-5 DOES NOT EXIST (RF-6..RF-8);
> milestone findings — M8-1..M8-9, M8-11, M8-12 supported at
> certification grade, M8-10 outstanding by design, **M-8 REMAINS
> UNACHIEVED pending successful :10:V-01**, Implemented ≠ Validated
> governing (RF-9..RF-11); findings and limitations register accepted
> non-blocking — FL-1 digest-depth limitation (FCQR-9-01 lineage)
> carried, FL-2 expected posture, FL-3/FL-4 informational, FL-5/DP-1
> `ecos/platform` registration decision NON-BLOCKING and DEFERRED until
> after successful independent validation unless an earlier
> constitutional dependency is discovered (RF-12..RF-16); validation
> handoff package H-1..H-12 complete, no additional assembly work
> required (RF-17..RF-19); AD-9 ECOS-F:10 CERTIFICATION COMPLETE, AD-10
> READY FOR INDEPENDENT VALIDATION; reservation dispositions RD-1..RD-5
> — RV-1 CLOSED (M-8 ratified), RV-2 CARRIED, RV-3 STRENGTHENED (SP-3
> Repository-Truth Posture adopted as mandatory :10:2 specification
> obligation), RV-4 STRENGTHENED (SP-4 Non-Assessment Marker likewise),
> RV-5 CARRIED (SI-1 governing); AD-13 F:10 READY for specification
> activity — conditions satisfied by M-8 ratification, M8-11/M8-12
> ratification and SP-3/SP-4 adoption; SD-1 successor
> AUTHORITY-ECOS-F-10-V-01-COMMISSION-01 for Independent Validation,
> SD-2 validation to operate independently against VT-10-1..8,
> M8-1..M8-12 and the EV-10 corpora without consuming certification
> conclusions as validation evidence, SD-3 Implemented ≠ Validated
> preserved.
> AUTHORITY-ECOS-F-10-V-01-COMMISSION-01 issued — :10:V-01 Independent
> Validation — and executed same day (validation-only; sole authority
> for M8-10): repository-truth re-verification pre and post — lattice
> `56a7f2f0b74a1fa120abfa1698aae256731a1321` tree clean, go build PASS,
> go vet PASS, uncached `go test ./...` 30 ok / 0 FAIL, platform corpus
> 16 RUN / 16 PASS, REGENERATION GATE PASS (empty diff) pre and post,
> Register Revision 14 unchanged; transient adversarial validation
> harness (probe families VF-A..VF-F beyond the :10:3 corpus) 6/6 PASS
> then removed with net-zero repository diff — VF-A grant-path sweep
> (full role×action cross-product: 14 legitimate grants, 42 typed
> refusals, 36 fabricated-action refusals, zero grant propagation),
> VF-B provenance falsification (7 incomplete/mismatched variants
> refused; 2 forged-but-structurally-complete variants recorded as
> observations with value plane asserted unreachable), VF-C packaging
> divergence (content/commit/estate-digest tampering all
> ClassDigestMismatch fail-closed), VF-D receipt tampering (digest
> rewrite, cross-artefact substitution, in-transit alteration all
> fail-closed), VF-E secret re-materialisation (no exported recovery
> path, fingerprint refusal, whole-plane plaintext scan clean), VF-F
> SP-4 marker tampering (9 variants × 3 record classes all
> ClassMarkerAbsent, zero records entered the plane); deliverables
> D-1..D-7 + execution record filed — **D-3 VT-10-1..8: 8 PASS, 0 FAIL,
> 0 BLOCKING FINDING**; **D-4 adversarial findings register: 0
> blockers, 4 non-blocking hardening observations** — VF-1
> structurally-complete forged provenance accepted at application (value
> plane unreachable; mis-attestation only; → RC Lifecycle Assurance,
> FCQR-9-02 lineage), VF-2 cardinality-only fingerprint coverage (→ RC,
> VF-1 companion), VF-3 derived-rendering divergence undetected by
> VerifyPackage, digest anchor truthful (→ POST-1.0 Replay/Artefact
> Assurance, FCQR-9-01 lineage), VF-4 receipt integrity envelope covers
> digest only, SP-4 emission-time enforcement unweakened (→ GOV
> clarification candidate); FL-1 digest-depth limitation re-recorded as
> standing; **D-5 M8-10 VALIDATED** — independent adversarial validation
> confirms operational readiness (five-point explicit reasoning);
> M8-1..M8-9, M8-11, M8-12 all HELD under challenge; **M-8 ready for
> the Authority's ACHIEVED determination** — milestone formally
> UNACHIEVED until AUTHORITY-ECOS-F-10-V-01-REVIEW-01; D-6 validation
> determination COMPLETE · PASS (with non-blocking observations),
> decision points DP-V-1..DP-V-4 presented (M-8 ACHIEVED determination;
> VF-1..VF-4 disposition; tranche closure review; DP-1 ecos/platform
> registration); D-7 READY FOR AUTHORITY REVIEW; :10:V-01 EXECUTED —
> AWAITING AUTHORITY REVIEW (AUTHORITY-ECOS-F-10-V-01-REVIEW-01 next;
> then subject to outcome, ECOS-F:10 tranche closure review).

**Dependency graph:** ECOS-F:7 (closed, CP-4/M-5) → ECOS-F:8 (closed,
M-6) → ECOS-F:9 (closed, M-7) → **ECOS-F:10** (this tranche) →
ECOS-F:11 → (ECOS-F:12 conditional) → ECOS-F:13 → CP-F (PATH-01 §1).
F:9 → F:10 is the mandatory next step (act §1: "the next mandatory
tranche in the ECOS‑F completion path").

### Routed DECOR Items

| Source (ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `ECOS-F/ECOS-F-8-opening-determination-authority-act.md` §7 EX-3 | Platform Surfaces reserved to ECOS-F:10 | This tranche — now operative | Adopted (mandate scope; act §3) |
| `ECOS-F/POST-7-RESTART/PROGRAMME-COMPLETION-PATH-01.md` §1 | F:10 scope line — deployment/config/auth/secrets/packaging core; M-8 | This tranche — planning evidence | Adopted (planning evidence; TIER-2 substitute) |
| `ECOS-F/Tranche-9-Re-Evaluation-and-Lifecycle-Services/AUTHORITY-ECOS-F-9-TRANCHE-CLOSURE-REVIEW-01.md` §7 SD-1 | Successor direction — mandatory route F:10 next | This tranche — lineage | Adopted (lineage evidence) |
| `ECOS-F/AUTHORITY-ECOS-F-12-MANDATE-REVISION-01.md` §8 (as consumed by act §8) | F:12 relationship — F:10 may identify interactions with F:12 candidates (Identity, Snapshot Runtime, Sub-Lattice Realisation) but may not realise them | This tranche — constraint; interaction findings route to F:12 review | Adopted (constraint; routing target recorded) |
| Thirteen standing pauses | Unlifted; none names ECOS-F:10 | Carried forward UNLIFTED | Carried (no A1 required; act §6/§8) |

### Inherited Programme Obligations

- Preserve all certified architectural boundaries established by F:8 and
  F:9 (TO-7 — act §5; obligation, not optional work).
- Preserve CP4-C1..CP4-C8 (certification floor; F:9 closure RF-10
  lineage).
- Preserve the accepted F:9 estates (`ecos/reeval`, `ecos/lifecycle`) and
  the F:8 Understanding estate as consumed capability — platform surfaces
  consume validated capabilities, they do not redefine them (F10-R-1
  required response).
- Programme obligations per programme-decor.md (P-EXT-01, P-EXT-03,
  P-OPP-04 planning postures) remain in force unmodified.

## 3. Constraints

- Thirteen standing pauses remain **UNLIFTED**; none lifted by the
  opening act (act §6 "It shall not lift F:12 pauses"; §8 "No pause is
  lifted").
- Register **Revision 14** governs (RC-1 alignment lineage).
- SI-1 — no distributed runtime machinery (act §6 "It shall not create
  distributed execution"; DA-FC-03/04 lineage).
- Trust use-time only — never persisted, never propagated
  (ECOS-CON-TRUST-01 lineage; F:9 SR/BX-9 estate). Secrets-handling
  shall not become a trust-evaluation system (F10-R-2 required
  response: "Secrets protect operation. Secrets do not create trust.").
- Authentication and Identity are distinct concerns; identity remains an
  F:12 candidate capability (act §7 F10-R-3 and §8).
- Administrative access does not invalidate governance doctrine —
  operator tooling must not create paths around governance (act §7
  F10-R-4 required response).
- Governance Core lifecycle rules: tranche-scoped records; no
  modification of other tranches' records; approval-gated
  `docs/architecture/`, `docs/design/`, `docs/adr/` (expectation not
  established by the act; any such writes remain gated when they occur).
- Corpus frozen where established by prior tranches; platform surfaces
  define and realise operational surfaces only (act §3).

## 4. Opportunities

- None identified at activation. The act authorises no work beyond the
  mandate; the §8 provision that F:10 may identify interactions with
  F:12 candidate capabilities is recorded as a constraint-bound routing
  channel (findings route to F:12 review), not as authorised work. Any
  future opportunities are to be surfaced through the tranche's own
  review activities and Authority confirmation.

## 5. Risks

Initial risk register (act §7, verbatim framing; each risk carries the
act's required response):

- **F10-R-1 — Operational Surface Creep.** The tranche may attempt to
  absorb runtime concerns already settled by F:8/F:9. Required response:
  "Platform surfaces consume validated capabilities. They do not redefine
  them." Source: act §7.
- **F10-R-2 — Secret Governance Leakage.** Secrets handling may
  inadvertently become a trust-evaluation system. Required response:
  "Secrets protect operation. Secrets do not create trust." Source: act
  §7.
- **F10-R-3 — Authentication Expansion.** Authentication may expand into
  identity architecture work. Required response: "Authentication and
  Identity are distinct concerns." The Authority notes that identity
  remains an F:12 candidate capability. Source: act §7.
- **F10-R-4 — Operator-Plane Governance Drift.** Operator tooling may
  create paths around governance. Required response: "Administrative
  access does not invalidate governance doctrine." Source: act §7.
- **Timing/composition uncertainty (executor-recorded).** The opening
  act commissions no work unit and defers final milestone wording; the
  authoritative scope, work-unit structure and M-8 definition are
  pending the Authority's commissioning of the opening review
  activities. Mitigation: none required at activation — recorded as the
  expected next Authority action.

> Update 2026-11-30: this risk is now addressed —
> AUTHORITY-ECOS-F-10-0-COMMISSION-01 commissioned the opening review
> activities (ECOS-F:10:0 Platform Surface Definition Review, OPEN FOR
> EXECUTION); authoritative scope, work-unit structure and the M-8
> definition are now :10:0 deliverable obligations (D-1..D-8, D-7).

> Update 2026-11-30 (standing review): AUTHORITY-ECOS-F-10-ISR-01
> ESTABLISHED — Implementation Standing Review, tranche-level
> informational Authority record (NOT a work unit; no certification,
> validation, reopening or amendment; Effect: Governing Reference After
> Tranche Closure), filed verbatim at
> `Tranche-10-Platform-Surfaces/AUTHORITY-ECOS-F-10-ISR-01.md`.
> SRF-1..SRF-3: architecture constitutionally stable through
> definition → boundary → specification → implementation → verification
> → certification → validation with no constitutional amendment
> required; PB-2..PB-5 cornerstones survived implementation unchanged;
> SP-3/SP-4 evolved from boundary concerns into implemented platform
> invariants. SRF-4..SRF-6 proven positions: repository truth,
> configuration governance, single-node deployment, authentication
> without identity, secrets without trust, restart purity, operational
> visibility, evidence-class separation; M8-11 zero grant propagation
> preserved across the complete tranche lifecycle; M8-12 Class-X dark
> estate survived independent challenge. SRF-7..SRF-9 deferred
> positions: identity architecture remains F:12 territory;
> distributed execution/federation/cross-estate topology outside F:10
> authority; `ecos/platform` registration = Deferred Programme Decision
> (not a tranche dependency). SRF-10/SRF-11: FCQR-9-01 digest-depth
> limitation continues without invalidating verification,
> certification or validation. SRF-12/SRF-13 standing programme
> guidance recorded (repository truth first, fail closed by default,
> verification before certification, Implemented ≠ Validated;
> SP-3/SP-4 as precedent for governance-concern → platform-contract
> conversion). SRF-14/SRF-15 closure readiness: subject to
> AUTHORITY-ECOS-F-10-V-01-REVIEW-01 the tranche possesses completed
> implementation, verification, certification and validation execution,
> and no known blocker remains against tranche-closure consideration if
> validation review succeeds. No state transition; Register Revision
> 14; thirteen standing pauses UNLIFTED.
>
> Update 2026-11-30 (standing-review acceptance):
> AUTHORITY-ECOS-F-10-ISR-REVIEW-01 ISSUED (filed verbatim at
> `Tranche-10-Platform-Surfaces/AUTHORITY-ECOS-F-10-ISR-REVIEW-01.md`)
> — Standing Record Review, EFFECTUAL UPON ISSUE. RF-ISR-1..RF-ISR-4:
> the standing review introduces no new obligations, authority,
> milestone conditions or tranche scope; the standing estate is
> accurately recorded; DP-1/DP-V-4 remain deferred programme decisions,
> correctly classified non-blocking; no inconsistency between ISR-01
> and the AUTHORITY-ECOS-F-10-1..5-REVIEW-01 chain. AD-ISR-1..AD-ISR-3:
> ISR-01 accepted as the governing standing-position record for
> ECOS-F:10 and remains effective following tranche closure unless
> superseded by future Authority action — **AUTHORITY-ECOS-F-10-ISR-01
> ESTABLISHED AND ACCEPTED.** No state transition; Register Revision
> 14; thirteen standing pauses UNLIFTED.
>
> Update 2026-11-30 (validation acceptance): AUTHORITY-ECOS-F-10-V-01-
> REVIEW-01 ISSUED (filed verbatim at
> `Tranche-10-Platform-Surfaces/AUTHORITY-ECOS-F-10-V-01-REVIEW-01.md`)
> — Independent Validation Review, EFFECTUAL UPON ISSUE. Review basis:
> the complete :10:V-01 submission estate (D-1..D-7 + execution record)
> plus the :10:5 review, ISR-01 and ISR-REVIEW-01. Validation
> integrity upheld — independence preserved (certification conclusions
> treated as propositions, never consumed as evidence), commission
> scope honoured, repository truth unchanged at `56a7f2f` / Register
> Revision 14 / REGENERATION GATE PASS empty diff (RF-V-1..RF-V-3).
> VT-10-1..8 accepted — 8 PASS, 0 FAIL, 0 BLOCKER, all targets
> survived independent challenge (RF-V-4..RF-V-6). Adversarial corpus
> accepted — grant propagation, provenance falsification, packaging
> tampering, distribution tampering, secrets discipline and SP-4
> marker integrity all challenged; all prohibited behaviours
> fail-closed; VF-A..VF-F passed; 0 blocker findings; routing accepted
> — VF-1/VF-2 → RC Lifecycle Assurance, VF-3 → POST-1.0 Replay/Artefact
> Assurance, VF-4 → Governance clarification (RF-V-7..RF-V-12).
> M8-1..M8-9, M8-11, M8-12 continue to hold under independent
> challenge (RF-V-13..RF-V-15). **M8-10 VALIDATED** (RF-V-16..RF-V-18,
> AD-V-9). **M-8 ACHIEVED** (RF-V-19..RF-V-21, AD-V-10) — all
> milestone conditions M8-1..M8-12 satisfied. **ECOS-F:10 VALIDATION
> COMPLETE** (AD-V-11); governing milestone satisfied (AD-V-12).
> Standing-record consistency with ISR-01 confirmed (RF-V-22);
> DP-1/DP-V-4 reaffirmed deferred programme decisions, non-blocking
> and not required for milestone achievement (RF-V-23..RF-V-24).
> Successor AUTHORITY-ECOS-F-10-CLOSURE-REVIEW-01 (SD-V-1); closure
> review shall consider work-unit completion, milestone achievement,
> standing-position estate, deferred programme decisions and archive
> readiness (SD-V-2). No state transition; Register Revision 14;
> thirteen standing pauses UNLIFTED.
