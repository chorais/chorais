# SDK-R6 — SDK Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01 (§7 SDK-R6, §8 acceptance criteria AC-SDK-R1..R10, §9 thresholds TD-SDK-R1..R6) · ADDENDUM-01 (§4 acceptance suite, §7 phases, §9 strong acceptance criteria AC-SDK-R11..R18, §10 thresholds TD-SDK-R7..R12, §3 rollback gates)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01-DISPOSITION-01)
> Consolidates: SDK-R1 (facade design) · SDK-R2 (capability map) · SDK-R3 (implementation) · SDK-R4 (traceability) · SDK-R5 (replay validation).
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Determination of record

**The approved SDK boundary has been realised as a stable, governed, replay-safe
library facade over the ten OUTCOME-B capabilities — with zero governance bypasses,
zero replay divergences and zero lineage losses observed.**

- Realised surface: `github.com/chorais/lattice/sdk` — 7 implementation files
  (~2,353 lines) + 7 test files (~1,678 lines), 41 tests, all passing
  (`go test ./sdk/` → ok; `go build ./...` and `go vet ./sdk/...` clean, 2026-12-10).
- The SDK is a **surface over the runtime, never a second runtime** (ADDENDUM-01
  §11): every operation routes through the same internal packages the CLI routes
  through; the runtime itself is byte-unchanged (additive `sdk/` only).
- All six release gates (SDK-C1..C6) satisfied by construction (SDK-R3 §2).
- All five phases (SDK-P1..P5) hold **READY** simultaneously (SDK-R3 §6).

## 2. Acceptance criteria — act §8 (AC-SDK-R1..R10)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-SDK-R1 | Every SDK surface traces to an approved OUTCOME-B capability | **SATISFIED** | 10/10 rows traced (SDK-R4 §2); nothing realised outside the map (SDK-R2 §1, §3) |
| AC-SDK-R2 | All six SDK release gates satisfied | **SATISFIED** | SDK-C1..C6 evidence table (SDK-R3 §2) |
| AC-SDK-R3 | Replay behaviour preserved | **SATISFIED** | determinism tests pass (SDK-R5 §2); `lrv` and replay doctrine untouched (SDK-R5 §7) |
| AC-SDK-R4 | Governance behaviour preserved | **SATISFIED** | admission-wrapped writes (SDK-R3 §2); AT-3 tests pass; RG-1 not triggered (SDK-R5 §6) |
| AC-SDK-R5 | Conditioning behaviour preserved | **SATISFIED** | PC-02 / RL-2 / MPV-RL-1 equivalence + lens-ordering sensitivity (SDK-R5 §4) |
| AC-SDK-R6 | Stewardship ownership preserved | **SATISFIED** | surface map is stewardship-domain aligned (SDK-R2 §2); no surface exists outside a stewardship responsibility; registry stewardship preserved (read-only, writes OUTCOME-C) |
| AC-SDK-R7 | No internal-only mechanism exposed directly | **SATISFIED** | no excluded internal imported (SDK-R3 §4); no internal type in exported signatures (SDK-R1 FR-1) |
| AC-SDK-R8 | Independent developer can use SDK capabilities without shelling out to CLI | **SATISFIED** | full plane coverage without process invocation; CLI appears only inside the test harness as the parity oracle |
| AC-SDK-R9 | SDK examples remain traceable to canonical examples | **SATISFIED** | EX-CONF / EX-EXCH / EX-LENS-101 ties (SDK-R4 §2; SDK-R5 §5) |
| AC-SDK-R10 | No accepted runtime behaviour diverges between CLI and SDK | **SATISFIED** | parity suite green (SDK-R5 §3); TD-SDK-R8 100% |

## 3. Strong acceptance criteria — ADDENDUM-01 §9 (AC-SDK-R11..R18)

| AC | Criterion | Verdict |
|---|---|---|
| AC-SDK-R11 | CLI behaviour preserved | **SATISFIED** — zero `cmd/` modifications; parity green |
| AC-SDK-R12 | Replay behaviour preserved | **SATISFIED** — SDK-R5 §2, §7 |
| AC-SDK-R13 | Governance behaviour preserved | **SATISFIED** — SDK-R5 §6 |
| AC-SDK-R14 | Perspective conditioning preserved | **SATISFIED** — `TestUnderstandSinglePerspectiveEquivalence` |
| AC-SDK-R15 | Lens conditioning preserved | **SATISFIED** — `TestUnderstandLensChainEquivalence` |
| AC-SDK-R16 | Multi-perspective conditioning preserved | **SATISFIED** — `TestUnderstandPerspectiveSetEquivalence`, `TestUnderstandSingleMemberDegrade` |
| AC-SDK-R17 | Stewardship boundaries preserved | **SATISFIED** — SDK-R2 §3 non-surfaces of record |
| AC-SDK-R18 | No internal mechanism leakage | **SATISFIED** — SDK-R1 FR-6 import-graph proof |

