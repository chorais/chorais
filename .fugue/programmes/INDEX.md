# Programme Registry

> Authoritative Fugue programme-discovery surface (FM-M5-APPLICATION-02).
> One read answers: what programmes exist, which are active / inter-tranche /
> dormant / closed, what the current tranche is, what the last decision was,
> and which authority acts opened, parked or closed them — without scanning
> individual programme state domains.
>
> **This registry is derived discovery state, never authoritative programme
> state.** Every programme's authoritative state lives in its own state
> domain (`.fugue/state/<programme>/`). On any contradiction, the state
> domain wins — always. A registry row is a by-reference summary of named
> records, not a record class of its own; it creates no authority, grants
> nothing, and supersedes nothing (C-04).

Registry established: 2026-11-03 (FM-M5-APPLICATION-02, determination record: `.fugue/history/governance/FM-M5/APPLICATION-02/FM-M5-APPLICATION-02-determination.md`)

---

## Registry Discipline

R-1  **Derived, not authoritative.** Programme state domains are the only
     authoritative programme state. The registry consumes them by
     reference (path + locator). It never re-records programme content
     beyond the by-reference summary fields below.
R-2  **Write points.** A row is written or amended only by the act that
     changes the programme's state: programme open, tranche open, closure
     act, dormancy act, restart act. No skill invents or refreshes rows
     on its own initiative outside such an act.
R-3  **Additive, never overwriting.** Row amendments are additive edits
     (update the row in place within its state section; move the row to
     the correct state section when state changes). Programme state
     domains are never modified to keep the registry in step.
R-4  **Contradiction rule.** A consumer (operator or skill) that finds a
     registry row contradicting a programme's state domain treats the
     state domain as correct, reports the discrepancy, and proposes a
     registry refresh under R-2. Never silently self-heal; never let the
     registry override observed state.
R-5  **No new lifecycle semantics.** The registry introduces no states,
     no transitions, no dormancy or restart rules. Dormancy semantics are
     exactly as adopted (M5-D3) and applied (FM-M5-APPLICATION-01):
     `programme-dormancy.md` in the programme's own state domain remains
     the live dormancy marker; DORMANT ≠ RETIRED (D-1); no DORMANT →
     ACTIVE edge.
R-6  **Ownership attribution is by act.** The Fugue corpus deliberately
     tracks no people-ownership structures (FM-M5 explicit non-goal).
     "Who opened / parked / closed" is answered by citing the authority
     act, which itself names the granting authority.

---

## OPEN · ACTIVE-TRANCHE

| Programme | Active tranche | Opened | Opening authority (act + locator) | Charter / work units | State domain |
|---|---|---|---|---|---|
| **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12) consumed: **AUTHORITY-ECOS-F-8-1-COMMISSION-01 issued** and work unit **ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED** under it (realisation work package — Understanding Artefact Class Realisation; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-1-commission-authority-act.md`) — deliverables **D-1..D-8 filed** + execution record (five-block semantic record-class specification · typed reference model R-C1..R-C6 · PR-1..PR-6 carriage with CR-5 monotonicity and FF-9 failures · admission contract V-1..V-9 + CR-9 obligations · Registry Seam resolution specification per D-REAL-LAT-13 · **29 machine-checkable invariants INV-8-1..INV-8-29** (I-A Identity · I-B Provenance · I-C Admission · I-D Boundary · I-E Replay · I-F Trust-consumption) · certification mapping M6-1..M6-10 + CP4-C1..C8 floor + extension claims E-1..E-5 · recommendation package A1..A5); routed concerns RC-1..RC-6 — **RC-1 register revision baseline reconciliation (R-1 Revision 12 vs D-REAL-LAT-13 seam-pinned revision 14) routed D-CON-1 CR-3: :8:3 register declaration gated pending authority disposition**; semantic-only specification (no serialisation format, ADR-0157 D-11); SP-1..SP-7 consumed verbatim, EX-1..EX-19 honoured, AC-08-2/ADR-C11 bar held; **ECOS-F:8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §10 anticipates :8:2/:8:3/:8:4 as parallel consumption work packages — consideration only). **AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 issued and EXECUTED** (Register Baseline Alignment Review — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md`, ECOS-F root — programme-scoped targeted review commission, diagnostic only) — deliverables **D-1..D-6 + execution record** filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/`: RQ-1 R-1 = generation/construction baseline, its Revision-12 selection tracing to the realignment record's observation of the REAL-LAT-01 11→12 bump only (the certified estate's machinery advances to revisions 13/14 under REAL-LAT-03/04, both 2026-11-26, not accounted — labelled inference, MEDIUM–HIGH 78); RQ-2 Revision 14 = REAL-LAT-04 (PL-5 Registry Seam Activation, ADR-0153) machinery-level register amendment, RA-commissioned (AUTHORITY-REAL-LAT-04-COMMISSION-01), acknowledged (AD-REAL-LAT-04 D-5/D-6 ACKNOWLEDGED; deltas within authorised scope), certified and hash-preserved (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, lattice commit 68f3ae6) — **the certified estate's register revision, seam-construction-pinned at 14**; RQ-3 machinery declarations only (rev 13: provenance_chain PR-1..PR-6 + Layer-A authority_trust fail-closed admission gate + declared_trust_context; rev 14: registry_seam block) — **no field or class contract change at either step**; RQ-4 Revision 14 alters no certified behaviour (it is the certified behaviour; CP4-C1..C8 floor intact; M6-4/M6-7 natively satisfiable only at 14; no CP-5; fail-closed properties strengthened); RQ-5 no ratified artefact incorrect in substance (R-1's numeric designation documentary-stale; operative content — post-RA generation baseline, Revision 11 conformance-only — preserved and strengthened at 14, supported_revisions [1..14]); RQ-6 divergence classified Documentary (origin) / Administrative (effect) — not behavioural, no architectural component. **Recommended disposition: D-B — Authority Alignment** (exactly one per commission §6): Revision 14 is already the effective authoritative register baseline; a targeted alignment determination is sufficient (suggested form AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 — record the lineage, confirm Revision 14 as the governing register baseline for successor ECOS work, record R-1's operative intent as preserved, discharge RC-1); **no uplift activity required** (F-8); confidence HIGH (87). **RC-1 remains routed (unresolved) pending that Authority act; the :8:3 gate stands**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 issued and ACCEPTED** (Register Baseline Alignment Determination — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md`, ECOS-F root, programme-scoped baseline-alignment determination) — adopts Disposition **D-B — Authority Alignment** (D-1), records Revision 12 → 13 → 14 as the authority-complete continuation of the register lineage considered by R-1 (D-3; findings F-1..F-3), determines **Revision 14 the governing register baseline for successor ECOS work** (D-4; AN-2), preserves R-1's operative intent and the validity of all prior ratified acts — POST-7-RESTART closure review, :8 charter approval, artefact approval, :8:0 and :8:1 outputs — interpreted through this alignment (D-2/D-5), confirms **no behavioural, architectural or certification divergence** — Documentary origin / Administrative effect; CP4-C1..C8 floor, Understanding Capability Extension and M6 obligations intact; no CP-5 (F-4..F-6) — and requires **no uplift programme** (D-6); the Registry Seam's revision-14 construction pinning confirmed consistent with the certified estate (D-7). **RC-1 DISPOSITIONED and CLOSED (§4); the RC-1 execution constraint LIFTED (§5) — ECOS-F:8:3 Admission Integration no longer blocked on register-baseline ambiguity, commissioning remains a separate authority act**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **Consumption Wave commissioned and EXECUTED same day** (AUTHORITY-ECOS-F-8-2-COMMISSION-01 · AUTHORITY-ECOS-F-8-3-COMMISSION-01 · AUTHORITY-ECOS-F-8-4-COMMISSION-01 + binding acceptance addendum ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01, all EFFECTUAL UPON ISSUE, received 2026-11-27, filed verbatim at `Tranche-8-Understanding-Services/`; parallel executor execution with disjoint write scopes) — :8:2 Discovery Candidate-Set Consumption (D-1..D-5 + execution record: six consumption paths P-1..P-6, rules CS-1..CS-10, contract CCC-8-2, seven surfaces S-1..S-7 classified under the binding ECOS-CON-DIS-01 D2 vocabulary, eleven ADR-0156 prohibitions verified, candidate-set-only maintained through every realised path, `internal/discovery` consumed read-only as registry-side substrate, Understanding Event determined not an ADR-0156 discovery surface) · :8:3 Admission Integration (D-1..D-5 + execution record: five-stage Construct → Ingest → Validate → Arbitrate → Coerce consumed unchanged, V-1..V-9 realised, CR-9 register Δ1..Δ8, failure catalogue F-1..F-12 classified into FR-CAN-1 only, denials persist nothing, Layer-A conformant-by-absence — no Authority StructuredRecord surface on the class) · :8:4 Provenance Carriage (D-1..D-6 + execution record: PR-1..PR-6 with MUST-answer/MUST-NOT-travel floor, CR-5 monotonicity verified across 12 scenarios incl. adversarial rewrite, FF-9 per-element failure model, trust/provenance separation review with closest-approach analysis showing no field approaches a trust surface) — acceptance self-assessment per addendum gates: :8:2 **PASS 8/8** · :8:3 **PASS 8/8** · :8:4 **PASS 9/9** · common C-1..C-6 all PASS (COMPLETE/ACCEPTED status remains an authority submission-review determination — deliverables filed awaiting review); :8:1 D-6 header documentary correction INV-8-1..INV-8-27 → INV-8-1..INV-8-29 (body already correct); no new CR-3 route raised; RC-2..RC-6 remain routed; :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED; wave outputs establish the consumed substrate required by :8:7 per the commissions' coordination direction. **Consumption Wave ACCEPTED** (AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01, EFFECTUAL UPON ISSUE, received 2026-11-27, filed verbatim at `Tranche-8-Understanding-Services/AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01.md`) — :8:2/:8:3/:8:4 each **COMPLETE · ACCEPTED** (AD-1..AD-3), Consumption Wave **COMPLETE · ACCEPTED** (AD-4); findings RF-1..RF-8: no implementation or runtime-construction activity, no unauthorised semantic expansion, the Understanding-Event-not-a-discovery-surface determination and the internal/discovery registry-side-substrate classification accepted, admission pipeline preserved unmodified, no trust-state persistence surface introduced, ADR-0154/0156/0157 and the Registry Architecture unmodified, no new CR-3 routing, RC-2..RC-6 unchanged; **RF-8: ECOS-F:8 amended zero code files — Lattice byte-for-byte unchanged at certified commit 68f3ae6**; AD-5 M6-4/M6-5/M6-6/M6-8 preparatory evidence adopted (final milestone certification remains future work); AD-6 the accepted invariant/contract/admission/discovery/provenance models are the governing baseline for successor ECOS-F:8 work; AN-1 the INV-8-29 administrative correction accepted; AN-2 RC-1 CLOSED reaffirmed; AN-3 AC-08-2/ADR-C11 remain active constraints. Programme position: :8:0..:8:4 all COMPLETE · ACCEPTED; next eligible authority action **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (Registry Seam Resolution & Trust Consumption) feeding the closure-critical :8:5 → :8:6 → :8:8 → :8:V-01 sequence; :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **AUTHORITY-ECOS-F-8-7-COMMISSION-01 issued and ECOS-F:8:7 EXECUTED same day (2026-11-27)** — Registry Seam Resolution & Trust Consumption integration bridge (D-1..D-7 + execution record): resolution exclusively via the seam's three construction-guaranteed modes under RG-1 at Revision 14 — FF-4 the only reachable resolution class, FF-3 structurally unreachable (revision drift is construction refusal, never a resolution verdict), ambiguity fails closed, no persisted locator (INV-8-19/8-20); four-phase stateless Layer-B trust lifecycle (pre-use zero trust state → resolution precondition grants no trust → at-use evaluation from ADR-0157 D-3 inputs → post-use verdict discarded), every use point re-evaluates; six trust–provenance closest-approach points CA-1..CA-6 resolved by consumed law; five-layer integrated failure model under ADR-0157 D-8 ownership + ADR-0152 D-H addressability precedence; dependency bridges DP-5-1..DP-5-5 and DP-6-1..DP-6-5 complete for :8:5/:8:6; acceptance self-assessed AC-8-7-1..11 PASS 11/11 + C-1..C-7 + S-1..S-8 at specification grade (behavioural halves of AC-8-7-4/C-5 deferred to :8:5/:8:6/:8:8/:8:V-01 as recorded obligations); zero code files, lattice clean at 68f3ae6; COMPLETE/ACCEPTED awaits authority submission review; D-7 requests A-1 gate acceptance, A-2 :8:5/:8:6 commissioning consideration, A-3 routed-concern register confirmation (RC-1 CLOSED, RC-2..RC-6 unchanged); :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§20 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act · `ECOS-F-8-1-commission-authority-act.md` · `ECOS-F-8-1-execution-record.md` · `ECOS-F-8-1-d1..d8-*.md` eight deliverables · `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md` review commission act · `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/` (d1..d6 + execution record) · `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` register-baseline alignment determination act · `ECOS-F-8-2-commission-authority-act.md` · `ECOS-F-8-3-commission-authority-act.md` · `ECOS-F-8-4-commission-authority-act.md` · `ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01.md` · `ECOS-F-8-2-d1..d5-*.md` five deliverables + execution record · `ECOS-F-8-3-d1..d5-*.md` five deliverables + execution record · `ECOS-F-8-4-d1..d6-*.md` six deliverables + execution record · `AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01.md` consumption-wave acceptance determination act · `ECOS-F-8-7-commission-authority-act.md` · `ECOS-F-8-7-d1..d7-*.md` seven deliverables + execution record); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening, :8:1, RC-1-review, register-baseline-alignment, consumption-wave, wave-acceptance and integration-bridge updates)
_(ECOS returned to OPEN · ACTIVE-TRANCHE at refresh 54 (2026-11-27,
`fugue-tranche-open` Phase 7 R-2 write point under AUTHORITY-ECOS-F-8-OPEN-01);
it had vacated this section at refresh 52 (ECOS-F:POST-7-RESTART CLOSED —
programme → OPEN · INTER-TRANCHE, see that section). Its refresh-53
inter-tranche row is preserved verbatim in the refresh-54 log entry
below.)_
_(ECOS vacated this section at refresh 52 (2026-11-27 — ECOS-F:POST-7-RESTART
CLOSED COMPLETE/ACCEPTED per AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01;
programme → OPEN · INTER-TRANCHE, see that section). Its refresh-51
active-tranche row is preserved verbatim in the refresh-52 log entry
below.)_
_(REGISTRY-ARCHITECTURE vacated this section at refresh 51 (2026-11-27 —
R-4 repair: the state domain records PROGRAMME FORMALLY CLOSED per
AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01 of 2026-11-26; the stale
active-tranche row was written against a pre-closure state). Its
refresh-50 active-tranche row (RA-TAX:2) is preserved verbatim in the
refresh-51 log entry below; the programme is now recorded in CLOSED ·
RETIRED.)_
_(REGISTRY-ARCHITECTURE returned to OPEN · ACTIVE-TRANCHE at refresh 50 work streams WS-1 Taxonomy Foundations · WS-2 Family Model & Candidate Inventory · WS-3 Type Model & Vocabulary Reconciliation · WS-4 Taxonomy Specification; deliverables D-5 `registry-taxonomy-v1.md` · D-6 `registry-family-v1.md` · D-7 `registry-type-v1.md`) | 2026-11-25 | **RA-TAX-2-COMMISSION-01** (APPROVED TO OPEN, §16; verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-TAX-2-COMMISSION-01.md`) + Phase 3 interview grants A1 (pause lifts "None Required" — B1–B9 remain in force) / A2 (verbatim adoption of commission §16) / A3 (EP-7 RESOLVED BY DECISION — taxonomy side of T-8 → RA-TAX:2, API side → RA-API:4, relationships → RA-REL:3, federation → RA-FED:5) (verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`) | Charter provenance **TIER-1**: `RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT / NOT APPROVED — verified; consumed as planning evidence only; RA-TAX-2-COMMISSION-01 GOVERNS where different); entry preconditions 6 MET + EP-7 resolved-by-decision; transition confidence 75 MEDIUM; Phase 3A context ACX-T2..T6 carried as non-authoritative hypotheses (FM-M3); programme records `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/` (`session-log.md` · `DECOR.md` · `TRANCHE_OPEN_SUMMARY.md`) | `.fugue/state/REGISTRY-ARCHITECTURE/` (active-tranche.md · tranche-decor.md · tranche-open-report.md · tranche-map.md)
_(REGISTRY-ARCHITECTURE returned to OPEN · ACTIVE-TRANCHE at refresh 50
(2026-11-25, `fugue-tranche-open` Phase 7 R-2 write point under
RA-TAX-2-COMMISSION-01 + Phase 3 interview grants); it had vacated this
section at refresh 49 (RA-CORE:1 CLOSED). Its refresh-48 active-tranche
row is preserved in the refresh-48 log entry below.)_
_(REGISTRY-ARCHITECTURE vacated this section at refresh 49 (2026-11-25 —
RA-CORE:1 CLOSED; programme → OPEN · INTER-TRANCHE, see that section).
Its refresh-48 active-tranche row is preserved in the refresh-48 log
entry below.)_
_(REGISTRY-ARCHITECTURE moved to OPEN · ACTIVE-TRANCHE at refresh 48
(2026-11-25, `fugue-tranche-open` Phase 7 R-2 write point under
RA-1-COMMISSION-01 + Phase 3A confirmation); it had opened as
OPEN · INTER-TRANCHE at refresh 47 — that row's by-reference content
is preserved in this row's authority/charter columns and in the
refresh-47 log entry below.)_
_(DEMO-ALIGNMENT moved to OPEN · ACTIVE-TRANCHE at refresh 44 per the combined
act; it had moved to OPEN · INTER-TRANCHE at refresh 43 following
AD-AL3-WP3-REVIEW-01. It moved to CLOSED · RETIRED at refresh 46 — see
that section; the refresh-44 row's by-reference content is preserved in
the retired row's authority/state columns.)_
_(The ECOS row was restated in the active-tranche schema at
refresh 40 and moved to OPEN · DORMANT at refresh 41 (2026-11-22) —
CT-1 Reconciliation Determination, closure position upheld:
ECOS-F:7 CLOSED, ECOS-F CLOSED, ECOS DORMANT. Refresh-40 row
preserved verbatim at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/`
`registry-ecos-row-refresh-40-preservation.md` — no content lost.)_

---

## OPEN · INTER-TRANCHE

| Programme | Inter-tranche posture | Last tranche closure | Authority (act + locator) | Successor posture | State domain |
|---|---|---|---|---|---|
| _None. No programme currently sits between tranches._ | | | | | |
_(ECOS vacated this section at refresh 54 (2026-11-27 — ECOS-F:8 opened
under AUTHORITY-ECOS-F-8-OPEN-01; programme → OPEN · ACTIVE-TRANCHE, see
that section). Its refresh-53 inter-tranche row is preserved verbatim in
the refresh-54 log entry below — no content lost.)_
_(ECOS passed through OPEN · INTER-TRANCHE at refresh 51 (2026-11-27) —
restart act PROGRAMME-RESTART-ECOS-01 (FM-M5: DORMANT → OPEN ·
INTER-TRANCHE) — and vacated the same day when the reconciliation tranche
ECOS-F:POST-7-RESTART opened under the same commission; no inter-tranche
row was issued for the same-day transition. See OPEN · ACTIVE-TRANCHE.)_ |
| | | | | |
_(REGISTRY-ARCHITECTURE returned to OPEN · INTER-TRANCHE at refresh 49
(2026-11-25 — RA-CORE:1 closure transition; row written by the
state-changing act per R-2). It had vacated this section at refresh 48
(RA-CORE:1 opened); the refresh-47 inter-tranche row is preserved in the
refresh-47 log entry below. The refresh-49 inter-tranche row was vacated
at refresh 50 (RA-TAX:2 opened); its by-reference content — closure
chain, successor posture, ratified-outputs inventory — is preserved in
the refresh-49 and refresh-50 log entries below.)_
_(ALPHA-DEMO moved to CLOSED · RETIRED at refresh 45 (2026-11-25,
AD-ALPHA-DEMO-PROGRAMME-REVIEW-01). The 2026-11-22 inter-tranche row —
seeded pre-tranche and stale through the programme's full life — was
replaced; its by-reference content is preserved in the refreshed history
row below.)_

---

## OPEN · DORMANT

| Programme | Dormancy act + date | Last decision before dormancy | Authority (act + locator) | Restart-condition reference |
|---|---|---|---|---|
| **ADR-GOV** | ADR-GOV-DORMANCY-01 (2026-11-03) — PROGRAMME-DORMANCY-01; live marker: `.fugue/state/adr-gov/programme-dormancy.md` (promoted copy: `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md`) | T4-CLOSURE-01 ENACTED; DG-04 rendered in T4-D4 — ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE | ADR-GOV-DORMANCY-01 Programme Dormancy Authority Act (authorised; Tech Lead, 2026-11-03) — act record: `.fugue/history/governance/ADR-GOV/ADR-GOV-DORMANCY-01.md` | R1 materially new programme-governance evidence vs the T4-D4 evidence position, or R2 authority-directed reopening — see live marker "Restart conditions"; one read there answers reason, last decision, governance position, unresolved populations and restart conditions |
| _None. No programme is currently dormant._ | | | | |
_(ECOS vacated this section at refresh 51 (2026-11-27) — restart act
PROGRAMME-RESTART-ECOS-01 (FM-M5) under Authority commission RESTART-ECOS-01,
R1 + R3 hold (R2 recorded NOT the basis); ECOS moved to OPEN · ACTIVE-TRANCHE
(ECOS-F:POST-7-RESTART opened). The dormancy row above was retired with the
live marker; the dormancy record is preserved verbatim at
`.fugue/history/ECOS-ecosystem-expansion/PROGRAMME-DORMANCY-ECOS-01.md`, and
this retired row's by-reference content — closure chain, authority locators,
restart conditions — is preserved in that record and in the refresh-41 and
refresh-51 log entries below.)_ | | | | |

---

## CLOSED · RETIRED

