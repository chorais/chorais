# CLI-SEC-AC — Acceptance Matrix (CLI-SEC-AC-01..12)

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — design-level verdict; no implementation authorised
**Date:** 2026-12-24

**Verdict scale:** PASS · PARTIAL · FAIL · BLOCKED. GREEN requires all twelve gates PASS with no material unresolved conflict. Per instrument §6, a test-migration (or verification) requirement may remain open when **its scope and implementation destination are explicitly established**; an identified future implementation/migration gap with an explicit destination does not prevent PASS. Verdicts below are design-level: they assess the evidence produced by CLI-SEC-D1..D7, not any implementation.

---

## Gate matrix

### CLI-SEC-AC-01 — Complete CLI command and authentication-assumption inventory — **PASS**

- **Evidence:** CLI-SEC-D1 §1.1 (verification listing of `cmd/`, 2026-12-24: **14 entry points** verified, enumerated 1–14, count matches `ls cmd/`, "no additional or missing entry point"); D1 §1.2 (38-case dispatcher; six captured families); D1 §2 (current authentication/authorisation assumptions: no command performs network authentication; no server code; no credentials, tokens, test identities or bypass flags anywhere); CLI-SEC-D2 §1 (method) and §2 (per-command authentication-assumption and exposure-risk matrix, rows 1–14 plus subprocess surfaces and estate-wide negative-path subject).
- **Observed finding:** the command inventory is complete and verified (14/14); the authentication-assumption inventory is complete at command level, grounded in the structural fact that no network authentication exists.
- **Remaining gap:** the **complete 38-case subcommand enumeration** was not captured (D1 §1.2 explicit PENDING, DEST: CLI-SEC-D5 → finalised at F18-3; D7 §3 P-1). Scope and destination explicitly established; this does not touch the command-level completeness this gate requires.
- **Owner / destination:** WS-S / CLI-SEC-D5 §3.1 finalisation at F18-3.
- **Required next action:** full 38-case enumeration and per-subcommand classification in the F18-3 CLI design (prerequisite of the designed dispatcher seam, D7 CTD-10).

### CLI-SEC-AC-02 — Existing tests classified by security requirements — **PASS**

- **Evidence:** CLI-SEC-D1 §5 (six categories verbatim from instrument §2; §5.2 per-command-family classification table; §5.3 honest caveat); CLI-SEC-D2 §2 (prospective classification column for all 14 commands plus subprocess surfaces and negative-path subject; matrix caveats (a)–(c)); CLI-SEC-D5 §2.1 (six test/execution classes with credential-supply mechanics) and §3 (per-command classification against all instrument §5 fields).
- **Observed finding:** the entire estate is classified — the ~1,530 internal pure tests to isolated in-process (Option C limb 1), the two subprocess files to test-principal candidacy, cmd/ tests per command family, the estate to future security-negative tests. The instrument §2 anti-classification rule is applied: **no test is classified safely anonymous anywhere**.
- **Remaining gap:** the classification is **prospective and category-level**; per-test granularity finalises at F18-3 against the MSS-accepted contract and the anonymous-public contract decision (D1 §5.3; D7 §3 P-3/P-4). Scope and destination explicitly established.
- **Owner / destination:** WS-S / F18-3 (per-command), F18-1/F18-3 (access-contract decision).
- **Required next action:** finalise per-command/per-test classification in the F18-3 commission after the MSS and access-contract decisions.

### CLI-SEC-AC-03 — Test service-principal option evaluated — **PASS**

- **Evidence:** CLI-SEC-D3 §2 (Option A faithful description per instrument §3; strengths; deficiencies; assessment), §5 (constraint rows: Option A PASS/PARTIAL across all twelve §4 constraints), §6 ground 2 ("Option C incorporates Option A"); CLI-SEC-D4 §1 L2 and §2 (Option A mechanics adopted wholesale: explicit identity, minimal scoped permissions, ephemeral credentials, expiry/revocation, deterministic setup/teardown, reveal-once, no leakage, fail-closed).
- **Observed finding:** the option is evaluated on its own merits and its accepted distinction is carried through: a **reusable test identity definition is acceptable; a reusable static secret is not** (D3 §2.1; D4 §2(1); D5 §2.2). Its deficiencies (no isolation, no fallback protection, shared-account drift) are recorded and drive the hybrid.
- **Remaining gap:** none for this gate. Realisation is deferred to its destination phases (not a gate gap).
- **Owner / destination:** WS-S — realised from F18-1 (identity/credential substrate) and F18-3 (first principal migrations).
- **Required next action:** realisation under the F18-1/F18-3 commissions; verified by TS-01/TS-02/TS-03 (D6).

