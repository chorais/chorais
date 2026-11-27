# ECOS-F:8:7 Execution Record

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This execution record
> documents the consumption and production of the ECOS-F:8:7 integration
> bridge. The work unit implements no code, creates no discovery,
> execution, Engram or replay runtime or capability, persists no trust
> state, propagates no trust outcome, amends no doctrine, and alters no
> ADR-0152 or ADR-0157 semantics (commission §6). No existing file was
> modified; session-log.md, INDEX and the tranche map were not touched.

---

## 1. Commission consumed

`ECOS-F-8-7-commission-authority-act.md` consumed in full (§1 Purpose
L12–48; §2 Objective L49–73; §3 Consumed Inputs L75–99; §4 Commission
Questions Q1–Q5 L100–134; §5 Required Deliverables D-1..D-7 L136–204;
§6 Explicit Restrictions L205–220; §7 Formal Acceptance Criteria — common
C-1..C-7 L221–256, seam/trust/integration AC-8-7-1..AC-8-7-11 L258–303,
gate PASS 11/11 L305–312; §8 Dependency Mapping Requirements DP-5-1..5 and
DP-6-1..5 L314–368; §9 Success Conditions S-1..S-8 L370–404; §10 Successor
Direction L406–420).

Governing authority acts consumed: AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01
(AD-2..AD-10, B-1..B-5, AN-2 bar); AUTHORITY-ECOS-REGISTER-BASELINE-
ALIGNMENT-01 (Revision 14 governing baseline; RC-1 CLOSED);
AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 (AD-6 governing-baseline
rule; RF-8 zero-code-files posture — honoured: all deliverables are
documentation-only).

## 2. Inputs consumed

| Input | Status | Location |
|---|---|---|
| :8:2 discovery deliverables D-1..D-5 (P-1..P-6, CS-1..CS-10, CCC-8-2, S-1..S-7, V-1..V-11) | Consumed unchanged (accepted; AD-6 governing baseline) | this directory, `ECOS-F-8-2-*` |
| :8:3 admission deliverables D-1..D-5 (five-stage pipeline, V-1..V-9, CR-9 Δ1..Δ8, F-1..F-12) | Consumed unchanged (accepted) | this directory, `ECOS-F-8-3-*` |
| :8:4 provenance deliverables D-1..D-6 (PR-1..PR-6, CR-5, FF-9 model, separation review incl. §7 closest-approach) | Consumed unchanged (accepted) | this directory, `ECOS-F-8-4-*` |
| :8:1 foundation: D-2 (typed reference model), D-5 (seam resolution specification), D-6 (INV-8-1..INV-8-29), D-7 (M6-1..M6-10 matrix; E-4 resolution half = :8:7), D-8 (realisation recommendation; RC-1..RC-6), execution record | Consumed unchanged | this directory, `ECOS-F-8-1-*` |
| :8:0 D-5 (admission-discovery-trust-consumption review), D-8 (Understanding Artefact specification proposal) | Consumed | this directory, `ECOS-F-8-0-*` |
| ECOS-CON-TRUST-01 | Consumed | `../POST-7-RESTART/ECOS-CON-TRUST-01.md` |
| ADR-0152 (Registry Seam doctrine; D-H locator failure model L510–555) | Consumed, normative, unaltered | `docs/adr/ADR-0152-registry-addressability-model.md` |
| ADR-0157 (D-1..D-11; Layer-A/Layer-B; trust at use) | Consumed, normative, unaltered | `docs/adr/ADR-0157-registry-trust-and-provenance-model.md` |
| D-REAL-LAT-13 (seam design; SD-1..SD-7; §5 RLQ-13) | Consumed, certified | `../REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01.md` (PL-5 ACCEPTED) |
| Lattice estate: `seam.go`, `register.yaml` | Consumed read-only (Revision 14; registry_seam block L386–478) | `/Users/calum.shaw-mackay/dev/lattice/...` |
| session-log.md (§1–§19) | Read-only; not modified | this directory |

