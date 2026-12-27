# ECOS-F-CLOSE-D8 — Pauses, Exclusions and Protected-Surface Ledger

| Field | Value |
|---|---|
| Deliverable | ECOS-F-CLOSE-D8 (Instrument 2 §8 — Pauses, exclusions and protected-surface ledger) |
| Programme | ECOS-F (Ecosystem Expansion / Knowledge Runtime Realisation), tranches ECOS-F:1 … ECOS-F:18 — CLOSED 2026-12-24 |
| Authority instrument | AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01 (ISSUED / OPERATIVE, EVIDENCE-ONLY); recorded verbatim at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-PROGRAMME-CLOSURE-PACKAGE-01/AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01-RECORDED-VERBATIM-01.md` |
| Status | **EVIDENCE-ONLY** — closure-time ledger; no pause lifted; no AB-3 waiver; nothing staged, committed, modified or deleted; scratch untouched |
| Extraction basis | `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-ECOS-F.md` §3.2 (primary for the pause estate), §3.9, §3.11; `D-EXTRACT-FUTURE-REGISTERS.md` §5; `D-EXTRACT-PRE-F-TRANCHES.md`; `D-EXTRACT-ECOS-E.md`; plus read-only live verification (paths and observations cited per section, performed 2026-12-27) |

---

## 1. Thirteen standing pauses — UNLIFTED at closure

The F12 canonical list (`ECOS-F-12-8-d3-deferred-concern-disposition.md`, the ECOS-F:12 terminal deferred-concern disposition) is treated as **authoritative** for the pause estate. Verified live read-only: the canonical file exists at

`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-8-d3-deferred-concern-disposition.md`

**Honest path note:** the brief cited the file at the ECOS-F/ top level; live verification found it **only** inside `Tranche-12-Topology-and-Knowledge-System-Architecture/` (the location also cited by D-EXTRACT-ECOS-F §3.2). The verified subdirectory path is cited here; no file was moved or created.

### 1.1 The thirteen pauses (from D-EXTRACT-ECOS-F §3.2; all UNLIFTED through F:1–F:18 and UNLIFTED at closure)

| # | ID | Pause | Disposition at closure | Carried in |
|---|---|---|---|---|
| 1 | PAUSE-01 | ADR-RX-01 IN FORCE | **UNLIFTED** | canonical list; `state/active-tranche.md`; dormancy; restart |
| 2 | PAUSE-02 | Cluster execution / activation / unfencing authority ungranted | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 3 | PAUSE-03 | XM8 freeze discipline (re-frozen 2026-11-25, digest `c9561e0689…` superseding `72586f2b…`; re-freeze executed as governance event, FCQR XM8-REFREEZE-EXECUTION-01) | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 4 | PAUSE-04 | HITL-3 five-fixture parse/IR regression sentinel | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 5 | PAUSE-05 | O-R10 consensus-before-arbitration | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 6 | PAUSE-06 | Certified-surface authority requirement for ECOS provider-path/transport work (AD-ECOS-D-5-CS-01) | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 7 | PAUSE-07 | Deterministic-path byte-identity expectation | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 8 | PAUSE-08 | Federated six-peer-root shape (ECOS platform side) | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 9 | PAUSE-09 | Protected-area rules | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 10 | PAUSE-10 | SD-1 PostgreSQL | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 11 | PAUSE-11 | TA-01 D-7 sharding | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 12 | PAUSE-12 | ADR-0137 snapshot | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |
| 13 | PAUSE-13 | IA-01 concurrency | **UNLIFTED** | canonical list; active-tranche; dormancy; restart |

All thirteen carry classification CARRIED-ALLOCATED, destination successor governance. **No pause is lifted by closure.**

### 1.2 Duplicate inventories — closed ONCE via the canonical list

The thirteen standing pauses appear in multiple corpora. Per D-EXTRACT-ECOS-F §4.2 item 17, the duplicates are:

| Inventory | Location | Treatment at closure |
|---|---|---|
| **F12 canonical list** (authoritative) | `ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-8-d3-deferred-concern-disposition.md` (verified) | The single disposition of record — counted once |
| Tranche-A activation | `state/active-tranche.md` (created at ECOS-F:1 activation; also carries the separate TA-R3 ten-area pauses ×10, "binding until the assertion persistence path is proven" — a distinct recorded set carried unlifted, per §3.2) | **DUPLICATE / LINKED** — closed once via the canonical list |
| Dormancy record | `PROGRAMME-DORMANCY-ECOS-01.md` — verified live L55–56: "standing pauses preserved (including ADR-RX-01 and the thirteen ECOS-F standing pauses)" | **DUPLICATE / LINKED** — closed once via the canonical list |
| Restart record | `PROGRAMME-RESTART-ECOS-01.md` — verified live L92: "thirteen ECOS-F standing pauses UNLIFTED"; L105 "UNLIFTED. P-CON-01..P-CON-07, ADR-RX-01, O-R10, DP-7 claim" | **DUPLICATE / LINKED** — closed once via the canonical list |

Related carried condition-sets, recorded once each and not conflated with the thirteen: P-CON-01..P-CON-07 (binding programme conditions from dormancy/restart, CARRIED-ALLOCATED) and the TA-R3 ten-area pauses (distinct set; closure lifts not recorded per-pause in read records). Note (extract §4.2 item 1): the dormancy record's topology text conflicts with the ratified realignment and is preserved verbatim under the P-3 no-rewrite rule — the realignment governs; the conflict is acknowledged here so the dormancy text is not consumed as current topology.

---

## 2. AB-3 — CARRIED / NOT WAIVED

| Field | Recording |
|---|---|
| Status at closure | **CARRIED / NOT WAIVED** (refresh 495: "AB-3 CARRIED / NOT WAIVED"). Sole standing regression failure: `TestAbsenceGoldenEstate`, AB-3 exclusion-plane condition, byte-identical cause of record across every accepted baseline from F18-1 onward (1,922 / 1,988 / 2,066 top-level baselines). |
| Honest disposition-instrument finding | **No separately named AB-3 disposition instrument was located in the read estate.** Verified read-only: a filename search for `*AB-3*` across `.fugue/` returned no results. This deliverable therefore records the operative disposition as the **standing carried/unwaived status across the F18-1..F18-5 accepted baselines** — the AB-3 condition's own carried status is its disposition of record; no waiver, no closure, no new instrument invented. |
| Authorised-absent lineage | AB-1..AB-7 derive from the F14 authorised-absent estate (F14-ARCH-1 Option B; ADR-0149/ADR-0150; D-3 standing pause; absence machine-verified). Verified live in the F14 matrix: "Mesh machinery — Authorised-absent — F14-ARCH-1 Option B; ADR-0149/ADR-0150; D-3 standing pause; absence machine-verified (AB-1..7) | F14-ARCH-1-DISPOSITION-01". The PoC mesh was later realised by ECOS-F:18 F18-4; the AB absence conditions carried through. |
| Verified matrix path | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/F14-RC-D3-deferred-and-routed-matrix.md` (verified present, 2026-12-02) |
| Security cross-reference | SEC-012 (`.fugue/future/risks/LATTICE-F-18-SECURITY.md` L40, §SEC-012 L269–277, L327) cross-references the AB-3 condition; "the standing AB-3 condition's own disposition governs"; register entry CARRIED / NOT WAIVED; no security successor established (cross-reference only — see ECOS-F-CLOSE-D7 §1.10). |

