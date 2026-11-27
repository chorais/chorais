# ECOS-F:8:5 — Execution Record

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> execution record documents the consumption and production of the
> ECOS-F:8:5 replay specification work unit. The work unit implements no
> code, creates no runtime replay machinery, no Engram construction, no
> discovery grammar/runtime, no RE-EVALUATE machinery and no Engram
> Boundary evidence; persists no trust verdict; introduces no trust
> state and no trust propagation; amends no doctrine, no ADR, no D-CON
> register, no replay obligation, and no B-1..B-5 rule (commission
> §3/§7/§10). Only the ten permitted files were created; session-log.md,
> INDEX.md anywhere, and the tranche map were not touched; the lattice
> estate was consumed read-only and is clean at certified commit
> **68f3ae6**.

---

## 1. Commission consumed

`ECOS-F-8-5-commission-authority-act.md` consumed in full (§1 Purpose
L12–38; §2 Authority Basis L40–59; §3 Objective L61–81; §4 Governing
Principle RP-1..RP-6 L82–114; §5 Commission Questions Q1..Q7 L116–196;
§6 Required Deliverables D-1..D-9 L198–252; §7 Explicit Restrictions
L253–268; §8 Formal Acceptance Criteria — common C-1..C-6 L270–293,
replay AC-8-5-1..AC-8-5-10 L295–334, gate PASS 10/10 L336–343; §9
Success Conditions S-1..S-10 L345–384; §10 Relationship to ECOS-F:8:6
L386–403; §11 Successor Direction L405–419; Determination L421–437).

Governing authority acts consumed: AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01
(AD-5: R-1..R-6 ratified; B-1..B-5; AN-2 bar); AUTHORITY-ECOS-F-8-7-
REVIEW-01 (AD-7: DP-5-1..DP-5-5 **adopted as governing** — consumed
without reinterpretation); AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01
(zero-code-files posture honoured: all deliverables documentation-only).

## 2. Inputs consumed

| Input | Status | Location |
|---|---|---|
| :8:7 D-6 successor dependency matrix (DP-5-1..DP-5-5; DP-6 mappings) | Consumed unchanged, **binding** | this directory, `ECOS-F-8-7-d6-successor-dependency-matrix.md` |
| :8:0 D-7 deterministic replay review (R-1..R-6, evidence model, AP-6 caveat) | Consumed unchanged (ratified, AD-5) | this directory, `ECOS-F-8-0-d7-deterministic-replay-review.md` |
| :8:0 D-8 Understanding Artefact specification proposal | Consumed unchanged (approved) | this directory, `ECOS-F-8-0-d8-…` |
| :8:1 D-3 provenance carriage specification (PR-1..PR-6, CR-5, FF-9) | Consumed unchanged (accepted) | this directory, `ECOS-F-8-1-d3-…` |
| :8:1 D-6 invariant catalogue (INV-8-1..INV-8-29; I-E replay group) | Consumed unchanged (accepted) | this directory, `ECOS-F-8-1-d6-…` |
| :8:1 D-7 certification mapping matrix (M6-1..M6-10; CP4 floor; E-1..E-5) | Consumed unchanged (accepted) | this directory, `ECOS-F-8-1-d7-…` |
| :8:7 D-1 seam consumption specification; D-2 trust consumption specification; D-4 integrated failure model; D-5 integration evidence package; execution record | Consumed unchanged (accepted integration estate; style/rigour precedent) | this directory, `ECOS-F-8-7-*` |
| Lattice estate: `register.yaml` (Register Revision 14, L29; registry_seam L386–478), `seam.go` | Consumed read-only; citations verified line-by-line this session at certified commit 68f3ae6 | `/Users/calum.shaw-mackay/dev/lattice/contracts/register.yaml`; `/Users/calum.shaw-mackay/dev/lattice/internal/registryseam/seam.go` |
| CP4-C1..CP4-C8 floor definitions | Consumed as ratified (charter approval; definitions read from `ECOS-F-7-charter-evaluation-d2-cp4-evaluation.md` L26–41) | `../ECOS-F-7-charter-evaluation-d2-cp4-evaluation.md` |
| session-log.md | Read-only; not modified | this directory |

## 3. Deliverables produced