## 3. Deliverables produced

| Deliverable | Content | Commission coverage |
|---|---|---|
| `ECOS-F-8-7-d1-seam-consumption-specification.md` | Resolution path (three seam modes), failure classes (FF-4-only; E-classified grammar refusals; FF-3 structurally unreachable), ambiguity handling (structural elimination + addressability FF-4 fail-closed), no-persisted-locator, exactness guarantees; Revision-14 consumption | Q1; D-1; AC-8-7-1..4; C-2 |
| `ECOS-F-8-7-d2-trust-consumption-specification.md` | Layer-B-only posture; four-phase stateless evaluation lifecycle (pre-use → resolution → at-use → post-use discard); evaluation timing constraints; Layer-B obligations LB-1..LB-6; prohibition verification; FF-10 refusal posture; resolution→trust composition | Q2; D-2; AC-8-7-5..8 |
| `ECOS-F-8-7-d3-trust-provenance-separation-review.md` | Non-blending principle at the integration point; per-element separation across PR-1..PR-6; closest-approach analysis CA-1..CA-6 (format per :8:4 D-5 §7); Layer-A absence under integration; propagation-path elimination | Q3; D-3; AC-8-7-6/7; C-4; S-3 |
| `ECOS-F-8-7-d4-integrated-failure-model.md` | Composition law (ownership + addressability precedence, exactly-once); five-layer integrated failure table; no new classes; six cross-layer worked examples W-1..W-6; fail-closed guarantees intact; Consumption Wave invalidation check | Q4; D-4; AC-8-7-9/11; C-5 |
| `ECOS-F-8-7-d5-integration-evidence-package.md` | Evidence-type declaration (specification vs demonstration grade); candidate→understanding, admission→provenance, resolution→trust paths; evidence-to-criteria mapping; M6 evidence-mapping confirmation | §5 D-5; AC-8-7-9..11; C-1..C-5 |
| `ECOS-F-8-7-d6-successor-dependency-matrix.md` | DP-5-1..DP-5-5 (replay inputs, provenance carriage, replay×trust-at-use, replay failure obligations, M6-10 evidence) and DP-6-1..DP-6-5 (boundary conditions, trust/provenance boundary conditions, registry-reference requirements, B-1..B-5 evidence map); inherited restrictions | §8; S-5/S-6 |
| `ECOS-F-8-7-d7-authority-recommendation-package.md` | Integration findings F-7-1..F-7-7; unresolved-concerns register (none new; RC-1 CLOSED; RC-2..RC-6 routed); readiness recommendation; successor commissioning recommendation; authority disposition requested | §5 D-7; S-8 |

## 4. Evidence verification method

- **Verbatim citation verification.** Every load-bearing claim cites a
  consumed source with file and section/line locator. Citations were
  verified against the sources during execution: `seam.go` (L54–57, L73–
  113, L139–163, L178–193), `register.yaml` (L29; registry_seam block
  L386–478), ADR-0152 D-H (L505–555), ADR-0157 (D-2 L245–265; D-3
  L266–285; D-5 L319–353; D-6 L367–393; D-8 L425–452; D-11 L515–538),
  commission (L1–420), :8:1 D-6 invariant groups I-D/I-E/I-F, :8:1 D-7
  milestone rows, and the :8:4/:8:2/:8:3 deliverables by section.
- **No-file-modification check.** Only the eight permitted files were
  created; no existing file was opened for write.
- **Doctrinal non-alteration check.** All D-1..D-7 positions are consumed
  by citation; no deliverable restates doctrine in altered form.
- **Grade discipline.** Every evidence item is labelled specification- or
  demonstration-grade; behavioural claims are recorded as :8:5/:8:6/:8:8/
  :8:V-01 obligations only (D-5 §2; D-6 §2–§3).

## 5. Routed concerns