| Programme | Closure decision | Authority (act + locator) | Notes |
|---|---|---|---|
| **REGISTRY-ARCHITECTURE** (registry-architecture) | Programme Closure Determination 2026-11-26: **REGISTRY-ARCHITECTURE FORMALLY CLOSED** — COMPLETE and CLOSED; both tracks COMPLETE/CLOSED/FINAL REVIEWED; no acceptance debt, no validation debt, no commissioned work open; certified realised architecture preserved — **Chorais c588f9b7f21243fb3e15dc7464d3b52accf715db** (PC-0..PC-4 outputs, corpus ADR-0151..ADR-0159, governance records) and **Lattice 68f3ae61f70977a72ae80aa5e1a515fb2a293db3** (PL-1..PL-5 outputs, fixtures, validation suites), verified by exact hash; adopted corpus **ADR-0151..ADR-0159**; conformance models **D-CON-1/2/3**; residual streams F3, A1, A4, Q1, RQ-D-3 confirmed independent governance streams (not closure blockers); Register Revision 11 → 12 with full regeneration (Rev 11 supported for old-revision conformance exercise only — RA session-log §26) | **AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01** (EFFECTUAL UPON ISSUE; verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md`) + **AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01** (same directory); executor-final reviews **AUTHORITY-REAL-LAT-FINAL-REVIEW-01** / **AUTHORITY-REAL-CHO-FINAL-REVIEW-01** | Closed-programme row written at refresh 51 (2026-11-27 — R-4 repair; the registry row had remained OPEN · ACTIVE-TRANCHE (RA-TAX:2, refresh 50) against a state domain recording FORMALLY CLOSED since 2026-11-26; state domain wins). Working state domain held in place at `.fugue/state/REGISTRY-ARCHITECTURE/` (active-tranche.md regeneration note records FORMALLY CLOSED; prior-tranche/tranche-map/preservation posture intact). The refresh-50 active-tranche row is preserved verbatim in the refresh-51 log entry below. Executor briefing for the ECOS restart: `ECOS-F-RESTART-BRIEFING-01.md` (programme-history root) |
| **DEMO-ALIGNMENT** (demo-alignment) | Programme Review Determination 2026-11-25: **MISSION ACHIEVED** · DEMO-ALIGNMENT = COMPLETE · CLOSED · **HISTORICAL**; O-1…O-6 all ACHIEVED; CC-1…CC-7 all SATISFIED; tranches DEMO-AL:1/:2/:3/:4/:5 + predecessor DPI-WP-1 all COMPLETE with recorded closure determinations; ALPHA READINESS = READY adopted as the formal programme terminal state (per AD-AL5-WP2-REVIEW-01, after AL5-WP1 validation 304 tests/63 captures → AL5-WP2 corrections of R-01/R-02/R-03/R-08, ledger 7 IMPROVED/3 UNCHANGED/0 REDUCED, R-15 CARRIED RISK); AL3-P12 satisfied programme-wide (REDUCED = 0, 0 escalations); no open programme obligations, findings or blockers | AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 (verbatim: `.fugue/history/DEMO-ALIGNMENT/programme-history/AUTHORITY-AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01.md`) consuming the programme review deliverable `DEMO-ALIGNMENT-PROGRAMME-REVIEW.md` (recommendation YES WITH FUTURE CONCERNS, accepted); AL:5 closure chain: AL5-WP1-COMMISSION-01 → AD-AL5-WP1-REVIEW-01 → AL5-WP2-COMMISSION-01 → AD-AL5-WP2-REVIEW-01 (AL:5 rulings filed verbatim at `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL5-WP1-REVIEW-01.md` / `AUTHORITY-AD-AL5-WP2-REVIEW-01.md` under RN-1); commit receipt b3bdfc2c (unpushed — push authority reserved) | Retired in place (RN-1…RN-8 executed 2026-11-25): working domain `.fugue/state/DEMO-ALIGNMENT/` held with retirement marker `programme-retired.md` (tranche-map + prior-tranche refreshed to final posture); authoritative history `.fugue/history/DEMO-ALIGNMENT/` (programme map → HISTORICAL; completion model CC record; AL:5 session-log §4 closure entry); programme review addendum records determination receipt (RN-8); deferred risks (R-15 `_error_payload` recursion `sutarti/cli/client.py:35` — carried, never trigger without authority; R-11/R-12; XM8 re-freeze A4; CAND-0146 promotion) and pending authority calls are future-concern candidates **DA-FC-01…19**, routed with ALPHA-DEMO FC-1…9 to the forthcoming Future Concerns & Open Questions Register (determination §11/§15) |
| **ALPHA-DEMO** (alpha-demo) | Programme Review Determination 2026-11-25: **MISSION ACHIEVED** · ALPHA-DEMO = COMPLETE · CLOSED · **HISTORICAL**; 2026-11-23 closure upheld (not reopened, invalidated or superseded); tranches 1–3 CLOSED confirmed; post-closure commissioned activity **ALPHA-DEMO:4** (Chord Assembly Graph Runtime Execution Enablement, 2026-11-24) **ACCEPTED**; OI-1 CLOSED; 9/9 deliverable domains DELIVERED; no open acceptance conditions, obligations or blockers | AD-ALPHA-DEMO-PROGRAMME-REVIEW-01 (verbatim: `.fugue/history/ALPHA-DEMO/programme-history/AUTHORITY-PROGRAMME-REVIEW-ALPHA-DEMO-01.md`), incorporating AUTHORITY-ALPHA-DEMO-4-REVIEW-01 (verbatim: `.fugue/history/ALPHA-DEMO/AUTHORITY-ALPHA-DEMO-4-REVIEW-01.md`; review deliverable `ALPHA-DEMO-4-REVIEW.md`); original closure: Programme Closure Act (`programme-history/AUTHORITY-PROGRAMME-CLOSURE-ALPHA-DEMO.md`) | Retired in place: working domain `.fugue/state/ALPHA-DEMO/` held with retirement marker `programme-retired.md`; authoritative history `.fugue/history/ALPHA-DEMO/` (programme map updated to HISTORICAL); succession DEMO-ALIGNMENT completed independently within the recorded candidate frame (ALPHA READINESS = READY per AD-AL5-WP2-REVIEW-01); FC-1…FC-9 routed to the forthcoming Future Concerns & Open Questions Register (determination §7/§11) |
| **HITL-3** | PROGRAMME CLOSED · SUCCESSOR AUTHORISED: ECOS — retired 2026-10-14; completion authority AUTHORISED_COMPLETE_WITH_ROUTED_DEBT | Tech Lead programme-close directive 2026-10-14 — working report: `.fugue/state/programme-close-report.md`; authoritative closure record in the archive (`programme-history/programme-closure-record.md`) | Retired via the existing programme-close path; D-1 precedent — completion-determined programmes retire, they do not become dormant. **Successor ECOS opened 2026-10-15 (see OPEN · INTER-TRANCHE)** |
| **FM-M5** | FM-M5-PROGRAMME-CLOSE-01 (2026-11-03) — determination **COMPLETE**; capability (DORMANT / PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01 / two transitions / D-1) and programme registry remain **ADOPTED · APPLIED · VALIDATED BY CONSUMPTION** and active for all consumers | FM-M5-PROGRAMME-CLOSE-01 Programme Closure Act (authorised; Tech Lead, 2026-11-03) — closure record: `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`; determination record: `.fugue/history/governance/FM-M5/FM-M5-EVIDENCE-REVIEW-01.md` | Retired via the programme-close path; D-1 consistent — completion-determined programmes retire, they do not become dormant. Single tranche M5-T1 CLOSED 2026-11-03 (M5-T1-CLOSURE-01). Frozen operational state: `.fugue/history/governance/FM-M5/programme-state/`; retired working domain held in place at `.fugue/state/fm-m5/`. Carry-forwards: CF-01 ADR-GOV (OPEN · DORMANT, ADR-GOV authority), CF-02 global skill promotion (separate authority decision), CF-03 future consumers (programme-specific authority acts) |
| **ADR-SKILLS** | ADR-SKILLS-CLOSE-01 (2026-11-04) — Programme Closure Record, Status: CLOSED; determination **COMPLETE** (PC-1 determination basis: AS-T2-RC1 reconciliation accepted by the Programme Authority; completion-model CC conditions evidenced, AC-1…AC-7 demonstrated by D7). Delivered: eight operational project-local ADR skills (8/8 implemented, 8/8 validated — SC-01…SC-07 PASS), candidate ADR model (`.fugue/work/adr-candidates/`, next number 0109), validation evidence archive (`.fugue/history/governance/ADR-SKILLS/AS-T2/validation/`). Capability disposition: Operational Transfer — Implemented · Validated · Operational · Available For Use; ownership passed to Repository Operational Use | ADR-SKILLS-CLOSE-01 Programme Closure Act (authorised; Programme Authority, 2026-11-04; Closure Basis: AS-T1-CLOSE-01 · AS-T2-CLOSE-01 · AS-T2-RC1) — closure record: `.fugue/history/governance/ADR-SKILLS/programme-history/programme-closure-record.md`; retirement marker: `.fugue/state/adr-skills/programme-retired.md`; close report: `.fugue/state/adr-skills/programme-close-report.md` | Retired via the programme-close path; frozen operational state: `.fugue/history/governance/ADR-SKILLS/programme-state/` (13 artefacts + programme summary); retired working domain held in place at `.fugue/state/adr-skills/`. No successor programme (Operational Transfer); next authorised direction: Return to ECOS. Future items recorded, not owned: FM-M6 project-scope concern (`.fugue/future/`); RC-F4 global `~/.agents/skills/` alignment (separate authority act) |
| **FM-M6** | FM-M6-T1-CLOSURE-01 (2026-11-19) — determination **CLOSED · SUCCESSFUL**; single-tranche methodology programme (FM-M6-T1 — DECOR Model Conformance); delivered `fugue-tranche-open` v1.9 + `fugue-reconcile` v1.3 five-section DECOR conformance (decor-model §3/§9) and the ECOS-F:2 DECOR §7 mutation; DECOR-FM-M6.1 RATIFIED/ARCHIVED; no successor | FM-M6-T1-CLOSURE-01 Tranche Closure Act (authorised; user grant verbatim, FM-M6-T1 Authority Record, 2026-11-19) — closure record: `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-CLOSURE-01.md`; authority record: `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-AUTHORITY-RECORD.md`; frozen operational state: `.fugue/history/governance/FM-M6/FM-M6-T1/programme-state/`; retired working domain held in place at `.fugue/state/fm-m6/` | Retired in place on the same day as opening (single-tranche implement-and-close pass, explicitly authorised); no successor tranche; FM-M6-CANDIDATE (project scope/themes future concern) unaffected and not pursued (ruling M6-R4); deferred Opportunities O-OP-1/O-OP-2 remain recorded in the ratified DECOR as non-mandatory |
| **Strategic Review Programme** | Closed as historical programme evidence (Burn Batches 03–04) | `.fugue/history/governance/strategic-review-programme/INDEX.md` | Legacy-model historical record; observations only, not a source of authority |

---

## NOT OPENED

_None. Every authorised programme in the corpus is OPEN or CLOSED._

_(ECOS-E…I, the remaining ECOS tranche topology, are tranche openings — not programme openings; they are tracked in `.fugue/state/ecos/tranche-map.md`, not here. ECOS-E's draft charter is NOT APPROVED.)_

---

## Adjacent working-state domains (not programmes)

For discovery completeness: `.fugue/state/fm-29-validation/` holds FM-29
Validation Activity working state (rehearsal outputs; FM-29 itself is an
unapproved methodology finding — `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md`,
Status: PROPOSED, Approved: NO). `.fugue/state/ecos/ecos-readiness/` holds the
accepted ECOS Readiness Determination working state — **consumed entry
evidence for ECOS's programme open (2026-10-15)**, now historical context,
not live programme state. Neither domain is a programme.

**ECOS programme state domain.** ECOS's live programme working state
resides at `.fugue/state/ecos/` (programme-open-report.md, prior-tranche.md,
tranche-map.md, programme-inputs.md, ecos-readiness/) — relocated from the
`.fugue/state/` root on 2026-11-04 under ADR-GOV-CLARIFICATION-01
(Programme State Domain Normalisation). It is mutated only by ECOS acts; the
root `programme-close-report.md` / `programme-close-checklist.md` are HITL-3's
retirement records (2026-10-14) held in place.

---

## Programme count and last registry verification

- Programmes tracked: 10 (ADR-GOV, ALPHA-DEMO, DEMO-ALIGNMENT, FM-M5, FM-M6, ECOS, HITL-3, Strategic Review Programme, ADR-SKILLS, REGISTRY-ARCHITECTURE)
- Seeded / verified against state domains: 2026-11-03 (FM-M5-APPLICATION-02); ECOS row re-verified 2026-11-22 (refresh 40 — REG-2026-11-R1) and moved to OPEN · DORMANT at refresh 41 (2026-11-22, CT-1 reconciliation; dormancy marker `.fugue/state/ecos/programme-dormancy.md`); ALPHA-DEMO seeded from `.fugue/state/ALPHA-DEMO/` 2026-11-22 (refresh 41); DEMO-ALIGNMENT row re-verified against its state domain and moved to CLOSED · RETIRED 2026-11-25 (refresh 46 — AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to OPEN · ACTIVE-TRANCHE 2026-11-25 (refresh 48 — RA-CORE:1 opened); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to OPEN · INTER-TRANCHE 2026-11-25 (refresh 49 — RA-CORE:1 closed); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to OPEN · ACTIVE-TRANCHE 2026-11-25 (refresh 50 — RA-TAX:2 opened); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to CLOSED · RETIRED 2026-11-27 (refresh 51 — R-4 repair; state domain: PROGRAMME FORMALLY CLOSED per AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, 2026-11-26); ECOS row re-verified against its state domain and moved from OPEN · DORMANT to OPEN · ACTIVE-TRANCHE 2026-11-27 (refresh 51 — restart act PROGRAMME-RESTART-ECOS-01 + tranche ECOS-F:POST-7-RESTART opened under commission RESTART-ECOS-01); ECOS row re-verified against its state domain and moved from OPEN · ACTIVE-TRANCHE to OPEN · INTER-TRANCHE 2026-11-27 (refresh 52 — closure determination AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01; ECOS-F:POST-7-RESTART COMPLETE/ACCEPTED/CLOSED); ECOS row updated 2026-11-27 (refresh 53 — charter-approval disposition write point: ECOS-F:8 charter APPROVED by AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01, DI-A/DI-B/DI-C settled, Understanding Boundary Clause and BC-1..BC-8 binding; programme remains OPEN · INTER-TRANCHE — no state transition; refresh-52 row preserved verbatim in the refresh-53 log entry); ECOS row re-verified against its state domain and moved from OPEN · INTER-TRANCHE to OPEN · ACTIVE-TRANCHE 2026-11-27 (refresh 54 — opening determination AUTHORITY-ECOS-F-8-OPEN-01, EFFECTUAL UPON ISSUE; ECOS-F:8 opened and activated, FM-M3 Phases A–D complete; refresh-53 row preserved verbatim in the refresh-54 log entry); ECOS row updated 2026-11-27 (refresh 55 — work-unit commission write point: ECOS-F:8:0 commissioned under AUTHORITY-ECOS-F-8-0-COMMISSION-01 and executed same day, deliverables D-1..D-9 filed awaiting Authority review; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-54 row preserved verbatim in the refresh-55 log entry); ECOS row updated 2026-11-27 (refresh 56 — artefact-approval write point: AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01, Understanding Artefact APPROVED/CANONICAL/RECORD CLASS, DI-N settled `ecos/understanding`, ECOS-F:8:0 recorded COMPLETE and ACCEPTED; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-55 row preserved verbatim in the refresh-56 log entry); ECOS row updated 2026-11-27 (refresh 57 — work-unit realisation write point: AUTHORITY-ECOS-F-8-1-COMMISSION-01, ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED same day, D-1..D-8 filed, 29 invariants catalogued, RC-1 routed CR-3 gating :8:3; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-56 row preserved verbatim in the refresh-57 log entry); ECOS row updated 2026-11-27 (refresh 58 — RC-1 review write point: AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 issued and executed same day, D-1..D-6 + execution record filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/`, disposition recommendation **D-B — Authority Alignment** (Revision 14 already the effective authoritative register baseline; targeted alignment determination sufficient; no uplift required), **RC-1 remains routed pending the Authority's alignment determination with the :8:3 gate standing**; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-57 row preserved verbatim in the refresh-58 log entry); ECOS row updated 2026-11-27 (refresh 59 — register-baseline alignment write point: AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 issued accepting Disposition D-B, Revision 12 → 13 → 14 lineage recognised, Revision 14 confirmed governing register baseline for successor ECOS work, R-1 operative intent preserved, no uplift required, RC-1 DISPOSITIONED and closed, RC-1 execution constraint lifted releasing the :8:3 register-baseline gate; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-58 row preserved verbatim in the refresh-59 log entry); ECOS row updated 2026-11-27 (refresh 60 — consumption-wave write point: AUTHORITY-ECOS-F-8-2/3/4-COMMISSION-01 + ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01 issued and ECOS-F:8:2/:8:3/:8:4 executed same day in parallel, 19 deliverable/record files filed, acceptance self-assessment :8:2 PASS 8/8 · :8:3 PASS 8/8 · :8:4 PASS 9/9 · C-1..C-6 all PASS awaiting authority submission review, no new CR-3 route, :8:1 D-6 header documentary correction INV-8-29; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-59 row preserved verbatim in the refresh-60 log entry); ECOS row updated 2026-11-27 (refresh 61 — consumption-wave acceptance write point: AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 issued, :8:2/:8:3/:8:4 and the Consumption Wave each COMPLETE · ACCEPTED, M6-4/M6-5/M6-6/M6-8 preparatory evidence adopted, accepted models confirmed governing baseline for successor work, zero-code-file finding accepted (RF-8), next eligible act AUTHORITY-ECOS-F-8-7-COMMISSION-01; programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-60 row preserved verbatim in the refresh-61 log entry); ECOS row updated 2026-11-27 (refresh 62 — AUTHORITY-ECOS-F-8-7-COMMISSION-01 filed and ECOS-F:8:7 Registry Seam Resolution & Trust Consumption executed (D-1..D-7 + execution record; DP-5-1..5 and DP-6-1..5 dependency bridges complete; AC-8-7-1..11 self-assessed PASS 11/11; zero code files — lattice clean at 68f3ae6); programme remains OPEN · ACTIVE-TRANCHE — no state transition; refresh-61 row preserved verbatim in the refresh-62 log entry)
- Refresh triggers: any act under R-2; any consumer-flagged contradiction (R-4)

## Refresh log

- **2026-11-27 (refresh 62 — AUTHORITY-ECOS-F-8-7-COMMISSION-01; ECOS-F:8:7
  Registry Seam Resolution & Trust Consumption executed; programme remains
  OPEN · ACTIVE-TRANCHE — no state transition).**
  **AUTHORITY-ECOS-F-8-7-COMMISSION-01** was received verbatim
  (EFFECTUAL UPON ISSUE — no date placeholder, none added) and filed
  unmodified at `.fugue/history/ECOS-ecosystem-expansion/`
  `ECOS-F/Tranche-8-Understanding-Services/`
  `ECOS-F-8-7-commission-authority-act.md` (integration-bridge
  commission linking the accepted Consumption Wave to the
  closure-critical sequence). **ECOS-F:8:7 was executed same day**
  against the mandatory consumed inputs (:8:2/:8:3/:8:4 accepted
  deliverables, ADR-0152/0157, D-REAL-LAT-13, ECOS-CON-TRUST-01):
  deliverables **D-1..D-7 + execution record** filed (seam consumption
  specification · trust consumption specification · trust–provenance
  separation review · integrated failure model · integration evidence
  package · successor dependency matrix · authority recommendation
  package). Key findings: resolution exclusively via the seam's three
  construction-guaranteed modes under RG-1 at Revision 14 — **FF-4 the
  only reachable resolution class, FF-3 structurally unreachable**
  (revision drift is construction refusal, never a resolution verdict);
  ambiguity fails closed twice (construction + FF-4 per ADR-0152 D-H);
  no persisted locator (INV-8-19/8-20); four-phase **stateless**
  Layer-B trust lifecycle with post-use verdict discarded and every
  use point re-evaluating; six trust–provenance closest-approach
  points CA-1..CA-6 resolved by consumed law (no trust value ever
  enters provenance or survives evaluation); five-layer integrated
  failure model under ADR-0157 D-8 ownership + ADR-0152 D-H
  addressability precedence; **DP-5-1..DP-5-5 and DP-6-1..DP-6-5
  dependency bridges complete** for :8:5 (Deterministic Replay —
  byte-identity covers artefact/provenance, not trust verdicts;
  replay re-runs Layer B) and :8:6 (Engram Boundaries — B-1..B-5
  evidence map). Acceptance self-assessed **AC-8-7-1..11 PASS 11/11**
  plus C-1..C-7 and S-1..S-8 at specification grade, behavioural
  halves of AC-8-7-4/C-5 explicitly deferred to :8:5/:8:6/:8:8/:8:V-01
  as recorded obligations (non-claims). No new CR-3 routing; RC-1
  CLOSED; RC-2..RC-6 unchanged. **Zero code files touched; Lattice
  clean at certified commit 68f3ae6.** COMPLETE/ACCEPTED awaits
  authority submission review; D-7 requests A-1 gate acceptance,
  A-2 authorisation to consider :8:5/:8:6 commissioning, A-3
  routed-concern register confirmation. No work package opened;
  :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED; thirteen pauses
  UNLIFTED. Programme count unchanged (10). This row written by the
  state-changing act per R-2; the refresh-61 row is preserved verbatim
  below — no content lost.

  > Preserved verbatim — ECOS refresh-61 active-tranche row (updated at
  > refresh 62):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12) consumed: **AUTHORITY-ECOS-F-8-1-COMMISSION-01 issued** and work unit **ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED** under it (realisation work package — Understanding Artefact Class Realisation; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-1-commission-authority-act.md`) — deliverables **D-1..D-8 filed** + execution record (five-block semantic record-class specification · typed reference model R-C1..R-C6 · PR-1..PR-6 carriage with CR-5 monotonicity and FF-9 failures · admission contract V-1..V-9 + CR-9 obligations · Registry Seam resolution specification per D-REAL-LAT-13 · **29 machine-checkable invariants INV-8-1..INV-8-29** (I-A Identity · I-B Provenance · I-C Admission · I-D Boundary · I-E Replay · I-F Trust-consumption) · certification mapping M6-1..M6-10 + CP4-C1..C8 floor + extension claims E-1..E-5 · recommendation package A1..A5); routed concerns RC-1..RC-6 — **RC-1 register revision baseline reconciliation (R-1 Revision 12 vs D-REAL-LAT-13 seam-pinned revision 14) routed D-CON-1 CR-3: :8:3 register declaration gated pending authority disposition**; semantic-only specification (no serialisation format, ADR-0157 D-11); SP-1..SP-7 consumed verbatim, EX-1..EX-19 honoured, AC-08-2/ADR-C11 bar held; **ECOS-F:8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §10 anticipates :8:2/:8:3/:8:4 as parallel consumption work packages — consideration only). **AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 issued and EXECUTED** (Register Baseline Alignment Review — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md`, ECOS-F root — programme-scoped targeted review commission, diagnostic only) — deliverables **D-1..D-6 + execution record** filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/`: RQ-1 R-1 = generation/construction baseline, its Revision-12 selection tracing to the realignment record's observation of the REAL-LAT-01 11→12 bump only (the certified estate's machinery advances to revisions 13/14 under REAL-LAT-03/04, both 2026-11-26, not accounted — labelled inference, MEDIUM–HIGH 78); RQ-2 Revision 14 = REAL-LAT-04 (PL-5 Registry Seam Activation, ADR-0153) machinery-level register amendment, RA-commissioned (AUTHORITY-REAL-LAT-04-COMMISSION-01), acknowledged (AD-REAL-LAT-04 D-5/D-6 ACKNOWLEDGED; deltas within authorised scope), certified and hash-preserved (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, lattice commit 68f3ae6) — **the certified estate's register revision, seam-construction-pinned at 14**; RQ-3 machinery declarations only (rev 13: provenance_chain PR-1..PR-6 + Layer-A authority_trust fail-closed admission gate + declared_trust_context; rev 14: registry_seam block) — **no field or class contract change at either step**; RQ-4 Revision 14 alters no certified behaviour (it is the certified behaviour; CP4-C1..C8 floor intact; M6-4/M6-7 natively satisfiable only at 14; no CP-5; fail-closed properties strengthened); RQ-5 no ratified artefact incorrect in substance (R-1's numeric designation documentary-stale; operative content — post-RA generation baseline, Revision 11 conformance-only — preserved and strengthened at 14, supported_revisions [1..14]); RQ-6 divergence classified Documentary (origin) / Administrative (effect) — not behavioural, no architectural component. **Recommended disposition: D-B — Authority Alignment** (exactly one per commission §6): Revision 14 is already the effective authoritative register baseline; a targeted alignment determination is sufficient (suggested form AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 — record the lineage, confirm Revision 14 as the governing register baseline for successor ECOS work, record R-1's operative intent as preserved, discharge RC-1); **no uplift activity required** (F-8); confidence HIGH (87). **RC-1 remains routed (unresolved) pending that Authority act; the :8:3 gate stands**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 issued and ACCEPTED** (Register Baseline Alignment Determination — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md`, ECOS-F root, programme-scoped baseline-alignment determination) — adopts Disposition **D-B — Authority Alignment** (D-1), records Revision 12 → 13 → 14 as the authority-complete continuation of the register lineage considered by R-1 (D-3; findings F-1..F-3), determines **Revision 14 the governing register baseline for successor ECOS work** (D-4; AN-2), preserves R-1's operative intent and the validity of all prior ratified acts — POST-7-RESTART closure review, :8 charter approval, artefact approval, :8:0 and :8:1 outputs — interpreted through this alignment (D-2/D-5), confirms **no behavioural, architectural or certification divergence** — Documentary origin / Administrative effect; CP4-C1..C8 floor, Understanding Capability Extension and M6 obligations intact; no CP-5 (F-4..F-6) — and requires **no uplift programme** (D-6); the Registry Seam's revision-14 construction pinning confirmed consistent with the certified estate (D-7). **RC-1 DISPOSITIONED and CLOSED (§4); the RC-1 execution constraint LIFTED (§5) — ECOS-F:8:3 Admission Integration no longer blocked on register-baseline ambiguity, commissioning remains a separate authority act**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **Consumption Wave commissioned and EXECUTED same day** (AUTHORITY-ECOS-F-8-2-COMMISSION-01 · AUTHORITY-ECOS-F-8-3-COMMISSION-01 · AUTHORITY-ECOS-F-8-4-COMMISSION-01 + binding acceptance addendum ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01, all EFFECTUAL UPON ISSUE, received 2026-11-27, filed verbatim at `Tranche-8-Understanding-Services/`; parallel executor execution with disjoint write scopes) — :8:2 Discovery Candidate-Set Consumption (D-1..D-5 + execution record: six consumption paths P-1..P-6, rules CS-1..CS-10, contract CCC-8-2, seven surfaces S-1..S-7 classified under the binding ECOS-CON-DIS-01 D2 vocabulary, eleven ADR-0156 prohibitions verified, candidate-set-only maintained through every realised path, `internal/discovery` consumed read-only as registry-side substrate, Understanding Event determined not an ADR-0156 discovery surface) · :8:3 Admission Integration (D-1..D-5 + execution record: five-stage Construct → Ingest → Validate → Arbitrate → Coerce consumed unchanged, V-1..V-9 realised, CR-9 register Δ1..Δ8, failure catalogue F-1..F-12 classified into FR-CAN-1 only, denials persist nothing, Layer-A conformant-by-absence — no Authority StructuredRecord surface on the class) · :8:4 Provenance Carriage (D-1..D-6 + execution record: PR-1..PR-6 with MUST-answer/MUST-NOT-travel floor, CR-5 monotonicity verified across 12 scenarios incl. adversarial rewrite, FF-9 per-element failure model, trust/provenance separation review with closest-approach analysis showing no field approaches a trust surface) — acceptance self-assessment per addendum gates: :8:2 **PASS 8/8** · :8:3 **PASS 8/8** · :8:4 **PASS 9/9** · common C-1..C-6 all PASS (COMPLETE/ACCEPTED status remains an authority submission-review determination — deliverables filed awaiting review); :8:1 D-6 header documentary correction INV-8-1..INV-8-27 → INV-8-1..INV-8-29 (body already correct); no new CR-3 route raised; RC-2..RC-6 remain routed; :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED; wave outputs establish the consumed substrate required by :8:7 per the commissions' coordination direction. **Consumption Wave ACCEPTED** (AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01, EFFECTUAL UPON ISSUE, received 2026-11-27, filed verbatim at `Tranche-8-Understanding-Services/AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01.md`) — :8:2/:8:3/:8:4 each **COMPLETE · ACCEPTED** (AD-1..AD-3), Consumption Wave **COMPLETE · ACCEPTED** (AD-4); findings RF-1..RF-8: no implementation or runtime-construction activity, no unauthorised semantic expansion, the Understanding-Event-not-a-discovery-surface determination and the internal/discovery registry-side-substrate classification accepted, admission pipeline preserved unmodified, no trust-state persistence surface introduced, ADR-0154/0156/0157 and the Registry Architecture unmodified, no new CR-3 routing, RC-2..RC-6 unchanged; **RF-8: ECOS-F:8 amended zero code files — Lattice byte-for-byte unchanged at certified commit 68f3ae6**; AD-5 M6-4/M6-5/M6-6/M6-8 preparatory evidence adopted (final milestone certification remains future work); AD-6 the accepted invariant/contract/admission/discovery/provenance models are the governing baseline for successor ECOS-F:8 work; AN-1 the INV-8-29 administrative correction accepted; AN-2 RC-1 CLOSED reaffirmed; AN-3 AC-08-2/ADR-C11 remain active constraints. Programme position: :8:0..:8:4 all COMPLETE · ACCEPTED; next eligible authority action **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (Registry Seam Resolution & Trust Consumption) feeding the closure-critical :8:5 → :8:6 → :8:8 → :8:V-01 sequence; :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§19 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act · `ECOS-F-8-1-commission-authority-act.md` · `ECOS-F-8-1-execution-record.md` · `ECOS-F-8-1-d1..d8-*.md` eight deliverables · `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md` review commission act · `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/` (d1..d6 + execution record) · `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` register-baseline alignment determination act · `ECOS-F-8-2-commission-authority-act.md` · `ECOS-F-8-3-commission-authority-act.md` · `ECOS-F-8-4-commission-authority-act.md` · `ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01.md` · `ECOS-F-8-2-d1..d5-*.md` five deliverables + execution record · `ECOS-F-8-3-d1..d5-*.md` five deliverables + execution record · `ECOS-F-8-4-d1..d6-*.md` six deliverables + execution record · `AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01.md` consumption-wave acceptance determination act); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening, :8:1, RC-1-review, register-baseline-alignment, consumption-wave and wave-acceptance updates)

  ```

- **2026-11-27 (refresh 61 — AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-
  REVIEW-01; Consumption Wave COMPLETE · ACCEPTED; programme remains
  OPEN · ACTIVE-TRANCHE — no state transition).**
  **AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01** was received
  verbatim (EFFECTUAL UPON ISSUE — no date placeholder, none added)
  and filed unmodified at `.fugue/history/ECOS-ecosystem-expansion/`
  `ECOS-F/Tranche-8-Understanding-Services/`
  `AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01.md` (tranche-level
  submission review and acceptance determination for the refresh-60
  Consumption Wave). Determinations: **:8:2/:8:3/:8:4 each COMPLETE ·
  ACCEPTED** (AD-1..AD-3); **Consumption Wave COMPLETE · ACCEPTED**
  under ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01 (AD-4). Findings
  RF-1..RF-8: all commissions within authorised scope; no
  implementation or runtime-construction activity; no unauthorised
  semantic expansion; the Understanding-Event-not-a-discovery-surface
  determination and the internal/discovery registry-side-substrate
  classification accepted (RF-2); admission pipeline preserved
  unmodified, denials persist nothing (RF-3); no trust-state
  persistence surface (RF-4); ADR-0154/0156/0157 and the Registry
  Architecture unmodified (RF-6); no new CR-3 routing or
  constitutional concerns, RC-2..RC-6 unchanged (RF-7); **RF-8: the
  Authority accepts that ECOS-F:8 amended zero code files — Lattice
  byte-for-byte unchanged at certified commit 68f3ae6**. AD-5: the
  submitted certification evidence adopted as authoritative basis for
  M6-4/M6-5/M6-6/M6-8 preparatory evidence (final milestone
  certification remains future work). AD-6: the accepted invariant,
  contract, admission, discovery and provenance models are the
  governing baseline for successor ECOS-F:8 work. AN-1: INV-8-29
  administrative correction accepted. AN-2: RC-1 CLOSED reaffirmed.
  AN-3: AC-08-2/ADR-C11 remain active constraints. Programme
  position: :8:0..:8:4 all COMPLETE · ACCEPTED; thirteen pauses
  UNLIFTED. Successor direction: next eligible authority action
  **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (Registry Seam Resolution &
  Trust Consumption), consuming the accepted :8:2/:8:3/:8:4 outputs
  and preparing the closure-critical :8:5 → :8:6 → :8:8 → :8:V-01
  sequence; no work package opened by this determination; :8:5..:8:8 +
  :8:V-01 remain PROPOSED — NONE OPENED. Programme count unchanged
  (10). This row written by the state-changing act per R-2; the
  refresh-60 row is preserved verbatim below — no content lost.

  > Preserved verbatim — ECOS refresh-60 active-tranche row (updated at
  > refresh 61):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12) consumed: **AUTHORITY-ECOS-F-8-1-COMMISSION-01 issued** and work unit **ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED** under it (realisation work package — Understanding Artefact Class Realisation; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-1-commission-authority-act.md`) — deliverables **D-1..D-8 filed** + execution record (five-block semantic record-class specification · typed reference model R-C1..R-C6 · PR-1..PR-6 carriage with CR-5 monotonicity and FF-9 failures · admission contract V-1..V-9 + CR-9 obligations · Registry Seam resolution specification per D-REAL-LAT-13 · **29 machine-checkable invariants INV-8-1..INV-8-29** (I-A Identity · I-B Provenance · I-C Admission · I-D Boundary · I-E Replay · I-F Trust-consumption) · certification mapping M6-1..M6-10 + CP4-C1..C8 floor + extension claims E-1..E-5 · recommendation package A1..A5); routed concerns RC-1..RC-6 — **RC-1 register revision baseline reconciliation (R-1 Revision 12 vs D-REAL-LAT-13 seam-pinned revision 14) routed D-CON-1 CR-3: :8:3 register declaration gated pending authority disposition**; semantic-only specification (no serialisation format, ADR-0157 D-11); SP-1..SP-7 consumed verbatim, EX-1..EX-19 honoured, AC-08-2/ADR-C11 bar held; **ECOS-F:8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §10 anticipates :8:2/:8:3/:8:4 as parallel consumption work packages — consideration only). **AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 issued and EXECUTED** (Register Baseline Alignment Review — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md`, ECOS-F root — programme-scoped targeted review commission, diagnostic only) — deliverables **D-1..D-6 + execution record** filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/`: RQ-1 R-1 = generation/construction baseline, its Revision-12 selection tracing to the realignment record's observation of the REAL-LAT-01 11→12 bump only (the certified estate's machinery advances to revisions 13/14 under REAL-LAT-03/04, both 2026-11-26, not accounted — labelled inference, MEDIUM–HIGH 78); RQ-2 Revision 14 = REAL-LAT-04 (PL-5 Registry Seam Activation, ADR-0153) machinery-level register amendment, RA-commissioned (AUTHORITY-REAL-LAT-04-COMMISSION-01), acknowledged (AD-REAL-LAT-04 D-5/D-6 ACKNOWLEDGED; deltas within authorised scope), certified and hash-preserved (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, lattice commit 68f3ae6) — **the certified estate's register revision, seam-construction-pinned at 14**; RQ-3 machinery declarations only (rev 13: provenance_chain PR-1..PR-6 + Layer-A authority_trust fail-closed admission gate + declared_trust_context; rev 14: registry_seam block) — **no field or class contract change at either step**; RQ-4 Revision 14 alters no certified behaviour (it is the certified behaviour; CP4-C1..C8 floor intact; M6-4/M6-7 natively satisfiable only at 14; no CP-5; fail-closed properties strengthened); RQ-5 no ratified artefact incorrect in substance (R-1's numeric designation documentary-stale; operative content — post-RA generation baseline, Revision 11 conformance-only — preserved and strengthened at 14, supported_revisions [1..14]); RQ-6 divergence classified Documentary (origin) / Administrative (effect) — not behavioural, no architectural component. **Recommended disposition: D-B — Authority Alignment** (exactly one per commission §6): Revision 14 is already the effective authoritative register baseline; a targeted alignment determination is sufficient (suggested form AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 — record the lineage, confirm Revision 14 as the governing register baseline for successor ECOS work, record R-1's operative intent as preserved, discharge RC-1); **no uplift activity required** (F-8); confidence HIGH (87). **RC-1 remains routed (unresolved) pending that Authority act; the :8:3 gate stands**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 issued and ACCEPTED** (Register Baseline Alignment Determination — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md`, ECOS-F root, programme-scoped baseline-alignment determination) — adopts Disposition **D-B — Authority Alignment** (D-1), records Revision 12 → 13 → 14 as the authority-complete continuation of the register lineage considered by R-1 (D-3; findings F-1..F-3), determines **Revision 14 the governing register baseline for successor ECOS work** (D-4; AN-2), preserves R-1's operative intent and the validity of all prior ratified acts — POST-7-RESTART closure review, :8 charter approval, artefact approval, :8:0 and :8:1 outputs — interpreted through this alignment (D-2/D-5), confirms **no behavioural, architectural or certification divergence** — Documentary origin / Administrative effect; CP4-C1..C8 floor, Understanding Capability Extension and M6 obligations intact; no CP-5 (F-4..F-6) — and requires **no uplift programme** (D-6); the Registry Seam's revision-14 construction pinning confirmed consistent with the certified estate (D-7). **RC-1 DISPOSITIONED and CLOSED (§4); the RC-1 execution constraint LIFTED (§5) — ECOS-F:8:3 Admission Integration no longer blocked on register-baseline ambiguity, commissioning remains a separate authority act**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **Consumption Wave commissioned and EXECUTED same day** (AUTHORITY-ECOS-F-8-2-COMMISSION-01 · AUTHORITY-ECOS-F-8-3-COMMISSION-01 · AUTHORITY-ECOS-F-8-4-COMMISSION-01 + binding acceptance addendum ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01, all EFFECTUAL UPON ISSUE, received 2026-11-27, filed verbatim at `Tranche-8-Understanding-Services/`; parallel executor execution with disjoint write scopes) — :8:2 Discovery Candidate-Set Consumption (D-1..D-5 + execution record: six consumption paths P-1..P-6, rules CS-1..CS-10, contract CCC-8-2, seven surfaces S-1..S-7 classified under the binding ECOS-CON-DIS-01 D2 vocabulary, eleven ADR-0156 prohibitions verified, candidate-set-only maintained through every realised path, `internal/discovery` consumed read-only as registry-side substrate, Understanding Event determined not an ADR-0156 discovery surface) · :8:3 Admission Integration (D-1..D-5 + execution record: five-stage Construct → Ingest → Validate → Arbitrate → Coerce consumed unchanged, V-1..V-9 realised, CR-9 register Δ1..Δ8, failure catalogue F-1..F-12 classified into FR-CAN-1 only, denials persist nothing, Layer-A conformant-by-absence — no Authority StructuredRecord surface on the class) · :8:4 Provenance Carriage (D-1..D-6 + execution record: PR-1..PR-6 with MUST-answer/MUST-NOT-travel floor, CR-5 monotonicity verified across 12 scenarios incl. adversarial rewrite, FF-9 per-element failure model, trust/provenance separation review with closest-approach analysis showing no field approaches a trust surface) — acceptance self-assessment per addendum gates: :8:2 **PASS 8/8** · :8:3 **PASS 8/8** · :8:4 **PASS 9/9** · common C-1..C-6 all PASS (COMPLETE/ACCEPTED status remains an authority submission-review determination — deliverables filed awaiting review); :8:1 D-6 header documentary correction INV-8-1..INV-8-27 → INV-8-1..INV-8-29 (body already correct); no new CR-3 route raised; RC-2..RC-6 remain routed; :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED; wave outputs establish the consumed substrate required by :8:7 per the commissions' coordination direction. Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§18 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act · `ECOS-F-8-1-commission-authority-act.md` · `ECOS-F-8-1-execution-record.md` · `ECOS-F-8-1-d1..d8-*.md` eight deliverables · `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md` review commission act · `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/` (d1..d6 + execution record) · `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` register-baseline alignment determination act · `ECOS-F-8-2-commission-authority-act.md` · `ECOS-F-8-3-commission-authority-act.md` · `ECOS-F-8-4-commission-authority-act.md` · `ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01.md` · `ECOS-F-8-2-d1..d5-*.md` five deliverables + execution record · `ECOS-F-8-3-d1..d5-*.md` five deliverables + execution record · `ECOS-F-8-4-d1..d6-*.md` six deliverables + execution record); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening, :8:1, RC-1-review, register-baseline-alignment and consumption-wave updates)
  ```

- **2026-11-27 (refresh 60 — Consumption Wave: ECOS-F:8:2/:8:3/:8:4
  commissioned and EXECUTED same day; binding acceptance addendum
  issued; programme remains OPEN · ACTIVE-TRANCHE — no state
  transition).**
  **AUTHORITY-ECOS-F-8-2-COMMISSION-01**,
  **AUTHORITY-ECOS-F-8-3-COMMISSION-01**,
  **AUTHORITY-ECOS-F-8-4-COMMISSION-01** and the binding
  **ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01** were received verbatim
  (EFFECTUAL UPON ISSUE — no date placeholder, none added) and filed
  unmodified at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`
  `Tranche-8-Understanding-Services/`. The three Consumption
  Realisation Commissions were executed the same day in parallel with
  disjoint write scopes: **:8:2 Discovery Candidate-Set Consumption**
  (D-1..D-5 + execution record — six consumption paths P-1..P-6, rules
  CS-1..CS-10, contract CCC-8-2, surfaces S-1..S-7 classified under the
  binding ECOS-CON-DIS-01 D2 vocabulary, eleven ADR-0156 prohibitions
  verified, candidate-set-only maintained, Understanding Event
  determined not an ADR-0156 discovery surface) · **:8:3 Admission
  Integration** (D-1..D-5 + execution record — five-stage Construct →
  Ingest → Validate → Arbitrate → Coerce consumed unchanged, V-1..V-9
  realised, CR-9 register Δ1..Δ8, failures F-1..F-12 into FR-CAN-1
  only, denials persist nothing, Layer-A conformant-by-absence) ·
  **:8:4 Provenance Carriage** (D-1..D-6 + execution record — PR-1..PR-6
  with MUST-answer/MUST-NOT-travel floor, CR-5 verified across 12
  scenarios incl. adversarial rewrite, FF-9 per-element failure model,
  trust/provenance separation with closest-approach review).
  Acceptance self-assessment per the addendum gates: **:8:2 PASS 8/8** ·
  **:8:3 PASS 8/8** · **:8:4 PASS 9/9** · common C-1..C-6 all PASS —
  COMPLETE/ACCEPTED status remains an authority submission-review
  determination; deliverables filed awaiting review. Documentary
  correction applied to the :8:1 D-6 header (INV-8-1..INV-8-27 →
  INV-8-1..INV-8-29; body already correct). No new CR-3 route raised;
  RC-2..RC-6 remain routed (RC-1 closed); :8:5..:8:8 + :8:V-01 remain
  PROPOSED — NONE OPENED. Programme count unchanged (10). This row
  written by the state-changing acts per R-2; the refresh-59 row is
  preserved verbatim below — no content lost.

  > Preserved verbatim — ECOS refresh-59 active-tranche row (updated at
  > refresh 60):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12) consumed: **AUTHORITY-ECOS-F-8-1-COMMISSION-01 issued** and work unit **ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED** under it (realisation work package — Understanding Artefact Class Realisation; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-1-commission-authority-act.md`) — deliverables **D-1..D-8 filed** + execution record (five-block semantic record-class specification · typed reference model R-C1..R-C6 · PR-1..PR-6 carriage with CR-5 monotonicity and FF-9 failures · admission contract V-1..V-9 + CR-9 obligations · Registry Seam resolution specification per D-REAL-LAT-13 · **29 machine-checkable invariants INV-8-1..INV-8-29** (I-A Identity · I-B Provenance · I-C Admission · I-D Boundary · I-E Replay · I-F Trust-consumption) · certification mapping M6-1..M6-10 + CP4-C1..C8 floor + extension claims E-1..E-5 · recommendation package A1..A5); routed concerns RC-1..RC-6 — **RC-1 register revision baseline reconciliation (R-1 Revision 12 vs D-REAL-LAT-13 seam-pinned revision 14) routed D-CON-1 CR-3: :8:3 register declaration gated pending authority disposition**; semantic-only specification (no serialisation format, ADR-0157 D-11); SP-1..SP-7 consumed verbatim, EX-1..EX-19 honoured, AC-08-2/ADR-C11 bar held; **ECOS-F:8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §10 anticipates :8:2/:8:3/:8:4 as parallel consumption work packages — consideration only). **AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 issued and EXECUTED** (Register Baseline Alignment Review — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md`, ECOS-F root — programme-scoped targeted review commission, diagnostic only) — deliverables **D-1..D-6 + execution record** filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/`: RQ-1 R-1 = generation/construction baseline, its Revision-12 selection tracing to the realignment record's observation of the REAL-LAT-01 11→12 bump only (the certified estate's machinery advances to revisions 13/14 under REAL-LAT-03/04, both 2026-11-26, not accounted — labelled inference, MEDIUM–HIGH 78); RQ-2 Revision 14 = REAL-LAT-04 (PL-5 Registry Seam Activation, ADR-0153) machinery-level register amendment, RA-commissioned (AUTHORITY-REAL-LAT-04-COMMISSION-01), acknowledged (AD-REAL-LAT-04 D-5/D-6 ACKNOWLEDGED; deltas within authorised scope), certified and hash-preserved (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, lattice commit 68f3ae6) — **the certified estate's register revision, seam-construction-pinned at 14**; RQ-3 machinery declarations only (rev 13: provenance_chain PR-1..PR-6 + Layer-A authority_trust fail-closed admission gate + declared_trust_context; rev 14: registry_seam block) — **no field or class contract change at either step**; RQ-4 Revision 14 alters no certified behaviour (it is the certified behaviour; CP4-C1..C8 floor intact; M6-4/M6-7 natively satisfiable only at 14; no CP-5; fail-closed properties strengthened); RQ-5 no ratified artefact incorrect in substance (R-1's numeric designation documentary-stale; operative content — post-RA generation baseline, Revision 11 conformance-only — preserved and strengthened at 14, supported_revisions [1..14]); RQ-6 divergence classified Documentary (origin) / Administrative (effect) — not behavioural, no architectural component. **Recommended disposition: D-B — Authority Alignment** (exactly one per commission §6): Revision 14 is already the effective authoritative register baseline; a targeted alignment determination is sufficient (suggested form AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 — record the lineage, confirm Revision 14 as the governing register baseline for successor ECOS work, record R-1's operative intent as preserved, discharge RC-1); **no uplift activity required** (F-8); confidence HIGH (87). **RC-1 remains routed (unresolved) pending that Authority act; the :8:3 gate stands**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. **AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 issued and ACCEPTED** (Register Baseline Alignment Determination — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md`, ECOS-F root, programme-scoped baseline-alignment determination) — adopts Disposition **D-B — Authority Alignment** (D-1), records Revision 12 → 13 → 14 as the authority-complete continuation of the register lineage considered by R-1 (D-3; findings F-1..F-3), determines **Revision 14 the governing register baseline for successor ECOS work** (D-4; AN-2), preserves R-1's operative intent and the validity of all prior ratified acts — POST-7-RESTART closure review, :8 charter approval, artefact approval, :8:0 and :8:1 outputs — interpreted through this alignment (D-2/D-5), confirms **no behavioural, architectural or certification divergence** — Documentary origin / Administrative effect; CP4-C1..C8 floor, Understanding Capability Extension and M6 obligations intact; no CP-5 (F-4..F-6) — and requires **no uplift programme** (D-6); the Registry Seam's revision-14 construction pinning confirmed consistent with the certified estate (D-7). **RC-1 DISPOSITIONED and CLOSED (§4); the RC-1 execution constraint LIFTED (§5) — ECOS-F:8:3 Admission Integration no longer blocked on register-baseline ambiguity, commissioning remains a separate authority act**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§16 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act · `ECOS-F-8-1-commission-authority-act.md` · `ECOS-F-8-1-execution-record.md` · `ECOS-F-8-1-d1..d8-*.md` eight deliverables · `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md` review commission act · `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/` (d1..d6 + execution record) · `ECOS-F/AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` register-baseline alignment determination act); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening, :8:1, RC-1-review and register-baseline-alignment updates)
  ```

- **2026-11-27 (refresh 59 — AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01;
  RC-1 DISPOSITIONED; Revision 14 confirmed governing register baseline;
  programme remains OPEN · ACTIVE-TRANCHE — no state transition).**
  **AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01** was received verbatim
  (EFFECTUAL UPON ISSUE — no date placeholder, none added) and filed
  unmodified at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`
  `AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md` (ECOS-F root —
  programme-scoped baseline-alignment determination, companion to the RC-1
  review at `RC-1-BASELINE-ALIGNMENT-REVIEW/`). The determination adopts
  Disposition **D-B — Authority Alignment** (D-1); records Revision
  12 → 13 → 14 as the authority-complete continuation of the register
  lineage considered by R-1 (D-3, findings F-1..F-3); determines
  **Revision 14 the governing register baseline for successor ECOS work**
  (D-4; AN-2); preserves R-1's operative intent and the validity of all
  prior ratified acts (D-2/D-5); confirms **no behavioural, architectural
  or certification divergence** (F-4..F-6 — Documentary origin /
  Administrative effect; CP4-C1..C8 floor, Understanding Capability
  Extension and M6 obligations intact; no CP-5) and requires **no uplift
  programme** (D-6); confirms the Registry Seam's revision-14 construction
  pinning as consistent with the certified estate (D-7). **RC-1 is
  DISPOSITIONED and closed (§4); the RC-1 execution constraint is lifted
  (§5) — ECOS-F:8:3 Admission Integration is no longer blocked on
  register-baseline ambiguity, commissioning remains a separate authority
  act**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Programme
  count unchanged (10). This row written by the state-changing act per
  R-2; the refresh-58 row is preserved verbatim below — no content lost.

  > Preserved verbatim — ECOS refresh-58 active-tranche row (updated at
  > refresh 59):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12) consumed: **AUTHORITY-ECOS-F-8-1-COMMISSION-01 issued** and work unit **ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED** under it (realisation work package — Understanding Artefact Class Realisation; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-1-commission-authority-act.md`) — deliverables **D-1..D-8 filed** + execution record (five-block semantic record-class specification · typed reference model R-C1..R-C6 · PR-1..PR-6 carriage with CR-5 monotonicity and FF-9 failures · admission contract V-1..V-9 + CR-9 obligations · Registry Seam resolution specification per D-REAL-LAT-13 · **29 machine-checkable invariants INV-8-1..INV-8-29** (I-A Identity · I-B Provenance · I-C Admission · I-D Boundary · I-E Replay · I-F Trust-consumption) · certification mapping M6-1..M6-10 + CP4-C1..C8 floor + extension claims E-1..E-5 · recommendation package A1..A5); routed concerns RC-1..RC-6 — **RC-1 register revision baseline reconciliation (R-1 Revision 12 vs D-REAL-LAT-13 seam-pinned revision 14) routed D-CON-1 CR-3: :8:3 register declaration gated pending authority disposition**; semantic-only specification (no serialisation format, ADR-0157 D-11); SP-1..SP-7 consumed verbatim, EX-1..EX-19 honoured, AC-08-2/ADR-C11 bar held; **ECOS-F:8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §10 anticipates :8:2/:8:3/:8:4 as parallel consumption work packages — consideration only). **AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 issued and EXECUTED** (Register Baseline Alignment Review — disposition of RC-1 Revision 12 vs Revision 14; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md`, ECOS-F root — programme-scoped targeted review commission, diagnostic only) — deliverables **D-1..D-6 + execution record** filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/`: RQ-1 R-1 = generation/construction baseline, its Revision-12 selection tracing to the realignment record's observation of the REAL-LAT-01 11→12 bump only (the certified estate's machinery advances to revisions 13/14 under REAL-LAT-03/04, both 2026-11-26, not accounted — labelled inference, MEDIUM–HIGH 78); RQ-2 Revision 14 = REAL-LAT-04 (PL-5 Registry Seam Activation, ADR-0153) machinery-level register amendment, RA-commissioned (AUTHORITY-REAL-LAT-04-COMMISSION-01), acknowledged (AD-REAL-LAT-04 D-5/D-6 ACKNOWLEDGED; deltas within authorised scope), certified and hash-preserved (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, lattice commit 68f3ae6) — **the certified estate's register revision, seam-construction-pinned at 14**; RQ-3 machinery declarations only (rev 13: provenance_chain PR-1..PR-6 + Layer-A authority_trust fail-closed admission gate + declared_trust_context; rev 14: registry_seam block) — **no field or class contract change at either step**; RQ-4 Revision 14 alters no certified behaviour (it is the certified behaviour; CP4-C1..C8 floor intact; M6-4/M6-7 natively satisfiable only at 14; no CP-5; fail-closed properties strengthened); RQ-5 no ratified artefact incorrect in substance (R-1's numeric designation documentary-stale; operative content — post-RA generation baseline, Revision 11 conformance-only — preserved and strengthened at 14, supported_revisions [1..14]); RQ-6 divergence classified Documentary (origin) / Administrative (effect) — not behavioural, no architectural component. **Recommended disposition: D-B — Authority Alignment** (exactly one per commission §6): Revision 14 is already the effective authoritative register baseline; a targeted alignment determination is sufficient (suggested form AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 — record the lineage, confirm Revision 14 as the governing register baseline for successor ECOS work, record R-1's operative intent as preserved, discharge RC-1); **no uplift activity required** (F-8); confidence HIGH (87). **RC-1 remains routed (unresolved) pending that Authority act; the :8:3 gate stands**; :8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§16 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act · `ECOS-F-8-1-commission-authority-act.md` · `ECOS-F-8-1-execution-record.md` · `ECOS-F-8-1-d1..d8-*.md` eight deliverables · `ECOS-F/AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md` review commission act · `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/` (d1..d6 + execution record)); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening, :8:1 and RC-1-review updates)
  ```