| Deliverable | Content | Commission coverage |
|---|---|---|
| `ECOS-F-8-5-d1-deterministic-replay-specification.md` | Master replay specification: definition, RP-1..RP-6 realisation, must-replay/may-vary/must-remain-invariant determination, pinned input set, four-phase replay lifecycle, non-objectives | §3 objective; D-1; all AC in concert |
| `ECOS-F-8-5-d2-replay-identity-equivalence-model.md` | Fourfold replay identity (artefact, provenance, reference, certification); byte-identity surface (verdicts excluded); semantic identity; acceptable/unacceptable variance; digest-based comparison semantics | Q1; Q2; D-2; AC-8-5-1/2; AC-8-5-8 half |
| `ECOS-F-8-5-d3-replay-seam-interaction-review.md` | DP-5-1 consumed: re-resolution never restatement; Revision-14 pinning (construction refusal); no persisted locator/cache; FF-4-only at replay use points; refusal-vs-mismatch distinction; four worked scenarios | Q3; D-3; AC-8-5-3; C-2; C-4 |
| `ECOS-F-8-5-d4-replay-provenance-interaction-review.md` | DP-5-2 consumed: replay inputs = pinned carriage set; byte-identity covers artefact + provenance carriage; CR-5 preservation (five mechanisms M-1..M-5); FF-9 on unanswerable elements; carried≠trusted at replay | Q4; D-4; AC-8-5-4 |
| `ECOS-F-8-5-d5-replay-trust-interaction-review.md` | DP-5-3 consumed: governing sentence unpacked; replay obligations RT-1..RT-5; evaluation obligations RE-1..RE-7; certification obligations RC-1..RC-5; divergence = process divergence, never verdict comparison; no governance effect/no trust state | Q5; D-5; AC-8-5-5/6; C-3 |
| `ECOS-F-8-5-d6-replay-failure-catalogue.md` | DP-5-4 consumed: five typed fail-closed classes FM-1 replay refusal, FM-2 replay mismatch (fails closed), FM-3 replay incompleteness, FM-4 trust-evaluation divergence, FM-5 provenance incompleteness; precedence/exactly-once at replay; failure-path evidence obligations; no new failure class | Q6; D-6; AC-8-5-7/8; C-5 |
| `ECOS-F-8-5-d7-m6-10-evidence-model.md` | DP-5-5 consumed: evidence elements E-1..E-5 (jointly sufficient for the replay half); production requirements (AP-6 re-realisation, R-5 evidence identity, admission, corpus sufficiency, zero trust content, CR-9); M6-10 completion model; :8:6 interface via DP-6 (B-1..B-5 untouched) | Q7; D-7; AC-8-5-9 |
| `ECOS-F-8-5-d8-certification-mapping-package.md` | Mapping to M6-10 + M6-2/7/8/9 continuity, CP4-C1..CP4-C8 floor (no claim disturbed), Understanding Capability Extension E-5 replay half; no new family, no CP-5; findings F-1..F-5 | D-8; AC-8-5-10; S-9/S-10 |
| `ECOS-F-8-5-d9-authority-recommendation-package.md` | Findings F-8-5-1..F-8-5-8; unresolved concerns (none new; RC register honoured; carriage-shape ambiguity pre-routed to D-CON-1 CR-3); certification posture with explicit non-claim; readiness recommendations R-1..R-5 for :8:8/:8:V-01; authority dispositions A-1..A-3 | D-9; S-10 |
| `ECOS-F-8-5-execution-record.md` | This record | — |

## 4. Evidence verification method

- **Verbatim citation verification.** Load-bearing machinery citations
  were verified against the lattice sources during execution at
  certified commit 68f3ae6 (`git log`/`git status` clean): `seam.go`
  (L54–57 RegisterRevision=14; L73–84 mode partition; L89–91 no
  ambiguity kind; L93–105 failure kinds; L108–113 FF-4-only/FF-3
  unreachable; L139–143 conditions-never-records; L144–159 Outcome
  fields; L161–163 immutability; L190–193 revision construction
  refusal) and `register.yaml` (L29 revision: 14; L386–478
  registry_seam; L404–411 outputs; L412–419 RG-1; L420–425 designation
  rule; L426–440 modes; L441–451 failure classes; L452–478 bounds).
  ADR-0152/ADR-0157 positions are cited by section as consumed via the
  accepted :8:7 deliverables' verified locators.