| Concern | Status | Note |
|---|---|---|
| RC-1 register revision baseline | **CLOSED** (AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01) | Revision 14 consumed as governing baseline throughout (D-1 §3) |
| RC-2..RC-6 | **Remain routed; not proceeded against** | Commission §6 and :8:1 D-8 register honoured; carried into successor restrictions (D-6 §4) |
| RC-3 serialisation format | Remains routed | All deliverables semantic-only (ADR-0157 D-11) |
| New CR-3 routed concerns | **None raised** | No thread entered AC-08-2/ADR-C11 territory (discovery-materialisation, visibility-scope, retrieval-ranking, discoverability policy); nearest-approach threads in D-3 §5 were resolved by consumed law without entering restricted scope (C-6) |

## 6. Restriction conformance

| Restriction (commission §6) | Conformance |
|---|---|
| No Registry Seam doctrine alteration | Consumed by citation only (D-1 §2) |
| No ADR-0157 alteration | Consumed by citation only (D-2 §2; D-3 §2) |
| No trust semantics alteration | Layer B consumed as adopted (D-2 §2, §4) |
| No provenance semantics alteration | PR-1..PR-6/CR-5 consumed unchanged (D-3 §2, §4) |
| No replay-obligation alteration | INV-8-21..8-25 consumed unchanged; replay obligations mapped, not modified (D-6 §2) |
| No Engram Boundary rule alteration | Boundary conditions mapped, not modified (D-6 §3) |
| No trust-state persistence | Stateless lifecycle specified; zero storage verified (D-2 §4, §6; D-3 §7) |
| No trust-outcome propagation | No propagation path exists (D-3 §7) |
| No discovery runtime / execution runtime | None created; discovery consumed candidate-set-only |
| No Engram capability / replay capability | None created; :8:5/:8:6 evidence recorded as obligations only |

## 7. Acceptance self-assessment

### 7.1 Formal acceptance criteria (target PASS 11/11 — achieved 11/11)

| Criterion | Statement (commission §7) | Disposition | Evidence |
|---|---|---|---|
| AC-8-7-1 | Resolution occurs exclusively through the Registry Seam | **PASS** | D-1 §4, §9; D-5 §5 steps 3.1–3.2; `seam.go` L161–163; `register.yaml` L386–478 |
| AC-8-7-2 | No persisted locator exists | **PASS** | D-1 §7; INV-8-19/8-20; `seam.go` L139–143 |
| AC-8-7-3 | Ambiguity cannot resolve successfully | **PASS** | D-1 §6; `seam.go` L88–91; ADR-0152 D-H L531–534 |
| AC-8-7-4 | FF-4 behaviour demonstrated | **PASS** (specification grade; behavioural demonstration recorded as :8:5 obligation, DP-5-4) | D-1 §5; `seam.go` L108–113; `register.yaml` L441–451; D-6 DP-5-4-b/c |
| AC-8-7-5 | Layer-B evaluation occurs exclusively at use | **PASS** | D-2 §4, §4.1, §6; INV-8-27; ADR-0157 D-3 L266–285 |
| AC-8-7-6 | No trust value travels with the artefact | **PASS** | D-2 §6; D-3 §3, §7; INV-8-28; ADR-0157 D-5 L339–343 |
| AC-8-7-7 | No trust value enters provenance | **PASS** | D-3 §4, §5 CA-5; CR-5; ADR-0157 D-5 |
| AC-8-7-8 | No trust value survives evaluation | **PASS** | D-2 §4 (post-use discard); INV-8-26 |
| AC-8-7-9 | Discovery, Admission, Provenance, Resolution and Trust compose without contradiction | **PASS** | D-4 §2–§4 (precedence laws, exactly-once, worked examples) |
| AC-8-7-10 | The integrated model supports M6-4, M6-5, M6-6 and M6-8 simultaneously | **PASS** | D-5 §7; :8:1 D-7 §1 (M6 rows; :8:7 = evidence work unit for M6-7/M6-8) |
| AC-8-7-11 | No accepted Consumption Wave result is invalidated | **PASS** | D-4 §6; D-5 §3–§5 consume :8:2/:8:3/:8:4 unchanged |