- **2026-11-27 (refresh 58 — AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01;
  RC-1 Register Baseline Alignment Review issued and EXECUTED same day;
  programme remains OPEN · ACTIVE-TRANCHE — no state transition).**
  **AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01** was received verbatim
  (EFFECTUAL UPON ISSUE — no date placeholder, none added) and filed
  unmodified at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`
  `AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01.md` (ECOS-F root —
  programme-scoped targeted review commission: it spans the POST-7-RESTART
  R-1 lineage, the Tranche-8 :8:1 RC-1 routing and future-tranche
  baselines, so it is not placed inside a single tranche directory). The
  commission is **diagnostic only** (§5 non-objectives honoured: no R-1
  amendment, no Revision-14 adoption/rejection, no migration/uplift, no
  Registry Architecture/ADR/D-CON alteration, no certification-posture
  change, no reconciliation-record reopening, :8:2/:8:3/:8:4 not
  commissioned); execution constraint §9 held (:8:3 uncommissioned, no
  self-selected baseline). Execution (two parallel read-only evidence
  passes over chorais corpus + lattice estate; all load-bearing citations
  re-verified by the executor): deliverables **D-1..D-6 + execution
  record** filed at `ECOS-F/RC-1-BASELINE-ALIGNMENT-REVIEW/` — D-1
  Revision-12 Authority Analysis (R-1 verbatim L122–130; generation/
  construction baseline classification; Revision-12 selection traced to
  the realignment record's 11→12 observation, revisions 13/14 not
  accounted — labelled inference) · D-2 Revision-14 Authority Analysis
  (RA commissioned chain: AUTHORITY-REAL-LAT-04-COMMISSION-01 →
  AD-REAL-LAT-04 D-5/D-6 ACKNOWLEDGED → CLOSURE-01 hash-fixed commit
  68f3ae6; seam construction-pinned at 14, refuses all others) · D-3
  Behavioural Comparison Matrix (machinery declarations only; **no field
  or class contract change 12→14**; Layer-A authority_trust gate = the
  one behaviour-tightening delta; seam block = governed verdicts replacing
  blanket refusal) · D-4 Certification Impact Review (CP4 floor intact;
  M6-4/M6-7 natively satisfiable only at 14; no CP-5; fail-closed
  strengthened) · D-5 ECOS Impact Assessment (no ratified artefact
  incorrect in substance; RQ-6 = Documentary origin / Administrative
  effect, not behavioural, no architectural component) · D-6 Disposition
  Recommendation (**D-B — Authority Alignment**, exactly one per §6:
  Revision 14 already the effective authoritative register baseline;
  targeted alignment determination sufficient — suggested form
  AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01: record the lineage,
  confirm Revision 14 as the governing register baseline for successor
  ECOS work, record R-1's operative intent as preserved, discharge RC-1;
  **no uplift required**; D-A/C/D/E rejected with reasons; findings
  register F-1..F-8; success conditions 7/7 PASS). Confidence HIGH (87).
  **RC-1 remains routed (unresolved) pending the Authority's alignment
  determination; the :8:3 register-baseline gate stands**; :8:2..:8:8 +
  :8:V-01 remain PROPOSED — NONE OPENED. Programme count unchanged (10).
  This row written by the state-changing act per R-2; the refresh-57 row
  is preserved verbatim below — no content lost.

  > Preserved verbatim — ECOS refresh-57 active-tranche row (updated at
  > refresh 58):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12) consumed: **AUTHORITY-ECOS-F-8-1-COMMISSION-01 issued** and work unit **ECOS-F:8:1 OPEN FOR EXECUTION and EXECUTED** under it (realisation work package — Understanding Artefact Class Realisation; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-1-commission-authority-act.md`) — deliverables **D-1..D-8 filed** + execution record (five-block semantic record-class specification · typed reference model R-C1..R-C6 · PR-1..PR-6 carriage with CR-5 monotonicity and FF-9 failures · admission contract V-1..V-9 + CR-9 obligations · Registry Seam resolution specification per D-REAL-LAT-13 · **29 machine-checkable invariants INV-8-1..INV-8-29** (I-A Identity · I-B Provenance · I-C Admission · I-D Boundary · I-E Replay · I-F Trust-consumption) · certification mapping M6-1..M6-10 + CP4-C1..C8 floor + extension claims E-1..E-5 · recommendation package A1..A5); routed concerns RC-1..RC-6 — **RC-1 register revision baseline reconciliation (R-1 Revision 12 vs D-REAL-LAT-13 seam-pinned revision 14) routed D-CON-1 CR-3: :8:3 register declaration gated pending authority disposition**; semantic-only specification (no serialisation format, ADR-0157 D-11); SP-1..SP-7 consumed verbatim, EX-1..EX-19 honoured, AC-08-2/ADR-C11 bar held; **ECOS-F:8:2..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §10 anticipates :8:2/:8:3/:8:4 as parallel consumption work packages — consideration only). Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§15 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act · `ECOS-F-8-1-commission-authority-act.md` · `ECOS-F-8-1-execution-record.md` · `ECOS-F-8-1-d1..d8-*.md` eight deliverables); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening update)
  ```

- **2026-11-27 (refresh 57 — AUTHORITY-ECOS-F-8-1-COMMISSION-01;
  ECOS-F:8:1 Understanding Artefact Class Realisation OPEN FOR EXECUTION
  and EXECUTED same day; programme remains OPEN · ACTIVE-TRANCHE — no
  state transition).**
  **AUTHORITY-ECOS-F-8-1-COMMISSION-01** was received verbatim
  (2026-11-27, EFFECTUAL UPON ISSUE — no date placeholder, none added)
  and filed unmodified at `.fugue/history/ECOS-ecosystem-expansion/`
  `ECOS-F/Tranche-8-Understanding-Services/ECOS-F-8-1-commission-`
  `authority-act.md` (work-unit-level act, per the :8:0 commission
  precedent). The commission opens ECOS-F:8:1 — the first execution
  work package of ECOS-F:8 — to realise the approved Understanding
  Artefact as a concrete registry record class: realisable record
  structures, registry contracts, identity/provenance/admission/
  resolution bindings, certification-ready invariants; settled
  positions SP-1..SP-7 consumed verbatim (no reopening); restrictions
  EX-1..EX-19 honoured; commission §7 reaffirms the AN-2
  AC-08-2/ADR-C11 bar (no :8:1 activity against discovery-
  materialisation/visibility-scope/retrieval-ranking/discoverability
  concerns; contact routes D-CON-1 CR-3 with work pausing). Execution
  completed same day: deliverables **D-1..D-8 + execution record**
  filed at `ECOS-F/Tranche-8-Understanding-Services/` — D-1
  record-class specification (five semantic blocks: Identity
  `{ecos/understanding, name, version}` · Descriptive content
  (Results/Candidates/Signals per ACA-09 D-1) · Provenance PR-1..PR-6 ·
  References R-C1..R-C6 · Replay evidence; structural absence
  guarantees machine-checked; category `understanding` recommended,
  never in identity; semantic-only — no serialisation format per
  ADR-0157 D-11/ADR-0151 D-8) · D-2 typed reference model (six
  categories: source knowledge, understanding/lineage, evidence,
  lineage, replay, boundary; all L2 deterministic-in-intent,
  seam-resolved, loud typed failure at use, no proactive repair, no
  persisted locators, no persisted discovery expressions) · D-3
  provenance carriage (PR-1..PR-6 element-by-element; floor-first +
  MAY-travel enrichment; CR-5 append-only monotonicity — versioning
  creates new chains, never rewrites; FF-9 fail-closed on unanswerable
  elements; MUST-NOT-travel enforced; carried ≠ trusted) · D-4
  admission contract (stage-by-stage per ECOS-CON-ADM-01 mapping;
  validation obligations V-1..V-9; CR-9 delta obligations specified —
  records produced at :8:3; failures typed per FR-CAN-1/FF-9; denials
  persist nothing; Arbitrate conformant-by-absence) · D-5 Registry Seam
  resolution (ModeClass/ModeScheme/ModeRegistry pathways consumed as
  realised per D-REAL-LAT-13; exactness-only; ambiguity structurally
  eliminated; FF-4 fail-closed, FF-3 construction-refused; no
  resolution machinery created) · D-6 invariant catalogue (**29
  machine-checkable invariants INV-8-1..INV-8-29**: I-A Identity ×6 ·
  I-B Provenance ×4 · I-C Admission ×4 · I-D Boundary ×6 · I-E Replay
  ×5 · I-F Trust-consumption ×4; mechanisms S/C/B/D; every failure
  typed; no certified fail-closed property weakened) · D-7
  certification mapping (M6-1..M6-10 → realisation elements + evidence
  sources + demonstration work units; CP4-C1..C8 floor contact analysis
  — extension additive, floor undisturbed; extension claim groups
  E-1..E-5) · D-8 recommendation package (A1..A5 + routed concerns
  RC-1..RC-6). Success conditions S-1..S-10 all achieved (D-8
  self-assessment). **Notable finding — RC-1 register revision baseline
  reconciliation, routed not resolved:** R-1 (POST-7-RESTART closure
  review §3) fixes Register Revision 12 as the ECOS generation
  baseline; the realised Registry Seam (D-REAL-LAT-13) pins the
  Canonical Contract Register at revision 14 at construction; no
  behavioural conflict at resolution (seam is register-authoritative
  and construction-refuses drift), but the revision baseline for the
  class's :8:3 register declaration is an authority matter — **routed
  under D-CON-1 CR-3; :8:3 must not proceed against a self-selected
  baseline pending authority disposition**. Non-objectives honoured: no
  implementation code, no production artefact, no register declaration,
  no CR-9 delta records (:8:3 scope), no discovery runtime/grammar, no
  federation runtime, no Engram construction, no provider onboarding,
  no RE-EVALUATE machinery, no corpus/ADR/D-CON amendment; all
  thirteen standing pauses UNLIFTED. Commission §10 successor
  direction: :8:2 (Discovery Candidate-Set Consumption), :8:3
  (Admission Integration) and :8:4 (Provenance Carriage) anticipated as
  parallel consumption work packages — **ECOS-F:8:2..:8:8 + :8:V-01
  remain PROPOSED — NONE OPENED** (subject to the RC-1 gate on :8:3).
  Programme count unchanged (10). This row written by the
  state-changing act per R-2; the refresh-56 row is preserved verbatim
  below — no content lost.

  > Preserved verbatim — ECOS refresh-56 active-tranche row (updated at
  > refresh 57):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 COMPLETE and ACCEPTED** — executed under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) with deliverables **D-1..D-9 filed**, then **APPROVED by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact Approval Determination; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` — ECOS-F root, tranche-level): findings F-1..F-5 confirm all commission success conditions; determinations AD-1..AD-10 — **AD-1** Understanding Artefact APPROVED as the canonical ECOS-F:8 artefact class (approved baseline = D-8 as modified and ratified by the act); AD-2 canonical definition (durable, descriptive output record of an Understanding Event); AD-3 definitive exclusions (route D-CON-1 CR-3); AD-4 Engram Boundary Model + B-1..B-5 ratified binding; AD-5 Deterministic Replay obligations R-1..R-6 ratified (certification evidence, not a production path); AD-6 D-5 consumption model ratified (admission Construct→Ingest→Validate→Arbitrate→Coerce per ADR-0154/ECOS-CON-ADM-01; discovery candidate-sets only; trust Layer-B evaluated at use, never cached/propagated — no stored trust metadata; ADR-0157 controlling); **AD-7 DI-N settled — namespace `ecos/understanding`** (canonical form `ecos/understanding/<name>@<version>` per ADR-0151/0152); **AD-8 Canonical Record-Class Status granted** (ACA-09 D-3..D-6 pattern; no implementation authority granted); **AD-9 D2-5 instrument-form question settled** (Authority Determination is the instrument; no ratifying ADR required); AD-10 certification = CP-4 estate + Understanding Capability Extension, no CP-5, CP4-C1..C8 floor. Authority notes: AN-1 stored-trust removal = highest-impact adaptation; **AN-2 AC-08-2/ADR-C11 — no ECOS-F:8 work unit may proceed against it without separate authority disposition**; AN-3 non-deterministic understanding profiles out of scope. Successor direction (§12): next recommended act **AUTHORITY-ECOS-F-8-1-COMMISSION-01** (Understanding Artefact Class Realisation); **ECOS-F:8:1..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (no successor work package opened by the determination). Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§14 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables · `ECOS-F/ECOS-F-8-artefact-approval-determination-authority-act.md` tranche-level approval act); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening update)
  ```

- **2026-11-27 (refresh 56 — AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01;
  Understanding Artefact APPROVED and granted Canonical Record-Class
  Status; ECOS-F:8:0 recorded COMPLETE and ACCEPTED; programme remains
  OPEN · ACTIVE-TRANCHE — no state transition).**
  **AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (Understanding Artefact
  Approval Determination) was received verbatim (2026-11-27, EFFECTUAL
  UPON ISSUE — no date placeholder, none added) and filed unmodified at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-artefact-`
  `approval-determination-authority-act.md` (ECOS-F root — tranche-level
  determination, matching charter-approval/opening-determination
  precedent; work-unit records remain in `Tranche-8-Understanding-`
  `Services/`). The Authority reviewed the complete ECOS-F:8:0 evidence
  package (D-1..D-9 + execution record), found all commission success
  conditions achieved (findings F-1..F-5 — artefact definition,
  historical continuity, Registry Architecture compatibility,
  demonstration-estate compatibility, specification completeness), and
  issued determinations AD-1..AD-10: **AD-1** Understanding Artefact
  APPROVED as the canonical ECOS-F:8 artefact class, approved baseline =
  D-8 (Understanding Artefact Specification Proposal) as modified and
  ratified by the determination; **AD-2** canonical definition — the
  durable, descriptive output record of an Understanding Event (may
  describe/characterise/organise/synthesise; shall not grant/govern/
  decide/authorise/determine trust, identity, admission or resolution);
  **AD-3** definitive exclusions (not an Understanding Event, Engram,
  Engram Candidate, Engram Construction mechanism, Governance Record,
  Trust Record, Discovery Expression, Authority Designation or Admission
  Decision; challenges route D-CON-1 CR-3); **AD-4** Engram Boundary
  Model + rules B-1..B-5 ratified binding (sequence: Understanding Event
  → Results/Candidates/Signals → Understanding Artefact → (optional)
  Engram Construction → Engram Candidate → Governance → Engram);
  **AD-5** Deterministic Replay obligations R-1..R-6 ratified — replay is
  certification evidence for Understanding production, not a separate
  production path, and remains an Understanding concern (not an Engram
  concern); **AD-6** D-5 consumption model ratified — admission
  exclusively Construct → Ingest → Validate → Arbitrate → Coerce per
  ADR-0154/ECOS-CON-ADM-01; discovery candidate sets only (never
  interpret/grant/resolve/authorise/materialise); trust Layer-B only,
  evaluated at use, never cached, never propagated, no stored trust
  metadata on the artefact (ADR-0157 controlling); **AD-7** DI-N settled
  — namespace `ecos/understanding`, canonical reference form
  `ecos/understanding/<name>@<version>` subject to ADR-0151/ADR-0152;
  **AD-8** Canonical Record-Class Status granted (ACA-09 D-3..D-6
  pattern) — eligible for identity assignment, admission, provenance
  carriage, Registry Seam resolution, certification participation; no
  implementation authority granted; **AD-9** ACA-09 D2-5 instrument-form
  question settled — record-class status granted by Authority
  Determination, no ratifying ADR required, this act is the instrument;
  **AD-10** certification = CP-4 Certified Estate + Understanding
  Capability Extension, no CP-5, CP4-C1..CP4-C8 floor. Authority notes:
  AN-1 highest-impact adaptation = removal of stored trust metadata
  (ADR-0157 prevails at trust/provenance contact); AN-2 AC-08-2/ADR-C11
  remains an active external authority-owned concern — no ECOS-F:8 work
  unit may proceed against it without separate authority disposition
  (formalising the D-2 RC-2/D-9 RC-2 routing); AN-3 non-deterministic
  understanding profiles outside ECOS-F:8 scope. §12 successor direction:
  next recommended execution activity
  **AUTHORITY-ECOS-F-8-1-COMMISSION-01** (Understanding Artefact Class
  Realisation); no successor work package opened by this determination —
  ECOS-F:8:1..:8:8 + :8:V-01 remain PROPOSED, NONE OPENED. Row updates:
  work-unit sentence now records ECOS-F:8:0 COMPLETE and ACCEPTED with
  the AD-1..AD-10 determinations; Records column gains the approval act
  (ECOS-F root) and session-log §1–§14. All thirteen standing pauses
  UNLIFTED. Programme count unchanged (10). This row written by the
  state-changing act per R-2; the refresh-55 row is preserved verbatim
  below — no content lost.

  > Preserved verbatim — ECOS refresh-55 active-tranche row (updated at
  > refresh 56):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work unit **ECOS-F:8:0 OPEN FOR EXECUTION and EXECUTED** under **AUTHORITY-ECOS-F-8-0-COMMISSION-01** (foundation work package — Understanding Artefact Definition and Boundary Realisation Review; EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `Tranche-8-Understanding-Services/ECOS-F-8-0-commission-authority-act.md`) — deliverables **D-1..D-9 filed** (Q1–Q9 answered: artefact definition · historical-model preservation (28 concepts classified) · Registry Architecture impacts · demonstration-estate impacts · admission/discovery/trust consumption model · Engram Boundary review · Deterministic Replay review (M6-10 achievable) · specification proposal (D-8) · authority recommendation package (D-9)); routed concerns include AC-08-2/ADR-C11 LIVE (authority-owned) and ACA-09 D2-5 instrument-form question; recommended successor act **AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01** (D-9 §7); **ECOS-F:8:1..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED** (commission §6). Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` §1–§13 · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md` · `ECOS-F-8-0-commission-authority-act.md` · `ECOS-F-8-0-execution-record.md` · `ECOS-F-8-0-d1..d9-*.md` nine deliverables); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening update)
  ```

- **2026-11-27 (refresh 55 — ECOS-F:8:0 commissioned and executed; row
  updated at a work-unit commission write point; programme remains
  OPEN · ACTIVE-TRANCHE — no state transition).**
  **AUTHORITY-ECOS-F-8-0-COMMISSION-01** was received verbatim
  (2026-11-27, EFFECTUAL UPON ISSUE) and filed unmodified at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-`
  `Services/ECOS-F-8-0-commission-authority-act.md` (the commission
  carries no "[Authority Issue Date]" placeholder — "Effect: EFFECTUAL
  UPON ISSUE" — no date added). The commission opens **ECOS-F:8:0 —
  Understanding Artefact Definition and Boundary Realisation Review** as
  the foundational work package of ECOS-F:8 (work unit OPEN FOR
  EXECUTION; no implementation commissioned; no production artefact; the
  original Shared Understanding design estate is the starting model of
  record / PRIMARY DESIGN INPUT). Execution completed same day: work-unit
  execution record + deliverables **D-1..D-9** filed at
  `ECOS-F/Tranche-8-Understanding-Services/` (D-1 definition report ·
  D-2 historical model preservation review (28 concepts classified
  UNCHANGED/MINOR ADAPTATION/MAJOR ADAPTATION/SUPERSEDED,
  evidence-located) · D-3 Registry Architecture impact review
  (ADR-0151/0152/0154/0156/0157/0158/0159 — no ADR redesign required on
  any contact; all adaptation on the historical/ECOS side) · D-4
  demonstration estate impact review (AP-6 caveat; demo replay
  digest/persist patterns support M6-2/M6-10 achievability as patterns
  at certified grade) · D-5 consolidated admission/discovery/trust
  consumption model (ECOS-CON-ADM/DIS/TRUST-01 governed) · D-6 Engram
  Boundary review (ACA-09 chain adopted unchanged; rules B-1..B-5) · D-7
  Deterministic Replay review (obligations R-1..R-6; M6-10 achievable) ·
  D-8 Understanding Artefact Specification Proposal (definition /
  lifecycle / identity / admission / provenance / trust / replay /
  certification postures; schema and fields remain work-unit concerns
  per DI-C) · D-9 Authority Recommendation Package (A1..A5 +
  routed-concerns register)). Session-log §13 appended. Non-objectives
  honoured: no implementation, no production artefacts, no discovery
  runtime/grammar, no federation runtime, no provider onboarding, no
  admission/trust/provenance semantic change, no corpus/ADR/D-CON
  amendment, no RE-EVALUATE machinery, no opening of :8:1 or any
  successor work package; all thirteen standing pauses UNLIFTED. Routed
  concerns recorded for authority attention: AC-08-2/ADR-C11 LIVE at
  Medium (ACA-09 execution record L301–306 — authority-owned; no F:8
  work proceeds against it); ACA-09 D2-5 instrument-form question
  (L119–129); namespace selection proposed as decision item DI-N
  (ADR-0152 D-G); stored-trust field designs route under D-CON-1 CR-3.
  Recommended successor act: **AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01**
  on the D-8 specification (settling DI-N and the class grant), with
  ECOS-F:8:1 commissioning to follow — recommendation only (D-9 §7); the
  Authority may alternatively commission :8:1 directly. Programme count
  unchanged (10). This row written by the state-changing act per R-2;
  the refresh-54 row is preserved verbatim below — no content lost.

  > Preserved verbatim — ECOS refresh-54 active-tranche row (updated at
  > refresh 55):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:8** — Understanding Services on the Certified Registry Architecture — ACTIVE (implementation class, integration-first: first Understanding Artefact class on the certified Registry Architecture — deterministic, grant-free, provenance-carried PR-1..PR-6 with CR-5 monotonicity, admitted through the ECOS-CON-ADM-01 mapped admission surface (M6-5, CR-9 delta classification), resolved exclusively via the Registry Seam (M6-7), discovery candidate-set consumption per ECOS-CON-DIS-01 (M6-6, ADR-0156 prohibitions intact), trust Layer-B consumption only (M6-8), Deterministic Replay + Engram Boundaries closure-critical (M6-10; Engram doctrine traced to ACA-09 D-1/D-2)) | 2026-11-27 | **AUTHORITY-ECOS-F-8-OPEN-01** (EFFECTUAL UPON ISSUE; received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-determination-authority-act.md`) acting on the approved charter under **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (verbatim: `ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) | Charter provenance **TIER-1**: approved ECOS-F:8 Charter as amended by the approval determination (draft + SUBSEQUENT STATE note: `ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md`). Goal **M-6 Understanding Realised** (M6-1..M6-10 verbatim, DI-B). Understanding Boundary Clause binding (descriptive capability, never governance authority; boundary-approaching proposals route under D-CON-1 CR-3). Constraints GC-1..GC-14 + BC-1..BC-8 binding (corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12 baseline; thirteen standing pauses UNLIFTED; no discovery grammar/runtime; no federation runtime; no trust propagation; no provider onboarding). Certification = CP-4 Certified Estate + Understanding Capability Extension (DI-A; CP4-C1..CP4-C8 floor re-demonstrated; no new certification family/boundary). Exclusions EX-1..EX-6 (RE-EVALUATE → F:9 per R-4; runtime/lifecycle → F:9; platform → F:10; repo ops → F:11; provider onboarding → ECOS-G; FCQR successor streams external). Work units ECOS-F:8:0..:8:8 + :8:V-01 **PROPOSED — NONE OPENED** (determination §8). Entry preconditions 5/5 MET (startup-report.md absent — current state reconstructed per the ECOS-CORE documented-substitution precedent; startup-agreement signal not claimed). Transition confidence 65 MEDIUM. FM-M3 Phases A–D complete (Context Review · DECOR **DECOR-ECOS.F-8** five sections · work-package definition · opening package with M6 evidence model). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/` (`session-log.md` · `DECOR.md` · `ECOS-F-8-context-review.md` · `ECOS-F-8-work-package-definition.md` · `ECOS-F-8-opening-package.md` · `TRANCHE_OPEN_SUMMARY.md`); results namespace `tests/results/ECOS/ECOS-F/` | `.fugue/state/ecos/` (active-tranche.md · tranche-decor.md staged · tranche-open-report.md · tranche-map.md with opening update)
  ```

- **2026-11-27 (refresh 54 — ECOS moved OPEN · INTER-TRANCHE →
  OPEN · ACTIVE-TRANCHE; ECOS-F:8 opened and activated).**
  **AUTHORITY-ECOS-F-8-OPEN-01** was received verbatim (2026-11-27,
  EFFECTUAL UPON ISSUE) and filed unmodified at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-opening-`
  `determination-authority-act.md` (the determination carries no
  "[Authority Issue Date]" placeholder — "Effect: EFFECTUAL UPON ISSUE" —
  no date added). The determination opens **ECOS-F:8 — Understanding
  Services on the Certified Registry Architecture** as OPEN · ACTIVE
  TRANCHE (§2), reaffirms the approved charter baseline (§3 —
  AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01; DI-A/DI-B/DI-C; Understanding
  Boundary Clause; BC-1..BC-8), sets the tranche goal M-6 via M6-1..M6-10
  without amendment (§4), reaffirms the Understanding Boundary with CR-3
  routing (§5), records mandatory governance constraints GC-1..GC-14 (§6 —
  corpus ADR-0151..0159 + D-CON-1/2/3 frozen; Register Revision 12
  baseline; ECOS-CON-ADM/DIS/TRUST-01 govern admission/discovery/trust;
  thirteen standing pauses UNLIFTED; no trust propagation; no doctrine/ADR
  amendment; no provider onboarding; no discovery grammar; no discovery
  runtime; no federation runtime), records excluded scope EX-1..EX-6 (§7 —
  RE-EVALUATE → ECOS-F:9 per R-4; runtime/lifecycle → F:9; platform →
  F:10; repo ops → F:11; provider onboarding → ECOS-G; external streams
  remain external), commissions FM-M3 activation (§8 — Phases A–D;
  "No work unit is opened by this determination"), and directs
  certification to extend CP4-C1..CP4-C8 with no new certification family
  (§9, DI-A). FM-M3 activation executed same day: opening determination
  filed verbatim; ECOS-F:8 records directory created
  (`ECOS-F/Tranche-8-Understanding-Services/` — session-log · DECOR
  anchor **DECOR-ECOS.F-8** · Context Review · Work Package Definition
  (ECOS-F:8:0..:8:8 + :8:V-01 PROPOSED, NONE OPENED) · Opening Package
  with M6 evidence model · TRANCHE_OPEN_SUMMARY); state domain updated
  (`active-tranche.md` created; `tranche-decor.md` staged;
  `tranche-open-report.md` written); tranche-map additive opening update
  appended; `tests/results/ECOS/ECOS-F/` created (no results yet). Entry
  preconditions 5/5 MET — P7 by documented substitution (startup-report.md
  absent; state reconstructed from tranche-map/prior-tranche/registry
  refresh 53 + POST-7-RESTART closure/charter records, current
  2026-11-27; startup-agreement confidence signal not claimed; ECOS-CORE
  precedent). Transition confidence 65 MEDIUM. Programme count unchanged
  (10). This row written by the state-changing act per R-2; the refresh-53
  row is preserved verbatim below — no content lost.

  > Preserved verbatim — ECOS refresh-53 inter-tranche row (vacated at
  > refresh 54):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | Programme restarted from OPEN · DORMANT (restart act PROGRAMME-RESTART-ECOS-01, FM-M5, 2026-11-27) and the reconciliation tranche **ECOS-F:POST-7-RESTART** completed and closed the same day — no active tranche; ECOS-F:8 Charter Evaluation completed 2026-11-27 (review activity consuming TRANCHE-REFORMULATION-01 §3.1 as amended by ruling R-4); **ECOS-F:8 charter APPROVED — see Successor posture** | **ECOS-F:POST-7-RESTART** — COMPLETE, ACCEPTED and CLOSED 2026-11-27 (RECONCILIATION-only: restart baseline (RESTART-BASELINE-01) · Part-II lattice reconstruction F:8..F:13 (PART-II-LATTICE-RECONSTRUCTION-01) · doctrine-contact reconciliation records ECOS-CON-ADM-01 / ECOS-CON-DIS-01 / ECOS-CON-TRUST-01 — classify/map/trace/route only, never implement · tranche reformulation (TRANCHE-REFORMULATION-01) · completion path (PROGRAMME-COMPLETION-PATH-01) · successor boundary review (SUCCESSOR-BOUNDARY-REVIEW-01) · Authority recommendation package (AUTHORITY-RECOMMENDATION-PACKAGE-01); 5/5 success conditions PASS; no implementation, no doctrine amendment, no pause lift, no successor activation) | **AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01** (verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/POST-7-RESTART/AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01.md`); rulings R-1..R-7 binding — R-1 Register Revision 12 the governing generation baseline (Rev 11 conformance-only) · R-2/R-3 discovery-layer and visibility-substrate equivalence questions MOOT for ECOS successor scope · R-4 RE-EVALUATE routed to ECOS-F:9 · R-5 successor boundaries confirmed (ECOS-G/H/I dormant; FCQR and Families Wave 3 external; F3/A1/A4/Q1/RQ-D-3 authority-owned) · R-6 tree-sitter-chord independent tooling stream · R-7 ephemera administrative; closure record: `closure-record.md` (same directory); charter approval act **AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01** (received 2026-11-27; verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md`) — findings F-1..F-4 confirmed; DI-A settled (certification extends the CP-4 lineage: CP-4 Certified Estate + Understanding Capability Extension; no new certification family/boundary; CP4-C1..CP4-C8 remain the floor) · DI-B settled (M-6 sub-criteria M6-1..M6-10 adopted) · DI-C settled (exactly one Understanding Artefact class; schema/fields remain work-unit concerns) · Understanding Boundary Clause adopted (descriptive capability, not governance authority) · binding constraints BC-1..BC-8 (BC-5 provider onboarding reserved to ECOS-G; BC-6 RE-EVALUATE reserved to ECOS-F:9; BC-8 thirteen pauses unlifted) | Mandatory route to CP-F: ECOS-F:8 → F:9 → F:10 → F:11 → F:13 (F:12 conditional, pause-gated) per PROGRAMME-COMPLETION-PATH-01; ECOS-G/H/I remain dormant and unopened; **ECOS-F:8 APPROVED · READY FOR OPENING CONSIDERATION · NOT YET OPEN** — next available constitutional act: **AUTHORITY-ECOS-F-8-OPEN-01** (may open the tranche, assign work-unit structure, establish execution governance, commence implementation); no ECOS-F:8 activity until that act | `.fugue/state/ecos/` (prior-tranche.md — ECOS-F:POST-7-RESTART, restart-era copy preserved at `ECOS-F/state/prior-tranche-ECOS-F-7-restart-era-superseded.md` · tranche-map.md with closure addendum; active-tranche marker retired, preserved verbatim at `ECOS-F/state/active-tranche-ECOS-F-POST-7-RESTART-closed.md`)
  ```

- **2026-11-27 (refresh 53 — ECOS-F:8 charter APPROVED; row updated at a
  charter-approval disposition write point; programme remains OPEN ·
  INTER-TRANCHE — no state transition).** **AUTHORITY-ECOS-F-8-CHARTER-
  APPROVAL-01** was received and filed verbatim at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-8-charter-`
  `approval-determination-authority-act.md` (the determination's
  "[Authority Issue Date]" placeholder is preserved verbatim in the filed
  copy). The Authority approved the **ECOS-F:8 Charter — Understanding
  Services on the Certified Registry Architecture** as the governing
  charter baseline (the draft charter as amended by the determination's
  rulings), after confirming findings F-1 Readiness · F-2 Scope
  Suitability · F-3 Closure Suitability · F-4 Governance Integrity of the
  ECOS-F:8 Charter Evaluation Package (D1–D5 + draft charter, filed at
  `ECOS-F/ECOS-F-8-charter-evaluation-package/`). Decision items settled:
  **DI-A** certification target shape — ECOS-F:8 certification extends the
  existing CP-4 lineage (CP-4 Certified Estate + Understanding Capability
  Extension = ECOS-F:8 Certification Target; no new certification family
  or boundary; CP4-C1..CP4-C8 remain the certification floor); **DI-B**
  milestone profile adopted verbatim (M-6 achieved only when M6-1..M6-10
  are demonstrated); **DI-C** exactly one Understanding Artefact class —
  the tranche establishes the class boundary and governing behaviour;
  schema/fields remain work-unit concerns. The **Understanding Boundary
  Clause** is adopted as binding: understanding is descriptive capability,
  not governance authority — an Understanding Artefact shall never grant
  authority, satisfy governance decisions, replace
determinations/reviews/approval acts, alter trust posture, admission
  outcomes, provenance, resolution decisions or governance state, or
  exercise authority on behalf of any actor. Binding charter constraints
  **BC-1..BC-8** recorded (BC-1/BC-2/BC-3 the ECOS-CON-ADM/DIS/TRUST
  records govern admission/discovery/trust activity respectively; BC-4
  trust propagation prohibited; BC-5 provider onboarding reserved to
  ECOS-G; BC-6 RE-EVALUATE reserved to ECOS-F:9; BC-7 D-CON-1 stage
  discipline and contract-versioning traceability; BC-8 all thirteen
  standing pauses unlifted). Rulings R-1 (Register Revision 12 generation
  baseline) and R-2/R-3 (consume ADR-0156 and ECOS-CON-DIS-01 exactly as
  certified; no equivalence exercise; no discovery runtime; no grammar
  work) reaffirmed. Position: **ECOS-F:8 APPROVED · READY FOR OPENING
  CONSIDERATION · NOT YET OPEN** — no implementation, work-unit or
  pause-lift authority granted; the next constitutional action available
  to the Authority is **AUTHORITY-ECOS-F-8-OPEN-01**. Records acts on
  receipt: determination filed verbatim; draft-charter SUBSEQUENT STATE
  annotation (ECOS-F:7 precedent); tranche-map additive charter-approval
  note; this refresh (row updated below, refresh-52 row preserved verbatim
  — no content lost).

  > Preserved verbatim — ECOS refresh-52 inter-tranche row (updated at
  > refresh 53):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | Programme restarted from OPEN · DORMANT (restart act PROGRAMME-RESTART-ECOS-01, FM-M5, 2026-11-27) and the reconciliation tranche **ECOS-F:POST-7-RESTART** completed and closed the same day — no active tranche; **next activity = ECOS-F:8 Charter Evaluation** (review activity consuming TRANCHE-REFORMULATION-01 §3.1 as amended by ruling R-4 — not a tranche opening) | **ECOS-F:POST-7-RESTART** — COMPLETE, ACCEPTED and CLOSED 2026-11-27 (RECONCILIATION-only: restart baseline (RESTART-BASELINE-01) · Part-II lattice reconstruction F:8..F:13 (PART-II-LATTICE-RECONSTRUCTION-01) · doctrine-contact reconciliation records ECOS-CON-ADM-01 / ECOS-CON-DIS-01 / ECOS-CON-TRUST-01 — classify/map/trace/route only, never implement · tranche reformulation (TRANCHE-REFORMULATION-01) · completion path (PROGRAMME-COMPLETION-PATH-01) · successor boundary review (SUCCESSOR-BOUNDARY-REVIEW-01) · Authority recommendation package (AUTHORITY-RECOMMENDATION-PACKAGE-01); 5/5 success conditions PASS; no implementation, no doctrine amendment, no pause lift, no successor activation) | **AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01** (verbatim: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/POST-7-RESTART/AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01.md`); rulings R-1..R-7 binding — R-1 Register Revision 12 the governing generation baseline (Rev 11 conformance-only) · R-2/R-3 discovery-layer and visibility-substrate equivalence questions MOOT for ECOS successor scope · R-4 RE-EVALUATE routed to ECOS-F:9 · R-5 successor boundaries confirmed (ECOS-G/H/I dormant; FCQR and Families Wave 3 external; F3/A1/A4/Q1/RQ-D-3 authority-owned) · R-6 tree-sitter-chord independent tooling stream · R-7 ephemera administrative; closure record: `closure-record.md` (same directory) | Mandatory route to CP-F: ECOS-F:8 → F:9 → F:10 → F:11 → F:13 (F:12 conditional, pause-gated) per PROGRAMME-COMPLETION-PATH-01; ECOS-G/H/I remain dormant and unopened; ECOS-F:8 Charter Evaluation authorised as the next review activity — **ECOS-F:8 NOT opened** until a subsequent Authority Opening Determination | `.fugue/state/ecos/` (prior-tranche.md — ECOS-F:POST-7-RESTART, restart-era copy preserved at `ECOS-F/state/prior-tranche-ECOS-F-7-restart-era-superseded.md` · tranche-map.md with closure addendum; active-tranche marker retired, preserved verbatim at `ECOS-F/state/active-tranche-ECOS-F-POST-7-RESTART-closed.md`)
  ```

- **2026-11-27 (refresh 52 — ECOS moved OPEN · ACTIVE-TRANCHE → OPEN ·
  INTER-TRANCHE; ECOS-F:POST-7-RESTART closed).** The reconciliation
  tranche **ECOS-F:POST-7-RESTART** was closed by
  **AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01** (received and
  filed verbatim 2026-11-27 at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/POST-7-RESTART/`; final
  disposition **COMPLETE, ACCEPTED and CLOSED**; findings F-1..F-4
  confirmed; success conditions 5/5 PASS; closure mode: single authority
  review determination, precedent AD-ECOS-CORE-CLOSE-01). Rulings R-1..R-7
  recorded binding: R-1 Register Revision 12 the governing generation
  baseline (Rev 11 conformance-only; no successor charter may set Rev 11);
  R-2/R-3 the discovery-layer and visibility-substrate equivalence
  questions ruled MOOT for ECOS successor scope (discharging the
  ECOS-CON-DIS-01 routed concerns; no conformance exercise commissioned);
  R-4 RE-EVALUATE execution machinery formally routed to ECOS-F:9 and
  removed from consideration as an ECOS-F:8 objective (amends
  TRANCHE-REFORMULATION-01 §3.1/§3.2 by ruling — the reformulation record
  itself stays unamended); R-5 successor boundaries confirmed (ECOS-G/H/I
  dormant; FCQR successor initiatives and Families ADR Wave 3 external;
  F3/A1/A4/Q1/RQ-D-3 authority-owned; no transfer); R-6 tree-sitter-chord
  classified an independent tooling stream (retrospective ratification
  note recorded at the POST-7-RESTART directory); R-7 `uv.lock` and
  working-tree ephemera administrative. The reconciliation introduced no
  implementation, no architecture redesign, no doctrine amendment, no
  pause lift and no successor activation. State disposition: the live
  active-tranche marker was preserved verbatim at
  `ECOS-F/state/active-tranche-ECOS-F-POST-7-RESTART-closed.md` and
  retired from `.fugue/state/ecos/` (programme → OPEN · INTER-TRANCHE);
  the ECOS-F:7 restart-era prior-tranche reference was preserved verbatim
  at `ECOS-F/state/prior-tranche-ECOS-F-7-restart-era-superseded.md` and
  `prior-tranche.md` now records ECOS-F:POST-7-RESTART; tranche-map
  closure addendum appended. Next activity: **ECOS-F:8 Charter
  Evaluation** (review-only, consuming TRANCHE-REFORMULATION-01 §3.1 as
  amended by R-4) — ECOS-F:8 is NOT opened until a subsequent Authority
  Opening Determination. The refresh-51 ECOS active-tranche row is
  preserved verbatim below; no content lost.

  > Preserved verbatim — ECOS refresh-51 active-tranche row (vacated at
  > refresh 52):

  ```text
  | **ECOS** (ECOS-ecosystem-expansion) | **ECOS-F:POST-7-RESTART** — ECOS Programme Restart and Part-II Reconciliation Tranche — ACTIVE (RECONCILIATION class: restart baseline (RESTART-BASELINE-01) · Part-II lattice reconstruction F:8..F:13 (PART-II-LATTICE-RECONSTRUCTION-01) · architectural reconciliation records ECOS-CON-ADM-01 / ECOS-CON-DIS-01 / ECOS-CON-TRUST-01 — classify/map/trace/route only, never implement · tranche reformulation (TRANCHE-REFORMULATION-01) · completion path (PROGRAMME-COMPLETION-PATH-01) · successor boundary review (SUCCESSOR-BOUNDARY-REVIEW-01) · Authority recommendation package (AUTHORITY-RECOMMENDATION-PACKAGE-01)) | 2026-11-27 | **RESTART-ECOS-01** (Authority commission — ECOS Programme Restart and Part-II Reconciliation Tranche) executed via restart act **PROGRAMME-RESTART-ECOS-01** (FM-M5: OPEN · DORMANT → OPEN · INTER-TRANCHE; R1 HOLD + R3 HOLD, R2 recorded NOT the basis; verbatim: `.fugue/history/ECOS-ecosystem-expansion/PROGRAMME-RESTART-ECOS-01.md`); dormancy marker PROGRAMME-DORMANCY-ECOS-01 retired from the live state domain and preserved verbatim at `.fugue/history/ECOS-ecosystem-expansion/PROGRAMME-DORMANCY-ECOS-01.md` (records act owed since dormancy — discharged) | Reconciliation-only mandate per commission RESTART-ECOS-01; mandatory restrictions: no implementation · no architecture redesign · no doctrine/ADR amendment · no discovery/federation runtime · no trust propagation · no identity aliases · no admission/provenance/trust/resolution change · no provider onboarding · no ECOS-G/H/I opening · no pause lifts; certified corpus ADR-0151..ADR-0159 + D-CON-1/2/3 normative; Register Revision 12 generation baseline (Rev 11 conformance-only); thirteen standing pauses UNLIFTED; work units = phases P1..P8 + the three reconciliation records + six Phase deliverables; records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/POST-7-RESTART/` (`session-log.md` · `TRANCHE_OPEN_SUMMARY.md`) | `.fugue/state/ecos/` (active-tranche.md · prior-tranche.md — ECOS-F:7, superseded copy preserved at `ECOS-F/state/prior-tranche-ECOS-F-7-superseded.md` · tranche-map.md with restart addendum)
  ```

- **2026-11-27 (refresh 51 — ECOS restart + ECOS-F:POST-7-RESTART opened;
  REGISTRY-ARCHITECTURE stale row repaired per R-4).** ECOS was restarted
  from OPEN · DORMANT to OPEN · INTER-TRANCHE by the FM-M5 restart act
  **PROGRAMME-RESTART-ECOS-01** under Authority commission
  **RESTART-ECOS-01** (ECOS Programme Restart and Part-II Reconciliation
  Tranche): restart conditions R1 HOLD (direct authority direction) and
  R3 HOLD (remaining ECOS-scope work required and unconsumable elsewhere —
  evidence `ECOS-F/ECOS-F-post-closure-realignment-report-01.md` §4);
  R2 recorded NOT the basis. The dormancy marker
  PROGRAMME-DORMANCY-ECOS-01 was retired from the live state domain and
  preserved verbatim at
  `.fugue/history/ECOS-ecosystem-expansion/PROGRAMME-DORMANCY-ECOS-01.md`
  (records act owed since dormancy — discharged). The reconciliation
  tranche **ECOS-F:POST-7-RESTART** was opened and activated the same day
  (RECONCILIATION class; inserted between ECOS-F:7 CLOSED and ECOS-F:8 NOT
  OPENED; no tranche renumbered); records at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/POST-7-RESTART/`.
  Post-dormancy state consumed and acknowledged by the restart act:
  REGISTRY-ARCHITECTURE FORMALLY CLOSED 2026-11-26 (corpus
  ADR-0151..ADR-0159; D-CON-1/2/3; preservation commits Chorais c588f9b7,
  Lattice 68f3ae61, hash-verified; final reviews AUTHORITY-REAL-LAT-FINAL-
  REVIEW-01 / AUTHORITY-REAL-CHO-FINAL-REVIEW-01); Register Revision 11 →
  12 (Rev 11 conformance-only); ALPHA-DEMO and DEMO-ALIGNMENT HISTORICAL
  (ALPHA READINESS = READY); FCQR OPEN · ACTIVE · AUTHORITATIVE, XM8
  re-frozen 2026-11-25 (digest c9561e06… — resolves ECOS debt-register
  §E3). **R-4 repair:** the REGISTRY-ARCHITECTURE row had remained in
  OPEN · ACTIVE-TRANCHE (RA-TAX:2, refresh 50) against a state domain
  recording PROGRAMME FORMALLY CLOSED since 2026-11-26; per R-4 the state
  domain wins — the row was vacated and the programme moved to CLOSED ·
  RETIRED (new row above). The refresh-50 active-tranche row is preserved
  verbatim below; no content lost.

  > Preserved verbatim — REGISTRY-ARCHITECTURE refresh-50 active-tranche
  > row (vacated at refresh 51):

  ```text
  | **REGISTRY-ARCHITECTURE** (registry-architecture) | **RA-TAX:2** —
  Registry Taxonomy — ACTIVE (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2`;
  work streams WS-1 Taxonomy Foundations · WS-2 Family Model & Candidate
  Inventory · WS-3 Type Model & Vocabulary Reconciliation · WS-4 Taxonomy
  Specification; deliverables D-5 `registry-taxonomy-v1.md` · D-6
  `registry-family-v1.md` · D-7 `registry-type-v1.md`) | 2026-11-25 |
  **RA-TAX-2-COMMISSION-01** (APPROVED TO OPEN, §16; verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-TAX-2-COMMISSION-01.md`)
  + Phase 3 interview grants A1 (pause lifts "None Required" — B1–B9 remain
  in force) / A2 (verbatim adoption of commission §16) / A3 (EP-7 RESOLVED
  BY DECISION — taxonomy side of T-8 → RA-TAX:2, API side → RA-API:4,
  relationships → RA-REL:3, federation → RA-FED:5) (verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`)
  | Charter provenance **TIER-1**: `RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md`
  (DRAFT / NOT APPROVED — verified; consumed as planning evidence only;
  RA-TAX-2-COMMISSION-01 GOVERNS where different); entry preconditions 6
  MET + EP-7 resolved-by-decision; transition confidence 75 MEDIUM; Phase
  3A context ACX-T2..T6 carried as non-authoritative hypotheses (FM-M3);
  programme records `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/`
  (`session-log.md` · `DECOR.md` · `TRANCHE_OPEN_SUMMARY.md`) |
  `.fugue/state/REGISTRY-ARCHITECTURE/` (active-tranche.md ·
  tranche-decor.md · tranche-open-report.md · tranche-map.md)
  ```

  Supersession disposition: the RA-TAX:2 tranche never closed — the
  programme was formally closed around it by the Authority; the closure
  determination governs (both tracks COMPLETE/CLOSED/FINAL REVIEWED;
  RA-TAX:2's work is subsumed by the preserved realised architecture and
  the adopted corpus).

- **2026-11-25 (refresh 50 — REGISTRY-ARCHITECTURE → OPEN · ACTIVE-TRANCHE;
  RA-TAX:2 opened).** RA-TAX:2 (Registry Taxonomy), the second tranche of
  REGISTRY-ARCHITECTURE, opened under **RA-TAX-2-COMMISSION-01**
  (APPROVED TO OPEN, §16; verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`
  `AUTHORITY-RA-TAX-2-COMMISSION-01.md`), confirmed by the RA-TAX:2 Phase 3
  opening interview response (interview COMPLETE; grants A1 pause lifts
  "None Required" — B1–B9 remain in force; A2 verbatim adoption of
  commission §16; A3 EP-7 RESOLVED BY DECISION — taxonomy side of T-8 →
  RA-TAX:2, API side → RA-API:4, relationships → RA-REL:3, federation →
  RA-FED:5; rulings R-TAX-1..R-TAX-6 APPROVED; personnel Tech
  Lead=Authority, Executor=ZED, Mode=REGISTRY-ARCHITECTURE Governance +
  Corpus Reuse + Taxonomy Specification; verbatim:
  `AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`, same directory;
  Phase 3A context ACX-T2..T6 non-authoritative under FM-M3:
  `AUTHORITY-RA-TAX-2-PHASE-3A-CONTEXT.md`). Opening performed by
  `fugue-tranche-open` v1.9: charter provenance TIER-1
  (`RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` DRAFT / NOT APPROVED —
  verified; planning evidence only; commission governs where different);
  entry preconditions 6 MET + EP-7 resolved-by-decision; DECOR anchor
  `DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2` activated with rulings
  R-TAX-1..R-TAX-6; work streams WS-1..WS-4 (Taxonomy Foundations /
  Family Model & Candidate Inventory / Type Model & Vocabulary
  Reconciliation / Taxonomy Specification); deliverables D-5..D-7;
  transition confidence 75 MEDIUM. Programme records:
  `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/` (`session-log.md`,
  `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`); working state:
  `active-tranche.md`, `tranche-decor.md`, `tranche-open-report.md` plus
  updated `tranche-map.md` (RA-TAX:2 → OPENED); results
  `tests/results/REGISTRY-ARCHITECTURE/RA-TAX-2/`. Startup artefacts
  (`startup-report.md`, `initial-decor.md`) session-scoped, untouched.
  Known drift carried as observation (never silently corrected):
  `programme-charter.md` §1/§7 and `programme-map.md` still show stale
  RA-CORE:1 status text. Next authority event: tranche work (WS-1) per
  the ratified DECOR; first deliverable expected
  `registry-taxonomy-v1.md` via WS-1..WS-4. Row written by the
  state-changing act per R-2. Programme count unchanged (10).
