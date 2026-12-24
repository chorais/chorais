# AUTHORITY REVIEW RECEIPT — ECOS-F:18 CLI/CI-1 MILESTONE ACCEPTANCE + F18-2 DRAFT RESERVED

Instrument: AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-RECEIPT-01
Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority of record: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Recorded: 2026-12-24 (recording session)

Receipt for: `AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-AND-F18-2-DRAFT-RECORDED-VERBATIM-01.md` (same directory), which records verbatim the combined Authority transmission received this session in three parts:

1. **Authority Review: ECOS-F:18 CLI/CI-1 Milestone** — Disposition: **GREEN / ACCEPT CLI/CI-1 WITH CARRIED QUALIFICATIONS / IMPLEMENTATION COMPLETE / CLI/CI-2 RESERVED** (§1..8 + Final Authority Disposition, Signed: figurativelycthulhu).
2. **ECOS-F:18 F18-2 Delegation and Trust Fabric Commission** — three instruments (AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 + F18-2 Acceptance Checklist + F18-2 Acceptance Test Matrix) recorded verbatim, **Status: DRAFT FOR AUTHORITY ISSUANCE / NOT ISSUED**.
3. The review body (§1..8), delivered after the F18-2 commission text in the transmission.

---

## 1. Entry-baseline verification

| Item | Expected | Observed | Result |
|---|---|---|---|
| Lattice HEAD | `4d149ff` (full `4d149ffa6e433111f029e23dd46e535051e1fc2c`) — cited by review §7 as the definitive implementation record | Matches | PASS |
| Lattice preservation baseline | `d50c2f8` with tag `ecos-f17-wsg-accepted-preservation-baseline` intact; 3 local commits over it; NO push | Verified unchanged | PASS |
| Lattice scratch | 27 pre-existing untracked entries | 27, unchanged | PASS |
| Chorais HEAD | `29dfa3d2` — cited by review §1.1 (CLI/CI-1 governance return) | Matches | PASS |
| Thirteen standing pauses | UNLIFTED | No pause lifted; no protected-surface change | PASS |
| Superseding conflict | None | No later Authority act materially conflicts with the recorded review or the reserved F18-2 draft | PASS |

## 2. Scratch delta receipt (chorais)

Chorais scratch at entry: **23 entries = 22 recorded + ONE new flagged untracked file**.

- **New flagged untracked (external provenance, preserved untouched, NOT staged, NOT edited, NOT deleted):** `ECOS-F/AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01/F18-CLI-ALL_DELIVERABLES.md` — a 685-line aggregate consolidating the executor's recorded CLI/CI-1 evidence corpus. This is the file the review §1 references as "the submitted F18-CLI-ALL_DELIVERABLES.md"; the review's acceptance reference resolves through it.
- Consistent with the precedent of `ECOS-F/AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01/F18-1-ALL_DELIVERABLES.md`, which remains flagged from its session and is likewise preserved untouched. **Both `*ALL_DELIVERABLES.md` aggregates remain flagged for Authority adjudication.**
- Observations recorded, never corrected (the file is not an executor artefact and is not edited): its inline HEAD note predates the implementation commit sha `4d149ff`, and its changed-path list enumerates only 5 of the 8 paths actually changed in `4d149ff`.
- The executor's committed corpus of record is unaffected (see §4).

## 3. Acceptance receipt (review Part 1 and Part 3)

