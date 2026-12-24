# F18-1-D7 — Acceptance Report: Gates F18-1-AC-01 through F18-1-AC-20

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-ACCEPTANCE-CHECKLIST-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Recording format:** per gate — PASS/PARTIAL/FAIL/BLOCKED · exact evidence · observed finding · remaining gap · destination.

| Gate | Requirement | Disposition | Evidence | Finding / remaining gap |
|---|---|---|---|---|
| F18-1-AC-01 | Accepted F18-0 baseline verified | **PASS** | D1 §1–2: entry lattice `d50c2f8` (tag intact), chorais `4084740d` (REL-01..10 10/10), F18-0 design `0fcfc303` unchanged; identity estate inventory | None |
| F18-1-AC-02 | Identity, authority and knowledge storage separated | **PASS** | D2 §1–2; ID-03, ID-04 both halves | None — logical separation enforceable and tested; physical databases not required by accepted architecture |
| F18-1-AC-03 | User and service principals represented distinctly | **PASS** | D2 §3, D4 §3; ID-01, ID-02, SA-01..04 | None |
| F18-1-AC-04 | WS-B-3 identity/authority contracts preserved | **PASS** | D5 §1–2; GOV-01, GOV-02, ID-04 governance half; `operator` untouched; REG-02 | None — `AuthContext` structurally authority-free |
| F18-1-AC-05 | Argon2id and unique salting implemented | **PASS** | D3 §1; PW-01, PW-05 | None |
| F18-1-AC-06 | Password change and reset secure | **PASS** | D3 §3; PW-03, PW-04 | Verifier-level reset implemented; session-invalidation breadth follows accepted policy as sessions arrive (F18-2+ destination) — design-level note, not a gap in F18-1 scope |
| F18-1-AC-07 | Credential expiry and revocation enforced | **PASS** | D4 §1; KEY-03, KEY-04 (dark tests: uniform fail-closed refusal) | None |
| F18-1-AC-08 | API keys/PATs generated and stored securely | **PASS** | D4 §1; KEY-01, KEY-02 | None |
| F18-1-AC-09 | Credential scopes and ownership preserved | **PASS** | D4 §1–2, D5 §1; KEY-06, GOV-05, SA-02 | None |
| F18-1-AC-10 | Credential rotation governed | **PASS** | D4 §1; KEY-05 | None — overlap bounded by original expiry |
| F18-1-AC-11 | Service-account lifecycle implemented | **PASS** | D4 §3; SA-01..04 | None — create/suspend/deactivate/revoke all tested |
| F18-1-AC-12 | Authentication cannot grant additional authority | **PASS** | D5 §1–2; GOV-01, GOV-02, KEY-06 | None |
| F18-1-AC-13 | Unknown, suspended and invalid principals fail closed | **PASS** | D5 §5; uniform ET-1 refusal population | None |
| F18-1-AC-14 | Secrets excluded from knowledge, logs and replay | **PASS** | D5 §4; GOV-03, GOV-04, KEY-02 | None |
| F18-1-AC-15 | Identity and credential audit attribution preserved | **PASS** | D5 §3; GOV-05, audit stream design (D2 §4) | None |
| F18-1-AC-16 | R-1 LAN-IP egress dispositioned | **PASS** | D6 §4; REG-03 `TestTransportConfigEmptyEnvironmentFailsClosed`; lattice `f3edf0e` | Intentional documented posture change (no-flag endpoint configuration now fails closed naming `WS_D_LLM_ENDPOINT`); explicit authorised configuration preserved; no new provider integration; broader provider-policy redesign not required → no STOP |
| F18-1-AC-17 | CLI-SEC Option C testing architecture preserved | **PASS** | D6 §2 TS-01..14 crosswalk; L1 isolated in-process tests throughout; no profiles/CLI wiring (excluded scope untouched) | None — L2/L3 surfaces arrive with the commission slices that need them; no bypass introduced |
| F18-1-AC-18 | Security regression and existing Lattice functionality preserved | **PASS** (with standing exception) | D6 §3: 3629 PASS / 3 SKIP / 1 FAIL at `f3edf0e`; the single failure `TestAbsenceGoldenEstate` verified failing identically at pristine baseline `d50c2f8` | **Standing failure carried, not an F18-1 regression**: AB-3 excluded-plane "stem federat" (`internal/iceberg` `TestIRT18NoNetworkNoFederation`); pre-dates F18-1; submitted for Authority adjudication; not fixed (out of F18-1 scope) |
| F18-1-AC-19 | Protected surfaces and repository integrity preserved | **PASS** | D6 §4: zero `docs/adr/` and `tests/results/**` paths; baseline tag intact; 13 pauses UNLIFTED; scratch preserved; no push | None |
| F18-1-AC-20 | Milestone return complete and Authority STOP | **PASS** | D8; this report; milestone return = GREEN with standing-failure note; STOP recorded | Awaiting Authority review |

## Disposition

**Result: GREEN — 20/20 gates evidenced PASS.**

- No acceptance criterion was satisfied by weakening any security-negative test; every negative-path behaviour is asserted positively (refusals, fail-closed, disclosure absence).
- No unexplained regression exists: the single suite failure is the standing `TestAbsenceGoldenEstate`, verified pre-existing at the pristine F:17 preservation baseline and carried unchanged for Authority adjudication. Per the checklist recording format it is recorded with evidence, finding, gap (none attributable to F18-1), and destination (Authority adjudication; excluded-plane gate owner in the lattice estate).
- Future implementation requirements remain explicitly open where the commission assigns them: SEC-08/SEC-09 (F18-2 delegated execution), TS-12 (CLI/CI successor), TS-15 (F18-3/P5-R), session-invalidation breadth (accepted reset policy destination). These are identified future implementation gaps with complete disposition, acceptable under the checklist rule.

**F18-1 milestone return: GREEN. STOP at Authority review.**