- **2026-11-25 (refresh 49 — REGISTRY-ARCHITECTURE → OPEN · INTER-TRANCHE;
  RA-CORE:1 closed).** RA-CORE:1 (Registry Core) closed under
  **AD-RA-CORE-1-REVIEW-01** (EFFECTUAL UPON ISSUE; §7: "RA-CORE:1
  COMPLETE … The tranche shall move to CLOSED upon closure-transition
  execution"; verbatim: `programme-history/`
  `AUTHORITY-AD-RA-CORE-1-REVIEW-01.md`). Closure transition executed by
  `fugue-tranche-closure` v1.1 after `fugue-reconcile` v1.3
  (reconciliation: 12 RECORDED / 0 PARTIAL / 0 UNRECORDED / 0 UNDECLARED /
  15 DEFERRED — all routed to evidence-backed destinations, 0 UNKNOWN;
  confidence 45 MODERATE, decoupled from closure authority). Closure
  evidence package: `ratification-record.md` (compilation of AD-WS1 /
  AD-WS2 / AD-RA-CORE-1-REVIEW-01 acceptance effects),
  `RA-CORE-1-CAPABILITY-ASSESSMENT.md` (capability DEMONSTRATED — four
  ratified specifications; nothing Operational / Production Proven),
  state evidence preserved verbatim (`RA-CORE-1/state/`, 7 artefacts),
  `closure-record.md` (Authorised Objective YES / Programme Vision
  PARTIAL — 4 of 12 CC-2 artefacts; CC-3 FOUNDATION ESTABLISHED),
  `SUCCESSOR_INPUTS.md`, `SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT /
  NOT APPROVED — proposes RA-TAX:2), `TRANCHE_CLOSE_SUMMARY.md` (FM-M1),
  `TRANCHE_CLOSURE_REPORT.md`. Session log §1–§13; DECOR.md protected on
  closure. Working state retired: only `tranche-map.md` (RA-CORE:1 →
  CLOSED), `prior-tranche.md`, and programme-level artefacts remain in
  `.fugue/state/REGISTRY-ARCHITECTURE/`. Successor posture: RA-TAX:2
  READY TO CHARTER (AD-RA-CORE-1-REVIEW-01 §8; §10 directs
  RA-TAX-2-COMMISSION-01 preparation). Next authority event:
  RA-TAX-2-COMMISSION-01. Row written by the state-changing act per R-2.
  Programme count unchanged (10).
- **2026-11-25 (refresh 48 — REGISTRY-ARCHITECTURE → OPEN · ACTIVE-TRANCHE;
  RA-CORE:1 opened).** RA-CORE:1 (Registry Core), the first tranche of
  REGISTRY-ARCHITECTURE, opened under **RA-1-COMMISSION-01** (APPROVED TO
  OPEN; verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`
  `AUTHORITY-RA-1-COMMISSION-01.md`), confirmed by the RA-CORE:1 Phase 3A
  response (interview COMPLETE; personnel Tech Lead=Authority,
  Executor=ZED, Mode=REGISTRY-ARCHITECTURE Governance + Corpus Review +
  Architecture Extraction; verbatim:
  `AUTHORITY-RA-CORE-1-PHASE-3A-CONFIRMATION.md`, same directory). Opening
  performed by `fugue-tranche-open` v1.9: charter provenance TIER-2
  (commission + programme-charter.md §7/§9); 12/12 entry preconditions MET
  (no A1 lifts or A3 decisions required); DECOR anchor
  `DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1` activated with rulings R-1..R-4;
  transition confidence 50 (MEDIUM). Programme records:
  `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/` (`session-log.md`,
  `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`); working state:
  `active-tranche.md`, `tranche-decor.md`, `tranche-open-report.md` plus
  updated `tranche-map.md` ([>] ACTIVE); results
  `tests/results/REGISTRY-ARCHITECTURE/RA-CORE-1/`. Next authority event:
  RA-CORE:1 Review Determination. Row written by the state-changing act
  per R-2. Programme count unchanged (10).