**No AB-3 waiver is issued or implied by closure.** The condition carries into successor governance exactly as recorded.

---

## 3. Production-readiness exclusions (from F18-5 acceptance)

The following are recorded as **not production-ready** per the F18-5 integrated acceptance; each requires its own commission in any successor — none is authorised by ECOS-F closure, and closure confers no production authority:

| # | Exclusion | Recorded basis |
|---|---|---|
| 1 | Public-network deployment | F18-5 acceptance exclusions (SEC-004 transport/exposure DEFERRED, not authorised) |
| 2 | Production federation | SEC-010 — NOT IMPLEMENTED / SUCCESSOR-REQUIRED (HIGH); candidate successor ECOS-G NOT CHARTERED |
| 3 | Production TLS/mTLS | F18-5 acceptance exclusions (transport security deferred) |
| 4 | OAuth/OIDC | F18-5 acceptance exclusions (production identity/authorisation surfaces deferred) |
| 5 | Production node enrolment | SEC-005 — DEFERRED (enrolment / attestation) |
| 6 | Automated anti-entropy | SEC-006 — DEFERRED (anti-entropy scheduling expansion) |
| 7 | Advanced conflict resolution | SEC-007 — DEFERRED (conflict-resolution expansion beyond deterministic quarantine) |
| 8 | Registry quotas / rate limiting | SEC-008 — DEFERRED (production rate limits / quotas) |
| 9 | Operational CI certification | SEC-003 — SPEC-BOUND (accepted as reconciled, NOT certified as running CI controls) |
| 10 | Production secret management | F18-5 acceptance exclusions |
| 11 | Availability / DR guarantees | F18-5 acceptance exclusions |
| 12 | Performance / SLOs | F18-5 acceptance exclusions |

**None of the above is production-ready. Any successor needs its own commission.** The binding security-risk register (`.fugue/future/risks/LATTICE-F-18-SECURITY.md`, established as a binding F18-5 deliverable) remains binding for successor governance; unassigned destinations remain AUTHORITY DETERMINATION REQUIRED (see ECOS-F-CLOSE-D7 §1.3).

---

## 4. Flagged external-provenance aggregates — reserved for separate adjudication