- **No-file-modification check.** Only the ten permitted files were
  created; no existing file was opened for write; no code file touched
  anywhere (zero code files).
- **Doctrinal non-alteration check.** All positions in D-1..D-9 are
  consumed by citation; no deliverable restates doctrine in altered
  form; R-1..R-6, B-1..B-5, INV-8-1..8-29, PR-1..PR-6/CR-5, seam
  doctrine and the ADRs are referenced, never amended.
- **Grade discipline.** All replay evidence is specification-grade;
  behavioural demonstration is recorded as :8:5(demonstration)/:8:6/
  :8:8/:8:V-01 obligations only (D-7 §5; D-6 §6; D-9 §4).

## 5. Routed concerns

| Concern | Status | Note |
|---|---|---|
| RC-1 register revision baseline | **CLOSED** (AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01) | Revision 14 consumed as governing baseline throughout (D-3 §4) |
| RC-2..RC-6 | **Remain routed; not proceeded against** | Commission §7 and :8:1 D-8 register honoured |
| RC-3 serialisation format | Remains routed | All deliverables semantic-only; equivalence defined over canonical digests and identity semantics (ADR-0157 D-11) |
| Replay-input carriage-shape ambiguity (e.g. context carriage shape) | **Pre-routed to D-CON-1 CR-3** — not resolved locally | Per the adopted :8:0 D-7 §5 recommendation; arises only at demonstration time, not resolved or assumed away here |
| New CR-3 routed concerns | **None raised** | No thread entered AC-08-2/ADR-C11 territory (C-6) |

## 6. Restriction conformance (commission §7)

| Restriction | Conformance |
|---|---|
| No alteration of B-1..B-5 | Consumed via DP-6 mappings only; interface documented, never redefined (D-7 §6) |
| No alteration of trust doctrine | Layer-B lifecycle consumed as adopted (D-5 §2, §5) |
| No alteration of provenance doctrine | PR-1..PR-6/CR-5 consumed unchanged (D-4 §2, §5) |
| No alteration of Registry Seam doctrine | Consumed by citation only (D-3 §2) |
| No alteration of replay obligations | R-1..R-6 and INV-8-21..8-25 consumed as ratified; realised, not modified (D-1 §2) |
| No trust-verdict persistence | Verdicts structurally excluded from the determinism surface; never recorded anywhere (D-2 §4; D-5 §4 RT-3) |
| No trust state introduced | Zero trust state across replay specified; divergence typed fail-closed (D-5 §5 RE-1..RE-7; D-6 FM-4) |
| No trust propagation introduced | No propagation path exists at replay (INV-8-28; D-5 §7) |
| No runtime replay infrastructure | Specification only; no machinery, no code, no implementation (D-1 §7) |
| No implementation machinery | Zero code files touched; lattice read-only |
| No ADR amendment | ADR-0152/ADR-0157 cited as consumed |
| No D-CON amendment | Concerns routed to D-CON-1 CR-3, register untouched (§5) |

## 7. Acceptance self-assessment

### 7.1 Formal acceptance criteria (target PASS 10/10 — achieved 10/10)

| Criterion | Statement (commission §8) | Disposition | Evidence |
|---|---|---|---|
| AC-8-5-1 | Replay identity model formally defined | **PASS** | D-2 §3 (four identities, consumed-not-invented) |
| AC-8-5-2 | Replay equivalence model formally defined | **PASS** | D-2 §4–§8 (byte surface, semantic identity, variance, comparison semantics) |
| AC-8-5-3 | Replay uses Registry Seam requirements unchanged | **PASS** | D-3 §3–§7; DP-5-1 consumed verbatim; `seam.go`/`register.yaml` citations |
| AC-8-5-4 | Replay preserves provenance monotonicity | **PASS** | D-4 §5 (M-1..M-5); CR-5; DP-5-2-d |
| AC-8-5-5 | Replay re-evaluates Layer-B trust | **PASS** | D-5 §4–§5; RP-5; DP-5-3 |
| AC-8-5-6 | Replay never reuses trust verdicts | **PASS** | D-5 §3–§4 RT-2; RP-6; INV-8-27; structural + procedural enforcement |
| AC-8-5-7 | Replay failure classes are typed | **PASS** | D-6 §3 (FM-1..FM-5, each typed with classification and trace) |
| AC-8-5-8 | Replay mismatch fails closed | **PASS** | D-6 §3 FM-2, §4 F-3, §5; AC named as the governing criterion |
| AC-8-5-9 | M6-10 evidence model is complete | **PASS** | D-7 §3–§6 (E-1..E-5 = DP-5-5-a..e; completion model; :8:6 interface) |
| AC-8-5-10 | No accepted ECOS-F:8 baseline is weakened | **PASS** | D-8 §4 floor table; all accepted outputs consumed by reference; D-1 §2 |