- **2026-11-25 (refresh 47 — REGISTRY-ARCHITECTURE programme open).**
  REGISTRY-ARCHITECTURE opened as an **architecture specification programme**
  (canonical registry architecture; no implementation) under the opening
  authority determination **AD-REGISTRY-ARCHITECTURE-OPEN-01** (APPROVED TO
  OPEN; verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`
  `AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md`), consummating the FCQR
  recorded next authority event (readiness READY per ratified
  AD-FCQR-CYCLE-CLOSE-01). Phase 7 of `programme-open` approved with
  amendments by disposition **AD-REGISTRY-ARCHITECTURE-A1** (verbatim:
  `AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md`, same directory): A1 new CC-3
  (Logical Registry Surface), A2 CC-6 (Registry Families), A3 CC-7
  (Compliance Model), A4 successor-posture wording, A5 RA-CORE:1 corpus
  review deliverable, A6 FCQR-not-inherited-debt clarification; plus tranche
  designators RA-CORE:1..RA-FED:5, tranche artefact lists, REVISED COMPLETION
  MODEL (CC-1..CC-7, all UNSATISFIED at opening), and the programme guiding
  statement. Programme records: `programme-charter.md`,
  `programme-completion-model.md`, `programme-debt-register.md`,
  `programme-map.md` at `.fugue/history/REGISTRY-ARCHITECTURE/`; working
  state: `programme-inputs.md`, `tranche-map.md`, `programme-open-report.md`
  at `.fugue/state/REGISTRY-ARCHITECTURE/`. No tranche opened; next
  authority event **RA-1 COMMISSION**. Row written by the open itself per
  R-2. Programme count updated 9 → 10.
- **2026-11-25 (refresh 46 — DEMO-ALIGNMENT moved OPEN · ACTIVE-TRANCHE →
CLOSED · RETIRED).** Discharged by the state-changing act itself (R-2):
programme review determination **AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01**
(verbatim: `.fugue/history/DEMO-ALIGNMENT/programme-history/AUTHORITY-AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01.md`)
— MISSION ACHIEVED; O-1…O-6 ACHIEVED; CC-1…CC-7 SATISFIED; ALPHA READINESS
= READY adopted as terminal state; programme status HISTORICAL; normalisation
RN-1…RN-8 executed (AL:5 rulings filed verbatim; AL:5 session-log §4;
state-domain tranche-map/prior-tranche refreshed; completion-model CC record;
programme map → HISTORICAL; retirement marker
`.fugue/state/DEMO-ALIGNMENT/programme-retired.md`; review receipt addendum).
The replaced active-tranche row (refresh 44) was superseded by this
restatement per R-4 — no content lost (closure chain preserved in the retired
row's authority column). DA-FC-01…19 routed to the forthcoming Future Concerns
& Open Questions Register. Commit receipt b3bdfc2c recorded (unpushed — push
authority reserved).
- **2026-11-25 (refresh 45 — ALPHA-DEMO moved OPEN · INTER-TRANCHE →
CLOSED · RETIRED).** Discharged by the state-changing act itself (R-2):
programme review determination **AD-ALPHA-DEMO-PROGRAMME-REVIEW-01**
(verbatim: `.fugue/history/ALPHA-DEMO/programme-history/AUTHORITY-PROGRAMME-REVIEW-ALPHA-DEMO-01.md`)
— MISSION ACHIEVED; 2026-11-23 closure upheld; ALPHA-DEMO:4 ACCEPTED
(incorporating AUTHORITY-ALPHA-DEMO-4-REVIEW-01; review deliverable
`ALPHA-DEMO-4-REVIEW.md`); OI-1 CLOSED; programme status HISTORICAL;
retirement marker `.fugue/state/ALPHA-DEMO/programme-retired.md`;
FC-1…FC-9 routed to the forthcoming Future Concerns & Open Questions
Register. The replaced inter-tranche row was stale (seeded 2026-11-22,
pre-tranche); its by-reference content is preserved in the new history
row.
- **2026-11-24 (refresh 44 — DEMO-ALIGNMENT moved OPEN · INTER-TRANCHE →
OPEN · ACTIVE-TRANCHE).** Discharged by the state-changing act itself (R-2):
combined authority act **AD-AL3-CLOSE-01 + AD-DEMO-AL5-OPEN-01** (verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-CLOSE-01-AND-AD-DEMO-AL5-OPEN-01.md`)
— Part I re-affirms DEMO-AL:3 formal closure; Part II opens **DEMO-AL:5
Demonstration Validation** (tranche active upon issue); Part III commissions
**AL5-WP1 Demonstration Validation** (OPEN; Streams A–E; SC-1..SC-5;
AC-1..AC-8). Row restated in the active-tranche schema and moved to
OPEN · ACTIVE-TRANCHE. State domain reconciled in the same act:
`.fugue/state/DEMO-ALIGNMENT/tranche-map.md` (DEMO-AL:5 row NOT-OPENED → OPEN,
authority AD-DEMO-AL5-OPEN-01); AL:3 closure package recorded at
`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/` (closure record, reconciliation,
ratification, capability assessment, successor inputs SI-1..SI-8, draft AL:5
charter, session-log §10–§11). Prior inter-tranche row (refresh 43) superseded
by this restatement per R-4 — no content lost. No `fugue-tranche-open`
lifecycle run performed; no lifecycle artefacts fabricated (FM-M7 compression
precedent; the act opened the tranche directly).
- **2026-11-24 (refresh 43 — DEMO-ALIGNMENT moved OPEN · ACTIVE-TRANCHE →
OPEN · INTER-TRANCHE).** Discharged by the state-changing act itself (R-2):
tranche closure AD-AL3-WP3-REVIEW-01 (verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-WP3-REVIEW-01.md`) —
AL3-WP-3 ACCEPTED/CLOSED, Finding E CLOSED, DEMO-AL:3 COMPLETE/CLOSED;
successor DEMO-AL:5 Demonstration Validation authorised for preparation.
Row restated in the inter-tranche schema and moved to OPEN · INTER-TRANCHE.
State domain reconciled in the same act: `.fugue/state/DEMO-ALIGNMENT/tranche-map.md`
(DEMO-AL:3 row closed; DEMO-AL:4 row backfilled per recorded AD-AL4-CLOSE-01;
DEMO-AL:5 marked opening-authorised) and `.fugue/state/DEMO-ALIGNMENT/prior-tranche.md`
(restated to DEMO-AL:3 inter-tranche continuity). Registry row had been stale
since refresh 42 (still showed DEMO-AL:2 active); discrepancy reported and
repaired here per R-4 — no content lost, prior row superseded by this restatement.
- **2026-11-24 (refresh 42 — DEMO-ALIGNMENT programme row added OPEN ·
ACTIVE-TRANCHE; ALPHA-DEMO row storage repaired).** Discharged the parked
INDEX.md omission per AD-P7-REVIEW-01 ruling D-E (2026-11-24, verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md`):
"the DEMO-ALIGNMENT programme row shall be incorporated as part of the
first registry-affecting activity arising from this determination."
DEMO-ALIGNMENT added OPEN · ACTIVE-TRANCHE (DEMO-AL:1 Surface Alignment,
opened 2026-11-24; authority chain: Programme Charter Act +
AD-DA-01/02/03 + DEMO-AL:1 opening interview AUTHORISED TO OPEN).
Registry defect repair (discovered during this act; content-preserving):
the ALPHA-DEMO OPEN · INTER-TRANCHE row had been stored one character per
physical line (~880 lines, lines 70–947); rejoined to a single line —
concatenation is the exact inverse of the corruption and the script
asserts the joined row starts `| **ALPHA-DEMO**` and ends `|`, so no
character was added, removed or altered. Adjacent maintenance: the
"_None._" placeholder note in OPEN · ACTIVE-TRANCHE amended to remove the
now-false "None" claim while preserving the ECOS historical note intact.
Programme count 8 → 9. Repair script preserved as provenance:
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-registry-repair.py`.
Classification: registry reconciliation under recorded authority act
(AD-P7-REVIEW-01 D-E) + storage-defect repair — not a programme
determination.

- **2026-11-22 (refresh 41 — ECOS dormancy + ALPHA-DEMO programme-open
registry reconciliation; ECOS row OPEN · ACTIVE-TRANCHE → OPEN ·
DORMANT; ALPHA-DEMO added OPEN · INTER-TRANCHE).** Authority act
CT-1-RECONCILIATION-DETERMINATION (Conflict Resolution Act, recorded
verbatim in `.fugue/history/ALPHA-DEMO/programme-charter.md`) resolved
Conflict CT-1 (raised during ALPHA-DEMO programme opening: stale
registry/state projections vs authoritative closure records) in favour
of the closure position and authorised programme-state reconciliation
(§5): ECOS-F:7 CLOSED 2026-11-22 (closure determination
`ECOS-F/Tranche-7-Knowledge-Execution-Determinations/`
`ECOS-F-7-tranche-closure-determination.md`, received verbatim
2026-11-22; CP-4 and M-5 ACHIEVED AND VALIDATED), ECOS-F CLOSED, ECOS
DORMANT, ECOS-G/H/I NOT OPENED. ECOS row moved to OPEN · DORMANT
(refresh-40 row preserved verbatim at `ECOS-F/state/registry-ecos-row-`
`refresh-40-preservation.md`); dormancy marker generated at
`.fugue/state/ecos/programme-dormancy.md` (FM-M5 form; recording act).
ALPHA-DEMO established OPEN · INTER-TRANCHE by the Authority Charter Act
(verbatim, same charter file; programme-open artefacts at
`.fugue/state/ALPHA-DEMO/`). Classification: registry reconciliation
under recorded authority acts — not a programme determination.
Programme count 7 → 8. Verification: V-1 registry matches authoritative
records; V-2 lineage recorded (this entry); V-3 stale projections
superseded and preserved, not deleted.
- **2026-11-22 (refresh 40 — REG-2026-11-R1 ECOS Registry Refresh:
  Repository Truth Reconciliation; ECOS row OPEN · INTER-TRANCHE →
  OPEN · ACTIVE-TRANCHE; no programme state transition).** Authority
  act REG-2026-11-R1 (`ECOS Registry Refresh Determination`, recorded
  verbatim at
  `.fugue/history/governance/REG-2026-11-R1_ECOS_REGISTRY_REFRESH_`
  `DETERMINATION.md`) CONFIRMED the registry divergence reported at the
  FM-M7 recording (registry row reflected the refresh-39 position —
  ECOS-F:3 closure — while the state domain already recorded ECOS-F:4
  CLOSED 2026-11-19 (CP-1, M-2 ACHIEVED; Independent Validation
  PASSED), ECOS-F:5 CLOSED 2026-11-20 (CP-2, M-3 ACHIEVED;
  Independent Validation PASSED), ECOS-F:6 CLOSED 2026-11-20 (CP-3,
  M-4 ACHIEVED; Independent Validation PASSED) and ECOS-F:7 OPEN
  2026-11-20 (charter APPROVED; CP-4 RATIFIED as certification target;
  M-5 ACTIVE; CA-1..CA-6 CLOSED)) and AUTHORISED the refresh as
  **Repository Truth Reconciliation — not a programme transition**;
  FM-M7 (`.fugue/history/governance/FM-M7_FUGUE_FAST_OPERATIONAL_`
  `MODEL.md`, GP-5) cited as the methodology-level repository-truth
  obligation. Refresh executed: ECOS row moved to OPEN ·
  ACTIVE-TRANCHE restating the already-authoritative ECOS-F:4–:7
  positions with act locators (ECOS-F:7 Charter Approval, Condition
  Disposition & Opening Determination; :7:R-01 READY WITH CONDITIONS →
  ACCEPTED & CLOSED; :7:C-01 ACCEPTED & CLOSED; work units ECOS-F:7:0
  ACCEPTED & CLOSED, ECOS-F:7:1 EXECUTED / acceptance outstanding);
  refresh-39 row preserved verbatim at
  `ECOS-F/state/registry-ecos-row-refresh-39-preservation.md`.
  Limitations honoured (RL-1..RL-8): no authority act reinterpreted;
  no new programme state; no tranche/scope/milestone/certification
  change; no tranche opened or closed. Verification: V-1 registry
  matches state domain; V-2 lineage recorded (this entry + execution
  record `.fugue/history/governance/REG-2026-11-R1_ECOS_REGISTRY_`
  `REFRESH_EXECUTION_RECORD.md`); V-3 no programme state change;
  V-4 no authority determination altered; V-5 classification
  Repository Truth Reconciliation. Act record:
  `.fugue/history/governance/REG-2026-11-R1_ECOS_REGISTRY_REFRESH_`
  `DETERMINATION.md`. Working state: `.fugue/state/ecos/` UNTOUCHED.

- **2026-11-19 (refresh 39 — ECOS-F:P-01 + ECOS-F:P-02 accepted &
  closed; programme DECOR activated; registry placement correction;
  no state transition).** ECOS row amended in place / restated at the
  ECOS-F:P-02 acceptance write point (programme remains OPEN ·
  INTER-TRANCHE). First, catch-up (events never previously logged):
  ECOS-F:P-01 (Programme Completion Planning & Dependency Analysis)
  commissioned and EXECUTED same day — six deliverables D-1..D-6
  (capability inventory 25 families / ~170 capabilities; dependency
  graph; register-to-capability mapping 1/43 realised; remaining-work
  breakdown 63 WPs + gates G-1..G-8; candidate tranche structure
  ECOS-F:4..13; recommended roadmap M-2..M-9) recorded at
  `ECOS-F/ECOS-F-P-01-programme-completion-planning/`; then ACCEPTED
  & CLOSED — D-5/D-6 RATIFIED as the programme planning baseline and
  completion framework; Directive D-3A DECOR reassessment DIRECTED
  (D-3B analytical only; D-3C resulting DECOR becomes authoritative
  programme baseline upon acceptance, prerequisite for ECOS-F:4
  opening approval). Then: ECOS-F:P-02 (Programme Complexity & DECOR
  Reconciliation) commissioned and EXECUTED same day — seven-dimension
  reassessment (scope, tranche count, dependency depth, governance,
  certification, horizon, complexity) + proposed programme-scope DECOR
  baseline recorded at
  `ECOS-F/ECOS-F-P-02-programme-decor-reconciliation/`; then ACCEPTED
  & CLOSED — Assumption A-1 CONFIRMED (programme scope; tranche DECORs
  relate by citation, not superseded); programme DECOR baseline
  ACTIVATED (P-DES/P-EXT/P-CON/P-OPP/P-RSK elements accepted;
  P-CON-01..07 binding until amended by authority act); programme
  complexity rating HIGH accepted (execution-planning characteristic,
  not grounds to delay ECOS-F:4); Directive D-3C SATISFIED — the D-3
  DECOR prerequisite for ECOS-F:4 opening approval is satisfied. Live
  programme DECOR recorded at `.fugue/state/ecos/programme-decor.md`.
  Programme State Determination: ECOS-F OPEN · INTER-TRANCHE;
  Programme DECOR ACTIVE; Planning Baseline RATIFIED; ECOS-F:4
  charter NOT YET APPROVED; ECOS-F:4 NOT OPENED. Next authority
  activity: ECOS-F:4 charter review and opening determination with
  disposition of G-1 (WP-08), G-2 (IC-2) and TA-R3 trigger-complete
  exclusions at opening. Registry placement correction (refresh-15
  precedent, disclosed): refresh 38 logged the ECOS row as moved to
  OPEN · INTER-TRANCHE but the full row remained physically under
  OPEN · ACTIVE-TRANCHE — corrected at this refresh: full refresh-38
  row preserved verbatim at
  `ECOS-F/state/registry-ecos-row-refresh-38-preservation.md`; ECOS
  restated in the inter-tranche schema. Act records:
  `ECOS-F/ECOS-F-P-02-acceptance-determination-and-programme-decor-`
  `activation.md` (verbatim); P-02 execution record + reassessment
  status updated to ACCEPTED. Working state: `.fugue/state/ecos/`
  (programme-decor.md added).

- **2026-11-19 (refresh 38 — ECOS-F:3:7 acceptance + IC-1 disposition +
  ECOS-F:3 tranche closure + lifecycle transition; state transition
  OPEN · ACTIVE-TRANCHE → OPEN · INTER-TRANCHE).** ECOS row moved from
  OPEN · ACTIVE-TRANCHE to OPEN · INTER-TRANCHE. The composite authority
  disposition was received and recorded verbatim (three files in the
  Tranche-3 directory): ECOS-F:3:7 ACCEPTED & CLOSED (repository truth
  established — Register-to-Type Crosswalk 43/43, realisation 1/43
  implemented / 41/43 architectural-only by recorded deferral / 1/43
  determined, shadow search clean, architectural completion by design
  accepted as a finding not a defect); IC-1 DISCHARGED effective
  immediately (resolved architectural uncertainty vs intentionally
  deferred implementation governed separately; residual concerns routed
  to risk and future-tranche mechanisms R-1..R-7, not reintroduced
  through IC-1); ECOS-F:3 COMPLETE, ACCEPTED & CLOSED. Lifecycle
  transition ACTIVE → PRIOR executed per closure authority following
  the ECOS-F:1 TA-10 and ECOS-F:2 precedent: closure artefacts produced
  (closure-record.md, TRANCHE_CLOSE_SUMMARY.md, TRANCHE_CLOSURE_REPORT.md,
  SUCCESSOR_INPUTS.md, SUCCESSOR_TRANCHE_CHARTER.md — ECOS-F:4 candidate
  DRAFT, NOT APPROVED); working state preserved verbatim at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-3/`
  (active-tranche.md, tranche-decor.md, tranche-open-report.md) before
  retirement from `.fugue/state/ecos/`; ECOS-F:2 prior-tranche reference
  preserved losslessly at `ECOS-F/state/prior-tranche-ECOS-F-2-superseded.md`;
  `prior-tranche.md` replaced with the ECOS-F:3 closure reference;
  tranche-map.md updated (header ECOS-F:3 CLOSED 2026-11-19 — COMPLETE,
  ACCEPTED & CLOSED; IC-1 DISCHARGED; closure update + Confidence-entry
  correction). DECOR-ECOS.9 closed with the tranche (Refresh 37 remains
  the reconciliation of record). Durable outcome recorded: Register
  Revision 6 authoritative — 43/43 dispositioned-or-better (1
  implemented, 41 derived, 1 determined, 0 staged), 411 fields / 255
  invariants, revisions 1→6 backward-compatible, critical path S1/S6/
  S15/S41 discharged, verified boundary between architecture and
  software. No active tranche remains; ECOS-F AWAITING AUTHORITY
  DIRECTION — eligible to proceed under ECOS-F:4 charter authority;
  ECOS-F:4 NOT OPENED (separate authority act required); ECOS-G…I NOT
  OPENED.