- **CLI/CI-1: ACCEPTED GREEN WITH CARRIED QUALIFICATIONS.** CLI1-AC-01..18 = 18/18 PASS; implementation checklist 61/61 dispositioned; test matrix 52/52 dispositioned; TM-01..16 complete; zero new regression failures; zero protected-surface violations; repository preservation GREEN (review §1).
- **Accepted capabilities (review §2):** secure local profiles under `~/.lattice`; global `--profile` selection; separate profile metadata and credential storage; restrictive filesystem permissions; developer-specific credential isolation; expiry, rotation and revocation; fail-closed profile resolution; no implicit privileged default profile; secure `LATTICE_HOME` overrides; existing CLI compatibility; security-negative tests against real identity-store paths.
- **CI safeguards — qualified acceptance, quoted verbatim of record:** the review accepts "the distinction between implemented application-level safeguards and CI-platform controls that remain specification-bound. No CI workflow currently exists." Therefore job-specific credential provisioning, trusted-workflow secret isolation, CI network allow-lists, automated secret scanning, CI log/artefact retention controls and always-run credential cleanup "must not be represented as operational CI controls" — binding prerequisites for future CI adoption. **CI-SEC-01..12: ACCEPTED AS RECONCILED, NOT CERTIFIED AS RUNNING CI CONTROLS** (review §3).
- **Deferred obligations (review §4):** TS-15 (real authenticated CLI-to-service integration) and CLI-T02 (protected commands require valid profiles) are **DEFERRED to CLI/CI-2 / F18-3** and are never accepted as passing during CLI/CI-1.
- **Regression accepted (review §5):** 1,827 passed / 3 skipped / 1 standing failure (`TestAbsenceGoldenEstate`, attributed, unwaived, carried under its governing authority) + 1,657 subtests passed. No new regression.
- **Threat-model disposition (review §6):** TM-01..16 accepted with residual-risk classifications — R-CLI1-1 MEDIUM (automated scanning required at CI adoption); R-CLI1-2 MEDIUM→LOW (CI retention controls outstanding); R-CLI1-3 MEDIUM (supply-chain controls carried); R-CLI1-4 LOW currently, **HIGH if CI is adopted without controls**. No unresolved HIGH/CRITICAL risk affects implemented CLI/CI-1 surfaces. **R-CLI1-4 must be reassessed before CI adoption or authenticated service exposure.**
- **Recording authorisation (review §7):** "Zed shall record: CLI/CI-1: ACCEPTED / GREEN WITH CARRIED QUALIFICATIONS" with the cited references (lattice `4d149ff`; governance `29dfa3d2`; CLI1-D1..D8; acceptance checklist and test matrix; threat model and successor handover). **This recording executes that authorisation** — the review is recorded verbatim at `AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-AND-F18-2-DRAFT-RECORDED-VERBATIM-01.md`, with state-lane updates (session-log §10, active-tranche dated section, tranche-map `:18-cli-ci-1-accepted-01`, INDEX refresh 479) and a local per-path commit. Preservation directives honoured: F:17 baseline tag `d50c2f8` intact; thirteen pauses intact; protected surfaces and ADRs untouched; existing scratch preserved; local-only commit discipline; NO remote push.

## 4. Provenance mapping (aggregate vs corpus of record)

- **Executor corpus of record:** the six `ECOS-F18-CLI1-*` files recorded at `ECOS-F/AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01/` (THREAT-MODEL-TM01-16-01, IMPLEMENTATION-CHECKLIST-01, ACCEPTANCE-TEST-MATRIX-01, THREAT-MITIGATION-CROSSWALK-01, CI-SEC-SAFEGUARDS-RECONCILIATION-01, DELIVERABLES-INDEX-01), committed at chorais `29dfa3d2`.
- The untracked `F18-CLI-ALL_DELIVERABLES.md` aggregate is **not an executor artefact**; it is externally provenanced and its content is a consolidation of the recorded corpus. No contradiction between the two is identified; where they could ever diverge, the committed corpus takes precedence.

## 5. F18-2 determination (review Part 2)

- The three F18-2 instruments are recorded **verbatim, complete and unmodified** in the single combined file `AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-AND-F18-2-DRAFT-RECORDED-VERBATIM-01.md` (single-file record per the F18-1 draft precedent, `:18-f18-1-draft-01`), with the review disposition header and the review body Parts 1/3.
- **Status: DRAFT / NOT ISSUED / RESERVED.** The review states explicitly: "F18-2 is not released by this review." Recording the draft is authorised by precedent; **executing F18-2.0 is NOT authorised by this recording.**
- **Execution trigger:** a future formal issuance act. Upon such issuance: record the issued instruments verbatim, verify entry conditions, record F18-2 as RELEASED / IN EXECUTION, then execute F18-2.0..2.5 under the 20-gate / 46-CK / 48-test acceptance framework and the §16 STOP conditions.
- The commission's "Recommended next action" (issue the three instruments together) is recorded as an **Authority next action, NOT executed by Zed**.
- **No F18-2.0 work has commenced.** No lattice changes were made this session.
- Baselines for eventual issuance verification: F18-0 `0fcfc303` (ACCEPTED GREEN); F18-1 `48b055d` + `f3edf0e` (ACCEPTED GREEN); CLI/CI-1 `4d149ff` (ACCEPTED GREEN WITH CARRIED QUALIFICATIONS); governance returns `29dfa3d2` (CLI/CI-1) and `69d54804` (F18-1); plus this recording commit.

## 6. Posture

ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN · F18-1 ACCEPTED GREEN · **CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS (recorded)** · CI-SEC-01..12 accepted as reconciled, not certified as running · TS-15 and CLI-T02 DEFERRED to CLI/CI-2 / F18-3 · TestAbsenceGoldenEstate carried, unwaived · R-CLI1-4 reassessment required before CI adoption or authenticated service exposure · **F18-2 DRAFT / NOT ISSUED / RESERVED pending formal issuance** · F18-2..F18-5 NOT RELEASED · CLI/CI-2 RESERVED for F18-3 · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED.

**STOP at Authority review — no F18-2 execution performed; awaiting the F18-2 issuance act; both flagged `*ALL_DELIVERABLES.md` aggregates remain for Authority adjudication.**