### CLI-SEC-AC-04 — Isolated test-environment option evaluated — **PASS**

- **Evidence:** CLI-SEC-D3 §3 (Option B faithful description; strengths; deficiencies — including the binding finding that isolation which stubs the evaluator violates instrument §3's "isolation must not mean bypassing authority evaluation"), §5 (Option B constraint rows), §6 ground 3 ("Option C incorporates Option B"); CLI-SEC-D4 §1 L1 (isolated non-network limb for the ~1,530 majority, with the explicit "isolation is not bypass" note) and §3 (network and data isolation: no production credentials, no reachable production endpoints, ephemeral cleaned storage, explicit-endpoint-only configuration, parallel-test isolation).
- **Observed finding:** the option is evaluated and its isolation properties are adopted for the in-process majority and the network-isolation layer, with its known deficiency (cannot serve the authenticated surface without violating the binding rule) recorded.
- **Remaining gap:** none for this gate. Isolation realisation (including replacement of the LAN-IP default egress) routes to F18-1 per CTD-4.
- **Owner / destination:** WS-S / F18-1 (isolation design realisation); verified by TS-09/TS-10.
- **Required next action:** realise isolation requirements at F18-1, including the explicit-endpoint-only test-configuration requirement (D4 §3).

### CLI-SEC-AC-05 — Hybrid approach evaluated and recommendation justified — **PASS**

- **Evidence:** CLI-SEC-D3 §4 (Option C reading on the evidence), §5 (constraint-by-constraint comparison; result: "**Option C is the only option that passes all twelve constraints and both supplementary requirements on its own terms**"), §6 (recommendation with five numbered evidence grounds, expressly consistent with the recorded F18-0 decision **D-5**); CLI-SEC-D4 §1 (the hybrid as four layers L1–L4 with per-layer mechanism and rationale).
- **Observed finding:** the hybrid is evaluated against the full instrument §4 constraint set and the estate evidence (~1,530 of ~1,773 test functions principal-free and internal; 109 cmd/ test functions and two subprocess files exercising real boundaries); the recommendation is justified, not asserted.
- **Remaining gap:** none for this gate. Architecture acceptance is the Authority's decision (D7 §5).
- **Owner / destination:** figurativelycthulhu (architecture acceptance) → realisation F18-1..F18-5.
- **Required next action:** Authority acceptance decision on the CLI-SEC architecture (D7 §5 item 1).

### CLI-SEC-AC-06 — No production security bypass introduced — **PASS**

- **Evidence:** CLI-SEC-D4 §4 (production-bypass prohibition: no test-mode bypass in production, no authorisation-disabling environment variable, test-only facilities structurally inert in production, frozen-kernel screening preserved as load-bearing, closed sets and pins exercised not routed around, no silent elevation) and §6 rows 5–6; CLI-SEC-D1 §2 (captured structural fact: no bypass flags exist anywhere) and §4 (frozen-kernel config screening as a standing structural negative path); CLI-SEC-D2 §3 R-4 (screening as standing countermeasure and preservation target, not a substitute); CLI-SEC-D6 §3 rows 5, 6, M6 (TS-07, TS-15 as verifying tests); CLI-SEC-D7 CTD-2.
- **Observed finding:** no bypass exists today, none was introduced by this assessment (no product/CLI/test-framework change was made at all — D7 §1), and none is authorised; the architecture affirmatively prohibits future bypass introduction and preserves the existing structural countermeasures.
- **Remaining gap:** none for this gate at design level. Verification of the prohibition at implementation is specified (TS-07, TS-15) with destinations F18-1/F18-3/F18-5.
- **Owner / destination:** WS-S; verified by TS-07 (F18-1 core, F18-3 surface-level) and TS-15 (F18-5 scope).
- **Required next action:** implement the TS-07/TS-15 verifications within their destination-phase commissions.

### CLI-SEC-AC-07 — Credential generation, expiry, rotation and cleanup specified — **PASS**

- **Evidence:** CLI-SEC-D4 §2 (seven-step lifecycle: 1 generation through the WS-S contract — reusable identity definition, never a reusable static secret, no committed material; 2 minimal scoped permissions against closed roles/actions; 3 explicit expiry no later than teardown with deterministic revocation and **revocation propagation**; 4 reveal-once handling; 5 no leakage into logs/snapshots/failure reports; 6 deterministic setup/teardown; 7 fail-closed provisioning) and §6 rows 1, 2, 7, 8, 11, 12; CLI-SEC-D6 TS-01, TS-02, TS-08, TS-10, TS-13 (rotation independence), TS-14 (fail-closed setup), with coverage rows 1, 2, 8, 11, 12, 14 and M2, M5; CLI-SEC-D5 §2.2 (credential-supply mechanics consistent with the WS-S design: PAT/API-key and service-account credential lifecycles, Argon2id verification never a CLI credential surface).
- **Observed finding:** generation, expiry, revocation, rotation independence and storage/data cleanup are each specified with mechanism, expected outcome, destination phase and verification owner (D6 §1 per-test template).
- **Remaining gap:** none for this gate at design level. Implementation is not authorised and occurs at destination phases.
- **Owner / destination:** WS-S — F18-1 (TS-01, TS-02, TS-08 core, TS-10 applied), F18-2 (TS-08 re-verified, TS-13), F18-5 (TS-12 posture).
- **Required next action:** realise the identity/credential substrate at F18-1 against D4 §2 and execute TS-01/TS-02 there.

### CLI-SEC-AC-08 — CI and local test execution compatibility established — **PASS** (design-level; CI-configuration verification routed to F18-1)

- **Evidence:** CLI-SEC-D4 §5 — CI runs without long-lived privileged credentials (TS-12); per-run provisioning with revocation at teardown; **local developer parity** (same provisioning path, same scoping, same teardown, same fail-closed behaviour, no developer-shortcut mode); the explicit clause "**CI CONFIGURATION DETAIL: TO BE VERIFIED AT IMPLEMENTATION (DEST: F18-1)** — no CI detail is invented here"; and the explicit compatibility paragraph ("Compatibility established (AC-08)": L1 majority requires no credential infrastructure; L2/L3 require only per-run ephemeral provisioning on the same deterministic path locally and in CI). Corroborated by CLI-SEC-D1 §3.5 (no CI configuration captured; fail-closed rules apply regardless of findings) and CLI-SEC-D2 §3 R-5 with §4 routing row R-5.
- **Observed finding:** compatibility is **established at design level**: the architecture's compatibility argument is complete (no credential infrastructure needed for L1; identical ephemeral provisioning path for L2/L3 in CI and locally). The concrete CI configuration (runner environment, provisioning hook placement, teardown guarantees, runner-side secret handling) is **not captured** and is honestly recorded as **TO BE VERIFIED AT IMPLEMENTATION — DEST: F18-1**, with the fail-closed invariants binding regardless of what verification finds. The TS-12 acceptance test executes at full scope at **F18-5** (D6 §3 destination summary; D5 §5 F18-5 row). These two destinations are complementary (verification of configuration at F18-1; full TS-12 execution at F18-5), not conflicting.
- **Remaining gap:** CI-configuration verification (P-2 in CLI-SEC-D7 §3). Scope and destination explicitly established; per instrument §6's recording format this is acceptable and does not downgrade the gate.
- **Owner / destination:** WS-S / F18-1 (verification and recording against D4 §5, divergence surfaced for Authority disposition); F18-5 (full TS-12).
- **Required next action:** verify and record CI configuration against D4 §5 at F18-1.

### CLI-SEC-AC-09 — Negative security tests and refusal behaviour specified — **PASS**

- **Evidence:** CLI-SEC-D6 TS-04 (missing authentication fails closed), TS-05 (insufficient permissions → typed governance refusal), TS-06 (anonymous execution only for contract-authorised public operations), TS-14 (failed setup cannot fall back to unauthenticated privileged execution), TS-07 (test-only configuration cannot activate in production), TS-11 (typed errors/exit codes correct) — each with precondition, mechanism, expected outcome, classification, destination phase and verification owner; D6 §3 coverage rows 9, 10, 14 and M5, M9, M10; CLI-SEC-D4 §1 L3 (real service and **real security evaluator** — no stubbed evaluator, no relaxed permission model, no test-mode shortcut; refusal paths exercised against the preserved enforcement surface) and §2(7); CLI-SEC-D5 §2.2 (failure reporting: typed governance refusals per MSS-08, never empty success; authentication failure cannot bypass Layer-A, SEC-14) and §4(5) (refusal shape).
- **Observed finding:** refusal behaviour is specified against the real enforcement machinery production uses, and every §4 constraint has at least one verifying test with no orphan test (D6 §3 coverage confirmation).
- **Remaining gap:** no executable negative-path subject exists today (no network authentication exists — D1 §4), and a function-level audit of existing negative-path assertions inside the 1,530 internal test functions is PENDING (D1 §4 boundary; D7 §3 P-6, destination as recorded: CLI-SEC-D5 / gate AC-09, first actionable at F18-3). Scope and destination explicitly established.
- **Owner / destination:** WS-S / P5-R — F18-3 (TS-04, TS-05, TS-06, TS-11, TS-14 surface-by-surface).
- **Required next action:** introduce the negative tests per D6 within the F18-3 commission and complete the function-level audit (P-6).

### CLI-SEC-AC-10 — Protected CLI, governance and test contracts preserved — **PASS**

- **Evidence:** CLI-SEC-D4 §4 (closed roles RoleNone/Deploy/Config/Ops and closed actions A-1..A-14 exercised, not routed around; PS-3 AUTH-1..9 and PS-4 SEC-1..9 pins; PB-2/PB-3; Layer-A authority gate ADR-0157; frozen-kernel screening preservation "required, not incidental") and §1 L3 (the preserved enforcement surface enumerated by file); CLI-SEC-D1 §4 (machinery and preservation pins captured); CLI-SEC-D2 §3 R-4 (screening as standing countermeasure; preservation target routed to CLI-SEC-D7 / AC-10); CLI-SEC-D5 §2.2 (config precedence preserved; credential values never enter `.lattice/config.yaml`) and §4 (output/exit-code preservation default); CLI-SEC-D6 §3 rows 5, 6, M7 (Layer-A on every request), M9 (contract preservation); CLI-SEC-D7 §1 (baseline `d50c2f8` == tag `ecos-f17-wsg-accepted-preservation-baseline` preserved; thirteen pauses UNLIFTED; protected contracts enumerated as constraints on future work).
- **Observed finding:** every protected surface named by the assessment context (PS-3/PS-4, PB-2/PB-3, closed Roles/Actions, Layer-A gate ADR-0157, frozen-kernel config screening, CLI output/exit-code contracts) is preserved as a binding constraint, and the Lattice repository itself is untouched.
- **Remaining gap:** none for this gate. Preservation holds at F18-0 by construction (nothing changed) and binds future phases by the register in CLI-SEC-D7 §1(6).
- **Owner / destination:** all phases F18-1..F18-5 (constraints inherited); preservation verified by TS-16 regression compatibility at F18-3/F18-5.
- **Required next action:** carry the CLI-SEC-D7 §1(6) constraint list into each future phase commission.

### CLI-SEC-AC-11 — Bounded implementation and migration proposal produced — **PASS**

- **Evidence:** CLI-SEC-D5 §5 (phased plan F18-1 → F18-2 → F18-3 → F18-5, each with released capability and bounded test-population action; "Every phase requires a separate Authority release; there is no automatic progression (R-18-8); no phase below is released by this document") and §5.1 (explicit non-migration rule: the ~1,530 internal pure tests **migrate NEVER**; no mass credential retrofit; migration per-surface, evidence-gated, Authority-released); §3.4 (first migration candidates bounded to the two subprocess files); CLI-SEC-D4 §1 L2 (final surface list fixed by D5) and §5; CLI-SEC-D6 §3 destination-phase and owner summary (every TS test bound to F18-1/F18-2/F18-3/F18-5 with an owner); CLI-SEC-D3 §8 (no automatic progression).
- **Observed finding:** the implementation and migration proposal is bounded on both sides: nothing migrates except surfaces that gain authentication (never preemptively), and the majority is protected from migration permanently. Every future test carries an explicit destination phase and owner.
- **Remaining gap:** none for this gate. Phase releases themselves are Authority decisions (D7 §5 item 3).
- **Owner / destination:** WS-S / F18-1..F18-5 commissions.
- **Required next action:** each phase's bounded migration executes only within that phase's separately issued commission.

### CLI-SEC-AC-12 — Evidence, recording and Authority STOP completed — **PASS** (design-level; recording act executed per CLI-SEC-D7 §4)

- **Evidence:** CLI-SEC-D7 §1 (preservation statement: Lattice untouched at `d50c2f8` == `ecos-f17-wsg-accepted-preservation-baseline`; chorais `.fugue` lane only; 21 scratch entries preserved; thirteen pauses UNLIFTED; protected contracts enumerated); D7 §2 (decision register CTD-1..CTD-10, each with evidence pointer and disposition); D7 §3 (unresolved/PENDING register P-1..P-9, nothing invented, nothing discharged by reclassification); D7 §4 (recording plan: exact per-path Git staging of the eight CLI-SEC files plus Tranche-18 session-log §3, tranche-map `:18-cli-sec-01`, INDEX refresh 472; local commit only; **no remote push**; commit-message identity `AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01 EXECUTED`); D7 §5 (Authority STOP with the three pending Authority decisions); D7 §6 (explicit non-effects restating instrument §10); the instrument verbatim recording (`INSTRUMENT-RECORDED-VERBATIM-01.md`) standing in the assessment directory per instrument §9 step 2; and this matrix itself as the gate-disposition record.
- **Observed finding:** evidence (D1..D6), recording (D7 §4 plan; staged and committed locally under the assessment's recording step), and the Authority STOP (D7 §5) are all present and dispositioned. No evidence gap is concealed; every open item carries an explicit destination.
- **Remaining gap:** none for this gate. The recording is local-commit-only by design; no remote push is performed or planned by this assessment.
- **Owner / destination:** figurativelycthulhu — the assessment now STOPS at Authority review.
- **Required next action:** Authority review of the CLI-SEC package (architecture acceptance; MSS acceptance separately; F18-1..F18-5 releases separately).

---

## Summary

| Gate | Verdict | One-line basis |
|---|---|---|
| CLI-SEC-AC-01 | **PASS** | 14/14 entry points verified; command-level authentication-assumption inventory complete (D1 §1–§2; D2 §2) |
| CLI-SEC-AC-02 | **PASS** | Estate classified across all six instrument categories; no test classified safely anonymous (D1 §5; D2 §2; D5 §2) |
| CLI-SEC-AC-03 | **PASS** | Option A evaluated on merits; its mechanics adopted in the hybrid (D3 §2, §5; D4 L2/§2) |
| CLI-SEC-AC-04 | **PASS** | Option B evaluated; its isolation adopted for the majority with the evaluator-bypass deficiency recorded (D3 §3, §5; D4 L1/§3) |
| CLI-SEC-AC-05 | **PASS** | Hybrid evaluated against all twelve §4 constraints; recommendation justified and consistent with F18-D8 D-5 (D3 §4–§6; D4 §1) |
| CLI-SEC-AC-06 | **PASS** | No bypass exists, introduced or authorised; prohibition specified and countermeasures preserved (D4 §4, §6; D1 §2/§4; D2 R-4) |
| CLI-SEC-AC-07 | **PASS** | Generation, expiry, revocation, rotation and cleanup specified as a full lifecycle (D4 §2; D6 TS-01/02/08/10/13/14) |
| CLI-SEC-AC-08 | **PASS** (design-level) | CI/local compatibility established at design level; CI-configuration verification routed to F18-1, invariants binding regardless (D4 §5; D1 §3.5; D2 R-5) |
| CLI-SEC-AC-09 | **PASS** | Negative/refusal tests specified against the real evaluator; no executable subject today recorded honestly (D6 TS-04..07/11/14; D4 L3) |
| CLI-SEC-AC-10 | **PASS** | All protected contracts preserved as constraints; Lattice untouched at the F:17 baseline (D4 §4; D1 §4; D2 R-4; D7 §1) |
| CLI-SEC-AC-11 | **PASS** | Bounded phased migration with the NEVER-migrate rule and no automatic progression (D5 §5–§5.1; D6 §3) |
| CLI-SEC-AC-12 | **PASS** (design-level) | Preservation, decision register, PENDING register, recording plan and Authority STOP completed (D7 §1–§6) |

**Tally: 12 / 12 PASS.**

## Material-conflict statement

**No material unresolved conflict exists across the CLI-SEC package.** The single destination nuance — CI-configuration detail verified at **F18-1** (D4 §5; D2 R-5) while the full TS-12 CI acceptance test executes at **F18-5** (D6 §3 destination summary; D5 §5) — is complementary sequencing, not a conflict: the fail-closed CI invariants bind from design now, the configuration is verified against them at F18-1 with divergence surfaced for Authority disposition, and the full-scope test runs at F18-5. Every other open item is recorded in the CLI-SEC-D7 §3 PENDING register with an explicit destination and required next action, and none is discharged by reclassification.

## GREEN statement

**The assessment returns GREEN: 12/12 gates PASS at design level, with no material unresolved conflict.** All open items (CLI-SEC-D7 §3, P-1..P-9) have explicitly established scope and destination, which instrument §6 expressly permits.

**GREEN does not authorise implementation.** No product, CLI or test-framework change is authorised; F18-1 through F18-5 are not released; the MSS contract decision remains separate and outstanding; and the assessment **STOPS at Authority review** (CLI-SEC-D7 §5), pending the Authority's decisions on CLI-SEC architecture acceptance, MSS contract acceptance, and phase releases.

---

**Boundaries preserved:** design assessment only; no product/CLI/test change made or authorised; Lattice preserved at `d50c2f8` == `ecos-f17-wsg-accepted-preservation-baseline`; F18-1..F18-5 RESERVED; P5-R blocked pending separate MSS acceptance; thirteen standing pauses binding; fail-closed doctrine preserved.

*End of CLI-SEC-AC acceptance matrix.*