- **2026-11-19 (refresh 37 — DECOR reconciliation at the ECOS-F:3:4
  execution write point; no state transition).** ECOS row amended in
  place at the DECOR-reconciliation write point (programme remains
  OPEN · ACTIVE-TRANCHE): DECOR-ECOS.9 reconciled per
  fugue-governance/decor-model.md §8 (user-directed, alongside the
  ECOS-F:3:4 execution) — every active element evaluated and
  dispositioned with evidence citations (Rulings 1 · Design 14 ·
  Extensions 4 · Routed Items 6 · Constraints 7 · Opportunities 3 ·
  Risks 5 — 40 rows): §8 RECORDED 13 · PARTIAL 11 · DEFERRED 2 ·
  DEFERRED→OBSERVATION 1 (IC-4 second envelope-compatibility input:
  revision 3→4, supported [1, 2, 3, 4], rev-1/rev-2/rev-3 persisted
  records remain conformant) · PARTIALLY EXERCISED 1 · REJECTED 0 ·
  SUPERSEDED 0; §9 Constraints CONFIRMED 7 (all carried unlifted,
  incl. SD-1 not engaged), Risks ACCEPTED-carried 5 with 4 exercised
  (derivation-quality mitigation executed for cohorts 2–3; scale
  reduced; regeneration coupling managed — generator fourth-status
  amendment BEFORE regeneration; cross-family dependency exercised —
  six typed edges crystallised incl. first intra-FABRIC edge FF-C→FF-B,
  3:1 baseline unamended; inheritance-routing exercised — OBS-2
  explicitly treated at AC16/AC17 and routed to IC-2, no rename).
  Key dispositions: IC-1 SUBSTANTIAL PARTIAL DISCHARGE 27/43
  derived-or-better (1 implemented + 25 derived + 1 determined
  CCR-STAGE-40; staged 26→16) — NOT discharged; IC-2 DEFERRED with
  OBS-2 review input recorded; IC-3 DEFERRED — not yet triggerable;
  IC-5 RECORDED — COMPLIANT for ECOS-F:3:3 and ECOS-F:3:4, BINDING;
  CA-1 RECORDED — CLOSED by ECOS-F:2:5, restart posture preserved at
  revision 4; unresolved/silent lapses NONE; contradiction sweep NONE
  (staged-count chain 42→35→26→16 and revision chain 1→2→3→4
  consistent across all records); anchor remains ACTIVE — `Reconciled`
  lifecycle state NOT entered, 16 staged classes remain, ECOS-F:3:4
  disposition outstanding. Recorded at
  `Tranche-3-…/DECOR.md` §DECOR Reconciliation — 2026-11-19 (refresh
  37, at the ECOS-F:3:4 execution write point) and mirrored to
  `.fugue/state/ecos/tranche-decor.md`. ECOS-F:3:4 submitted for
  authority disposition determination — no self-acceptance;
  ECOS-F:3:5..3:7 not commissioned; serial discipline preserved.

- **2026-11-19 (refresh 36 — ECOS-F:3:3 acceptance + ECOS-F:3:4 commission
  and execution; no state transition).** ECOS row amended in place at the
  ECOS-F:3:4 execution write point (programme remains OPEN ·
  ACTIVE-TRANCHE). First: ECOS-F:3:3 (F-C Lifecycle & Preservation Cohort
  Derivation) ACCEPTED as COMPLETE and CLOSED — acceptance determination
  recorded verbatim (`ECOS-F-3-3-acceptance-determination.md`); F-C
  cohort accepted field-level derived (D-2); Register Revision 3 accepted
  as authoritative with rev-1/rev-2 support retained (D-3); IC-1
  SUBSTANTIAL PARTIAL DISCHARGE 17/43 derived-or-better, 26 staged (D-4);
  lifecycle and preservation semantics accepted field-level (D-5);
  certification preserved (D-6); IC-5 compliant (D-7); FA and FC families
  hold accepted field-level definitions (D-8); ECOS-F:3:4 RECOGNISED as
  next logical cohort — recognition only, NOT commissioned (D-9).
  Then: ECOS-F:3:4 (F-B Governance, Trust, Bridge & FABRIC Cohort
  Derivation) COMMISSIONED as a separate authority act and EXECUTED same
  day — nine classes derived at field level in the mandated order
  CCR-STAGE-8 → 41 → 42 → 9 → 10 → 11 → 12 → 13 → 14 (S8
  FB-GOVERNANCE-RECORDS 9/6, four verbatim ADR-0124 taxonomies;
  S41 FABRIC-FF-B 7/6, ADR-0142 D-8 verbatim, D-2 five-capability set,
  F9-FC9 whole-MCD granularity; S42 FABRIC-FF-C 7/8, ADR-0143 D-9
  verbatim, D-2 seven-state set; S9 FB-TRUST-POSTURE-RECORD 9/6 grade
  FULL, ADR-0134 D-3 verbatim, trust-taxonomy divergence
  resolved-to-record — D-2 body [None, Limited, Moderate, Strong,
  Equivalent]; S10 FB-ALIGNMENT-RECORD 9/6 grade FULL, ADR-0134 D-7
  verbatim; S11 FB-TRUST-EVENT-RECORDS 8/6, D-8 five-event taxonomy
  verbatim, co-occurrence discipline; S12 FB-BRIDGE-LATTICE-AGREEMENT
  8/7, D-3 four-posture closed set verbatim, joint deadlock fail-closed,
  AB-05; S13 FB-BRIDGE-PER-LEG-POSTURE-RECORDS 9/7, D-5 per-leg graph,
  minimum four legs; S14 FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS 8/7,
  D-11 four-stage lifecycle verbatim, no sixth event class) — plus the
  mandated final-position CCR-STAGE-40 (FABRIC-FF-A) EXPLICIT
  No-Derivation-Owed determination (ADR-0142 D-8 identity-only semantics;
  no stored record class; destination "CCR-STAGE-40 closed as
  determined"; IC-1 coverage satisfied by determination, never silently
  lapsed). 74 fields, 59 invariants, 13 verbatim closed enums, 4 derived
  enums disclosed (ECOS-F:3:3 precedent), derived-doctrine grade
  introduced and disclosed for S8/S11/S12/S13/S14. Register revision
  bumped 3 → 4 (supported [1, 2, 3, 4]); staged count 26→16, determined
  1 (IC-1: 27/43 classes derived-or-better — NOT discharged; all four
  3:1 audit critical-path classes S1, S6, S15, S41 now discharged).
  Generator truthfulness amendment
  (internal/registergen/generate.go): fourth derivation status
  determined-no-derivation added to counts/summary/manifest/crosswalk —
  distribution 1 implemented + 25 derived + 16 staged + 1 determined =
  43. FF-B owning-ADR corrected in the register entry (staged inventory
  said ADR-0143; record grant is ADR-0142 D-8 — provenance correction
  disclosed, no contract content changed). Six newly-crystallised typed
  reference edges recorded in work-unit evidence without amending the
  accepted ECOS-F:3:1 baseline map. OBS-2 (FF-/FABRIC prefix collision)
  explicitly treated per ECOS-F:3:4 AC17: family-file label-discipline
  note verified intact, routed to IC-2 review, no label renamed.
  Verification: generation OK, regen gate PASS empty diff (headers
  revision 4, determined 1), build PASS, vet PASS, go test ./... PASS,
  CERTIFICATION PASS (revision 4, 43 classes; index 11/11; fixture
  matrix 11/11; rev-1/rev-2/rev-3 fixtures supported; revision-99
  rejected). Deliverables D-1..D-8 in `Tranche-3-…/`; IC-5 results
  artefacts ECOS-F-3-4-derivation-manifest.yaml +
  ECOS-F-3-4-verification.yaml. ECOS-F:3:4-AC1..AC30 all SATISFIED per
  execution record. No new DECOR refresh performed — Refresh 33 remains
  the reconciliation of record (accepted by ECOS-F:3:2 D-6); revisit at
  the Authority's direction at the disposition point. ECOS-F:3:4
  submitted for authority disposition determination — no
  self-acceptance; ECOS-F:3:5 not commissioned; serial discipline
  preserved. Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-map.md updated).