**Gate: PASS 10/10.**

### 7.2 Common criteria

| Criterion | Statement | Disposition | Evidence |
|---|---|---|---|
| C-1 | All accepted F:8 outputs remain valid | **PASS** | Consumed by reference throughout; D-8 §4; no amendment anywhere |
| C-2 | DP-5-1..DP-5-5 consumed without reinterpretation | **PASS** | Each DP cited and applied verbatim (D-3 §2–§4; D-4 §2–§3; D-5 §2–§6; D-6 §2–§4; D-7 §2–§3) |
| C-3 | No trust state survives replay | **PASS** | D-5 §4 RT-3, §7; INV-8-26/8-28; D-6 FM-4 |
| C-4 | Revision 14 baseline preserved | **PASS** | D-3 §4; `seam.go` L54–57, L190–193; `register.yaml` L29, L461–464 |
| C-5 | Fail-closed replay posture maintained | **PASS** (specification grade; behavioural half = :8:8/:8:V-01 obligation) | D-6 §3, §5 |
| C-6 | No prohibited scope entered | **PASS** | §6 restriction table; AN-2 bar honoured (§5) |

## 8. Success conditions (S-1..S-10)

| Condition (commission §9) | Disposition | Evidence |
|---|---|---|
| S-1 Deterministic replay formally characterised | **PASS** | D-1 §3–§7 |
| S-2 Replay identity established | **PASS** | D-2 §3 |
| S-3 Replay equivalence established | **PASS** | D-2 §4–§8 |
| S-4 Replay–Seam interactions established | **PASS** | D-3 (DP-5-1 consumed; re-resolution, pinning, failures) |
| S-5 Replay–Provenance interactions established | **PASS** | D-4 (DP-5-2 consumed; CR-5 preservation demonstrated) |
| S-6 Replay–Trust interactions established | **PASS** | D-5 (DP-5-3 consumed; three obligation sets) |
| S-7 Replay failure model established | **PASS** | D-6 (five typed fail-closed classes under consumed precedence) |
| S-8 M6-10 evidence model established | **PASS** | D-7 (E-1..E-5; production requirements; completion model) |
| S-9 Certification mapping complete | **PASS** | D-8 (M6-10, CP4 floor, extension) |
| S-10 Successor certification assembly can consume outputs without ambiguity | **PASS** | D-8 §5 E-5; D-9 §5 (readiness, unambiguous input set for :8:8) |

## 9. Explicit non-claims and unverified items

**Behavioural replay certification finality remains with ECOS-F:8:8
(Certification Evidence Assembly), ECOS-F:8:V-01 (Independent
Validation), and authority acceptance.** This work unit claims no
executed replay run, no observed byte-identity, no observed FF-4/FF-9/
FF-10 condition, no observed trust verdict, and no behavioural replay
certification. All behavioural evidence is recorded as obligations
(D-6 §6; D-7 §3–§5; D-9 §4).

**Items not verified in this execution** (recorded for transparency):
- No replay demonstration was executed (by design — no runtime creation
  permitted, commission §3/§7).
- Lattice estate files were consumed read-only at certified commit
  68f3ae6 (`git status` clean; HEAD → main at 68f3ae6); `seam.go` was
  never executed.
- The :8:6 commission's outputs do not yet exist; the DP-6 interface is
  a consumption obligation on :8:6, not a verified exchange (D-7 §6).
- ADR-0152/ADR-0157 line-level locators were consumed via the accepted
  :8:7 deliverables rather than re-read from the ADR files; all such
  positions are doctrine-stable and cited by section.

**Lattice state:** `/Users/calum.shaw-mackay/dev/lattice` clean at
certified commit **68f3ae6** ("Preserve accepted REGISTRY-ARCHITECTURE
realisation state (Lattice, PL-1..PL-5)") at execution time — zero code
files touched; certified input estate untouched.

*End of ECOS-F:8:5 execution record.*