## 4. Quantitative thresholds — act §9 + ADDENDUM-01 §10 (TD-SDK-R1..R12)

| TD | Threshold | Result |
|---|---|---|
| TD-SDK-R1 | 100% of approved capability surfaces realised | **10/10 = 100%** |
| TD-SDK-R2 | 100% of SDK surfaces traced to accepted evidence | **10/10 = 100%** (SDK-R4 §3) |
| TD-SDK-R3 | 0 governance bypasses | **0** |
| TD-SDK-R4 | 0 replay divergences | **0** |
| TD-SDK-R5 | 0 lineage losses | **0** |
| TD-SDK-R6 | 0 direct exposures of protected internal mechanisms | **0** |
| TD-SDK-R7 | 100% acceptance-suite coverage | **41/41 tests passing; every capability row covered** (SDK-R2 §2) |
| TD-SDK-R8 | 100% CLI ↔ SDK equivalence | **11 parity surfaces, all green** (SDK-R5 §3) |
| TD-SDK-R9 | 0 replay divergences | **0** |
| TD-SDK-R10 | 0 governance divergences | **0** |
| TD-SDK-R11 | 0 conditioning divergences | **0** |
| TD-SDK-R12 | 0 unclassified rollback events | **0** — SDK Recovery Ledger empty (SDK-R5 §6) |

**All twelve thresholds satisfied.**

## 5. Release-gate and phase posture

- **P1 READY · P2 READY · P3 READY · P4 READY · P5 READY** — the ADDENDUM-01 §8
  simultaneous-hold condition is met; an SDK release recommendation is now possible
  and awaits Authority disposition.
- Rollback gates RG-1..RG-5: zero triggers (SDK-R5 §6).

## 6. Classification decisions of record (honesty posture)

1. **Absent verify/export classified at the facade boundary** as ET-2 via `Status`
   pre-checks; the operator's worded-but-unclassified errors are not re-fabricated
   internally (SDK-R3 §5.1).
2. **Divergent-presence import refusal carried verbatim** — no fabricated ET-1
   sentinel; refusal + estate-unchanged proven by test (SDK-R3 §5.2).
3. **Retirement is located-but-withheld** (`Found=true, Visible=false,
   State=RETIRED, Failure=nil`), honestly distinct from VISIBILITY-DENIED
   (SDK-R3 §5.3).
4. **Exchange agreement mismatch** surfaces as a single whole-run refusal entry with
   empty `FailureClass` — no AuthorityTrust verdict is fabricated at pre-admission
   (SDK-R3 §5.4).

## 7. Makefile statement (user instruction)

No new command was created; the SDK is a library package, so the Makefile `CMDS`
list is unchanged by this commission (SDK-R3 §3). Pre-existing omissions
(`lattice-exchange`, `semantic-matrix`) recorded as observation only.

## 8. Constraints inherited and honoured

SDK-C1..C6 (seam disposition §11) satisfied by construction; CF-WSG-4 (stewardship
naming) and CF-WSG-5 (invocation guidance) respected — the SDK declares no new
vocabulary and preserves the invocation triangle through the runtime packages.
`lrv` untouched (act §11 architecture protection).

## 9. Relationship to WS-S

No trust claims are made by this realisation. Trust Fabric, Identity,
Authentication, Authorisation, RBAC, Secrets, Keys, Encryption remain WS-S scope
(CF-WSS-1/CF-WSS-2, WS-S READY · NOT YET COMMENCED). Service-API surfaces
(OUTCOME-C) remain gated by AG-4 WS-S Trust Posture and future Authority act.

## 10. Future work of record (not blockers)

- `internal/record` vacant/undefined follow-up (seam disposition §12) — untouched.
- SDK Realisation follow-ons where a future commission authorises them: OUTCOME-C
  service APIs, registry write SDK surfaces, exchange at scale.
- Pre-existing Makefile omissions (observation only, SDK-R3 §3).

## 11. Authority observation echoed

The commission's question — *can an SDK exist without exposing the mechanisms that
make the platform trustworthy?* — is answered affirmatively by evidence: usability
was gained through facades over accepted runtime surfaces, while governance, replay,
recovery, traceability and evidence lineage remain protected and byte-unchanged.

## 12. Determination

**SDK-REALISATION-01: EXECUTED — COMPLETE · ACCEPTANCE SUITE GREEN · ALL GATES
SATISFIED · AWAITING AUTHORITY DISPOSITION.**

Recommended disposition posture for the Authority: PASS, with the SDK Foundation
designated REALISED · TRACEABLE · GOVERNED · REPLAY-SAFE, ready to become the
primary developer-facing integration surface for the operational runtime (act
EXPECTED OUTCOME), and the next decision point being SDK release recommendation
versus WS-S Commencement at Authority discretion.