**Gate: PASS 11/11.**

### 7.2 Common criteria

| Criterion | Statement | Disposition | Evidence |
|---|---|---|---|
| C-1 | All accepted outputs of :8:2/:8:3/:8:4 remain valid and unmodified | **PASS** | All deliverables consume by reference; no amendment; D-4 §6 |
| C-2 | Revision 14 is consumed correctly | **PASS** | D-1 §3; `seam.go` L54–57, L190–193; `register.yaml` L29, L386–478 |
| C-3 | No trust state persists | **PASS** | D-2 §4, §6; D-3 §7; INV-8-26 |
| C-4 | No trust propagation path exists | **PASS** | D-3 §7 termination table; INV-8-28 |
| C-5 | All fail-closed guarantees remain demonstrably intact | **PASS** (specification grade; behavioural half recorded as :8:5/:8:6/:8:8 obligation) | D-4 §5; D-6 DP-5-4, DP-6-5 |
| C-6 | No new CR-3 concern is ignored | **PASS** | Execution record §5 — no new concern raised; none ignored |
| C-7 | No prohibited scope entered | **PASS** | Execution record §6 restriction table; no thread entered AC-08-2/ADR-C11 territory |

## 8. Success conditions (S-1..S-8)

| Condition (commission §9) | Disposition | Evidence |
|---|---|---|
| S-1 Registry Seam consumption is fully characterised | **PASS** | D-1 (path, failures, ambiguity, exactness, pinning) |
| S-2 Trust consumption is fully characterised | **PASS** | D-2 (lifecycle, timing, obligations, prohibitions, refusal posture) |
| S-3 Trust/provenance separation remains intact | **PASS** | D-3 (consumed asymmetry; closest-approach resolved) |
| S-4 Integrated fail-closed behaviour is demonstrated | **PASS** (specification grade; behavioural half = :8:5/:8:6/:8:8 obligation) | D-4 §3–§5 |
| S-5 Dependency mapping for :8:5 is complete | **PASS** | D-6 §2 (DP-5-1..DP-5-5) |
| S-6 Dependency mapping for :8:6 is complete | **PASS** | D-6 §3 (DP-6-1..DP-6-5) |
| S-7 Integration evidence exists | **PASS** | D-5 (three paths; evidence-to-criteria mapping) |
| S-8 Successor commissioning can proceed without architectural ambiguity | **PASS** | D-6 (complete mappings); D-7 §5 (successor content recommendation) |

## 9. Explicit non-objectives honoured and unverified items

**Explicit non-claims (no over-claim).** No executed resolution, evaluation,
replay or boundary event is claimed. No byte-identity, FF-4/FF-9/FF-10
observation, or trust verdict is claimed. All behavioural evidence is
recorded as obligations: **:8:5** (DP-5-5-a..e; AC-8-7-4 demonstration
half), **:8:6** (DP-6-5 B-1..B-5), **:8:8** (M6-1/M6-7 assembly
complement), **:8:V-01** (validation).

**Items not verified in this execution** (recorded for transparency):
- The :8:5/:8:6 commissions do not yet exist; their consumption of the
  D-6 mappings is a future act, not a verified one (D-7 §5–§6).
- Lattice estate files were consumed read-only; no execution of
  `seam.go` was performed (by design — no runtime creation permitted).
- session-log.md §16–§19 were consumed at header level during execution;
  their narrative detail was not re-read line-by-line in this session
  beyond the tranche context established by §1–§15. No dependency of
  D-1..D-7 rests on that unread detail.

## 10. Expected successor direction

Per commission §10 (L406–420): the closure-critical sequence — **ECOS-F:8:5
Deterministic Replay** and **ECOS-F:8:6 Engram Boundaries** — should be
commissioned consuming the D-6 dependency mappings as mandatory inputs,
under the inherited restrictions (D-6 §4). D-7 records the advisory
recommendation; authority disposition is requested there (A-1..A-3) and
remains external to this work unit.

*End of ECOS-F:8:7 Execution Record.*
