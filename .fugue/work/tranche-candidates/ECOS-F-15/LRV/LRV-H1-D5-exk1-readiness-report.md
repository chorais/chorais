# LRV-H1-D5 — First Trusted Evidence Readiness Report (EX-K1 Gate)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Acts: AUTHORITY-ECOS-F-15-LRV-S3B-COMMISSION-01 (§9 gate between journal design and corpus execution, §11 AC-H1-1..12, §12 golden/dark/failure tests, §15 acceptance gate) + AUTHORITY-ECOS-F-15-LRV-PLAN-02-RATIFICATION-01 (§5 first trusted evidence gate at S4) -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Stage:** S3b — deliverable LRV-H1-D5
- **Status:** CANDIDATE — executed 2026-12-07; commission receipt at session-log §191; execution receipt at §192
- **Authority posture (explicit):** this report is the executor's readiness recommendation. **The determination of whether EX-K1 is permitted to begin is the Authority's alone** — no self-authorisation.

---

## 1. Acceptance Criteria AC-H1-1..12

| AC | Criterion | Status | Evidence |
|---|---|---|---|
| AC-H1-1 | J-1..J-15 fully mapped | **MET** | LRV-H1-D2 §2 (per-section mapping); RAT-H1-G2 |
| AC-H1-2 | All required digests recorded | **MET** | LRV-H1-D3 §1 (§4 floor derivation surfaces); RAT-H1-G3; F2 battery |
| AC-H1-3 | Replay recording operational | **MET** | 11/11 replay entries in live runs; RAT-H1-G4; F4 battery |
| AC-H1-4 | Independent reviewer requirements operational | **MET** | LRV-H1-D4 (IR-1..IR-10 from journal alone); RAT-H1-G5; `journal.Verify` |
| AC-H1-5 | EX-K1 gate assessable | **MET** | this report is the assessment of record for the gate |
| AC-H1-6 | Journal generation deterministic | **MET** | live: identical journal digest `adc6fa95…` across two different execution timestamps; RAT-H1-G6 |
| AC-H1-7 | No lineage omission exists | **MET** | every lineage edge is a digested edge; F1/F4 refuse omissions |
| AC-H1-8 | No digest omission exists | **MET** | fail-closed at setter and build (F2); malformed digest refused |
| AC-H1-9 | No runtime stage required by the journal is unmapped | **MET** | LRV-H1-D2 §1/§4; RAT-H1-G2; RS-1/RS-16 explicitly out-of-scope per S2 disposition §5 |
| AC-H1-10 | Runtime citation review complete | **MET** | LRV-H1-D6 (CR-1..CR-4 inventory complete) |
| AC-H1-11 | No critical behaviour depends upon an unfiled source | **PARTIAL — raised, not reconciled** | see §3 below |
| AC-H1-12 | Evidence system ready to become the authoritative trust surface | **MET subject to AC-H1-11 disposition** | §4 posture |

## 2. Test Battery — all pass (19/19)

| Class | Tests | Result |
|---|---|---|
| Golden (§12 RAT-H1-G1..G6) | G1 complete journal · G2 mapping resolves · G3 digest floor · G4 replay recording · G5 IR checklist · G6 deterministic | 6/6 PASS |
| Dark (§13 RAT-H1-D1..D4) | D1 optional stage absent recorded · D2 no candidate disclosed · D3 no governance intake disclosed · D4 historical replay only | 4/4 PASS |
| Failure (§14 RAT-H1-F1..F5) | F1 missing section refused · F2 missing digest refused · F3 unmapped stage refused · F4 replay evidence absent refused · F5 critical unfiled source raised | 5/5 PASS |
| Additional fail-closed | behaviour-absent-without-reason refused · optional-absent-without-reason refused · malformed digest refused · tampered document refused by `Verify` | 4/4 PASS |

`go test ./internal/journal/` — ok. Module-wide `go build ./...` and existing packages unaffected (additive change only).

## 3. AC-H1-11 — the raised set (surfaced, not reconciled)

LRV-H1-D6 identifies two **Missing Source** acts that load-bearing runtime doctrine cites:

- `WS-E-RETENTION-DISPOSITION-01` (37 sites / 10 files) — outcome classes, retention classes, RL-1 witness rule, F-1..F-8 amendment.
- `WS-E-6-COMMISSION-ADDENDUM-01/-02` (65 sites / 3 files) — governance decision classes (§4 closed vocabulary), execution rules of record, replay sequencing, execution safety.

**Scoping fact for the gate:** the EX-K1 chain (RS-3 → RS-15 via `cmd/lrv`) traverses the perspective, lens, generation and understandingevent estates. The raised citations live in the **stimulus/behaviour estate (WS-E)** and the lifecycle/reeval posture comments — **none are on the EX-K1 execution path**, and none enter the EX-K1 journal digest. The raised-citation mechanism (RAT-H1-F5) is nevertheless operational and demonstrated: were a critical unfiled citation to arise inside a run, the journal raises it under J-13 rather than silently carrying it.

**Executor position:** AC-H1-11 is satisfiable for the EX-K1 gate on path-scoping grounds; the unfiled acts remain programme-level blockers for any example that traverses the WS-E behavioural estate, and their Re-Issue recommendation is recorded in LRV-H1-D6 §CR-4. The contradiction between "load-bearing unfiled acts" and "no critical behaviour depends on an unfiled source" is **surfaced for Authority determination, not silently reconciled**.

## 4. Readiness Recommendation

The executor **recommends EX-K1 readiness**: the journal system is realisable, deterministic, fail-closed, replay-complete and independently reviewable, and the first trusted-evidence checkpoint (ratification §5: J-1..J-15 structure, replay pair, digest recording, independent reviewer evidence) is demonstrable end-to-end through `cmd/lrv` and the emitted journals.

**Subject to Authority disposition of:** (a) the LRV-H1-D5 §3 raised set (or its path-scoping acceptance), and (b) the LRV-H1-D6 CR-4 recommendations. The gate itself — EX-K1 permission to begin — is reserved to the Authority.

*End of LRV-H1-D5.*