The flagged external-provenance aggregate files are **untouched and excluded from all staging and push**; they are reserved for separate adjudication. Verified read-only in the chorais working tree (`git status --porcelain`, 2026-12-27) — all four present as untracked (`??`):

| # | File (untracked, verified) | Authority directory |
|---|---|---|
| 1 | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01/F18-CLI-ALL_DELIVERABLES.md` | F18 CLI/CI/Security Foundation |
| 2 | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01/F18-1-ALL_DELIVERABLES.md` | F18-1 Identity, Credential and Service Account |
| 3 | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01/F18-2-ALL_DELIVERABLES.md` | F18-2 Delegation and Trust Fabric |
| 4 | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/F18-4-ALL-DELIVERABLES.md` | F18-4 Distributed Registry and PoC Mesh |

- The three originally flagged aggregates (items 1–3) **remain reserved** for separate adjudication.
- The **F18-4 aggregate** (item 4) is **likewise excluded from staging as scratch preservation** — verified present and untracked; untouched.
- Observation of record: a fifth untracked aggregate exists in the working tree, `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MPV-PC-ALL_DELIVERABLES.md` (CHORAIS-MVP-ER scope, outside the ECOS-F closure mandate). Recorded for completeness; not adjudicated here; untouched.

---

## 5. Protected surfaces and pins — unchanged

| Item | Recording at closure |
|---|---|
| Protected surfaces and pins | **Unchanged.** No protected ADR or pin was modified by closure. |
| Product code | **No product code modified by closure.** Closure is a governance-recording act; EVIDENCE-ONLY. |
| Preserved scratch — chorais | **Untouched.** Verified read-only 2026-12-27: **27 untracked entries** in the chorais working tree (the brief recorded ~26; the live count at verification time is 27, including the closure-package and closure-work directories themselves and the four + one deliverable aggregates noted in §4). Recorded honestly; nothing staged, modified or deleted. |
| Preserved scratch — lattice | **Untouched.** Verified read-only 2026-12-27: **27 untracked entries** in the lattice working tree (e.g. `design-concerns/additional-assets/`, interview-session records). Nothing staged, modified or deleted. |

---

## 6. Carried test-posture items

| Item | Recording |
|---|---|
| Gated live-LLM skips | **Three gated live-LLM skips** remain attributed of record (gated live-model test posture; not silently dropped). |
| Formatting deviations | **Two pre-existing formatting deviations** remain attributed of record (pre-existing at the baseline; not introduced or repaired by closure). |
| Regression baseline of record | **2,066 top-level regressions = 2,062 PASS / 1 FAIL / 3 SKIP + 1,835 subtests passed**; sole failure `TestAbsenceGoldenEstate`, AB-3-attributed, **CARRIED / NOT WAIVED**. Verified live in the F18-5 final-acceptance receipt: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-ACCEPTANCE-IMPLEMENTATION-COMMISSION-01/F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-RECEIPT-AND-ENTRY-VERIFICATION-01.md` L18 ("Regression of record | 2,066 top-level = 2,062 PASS / 1 FAIL / 3 SKIP + 1,835 subtests; sole failure `TestAbsenceGoldenEstate` AB-3-attributed CARRIED / NOT WAIVED"). |

---

## 7. Ledger summary

- **Thirteen standing pauses: UNLIFTED.** Closed once via the F12 canonical list (verified at `Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-8-d3-deferred-concern-disposition.md`); Tranche-A activation, dormancy and restart inventories DUPLICATE / LINKED and closed once.
- **AB-3: CARRIED / NOT WAIVED.** No separately named AB-3 disposition instrument located (recorded honestly); operative disposition is the standing carried/unwaived status across F18-1..F18-5 baselines; F14 authorised-absent lineage and matrix path verified; SEC-012 cross-references it.
- **Production-readiness exclusions: 12 enumerated**, none production-ready; successors need their own commissions.
- **External-provenance aggregates: four verified untracked**, untouched, excluded from staging and push, reserved for separate adjudication (plus one out-of-scope MPV-PC aggregate observed).
- **Protected surfaces and pins: unchanged;** no protected ADR or pin modified; no product code modified; preserved scratch (chorais 27 untracked, lattice 27 untracked) untouched.
- **Test posture: three gated live-LLM skips and two formatting deviations attributed; regression baseline 2,066 / 2,062 PASS / 1 FAIL (TestAbsenceGoldenEstate) / 3 SKIP / 1,835 subtests — verified.**

Nothing in this ledger lifts a pause, waives a condition, discharges an exclusion or mutates any record. All content is the recorded state at closure.

---

*Sign-off: Zed (FM-M7 Fugue-Fast) — EVIDENCE-ONLY closure ledger under AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01. Read-only verification; no pause lifted; no AB-3 waiver; no staging, commit, modification or deletion performed.*