- **2026-11-19 (refresh 35 — ECOS-F:3:3 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:3:3 execution
  write point (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:3:3 (F-C
  Lifecycle & Preservation Cohort Derivation) COMMISSIONED as a separate
  authority act and EXECUTED same day — all nine F-C classes promoted
  from class-level-staged to field-level-derived in the mandated
  two-phase order: Phase 1 CCR-STAGE-15 (FC-LIFECYCLE-STATE-RECORDS —
  critical path; 6 fields / 5 invariants; six-state lifecycle enum
  verbatim per ADR-0136 D-1; governance-record exemption and six
  structural negations as invariants; IA-08 plane separation per ACA-09
  D-8) → CCR-STAGE-16 (FC-DARK-TIER-DELETION-RECORDS; 6/4; deletion
  metadata triple verbatim per ADR-0136 D-9/D-2; commission label
  "FC-LIFECYCLE-HANDLING-RECORDS" mapped to the registered identity,
  disclosed — no rename, no silent relapse); Phase 2 CCR-STAGE-17..23
  (S17 FC-SNAPSHOT-MANIFEST 8/4, S18 FC-SNAPSHOT-LAYER-RECORDS 5/3 with
  the six-layer enum verbatim per ADR-0137 D-3, S19
  FC-VERIFICATION-GATE-RECORDS 6/3 fail-closed per D-4, S20
  FC-RECOVERY-OUTCOME-RECORDS 7/4 with the never-recomputes invariant
  per D-5 executing ADR-0136 D-8, S21 FC-REHYDRATION-RECORDS 6/3 per
  D-7, S22 FC-DRIFT-OBSERVATION-RECORDS 6/3 per D-9 with CAND-0144-NQ1
  recorded deferred unowned, S23 FC-RETENTION-ENFORCEMENT-RECORDS 7/5
  per D-10) — 57 fields, 34 invariants, 5 enumerated sets, every field
  citing its owning ADR decision. OBS-3 discharged: owning-determination
  pins established for S19→D-4, S20→D-5, S21→D-7, S22→D-9, S23→D-10.
  Register revision bumped 2 → 3 (supported [1, 2, 3]); staged count
  35→26 (IC-1: 17/43 classes derived-or-better — NOT discharged; 3:1
  critical path reduced to CCR-STAGE-41; ECOS-F:3:3 SC-4 achieved). NO
  generator or test amendment required (data-driven machinery from
  ECOS-F:3:2 absorbed the promotions). Six newly-surfaced typed
  reference edges (incl. FC-SNAPSHOT-LAYER-RECORDS→FC-SNAPSHOT-MANIFEST
  and FC-DRIFT-OBSERVATION-RECORDS→FA-ENGRAM) recorded in work-unit
  evidence without amending the accepted ECOS-F:3:1 baseline map.
  OBS-4 recorded: ADR-0137 D-8 regeneration act records have no register
  class in the declared F-C inventory — routed to register maintenance /
  future authority act, never silently lapsed. Verification: regen gate
  PASS empty diff (headers revision 3), build PASS, vet PASS,
  go test ./... PASS, CERTIFICATION PASS (revision 3, 43 classes incl.
  all nine F-C, fixture matrix 11/11; rev-1/rev-2 fixtures supported;
  revision-99 rejected). Deliverables D-1..D-8 in `Tranche-3-…/`; IC-5
  results artefacts ECOS-F-3-3-derivation-manifest.yaml +
  ECOS-F-3-3-verification.yaml. ECOS-F:3:3-AC1..AC30 all SATISFIED per
  execution record. No new DECOR refresh performed — Refresh 33 remains
  the reconciliation of record (accepted by ECOS-F:3:2 D-6); revisit at
  the Authority's direction at the disposition point. ECOS-F:3:3
  submitted for authority disposition determination — no
  self-acceptance; ECOS-F:3:4 not commissioned; serial discipline
  preserved. Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-map.md updated).

- **2026-11-19 (refresh 34 — ECOS-F:3:2 acceptance determination; no state
  transition).** ECOS row amended in place at the ECOS-F:3:2 acceptance
  write point (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:3:2
  (F-A Knowledge Cohort Derivation) ACCEPTED as COMPLETE and CLOSED —
  acceptance determination recorded verbatim at
  `Tranche-3-…/ECOS-F-3-2-acceptance-determination.md`; F-A Knowledge
  Cohort accepted as field-level derived (D-2 — FA-RELATIONSHIP,
  FA-RELATIONSHIP-AGGREGATE, FA-ENGRAM, FA-UNDERSTANDING-EVENT,
  FA-PERSPECTIVE, FA-LENS, FA-COLLECTION); Register Revision 2 accepted
  as the current authoritative register revision with Revision 1 support
  retained as an accepted compatibility requirement (D-3); IC-1 remains
  OPEN — advanced from Baselined to PARTIAL DISCHARGE, measured position
  8/43 classes field-level derived or better, 35 staged classes remain
  (D-4); governance determination — traceability, regeneration,
  certification and backward compatibility PRESERVED (D-5); Refresh 33
  reconciliation ACCEPTED — 0 contradictions, 0 silent lapses, 0
  undispositioned rows (D-6); IC-5 compliant for ECOS-F:3:2 (D-7);
  tranche progresses from Audit Phase to Active Register Derivation
  (D-8); AC1..AC30 SATISFIED. D-9 recognises ECOS-F:3:3 (F-C Lifecycle
  & Preservation Cohort Derivation) as the next logical work unit —
  recognition only, NOT a commission; separate authority act required.
  No new DECOR reconciliation directed at this acceptance write point —
  Refresh 33 remains the reconciliation of record (accepted by D-6);
  DECOR anchor remains ACTIVE. ECOS-F:3:3 not commissioned; serial
  discipline preserved. Working state: `.fugue/state/ecos/`
  (active-tranche.md, tranche-map.md updated).

- **2026-11-19 (refresh 33 — ECOS-F:3:2 execution + DECOR reconciliation;
  no state transition).** ECOS row amended in place at the ECOS-F:3:2
  execution write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:3:2 (F-A Knowledge Cohort Derivation) COMMISSIONED as a separate
  authority act and EXECUTED same day — all seven F-A classes
  CCR-STAGE-1..7 promoted from class-level-staged to field-level-derived
  in the mandated order FA-RELATIONSHIP → FA-RELATIONSHIP-AGGREGATE →
  FA-ENGRAM → FA-UNDERSTANDING-EVENT → FA-PERSPECTIVE → FA-LENS →
  FA-COLLECTION (93 fields, 32 invariants, 12 enumerated sets with
  recorded inline-ratified authority, every field citing its owning ADR
  decision; per-field traceability); register revision bumped 1 → 2 with
  supported_revisions [1, 2] (rev-1 records remain conformant — ECOS-F:2
  restart posture preserved via the Revision-2 Interchange Note);
  staged count 42→35 (IC-1 partial discharge: 8/43 classes derived-or-
  better incl. FA-ASSERTION — NOT discharged); five newly-surfaced
  reference-typed dependency edges recorded in work-unit evidence without
  amending the accepted ECOS-F:3:1 baseline map. Two recorded
  register-maintenance consequences: generator truthfulness amendment
  (internal/registergen/generate.go — derivation counts / crosswalk staged
  prose / manifest counts made data-driven) and certify test revision
  assertion made live-register-loaded. Verification all PASS:
  regeneration gate empty diff, build, vet, `go test ./...`,
  `cmd/certify` CERTIFICATION PASS (revision 2, 43 classes, fixture
  matrix 11/11; revision-99 still rejected). Deliverables D-1..D-8 in
  `Tranche-3-…/`; IC-5 results artefacts derivation-manifest.yaml +
  verification.yaml. DECOR-ECOS.9 reconciled per decor-model §8 at the
  execution write point (40 rows: §8 RECORDED 13 · PARTIAL 11 ·
  DEFERRED 2 · DEFERRED→OBSERVATION 1 (IC-4 — the revision-bump
  envelope-compatibility observation is the tranche's first IC-4 input) ·
  PARTIALLY EXERCISED 1 · REJECTED 0 · SUPERSEDED 0; §9 Constraints
  CONFIRMED 7, Risks ACCEPTED-carried 5 with 3 exercised;
  unresolved/silent lapses NONE; contradiction sweep NONE; anchor
  remains ACTIVE — `Reconciled` lifecycle state NOT entered, 35 staged
  classes remain). Recorded at `Tranche-3-…/DECOR.md` §DECOR
  Reconciliation — 2026-11-19 (refresh 33, at the ECOS-F:3:2 execution
  write point) and mirrored to `.fugue/state/ecos/tranche-decor.md`.
  ECOS-F:3:2 submitted for authority disposition determination — no
  self-acceptance; ECOS-F:3:3 not commissioned; serial discipline
  preserved. Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-decor.md updated).

- **2026-11-19 (refresh 32 — ECOS-F:3 DECOR reconciliation; no state
  transition).** ECOS row amended in place at the DECOR-reconciliation
  write point (programme remains OPEN · ACTIVE-TRANCHE): DECOR-ECOS.9
  reconciled per fugue-governance/decor-model.md §8 at the ECOS-F:3:1
  acceptance write point — every active element evaluated and
  dispositioned with evidence citations (Rulings 1 · Design 14 ·
  Extensions 4 · Routed Items 6 · Constraints 7 · Opportunities 3 ·
  Risks 5 — 40 rows): §8 RECORDED 16 · PARTIAL 6 · DEFERRED 6 ·
  REJECTED 0 · SUPERSEDED 0; §9 Constraints CONFIRMED 7, Risks
  ACCEPTED-carried 5; unresolved/silent lapses NONE; contradiction
  sweep NONE. Key dispositions: IC-1 PARTIAL (BASELINED, not discharged —
  acceptance D-4); IC-2/IC-3/IC-4 DEFERRED pending derivation review
  (OBS-2/OBS-4 inputs recorded); IC-5 RECORDED compliant + binding;
  CA-1 RECORDED closed in ECOS-F:2:5; all 7 constraints confirmed
  carried; all 5 risks accepted-carried (scale and cross-family
  partially mitigated by the accepted baseline); Dependency Mapping
  stream RECORDED delivered (D1–D12 accepted, D-3). DECOR anchor
  remains ACTIVE — lifecycle `Reconciled` state NOT entered
  (mid-tranche; scope open). Reconciliation recorded in the tranche
  DECOR record (`Tranche-3-…/DECOR.md` §DECOR Reconciliation —
  2026-11-19) and mirrored to `.fugue/state/ecos/tranche-decor.md`.
  Working state: `.fugue/state/ecos/` (active-tranche.md updated).

- **2026-11-19 (refresh 31 — ECOS-F:3:1 acceptance determination; no state
  transition).** ECOS row amended in place under the ECOS-F:3:1
  acceptance write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:3:1 (Register Audit & Derivation Baseline) ACCEPTED as
  COMPLETE and closed (D-1, acceptance determination recorded verbatim
  at `Tranche-3-…/ECOS-F-3-1-acceptance-determination.md`); audit
  baseline ACCEPTED as the authoritative record of the staged register
  surface (D-2 — register size/status, readiness classes, dependency
  structure, critical path, high-risk areas now established facts);
  dependency model + derivation sequence ACCEPTED as the tranche
  planning baseline (D-3 — future commissions may amend execution
  batching but shall not silently disregard recorded dependency
  relationships); IC-1 BASELINED, NOT discharged — transformed from
  Inherited Obligation into Measured Derivation Programme with
  complete disposition coverage for all 42 staged refs (D-4);
  governance determination recorded (D-5 — no unauthorised
  derivation/contract amendment/implementation); IC-5 compliance
  recorded successful (D-6); tranche READY FOR DERIVATION ACTIVITY
  (D-7 — readiness ≠ commencement authority); ECOS-F:3:2 (F-A
  Knowledge Cohort Derivation) RECOGNISED as next logical cohort,
  NOT commissioned (D-8). AC1..AC30 SATISFIED; SC1..SC5 SATISFIED.
  Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-map.md updated).

- **2026-11-19 (refresh 30 — ECOS-F:3:1 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:3:1 write point
  (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:3:1 (Register Audit
  & Derivation Baseline) commissioned (verbatim record) and EXECUTED
  same day as a read-only audit of the lattice repository — no
  derivation, no contract amendment (envelope exception not exercised:
  none required), no lattice mutation (regen gate PASS empty diff,
  build PASS, vet PASS, `go test ./...` PASS). Headline: register
  revision 1 carries 43 classes across 7 family files — FA-ASSERTION
  field-level implemented (generation active) and CCR-STAGE-1..42
  class-level staged in exact 1:1 correspondence (crosswalk-
  corroborated). Readiness: 34 Ready For Derivation; 7 Requires
  Clarification (family F-F CCR-STAGE-33..39 — derivation sources cite
  architecture records IA-07/IA-08/IA-09 rather than named ratified
  responsibility tables, register rule D2-1; blocker + destination
  recorded); 1 Already Satisfied no-derivation-owed (FABRIC-FF-A /
  CCR-STAGE-40 — no stored record class; explicit determination
  required for IC-1 discharge); 0 blocked; 0 superseded. Twelve
  evidence-cited dependencies mapped (no cycles; critical path
  CCR-STAGE-1/-6/-15/-41); 8-cohort derivation order; PROPOSED
  (non-authoritative) six-unit catalogue ECOS-F:3:2..ECOS-F:3:7
  covering 42/42 staging refs; IC-1 transformed into a measurable plan
  (34 derivations + 7 clarifications→derivations + 1 explicit
  no-derivation determination). Deliverables D-1..D-8 recorded under
  `Tranche-3-Register-Completion-Knowledge-Model-Derivation/` incl. 3
  IC-5 results artefacts (register-inventory.yaml, verification.yaml,
  audit-manifest.yaml); execution record accounts ECOS-F:3:1-AC1..AC30
  all MET. Observations routed: FA-ASSERTION residual CAND deferrals
  (outside IC-1); FF-/FABRIC prefix label collision (→ IC-2);
  determination-level pinning (→ record at derivation time); IC-2/IC-3
  review items not yet triggerable (no naming / C-R7 / OC-5
  observations surfaced at audit). ECOS-F:3:1 submitted for authority
  disposition determination; ECOS-F:3:2 commissioning requires a
  separate authority act. Working state:
  `.fugue/state/ecos/` (active-tranche.md, tranche-map.md updated).

- **2026-11-19 (refresh 29 — ECOS-F:3 tranche opening; state transition
  OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE).** ECOS row moved from
  OPEN · INTER-TRANCHE back to OPEN · ACTIVE-TRANCHE. Tranche
  **ECOS-F:3 — Register Completion & Knowledge Model Derivation**
  OPENED under `fugue-tranche-open` v1.9 (DECOR anchor **DECOR-ECOS.9**,
  assigned per repository convention) following the ECOS-F:2 closure
  chain (closure determination + M-01 ACHIEVED + reconciliation 8/8)
  and the ECOS-F Post-Closure Strategic Assessment. Both authority acts
  received in one grant and recorded verbatim: the **ECOS-F:3 Tranche
  Opening Determination** (Status OPEN; mandate — convert CCR-STAGE-1..42
  from class-level placeholders into field-level derivations; discharge
  IC-1; boundary — Knowledge Platform only, no Knowledge Corpus) and the
  **ECOS-F:3 Charter** (classification Contract-Capable · Model-Defining
  · Non-Implementation; Exit Condition IC-1 Closed / CCR-STAGE-1..42
  Derived / Knowledge Model Complete) at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-3-Register-Completion-Knowledge-Model-Derivation/`
  (opening determination + charter + session-log.md + DECOR.md +
  TRANCHE_OPEN_SUMMARY.md; results dir under IC-5 discipline). Charter
  provenance **TIER-3** — charter-of-record `ECOS-F-3-charter.md`
  recorded verbatim in the act, no planning-deferral gap. Preconditions
  **8/8 MET** (A1 none required, A2 verbatim, A3 none required).
  Rulings: none recorded at activation — none invented. Inheritance:
  IC-1..IC-5 accepted for review and routing (IC-1 discharge target;
  IC-5 BINDING; CA-1 not inherited — closed by ECOS-F:2:5); standing
  pauses carried unlifted incl. SD-1. ECOS-F:3:1 (Register Audit &
  Derivation Baseline) defined, NOT commissioned — separate authority
  required. Transition confidence 50 (MEDIUM). Working state:
  `.fugue/state/ecos/` (active-tranche.md, tranche-decor.md,
  tranche-open-report.md, tranche-map.md updated).

- **2026-11-19 (refresh 28 — ECOS-F:2:M-01 milestone acceptance +
  ECOS-F:2 tranche closure + lifecycle transition; state transition
  OPEN · ACTIVE-TRANCHE → OPEN · INTER-TRANCHE).** ECOS row moved from
  OPEN · ACTIVE-TRANCHE to OPEN · INTER-TRANCHE. Both authority acts
  received and recorded verbatim: milestone ECOS-F:2:M-01 (Persistence
  Portability Milestone) ACCEPTED as ACHIEVED (D-1/D-2 — Persistence
  Portability ACHIEVED, Provider Validation ACHIEVED, Cross-Provider
  Equivalence CERTIFIED, Restart Behaviour CERTIFIED; complete
  milestone chain executed, no element inferred); ECOS-F:2 determined
  **CLOSED — SUCCESSFUL** (closure D-1; D-3 Status CLOSED / Outcome
  SUCCESSFUL / M-01 ACHIEVED). D-6 post-closure strategic assessment
  produced at programme level (`ECOS-F/ECOS-F-post-closure-strategic-`
  `assessment.md` — topics A..D; recommendations only, opens nothing;
  Knowledge Platform vs Knowledge Corpus distinguished). Lifecycle
  transition ACTIVE → PRIOR executed per closure D-2 following the
  ECOS-F:1 TA-10 precedent: final dated block appended to
  active-tranche.md; working state preserved verbatim at
  `…/ECOS-F/state/tranche-2/` (active-tranche.md, tranche-decor.md,
  tranche-open-report.md); ECOS-F:1's prior-tranche reference preserved
  losslessly at `ECOS-F/state/prior-tranche-ECOS-F-1-superseded.md`;
  prior-tranche.md replaced with the ECOS-F:2 closure reference;
  active-tranche.md, tranche-decor.md and tranche-open-report.md
  retired from `.fugue/state/ecos/` after preservation; tranche-map
  updated (header status, ECOS-F:2 sub-entry closure update, confidence
  bullet → CLOSED KNOWN). Programme posture: AWAITING AUTHORITY
  DIRECTION — no active tranche; ECOS-F:3+ NOT OPENED; ECOS-G…I NOT
  OPENED. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/`
  (ECOS-F-2-M-01-persistence-portability-milestone-acceptance.md,
  ECOS-F-2-tranche-closure-determination.md);
  `…/ECOS-F/ECOS-F-post-closure-strategic-assessment.md`.
- **2026-11-19 (refresh 27 — ECOS-F:2 reconciliation review commission
  + execution; no state transition).** ECOS row amended in place under
  the reconciliation write point (programme remains OPEN ·
  ACTIVE-TRANCHE): reconciliation review commissioned (verbatim record)
  and EXECUTED as a governance review — machine-measured corroboration
  re-run at reconciliation (regeneration gate PASS empty diff, Register
  revision 1, certify CERTIFICATION PASS 11/11, build/vet PASS, test
  suite exit 0 with postgres skipping per SD-1); reconciliation report
  produced (declared-work inventory 8 of 8 RECORDED — 0 UNRECORDED,
  0 UNDECLARED; objective achieved; inheritance correct; closure
  readiness evidenced SC-1..SC-9 9/9; capability boundaries respected,
  no synthetic completion; confidence 40 HIGH); milestone ECOS-F:2:M-01
  acceptance RECOMMENDED (O-5) and tranche closure DETERMINATION
  RECOMMENDED once M-01 accepted (O-6) — both remain authority acts;
  no successor opened. No implementation activity performed. No
  transition; no other rows touched. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/`
  (ECOS-F-2-reconciliation-review-commission.md,
  ECOS-F-2-reconciliation-report.md).
- **2026-11-19 (refresh 26 — ECOS-F:2:6 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:6
  disposition write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:6 ACCEPTED as COMPLETE and closed (D-1); inheritance
  disposition register ACCEPTED (D-2 — every inherited obligation has
  Status/Destination/Rationale, nothing silently lapses); closure
  readiness ACCEPTED (D-3) — ECOS-F:2 READY FOR RECONCILIATION REVIEW;
  record integrity ACCEPTED (D-4); governance completeness recorded
  (D-5 — implementation/disposition/inheritance/record coverage
  established); scope boundary reminder (D-6 — IA-1..IA-10 +
  filesystem/sqlite/postgres implemented and certified, OP-1..OP-16
  remain recorded as absent/deferred and shall not be represented as
  implemented capability); reconciliation review may commence (D-7 —
  readiness determination, not commencement authority). Work-unit
  sequence ECOS-F:2:1..2:6 fully executed and dispositioned; next steps
  are the reconciliation review then closure authority. No
  implementation activity performed. No transition; no other rows
  touched. Act record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-6-inheritance-disposition-records-closure-readiness-disposition.md`.
- **2026-11-19 (refresh 25 — ECOS-F:2:6 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:6
  commission/execution write point (R-2; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:6 (Inheritance Disposition & Records
  Closure-Readiness) commissioned (verbatim record) and EXECUTED as a
  governance activity — IC-1..IC-4 explicitly routed onward per charter
  §9 with recorded destinations (nothing silently lapses); IC-5 verified
  compliant across the tranche; CA-1 confirmed CLOSED; deliverables
  D-1..D-8 produced (inheritance disposition register, open items
  register, closure readiness assessment — charter SC-1..SC-9 9/9
  SATISFIED, verdict CLOSURE-READY; record integrity assessment — 0
  unrecorded, 0 undeclared; successor preparation review — no selection,
  no opening; closure recommendation; reconciliation package; inventory
  artefact). Verification: regeneration gate PASS (empty diff),
  build/vet PASS, cmd/certify CERTIFICATION PASS. Zero contract changes
  (E2-R3); zero provider modifications (E2-R4); no successor tranche
  opened (AC24). Execution record 25/25 AC MET. ECOS-F:2:6 NOT closed —
  awaits authority disposition; remaining steps are authority acts only
  (2:6 disposition → reconciliation review → milestone ECOS-F:2:M-01
  acceptance → closure determination). No implementation activity
  performed. No transition; no other rows touched. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/`
  (commission, execution record, D-1..D-7, results/).
- **2026-11-19 (refresh 24 — ECOS-F:2:5 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:5
  disposition write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:5 ACCEPTED as COMPLETE and closed (D-1); CA-1 CLOSED (D-2 —
  Demonstrated·Measured·Certified; final inherited capability inference
  from ECOS-F:1 removed); restart validation ACCEPTED (D-3);
  cross-provider restart equivalence CERTIFIED (D-4); architecture
  CERTIFIED·CHARACTERISED·BOUNDED·RESTART-VALIDATED (D-6);
  E2-R1..R4 COMPLIANT; IC-1..IC-4 unchanged (D-11); IC-5 compliant
  (D-12); ECOS-F:2:6 READY FOR COMMISSIONING (D-14 — readiness ≠
  commission; separate commission required). No implementation activity
  performed under this act. No transition; no other rows touched. Act
  record:
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-5-ca-1-restart-re-read-validation-disposition.md`.
- **2026-11-19 (refresh 23 — ECOS-F:2:5 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:5
  commission/execution write point (R-2; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:5 (CA-1 Restart / Re-Read Validation)
  commissioned (verbatim record) and EXECUTED — restart validation
  instrument delivered as new certification code only (`internal/restart`
  two-phase persist/verify model with manifest handoff +
  `cmd/restartcheck` CLI, one process per phase — Terminate Process
  honoured as execution fact, AC25; zero provider modifications, AC14/
  E2-R4; zero contract changes, E2-R3). Certifying runs per provider as
  separate OS processes: after-restart positive re-read complete (exists,
  byte-identical, SHA-256 agreement, contract validity all true);
  negative re-attempts 10/10 ET-1 for the generated index rule
  identities; absent probe ET-2 never success-shaped; duplicate probe
  ET-1 — PASS ×3 (filesystem, sqlite, postgres); cross-provider restart
  equivalence 3/3 pairs AGREE (D-5,
  `ECOS-F-2-5-cross-provider-restart-equivalence.yaml`). Build/vet/test
  PASS (postgres suite live per SD-1, server stopped after evidence
  capture); regeneration gate PASS; `cmd/certify` PASS.
  Deliverables: restart-validation-specification.md (D-1),
  ca-1-closure-recommendation.md (D-6 — closure requested at
  disposition). Execution record 26/26 AC MET
  (`ECOS-F-2-5-ca-1-restart-re-read-validation-execution-record.md`).
  ECOS-F:2:5 NOT closed — awaits authority disposition; ECOS-F:2:6
  (Inheritance Disposition & Records Closure-Readiness) NOT commissioned
  (E2-R2). No transition; no other rows touched. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/` (commission
  record, execution record, results/, session-log.md).
- **2026-11-19 (refresh 22 — ECOS-F:2:4 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:4
  disposition write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:4 (Cross-Provider Certification & Equivalence Report)
  ACCEPTED as COMPLETE and closed (D-1); tranche-wide cross-provider
  certification outcome accepted — certified provider set filesystem,
  sqlite, postgres (D-2); equivalence for all three pairs certified for
  the generated fixture corpus (D-3 — cross-provider equivalence is no
  longer an assertion, it is certified evidence); persistence
  architecture progressed from Architectural Claim to Certified
  Multi-Provider Capability for the implemented provider set (D-4 —
  limited to implemented providers, implemented interface actions,
  certified corpus; no implication for unimplemented capabilities);
  capability inventory accepted as the authoritative statement of
  implemented persistence capabilities (D-5, IA-1..IA-10); outstanding
  capability register accepted as the authoritative statement of
  absent/deferred/out-of-scope capabilities (D-6, OP-1..OP-16
  explicitly bounded and non-implied); architecture recorded CERTIFIED
  · CHARACTERISED · BOUNDED (D-7); E2-R1..E2-R4 confirmed compliant
  (D-8..D-11); IC-1..IC-4 unchanged (D-12); IC-5 compliance recorded
  successful (D-13); ECOS-F:2:5 (CA-1 Restart / Re-Read Validation)
  determined READY FOR COMMISSIONING (D-14 — readiness ≠ commission;
  separate commission required). No implementation activity performed
  under this act. Disposition record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-4-cross-provider-certification-equivalence-report-disposition.md`.
- **2026-11-19 (refresh 21 — ECOS-F:2:4 commission + execution; no state
  transition).** ECOS row amended in place under the ECOS-F:2:4 write
  point (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:2:4 (Cross-
  Provider Certification & Equivalence Report) commissioned (verbatim
  record) and EXECUTED as a certification and evidence exercise — fresh
  full-corpus conformance runs for all three certified providers 11/11
  PASS; pairwise equivalence machine-measured across all three pairs
  (filesystem ↔ sqlite via `ECOS-F-2-4-equivalence-filesystem-sqlite.yaml`;
  filesystem ↔ postgres and sqlite ↔ postgres via
  `ECOS-F-2-4-equivalence-cross-report.yaml`) — agree: true corpus-wide
  (verdict, error class, rule identity), 0 divergences, byte-identity
  holding for the persisted positive record on every provider; E2-R1
  COMPLIANT at tranche scope; `cmd/certify` PASS (regeneration gate +
  ECOS-F:1 framework intact; taxonomy probe filesystem-mechanism-specific
  by design, per-provider corpus agreement via the conformance harness);
  consolidated reports D-1/D-2 captured as derived evidence with
  derived_from pointers to the machine artefacts (IC-5 discipline);
  docs D-3 persistence-capability-inventory.md (IA-1..IA-10), D-4
  persistence-architecture-assessment.md, D-5 outstanding-persistence-
  capabilities.md (OP-1..OP-16, commission classifications verbatim),
  D-6 `docs/providers/ECOS-F-2-5-HANDOFF.md` (CA-1 restart/re-read
  handoff); build/vet/test PASS (postgres suite live against a real
  server started per SD-1 and stopped after evidence capture); zero
  contract artefact changes (E2-R3); zero provider/framework code changes
  (AC19, E2-R4). Execution record 20/20 AC MET
  (`ECOS-F-2-4-cross-provider-certification-equivalence-report-execution-
  record.md`). ECOS-F:2:4 NOT closed — awaits authority disposition;
  ECOS-F:2:5 (CA-1) READY but NOT commissioned (E2-R2). Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/` (commission
  record, execution record, results/, session-log.md).
- **2026-11-19 (refresh 20 — ECOS-F:2:3 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:3
  disposition act (R-2 write point; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:3 (PostgreSQL Persistence Provider)
  ACCEPTED as COMPLETE and closed (D-1); PostgreSQL provider accepted
  as a certified persistence provider for the scope validated by
  ECOS-F:2 (D-2); second portability proof recorded as achieved —
  Filesystem ↔ PostgreSQL AND SQLite ↔ PostgreSQL equivalence
  demonstrated (D-3); persistence strategy progressed from
  Architectural Claim to Demonstrated Multi-Provider Capability (D-4),
  full tranche portability remaining subject to ECOS-F:2:4; E2-R1..
  E2-R4 confirmed compliant on execution evidence (D-5..D-8); testing
  posture accepted sufficient with no omitted strata (D-9); PostgreSQL
  test environment shut down per D-10 (execution infrastructure, not
  authoritative programme state); D-11 standing regression and
  certification directive established — the PostgreSQL server shall be
  started and made available whenever PostgreSQL-backed verification is
  required; IC-1..IC-4 unchanged (D-12); IC-5 compliance recorded
  successful (D-13); ECOS-F:2:4 (Cross-Provider Certification &
  Equivalence Report) determined READY FOR COMMISSIONING (D-14) —
  readiness is not commencement authority; a separate commission
  remains required. Complete certified provider set established
  (filesystem, sqlite, postgres). Disposition record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-3-postgresql-persistence-provider-disposition.md`.
- **2026-11-19 (refresh 19 — ECOS-F:2:3 execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:3 execution
  write point (R-2; programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:3 (PostgreSQL Persistence Provider) EXECUTED following
  separate commission (incl. Technical Environment Note — provider-
  owned, reproducible, disposable, non-authoritative test databases);
  implementation `internal/store/postgres` (pgx v5.13.0, schema v1
  BYTEA, no wall-clock columns) plus provider-owned certification
  database lifecycle (Provision/ProvisionEphemeral/DropDatabase);
  execution record 30/30 AC MET (T-1..T-6 all implemented, 17 tests
  executed live against a real PostgreSQL 15 server); second
  portability proof — CROSS-PROVIDER EQUIVALENCE postgres vs
  filesystem,sqlite PASS corpus-wide (filesystem ↔ postgres AND
  sqlite ↔ postgres both agree: true in verdict, error class and rule
  identity per E2-R1); CrossProviderReport multi-baseline primitive and
  multi-baseline -against CLI extension delivered; IC-5 results
  artefacts captured (postgres conformance + cross-provider equivalence
  + certification reports); provider docs `docs/providers/postgres.md`
  and ECOS-F:2:4 handoff supplied. ECOS-F:2:3 awaiting authority
  disposition; ECOS-F:2:4 (Cross-Provider Certification & Equivalence
  Report) NOT commissioned — awaits separate authority (E2-R2).
  Evidence: `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-3-postgresql-persistence-provider-execution-record.md`;
  commission `…/ECOS-F-2-3-postgresql-persistence-provider-commission.md`.
- **2026-11-19 (refresh 18 — ECOS-F:2:2 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:2
  disposition act (R-2 write point; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:2 (SQLite Persistence Provider) ACCEPTED as
  COMPLETE and closed (D-1); SQLite provider accepted as a certified
  persistence provider for the scope validated by ECOS-F:2 (D-2); first
  portability proof recorded as achieved — Filesystem ↔ SQLite
  equivalence demonstrated (D-3, explicitly limited to that pair, not
  yet full tranche portability objectives); E2-R1..E2-R4 confirmed
  compliant on execution evidence (D-4..D-7); testing posture accepted
  as sufficient with no omitted strata (D-8); IC-1..IC-4 unchanged
  (D-9); IC-5 compliance recorded successful (D-10); ECOS-F:2:3
  (PostgreSQL Persistence Provider) determined READY FOR COMMISSIONING
  (D-11) — readiness is not commencement authority; a separate
  commission remains required. Disposition record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-2-sqlite-persistence-provider-disposition.md`.
- **2026-11-19 (refresh 17 — ECOS-F:2:2 execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:2
  commission/execution write point (R-2; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:2 (SQLite Persistence Provider) EXECUTED
  under separate commission incl. Addendum A (test strata T-1..T-6,
  AC21..AC28) — SQLite provider implemented
  (`internal/store/sqlite`, modernc.org/sqlite pure-Go, schema v1),
  full corpus 11/11 PASS through the conformance harness, first
  portability proof achieved: EQUIVALENCE filesystem vs sqlite PASS
  corpus-wide (agree: true — verdict, error class and rule identity
  per E2-R1), build/vet/test + regeneration gate PASS, IC-5 results
  artefacts captured (conformance, equivalence, certification),
  provider documentation (`docs/providers/sqlite.md`) and ECOS-F:2:3
  handoff package supplied; execution record 28/28 AC MET
  (`ECOS-F-2-2-sqlite-persistence-provider-execution-record.md`);
  E2-R3 honoured (zero contract changes), E2-R4 honoured (PostgreSQL
  not implemented, no stubs). ECOS-F:2:3 NOT commissioned — awaits
  separate authority direction (E2-R2). No transition; no other rows
  touched. Act records: `…/Tranche-2-Persistence-Portability-Provider-
  Validation/ECOS-F-2-2-sqlite-persistence-provider-commission.md`,
  `…-execution-record.md`, `session-log.md`.
- **2026-11-19 (refresh 16 — ECOS-F:2:1 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:1
  disposition act (R-2 write point; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:1 (Provider Conformance Harness &
  Equivalence Specification) ACCEPTED as COMPLETE and closed;
  equivalence specification accepted as the tranche provider-
  certification baseline; filesystem provider accepted as certified
  tranche baseline (D-7); E2-R1..E2-R4 re-confirmed active rulings;
  IC-1..IC-4 unchanged; IC-5 compliance recorded successful; ECOS-F:2:2
  (SQLite) determined READY FOR COMMISSIONING (D-10) — readiness is
  not a commission; a separate commission remains required. Disposition
  record: `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-1-provider-conformance-harness-equivalence-specification-
  disposition.md`.
- **2026-11-19 (refresh 15 — ECOS catch-up + ECOS-F:2:1 commission/execution
  write point; executes the refresh pending since refresh 14).** ECOS
  transitioned OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche
  **ECOS-F:2** (Persistence Portability & Provider Validation) opened under
  **TA-11** (Successor Tranche Opening Authority Determination, 2026-11-19;
  predecessor ECOS-F:1 closed-with-conditions · successful via TA-09/TA-09A/
  TA-10). Charter-of-record **ECOS-F-2-charter.md** assembled the same day
  under the ECOS-F:2:0 Planning & Charter Assembly Commission (work units
  ECOS-F:2:1..2:6 serial; milestone ECOS-F:2:M-01; rulings E2-R1..E2-R4
  proposed; inheritance §9; opening readiness READY FOR IMPLEMENTATION
  COMMISSIONING). Rulings E2-R1..E2-R4 **CONFIRMED** at the ECOS-F:2:1
  commission (2026-11-19). ECOS-F:2:1 (Provider Conformance Harness &
  Equivalence Specification) then **executed**: provider-neutral conformance
  harness (`internal/harness` — RunCorpus/Agree per E2-R1), equivalence
  specification (E2-R1 formalised), certification framework provider-
  parameterised (`certify.Config.ProviderOpen`), filesystem baseline certified
  through the harness (11/11 PASS — 1 accepted, 10 rejected, all ET-1 with
  correct rule identities), IC-5 results artefacts captured from first
  execution, SQLite handoff package supplied; build/vet/test + regeneration
  gate all PASS; zero contract changes (E2-R3). Execution record 20/20 AC
  MET (`ECOS-F-2-1-execution-record.md`). ECOS-F:2:2 (SQLite) NOT
  commissioned — awaits separate authority (E2-R2). Timing note (R-4
  remediation): the TA-11 open and ECOS-F:2:0 charter events predate this
  entry; refresh 14 flagged the stale row and deferred to an ECOS write
  point — this commission/execution act is that write point; the row is
  corrected here rather than self-healed. Act records: `…/Tranche-2-
  Persistence-Portability-Provider-Validation/` (TA-11 record, ECOS-F-2-0
  commission record, charter, opening readiness, ECOS-F-2-1 commission
  record, ECOS-F-2-1 execution record, session-log.md).
- **2026-11-19 (refresh 14 — FM-M6 programme open + close, single
  authority pass).** The **FM-M6** methodology programme (DECOR Model
  Conformance) was opened and closed on 2026-11-19 under one verbatim
  user authority grant (FM-M6-T1 Authority Record): a single tranche
  FM-M6-T1 executing a full implement-and-close pass — `fugue-tranche-open`
  v1.9 (five-section tranche DECORs per `fugue-governance/decor-model.md`
  §3/§9; decor-model now loaded per §1), `fugue-reconcile` v1.3
  (five-section conformance check), and the ECOS-F:2 DECOR five-lens §7
  mutation (Risks R-1..R-5 from charter §12; Opportunities OP-1/OP-2 —
  governance-shape change only; no ECOS-F:2 work unit commissioned;
  E2-R1..E2-R4 remain PROPOSED). Row written at this R-2 point;
  placed directly in CLOSED · RETIRED as open and close occurred within
  the same act. ECOS row unchanged by this refresh. Observation recorded
  under R-4: the ECOS row's last logged refresh (13) predates the
  ECOS-F:2 tranche open and charter events of 2026-11-19 — refresh
  pending an ECOS write point, not self-healed. Act records:
  `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-AUTHORITY-RECORD.md`,
  `FM-M6-T1-CLOSURE-01.md`.
- **2026-11-05 (refresh 13 — AD-ECOS-PROGRAMME-STATUS-01, programme status
  recorded; no transition).** ECOS status act **AD-ECOS-PROGRAMME-STATUS-01**
  (PROGRAMME STATUS AUTHORITY; Decision RECORDED) confirmed the official
  programme state **OPEN · INTER-TRANCHE** with no active tranche and no open
  execution authority — registry row unchanged in semantics (R-2: acts that
  record without transition are still logged). The act re-records: ECOS-CORE
  and ECOS-HELLO CLOSED · SUCCESSFUL; ADR-0101…ADR-0106 ACCEPTED FOR
  OPERATIONAL USE (the accepted ECOS platform baseline); the ECOS-HELLO
  fixture as protected canonical reference assets (future consumer-behaviour
  platform changes shall be evaluated against it); programme lessons learned;
  GAP-01…GAP-08 as intentional non-blocking carry-forwards (no grounds to
  reopen ECOS-CORE); external matters (XM8 Lockdown Refresh, HITL-3 Batch M
  Failures, M5S4A Timeouts, Repository-Wide Operational Debt) subject to
  separate authority action; standing constraints (XM8 Freeze Discipline,
  AD-ECOS-D-5-CS-01, DP-7, O-R10, Protected-Area Rules, ADR-RX-01) unchanged.
  Platform Construction concluded successfully; ECOS enters an intentional
  planning period — next decision concerns Platform Consumption. ECOS-E
  remains NOT OPENED; any successor tranche requires its own authority review
  and opening act. Act record:
  `.fugue/history/ECOS-ecosystem-expansion/AD-ECOS-PROGRAMME-STATUS-01.md`.
- **2026-11-05 (refresh 12 — ECOS-CORE tranche close + ECOS-HELLO close).**
  ECOS transitioned OPEN · ACTIVE-TRANCHE → **OPEN · INTER-TRANCHE**: tranche
  **ECOS-CORE** CLOSED under **AD-ECOS-CORE-CLOSE-01** (CLOSURE AUTHORITY —
  APPROVED; disposition SUCCESSFUL). Authority reviewed CORE-D1/D2/D6/D7,
  determined ADR-0101…ADR-0106 VALIDATED with all evidence requirements
  satisfied and the platform operationally ready, accepted all six ADRs for
  operational use (Compliance Register: VALIDATED → ACCEPTED FOR OPERATIONAL
  USE), and closed the tranche. Follow-up items outside closure scope:
  XM8 Lockdown Refresh, HITL-3 Batch M Failures, M5S4A Timeouts,
  Repository-Wide Operational Debt. Procedural deviation recorded: closure
  executed directly on the authority act without standalone
  reconciliation/ratification records. Working state preserved at
  `ECOS-CORE/state/` and retired; `prior-tranche.md` now records ECOS-CORE.
  Same day, the **ECOS-HELLO** consumer-validation programme closed under
  **AD-ECOS-HELLO-CLOSE-01** (SUCCESSFUL): fixture `tests/ecos_hello/`
  designated Canonical Consumer Validation / Canonical Plugin Example /
  Canonical Scena Example / Canonical Replay Fixture and a protected
  regression asset; all 8 gaps NON-BLOCKING, routed to DX / ECOS-E /
  Platform follow-up. ECOS-E remains NOT OPENED. Row moved by the closure
  acts per R-2.

- **2026-11-04 (refresh 11 — ECOS-CORE tranche open).** ECOS transitioned
  OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche **ECOS-CORE**
  (Plugin Foundation Implementation, Programme Extension) opened under
  fugue-tranche-open v1.8 (DECOR-ECOS.5; 2026-11-04; TIER-3 charter
  provenance — opening record is the charter-of-record). Implements the
  ratified plugin-architecture corpus ADR-0101…ADR-0106 (AD-ADR-010X-
  RATIFICATION-01, 2026-10-27/28) into an operational, validated plugin
  substrate (CORE-D1…CORE-D7) under an evidence-gated per-ADR status model
  (CORE-R1…CORE-R7 binding at activation). Position fixed by verbatim A3
  topology amendment: "Replace: ECOS-D ↓ ECOS-E with: ECOS-D ↓ ECOS-CORE ↓
  ECOS-E" — ECOS-E remains NOT OPENED (first consumer). Predecessor ECOS-D
  CLOSED 2026-10-22 verified; standing pauses carried unlifted (ADR-RX-01,
  XM8 discipline census 78F, certified-surface authority requirement, DP-7,
  O-R10). Transition confidence 60 (MEDIUM). Row moved by the opening act
  itself per R-2. Open report: `.fugue/state/ecos/tranche-open-report.md`;
  opening records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/`.

- **2026-11-04 (refresh 10 — ADR-GOV-CLARIFICATION-01).** Repository
  governance clarification (Programme State Domain Normalisation) executed:
  ECOS-owned working state relocated from the `.fugue/state/` root into the
  programme state domain `.fugue/state/ecos/` (programme-open-report.md,
  prior-tranche.md, tranche-map.md, programme-inputs.md, ecos-readiness/).
  No lifecycle, authority or tranche semantics changed; no programme state
  transition occurred (ECOS remains OPEN · INTER-TRANCHE). ECOS row and
  adjacent-domains section updated; live references in
  `.fugue/project-roadmap.md` and
  `docs/design/resolution/ecos-resolution-alignment-guide.md` updated;
  Programme State Domain Rule recorded in `.fugue/FUGUE_ARCHITECTURE_V1.md`
  §3.1. Clarification record:
  `.fugue/history/governance/ADR-GOV-CLARIFICATION-01-programme-state-domain-normalisation.md`.
  Historical records and retired domains (`adr-skills/`, `fm-m5/`,
  `fm-29-validation/`, `adr-gov/`) left as-written; legacy locators resolve
  via the mapping table in the clarification record.

- **2026-11-04 (refresh 9 — ADR-SKILLS-CLOSE-01).** ADR-SKILLS transitioned
  OPEN · INTER-TRANCHE → **CLOSED · RETIRED**: programme closed under
  ADR-SKILLS-CLOSE-01 (Programme Authority, 2026-11-04; Closure Basis:
  AS-T1-CLOSE-01 · AS-T2-CLOSE-01 · AS-T2-RC1), determination **COMPLETE**.
  Tranche history: AS-T1 CLOSED (AS-T1-CLOSE-01); AS-T2 CLOSED (AS-T2-CLOSE-01).
  Programme-close execution verified no blockers (PC-1 by documented
  substitution: AS-T2-RC1 accepted as the determination basis; PC-2 the closure
  act itself; PC-3 no active tranche; PC-4 Operational Transfer), froze
  programme state (`.fugue/history/governance/ADR-SKILLS/programme-state/`,
  13 artefacts + programme summary), promoted the closure record
  (`…/programme-history/programme-closure-record.md`), retired the working
  domain in place (`.fugue/state/adr-skills/programme-retired.md`) and generated
  the programme-local close report (`.fugue/state/adr-skills/programme-close-report.md`;
  the root close-report paths remain HITL-3's held-in-place retirement records).
  Capability disposition: Operational Transfer — the eight `adr-*` skills,
  candidate surface and validation evidence archive remain operational repository
  assets. Debt: NONE. Verified unchanged: ADR-GOV (OPEN · DORMANT), FM-M5,
  `docs/adr/` (highest ADR-0106), ECOS, registry semantics. No successor
  programme; next authorised direction: Return to ECOS. Row moved by the closure
  act itself per R-2.

- **2026-11-04 (refresh 8 — AS-T2-CLOSE-01).** ADR-SKILLS transitioned
  OPEN · ACTIVE-TRANCHE → **OPEN · INTER-TRANCHE**: tranche AS-T2 (ADR Capability
  Suite Implementation) CLOSED 2026-11-04 under AS-T2-CLOSE-01, approved by the
  Programme Authority following AS-T2-RC1 (reconciliation: D1–D7 all COMPLETE,
  8/8 capabilities implemented, SC-01…SC-07 validation PASS, boundaries held,
  pipeline readiness YES; DETERMINATION = CLOSE AS-T2, accepted). Closure actions
  CA-1…CA-6 executed: state marker CLOSED; validation evidence archive created
  (`.fugue/history/governance/ADR-SKILLS/AS-T2/validation/` — CAND-0107/CAND-0108
  moved from `.fugue/work/adr-candidates/`, classified validation evidence, not
  pending disposition, not eligible for promotion without separate authority
  action); candidate area reset to README-only with next candidate number 0109;
  `docs/adr/` unchanged (highest ADR-0106); ADR-GOV unchanged at OPEN · DORMANT;
  FM-M5 consumed not modified; FM-M6 remains a future concern. No successor
  tranche opened; any future ADR-SKILLS activity requires a separate authority
  act. Next authorised direction: Return to ECOS. Row moved by the closure act
  itself per R-2. Closure record:
  `.fugue/history/governance/ADR-SKILLS/AS-T2/AS-T2-CLOSE-01-closure-record.md`.

- **2026-11-04 (refresh 7 — AS-T2 tranche open).** ADR-SKILLS transitioned
  OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche AS-T2 (ADR Capability
  Suite Implementation) opened under the authorised AS-T2 Opening Commission
  (programme authority, 2026-11-04; DECOR-ADR-SKILLS.T2) — implements the ratified
  AS-T1 baseline (D1–D5 as amended): repository bootstrap, eight project-local
  skills, candidate model, validation execution. Advisory-only/authority-external
  (AC-06); ADR-GOV verified unchanged at OPEN · DORMANT during opening (T2-R2);
  FM-M5 consumed not modified (T2-R3); FM-M6 remains a future concern (T2-R4);
  ECOS not reopened (T2-R5). Row moved by the opening act itself per R-2.
  Open report: `.fugue/state/adr-skills/tranche-open-report.md`; opening records:
  `.fugue/history/governance/ADR-SKILLS/AS-T2/`.
- **2026-11-04 (refresh 6 — AS-T1-CLOSE-01).** ADR-SKILLS transitioned
  OPEN · ACTIVE-TRANCHE → **OPEN · INTER-TRANCHE**: tranche AS-T1 (ADR Capability
  Suite Design & Specification) CLOSED 2026-11-04 under AS-T1-CLOSE-01, approved
  by the Programme Authority following AS-T1-RC1 reconciliation (all seven
  deliverables complete; 21 ratification items dispositioned — ED-1…ED-6,
  RV-1…RV-3, DA-1…DA-6, DN-1…DN-6 — zero rejections; AS-T2 readiness YES;
  D4 RATIFIED AS AMENDED — Model B, project-owned candidates, mandatory
  provenance; DN-6 ECOS mapping informational only). FM-M6 (Project Scope
  Formalisation) recorded as a future concern:
  `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`. ADR-GOV
  verified unchanged at OPEN · DORMANT during closure. Row moved by the closure
  act itself per R-2. Closure record:
  `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md`.
- **2026-11-04 (refresh 5 — AS-T1 tranche open).** ADR-SKILLS transitioned
  OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche AS-T1 (ADR Capability
  Suite Design & Specification) opened under the authorised AS-T1 Opening
  Commission (programme authority, 2026-11-04; DECOR-ADR-SKILLS.T1). Design-only
  tranche — no implementation, no ADRs created, no AS-T2 opened. ADR-GOV verified
  unchanged at OPEN · DORMANT during opening (R1). Row moved by the opening act
  itself per R-2. Open report: `.fugue/state/adr-skills/tranche-open-report.md`;
  opening records: `.fugue/history/governance/ADR-SKILLS/AS-T1/`.
- **2026-11-03 (refresh 1, authority-directed).** ECOS corrected from "NOT
  OPENED" to **OPEN · INTER-TRANCHE**. The seed row had been mis-derived
  from the readiness decision record alone (R-4 applies: the state domain
  wins). Verified fresh: ECOS programme-open executed 2026-10-15
  (`.fugue/state/programme-open-report.md`); tranches ECOS-A…ECOS-D CLOSED,
  ECOS-E…I NOT OPENED (`.fugue/state/tranche-map.md`); no active-tranche
  marker at root; inter-tranche reference `.fugue/state/prior-tranche.md`
  (ECOS-D, closed 2026-10-22 under AD-ECOS-D-CLOSE-REVIEW-01). Root-level
  working state reclassified as ECOS's live programme state (see adjacent
  domains note). Correction addendum: APPLICATION-02 assessment §8.
- **2026-11-04 (refresh 4 — ADR-SKILLS programme open).** ADR-SKILLS (ADR
  Capability Suite Design and Implementation) opened as a **standalone**
  Capability Creation Programme under the authorised ADR-SKILLS-01 commission
  plus the authority's Reading-1 directive: the commission header
  `Programme: ADR-GOV` is lineage/authority provenance, not ownership; ADR-SKILLS
  is not a sub-programme or tranche of ADR-GOV. ADR-GOV remains OPEN · DORMANT
  (no PROGRAMME-RESTART-01 issued; no ADR-GOV-T5 opened); FM-M5 capability
  consumed as dependency. State domain `.fugue/state/adr-skills/`; history
  `.fugue/history/governance/ADR-SKILLS/`. Row written by the open itself per
  R-2. Programme count updated 5 → 6.
- **2026-11-03 (refresh 3 — FM-M5-PROGRAMME-CLOSE-01).** FM-M5 transitioned
  OPEN · INTER-TRANCHE → **CLOSED · RETIRED** by the Programme Closure Act
  FM-M5-PROGRAMME-CLOSE-01 (determination COMPLETE; completion authority
  Tech Lead, 2026-11-03). D-1 consistent: a completion-determined programme
  retires, it does not become dormant. Closure record:
  `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`;
  frozen operational state:
  `.fugue/history/governance/FM-M5/programme-state/`; retired working domain
  held in place at `.fugue/state/fm-m5/`. The adopted dormancy capability and
  the registry capability remain ADOPTED · APPLIED · VALIDATED BY CONSUMPTION
  and are unaffected by FM-M5's closure. Row written by the closure act
  itself per R-2.
- **2026-11-03 (refresh 2 — ADR-GOV-DORMANCY-01).** ADR-GOV transitioned
  OPEN · INTER-TRANCHE → **OPEN · DORMANT** by the dormancy authority act
  ADR-GOV-DORMANCY-01 (C1–C4 and D-1 verified with locators before the
  transition). Live marker: `.fugue/state/adr-gov/programme-dormancy.md`;
  promoted copy: `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md`.
  All ADR-GOV populations preserved unchanged by reference. Row written by
  the dormancy act itself per R-2.