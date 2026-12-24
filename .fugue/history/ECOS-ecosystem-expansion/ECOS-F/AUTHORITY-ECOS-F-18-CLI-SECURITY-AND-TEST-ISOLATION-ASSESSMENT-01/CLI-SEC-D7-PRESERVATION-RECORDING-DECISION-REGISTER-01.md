# CLI-SEC-D7 — Preservation, Recording and Decision Register

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

---

## §1. Preservation statement

1. **Lattice repository untouched.** The Lattice repository is preserved at baseline **`d50c2f8`**, which equals the accepted tag **`ecos-f17-wsg-accepted-preservation-baseline`**. No product code, CLI code, test framework, test file, security policy or protected-surface file in Lattice was created, modified, deleted or reverted by this assessment. The assessment performed **inspection only** (read-only listing and captured findings, as recorded in CLI-SEC-D1 §1–§4).

2. **No change made or authorised.** This assessment makes **no product, CLI or test-framework change**, and authorises none. Nothing in CLI-SEC-D1 through D7 or the acceptance matrix implements authentication, changes a CLI command, rewrites a test, creates a service account, stores a credential, modifies security policy, alters Lattice knowledge storage, changes a protected surface, or lifts a standing pause. Every sibling document carries its own explicit non-effect statement to this effect (D1 §6; D2 §5; D3 §7; D4 §8; D5 §6; D6 §4).

3. **Chorais lane only.** All eight assessment documents (CLI-SEC-D1..D7 and CLI-SEC-AC-ACCEPTANCE-MATRIX-01, plus the verbatim instrument recording) were written in the **chorais `.fugue` lane** — `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01/` — and nowhere else. No file outside this directory and the designated recording targets (§4) was touched.

4. **Pre-existing scratch preserved.** The **21 pre-existing untracked scratch entries** in chorais are preserved untouched. No scratch file was staged, modified, moved or deleted.

5. **Standing pauses.** All **thirteen standing pauses remain UNLIFTED** and binding. This assessment lifts none of them, and none of its conclusions presupposes any pause being lifted.

6. **Protected CLI and test contracts preserved as constraints on future work.** The following accepted surfaces are preserved and bind every future phase (F18-1..F18-5) that realises this architecture; none may be routed around:
   - **PS-3 AUTH-1..9** and **PS-4 SEC-1..9** preservation pins on `internal/platform/authsecrets.go` (D1 §4; D4 §1 L3);
   - **PB-2** (secrets never create trust) and **PB-3** (authentication is not identity) (D1 §4; D4 §4);
   - the **closed role set** (RoleNone/RoleDeploy/RoleConfig/RoleOps) and **closed action set A-1..A-14** — no new test role or action may be invented outside these sets (D4 §4);
   - the **Layer-A admission gate** (`internal/authoritytrust/gate.go`, ADR-0157; SEC-14) — authentication failure may never bypass it (D1 §4; D4 §4; D5 §2.2);
   - **frozen-kernel configuration screening** (`internal/platform/config.go`) refusing bypass-shaped keys — preserved as a standing structural countermeasure and preservation target, and explicitly **not** a substitute for not introducing bypass-shaped keys (D2 R-4; D4 §4);
   - the **existing CLI output and exit-code contracts**, preserved by default, with intentional security-driven changes subject to the documentation and typed-error negative-test discipline of D5 §4.

---

## §2. Decision register

Each decision below is a Cross-Tranche Design (CTD) determination made by this assessment at F18-0 design level. Each carries its evidence pointer and its disposition. No decision below self-executes: each takes effect only under the separate Authority release of its destination phase (no automatic progression, R-18-8).

| # | Decision | Rationale / evidence | Disposition |
|---|---|---|---|
| **CTD-1** | **Option C hybrid** is the recommended test-security architecture — isolated in-process tests for pure knowledge/algorithmic functionality; ephemeral governed test principals for authenticated CLI and service tests; real security enforcement for integration tests; explicit anonymous-access tests only for contract-authorised public operations. | CLI-SEC-D3 §4–§6 (only Option C passes all twelve instrument §4 constraints and both supplementary requirements as a whole architecture, §5 result); consistent with the recorded F18-0 decision **D-5** ("Option C hybrid preferred, subject to the full comparison in CLI-SEC-D3/D4" — D3 §6 ground 0). | RECOMMENDED at F18-0; submitted to Authority for acceptance; realisation phases F18-1..F18-5 each require separate Authority release. |
| **CTD-2** | **No test-mode authority bypass** — the architecture prohibits any test-mode authentication bypass in production, any global environment variable that disables authorisation, and any test-only facility activatable in production; provisioning and isolation failure fails closed. | Instrument §4 (constraints 5, 6, 9, 14-shape); CLI-SEC-D4 §4 (production-bypass prohibition) and §2(7) (fail-closed provisioning, TS-14); grounded in the captured structural fact that no bypass flags exist today (D1 §2). | BINDING design constraint on all future phases; preserved now (frozen-kernel screening, D2 R-4); verified at implementation by TS-07 and TS-15 (D6). |
| **CTD-3** | Test principals are **ephemeral and governed** — a reusable test identity *definition* is acceptable (and may be versioned); a **reusable static secret is not**; no credential material is committed anywhere, ever. | Instrument §3 Option A verbatim distinction, adopted at D4 §2(1); D3 §5 constraint rows 1–2; D5 §2.1 TEST-PRINCIPAL credential mechanics. | BINDING design constraint; lifecycle (generation → minimal scope → expiry/revocation → reveal-once → no leakage → deterministic teardown → fail-closed) specified in D4 §2; verified by TS-01, TS-02, TS-08, TS-13 (D6). |
| **CTD-4** | The **`WS_D_LLM_*` hardcoded LAN-IP default** (`http://192.168.68.86:11434`) is classified as a **network-isolation risk** (R-1): a missing explicit configuration silently produces egress to a hardcoded external host instead of failing closed. The design requirement of **explicit-endpoint-only test configuration** (no default egress; every external endpoint explicitly configured or no external reachability) is recorded and **routed to F18-1** for implementation. | CLI-SEC-D2 §3 R-1 (and grounded extension R-7: environment-dependent egress target); CLI-SEC-D4 §3 (recorded design requirement; "Nothing is changed now"); D3 §6 ground 5. Nothing changes now — no code, configuration or test is modified by this assessment. | RECORDED design requirement; DEST: F18-1 (test isolation & credential-provisioning design realisation); D2 §4 routing row R-1. |
| **CTD-5** | **CI credential provisioning is per-run with revocation at teardown** — CI runs without long-lived privileged credentials (TS-12); nothing persists between runs; local execution uses the same provisioning path as CI (no developer-shortcut mode). **CI configuration detail: TO BE VERIFIED AT IMPLEMENTATION (DEST: F18-1)**; the fail-closed invariants (no long-lived privileged credentials, failed provisioning fails the run closed, no secrets in logs/snapshots) bind regardless of what verification finds. | CLI-SEC-D4 §5 (CI and local execution; the explicit DEST: F18-1 verification clause and the AC-08 compatibility paragraph); CLI-SEC-D1 §3.5 (no CI configuration captured); CLI-SEC-D2 §3 R-5, §4 routing row R-5. | BINDING design requirement now; concrete CI configuration (runner environment, provisioning hook placement, teardown guarantees, runner-side secret handling) verified and recorded at F18-1 with any divergence surfaced for Authority disposition; TS-12 executed at full scope at F18-5 (D6 §3 summary). |
| **CTD-6** | **Mass principal retrofit is prohibited.** The ~1,530 internal-package pure tests stay isolated in-process and **migrate NEVER**; no fixture sweep injecting credentials into the estate; migration is per-surface, evidence-gated and Authority-released. | Instrument §3 Option C first limb; CLI-SEC-D4 §1 L1 (no principals, no credentials, no reachability — and isolation is not bypass, L1 note); CLI-SEC-D2 §3 R-6 (credential-normalisation risk); CLI-SEC-D5 §5.1 (explicit non-migration rule) and §5 (no mass credential retrofit at F18-3). | BINDING design constraint; enforced at every phase; deviation (a package later given an authenticated surface) is a new, separately authorised migration, not this plan (D5 §5.1). |
| **CTD-7** | **CLI output and exit-code contracts are preserved by default.** Where WS-S security requires an intentional behavioural change, the change must be explicitly documented (in the phase commission and its acceptance contract) and covered by a typed-error negative test aligned with TS-11 and TS-16; no silent elevation of anonymous execution into privilege; no silent authenticated→anonymous fallback; security failures are typed governance refusals (MSS-08), never empty success. | Instrument §5 ("Existing output and exit-code contracts should be preserved where possible. Where security requires an intentional behavioural change, the change must be explicitly documented and tested."); CLI-SEC-D5 §4 (five rules); D6 §3 rows M9, M10 and TS-11/TS-16. | BINDING design rule on all future phases; preservation default applies to the entire local surface today (D5 §3.1–§3.2); verified by TS-11 and TS-16 at their destination phases. |
| **CTD-8** | **Per-command WS-S postures are prospective design determinations**, not descriptions of current behaviour, and are **finalised at F18-3** (or at their named destination phase). No posture below self-executes; each takes effect only under the separate Authority release of its phase. | Instrument §2 rule (do not classify a test as safely anonymous merely because it runs without authentication) applied throughout; CLI-SEC-D5 §1 (grounding rule — PROSPECTIVE design determinations) and §3 (per-command fields, each PENDING item naming its destination); CLI-SEC-D2 §2 matrix caveats (a)–(c). | BINDING finalisation discipline; recorded per command in D5 §3.1–§3.4 with destinations; final classification gated on the MSS-accepted contract and the P5-R service-boundary design at F18-3. |
| **CTD-9** | The **two subprocess test files** (`sdk/sdk_test.go`, `internal/platform/platform_test.go`) are designated the **first migration cohort** for ephemeral test principals — only as their exercised surfaces gain authentication, never preemptively. Their position as the only observers of a real process/service boundary makes them the surfaces where an improvised insecure workaround would otherwise be most likely (R-2); designing their adoption first forecloses it. | CLI-SEC-D2 §3 R-2; CLI-SEC-D4 §1 L2 (first candidates); CLI-SEC-D5 §3.4 (first migration candidates; PENDING, DEST: F18-3) and §5 F18-3 row (a). | DESIGNATED at F18-0; actual migration PENDING (DEST: F18-3) as surfaces gain authentication, under the F18-3 commission. |
| **CTD-10** | The **38-case dispatcher seam is a designed seam, not an accidental one**: principal resolution, credential supply and failure reporting for any future authenticated subcommand variants are designed **once** at the dispatcher seam rather than per entry point, while output/exit-code contracts (TS-11, TS-16) are verified **per case**, not per entry point. | CLI-SEC-D2 §3 R-3 (concentration risk and migration advantage, net: treat as a designed seam in CLI-SEC-D5); CLI-SEC-D5 §3.1 (dispatcher fields; prospective network-service variants PENDING, DEST: F18-3). | DESIGN seam recorded; realisation at F18-3 with the full 38-case enumeration prerequisite (PENDING — see §3 below). |

---

## §3. Unresolved / PENDING items register

Every PENDING item recorded across CLI-SEC-D1..D6 is collected here. **Nothing is invented; nothing is discharged by reclassification.** Each item retains its recorded destination and required next action. An open item with an established scope and destination is acceptable per instrument §6 ("A test migration requirement may remain open if its scope and implementation destination are explicitly established"); none of these items is resolved by this register — it only indexes them.

| # | PENDING item | Recorded in | Destination | Required next action |
|---|---|---|---|---|
| **P-1** | **Dispatcher 38-case enumeration detail.** The complete 38-case subcommand enumeration was NOT captured in the inspection findings; only the six families (discovery/query/registry/synaptic/lens/engram) were captured, described as representative ("incl."), not exhaustive. | CLI-SEC-D1 §1.2 (explicit PENDING, DEST: CLI-SEC-D5); CLI-SEC-D2 §1(4), §4 R-3 row | Final per-subcommand classification at **F18-3** (CLI-SEC-D5 §3.1 records the grounded IN-PROCESS/UNAFFECTED default per family; any network-service subcommand variant requires authentication per the accepted MSS contract — PENDING, DEST: F18-3) | Full 38-case enumeration and per-subcommand posture classification within the F18-3 CLI design, as a prerequisite of the designed dispatcher seam (CTD-10) |
| **P-2** | **CI configuration detail.** No test-runner configuration and no CI configuration was captured; how CI executes tests, its egress posture, and how it would provision ephemeral test principals are all undetermined. | CLI-SEC-D1 §3.5; CLI-SEC-D2 §3 R-5, §4 R-5 row; CLI-SEC-D4 §5 (explicit clause) | **TO BE VERIFIED AT IMPLEMENTATION — DEST: F18-1** (verification of runner environment, provisioning hook placement, teardown guarantees, runner-side secret handling; divergence surfaced for Authority disposition); full TS-12 execution at **F18-5** (D6 §3 summary) | Verify and record CI configuration against D4 §5 at F18-1; the fail-closed invariants (TS-12/TS-14/TS-08 shapes) bind regardless of findings |
| **P-3** | **Per-command prospective WS-S postures finalised at F18-3.** Every per-command field in D5 §3.1–§3.3 (auth, principal, authority, credentials, failure reporting, offline capability, test identity supply, test change, compatibility) that depends on a not-yet-taken service-boundary decision is PENDING (DEST: F18-3). | CLI-SEC-D5 §1, §3 passim; CLI-SEC-D2 §2 (all 14 rows PENDING DEST: F18-3, matrix caveats (a)–(c)) | **F18-3** (P5-R secure service exposure; MSS realisation) | Determine each command's final posture against the MSS-accepted contract and the P5-R supported-operation registry within the F18-3 commission |
| **P-4** | **Anonymous-public contract decision.** Whether any operation is explicitly anonymous/public under WS-S is a WS-S access-contract decision not yet taken. No test anywhere in this assessment is classified "safely anonymous". | CLI-SEC-D1 §5.3; CLI-SEC-D2 §2 caveat (b) and §4 cross-cutting; CLI-SEC-D5 §2.1 ANONYMOUS-PUBLIC class, §3.2 Anon row | **F18-1 / F18-3** (as recorded: the WS-S access-contract decision gates final per-command/per-test classification) | Take the access-contract decision under its destination-phase commission; record the authorised public-operation set in the accepted supported-operation registry (F18-3); until then the fail-closed default (L4 negative space, D4 §1) applies |
| **P-5** | **Test-data storage detail.** No dedicated test-data storage, fixture store, or test-identity store was captured; the `LATTICE_PROVIDER`/`LATTICE_LOCATION` presence in tests is consistent with runtime provider selection but is an inference, not a captured finding; no storage layout, retention or isolation property is established. | CLI-SEC-D1 §3.4 (explicit clause) | **TO BE VERIFIED AT IMPLEMENTATION** against the CLI-SEC-D4 architecture (ephemeral, isolated, deterministically cleaned storage, TS-10) at **F18-1** | Verify the actual test-data storage state at implementation; design storage isolation/cleanup per D4 §3 and TS-10 |
| **P-6** | **Function-level negative-path audit.** The captured findings establish which negative-path machinery exists and is pinned (D1 §4), but do not include a function-level audit of which negative-path assertions exist inside the 1,530 internal test functions. | CLI-SEC-D1 §4 (explicit boundary clause) | **DEST as recorded: CLI-SEC-D5 / gate CLI-SEC-AC-09** — audit at the implementing phase (first actionable at **F18-3**, when refusal-behaviour tests TS-04/TS-05/TS-06/TS-11/TS-14/TS-16 are introduced) | Audit existing negative-path assertions across the internal estate; confirm no governance-refusal test is weakened by migration; attach new negative tests per D6 |
| **P-7** | **First-principal migration candidates.** The two subprocess test files are designated first migration candidates, but their actual migration to ephemeral test principals is PENDING. | CLI-SEC-D5 §3.4 (PENDING, DEST: F18-3); CLI-SEC-D2 §3 R-2; CLI-SEC-D4 §1 L2 | **F18-3**, only as their exercised surfaces gain authentication | Migrate the two subprocess files to ephemeral governed test principals under the F18-3 commission, per the D4 §2 lifecycle and fail-closed provisioning |
| **P-8** | **`lrv` / generation-path provider-egress WS-S posture.** Whether provider calls acquire authenticated identity is PENDING; provider egress is provider trust, never Lattice authority. | CLI-SEC-D5 §3.2 Note (lrv); CLI-SEC-D2 §2 row 3 | **F18-3** | Determine the generation path's authenticated posture (if any) in the F18-3 CLI design; meanwhile provider-egress tests run isolated/stubbed per Option B (R-1/R-7 routing, F18-1) |
| **P-9** | **`certify` attributed execution records.** Certification semantics may later require attributed execution records (MSS-06); the decision is PENDING. | CLI-SEC-D2 §2 row 6 | **F18-3** (MSS realisation) | Determine whether certification requires attributed execution under the accepted MSS contract at F18-3 |

---

## §4. Recording plan

The assessment is recorded as follows (per instrument §9):

1. **Exact per-path Git staging** of the **eight CLI-SEC files** — and only these paths, plus the designated recording targets:
   - `CLI-SEC-D1-CLI-COMMAND-AND-TEST-ESTATE-INVENTORY-01.md`
   - `CLI-SEC-D2-AUTHENTICATION-ASSUMPTION-AND-EXPOSURE-RISK-MATRIX-01.md`
   - `CLI-SEC-D3-OPTION-ABC-COMPARISON-01.md`
   - `CLI-SEC-D4-RECOMMENDED-TEST-IDENTITY-ISOLATION-CI-ARCHITECTURE-01.md`
   - `CLI-SEC-D5-CLI-COMPATIBILITY-AND-TEST-MIGRATION-PLAN-01.md`
   - `CLI-SEC-D6-TS-01-16-ACCEPTANCE-TEST-SPECIFICATION-01.md`
   - `CLI-SEC-D7-PRESERVATION-RECORDING-DECISION-REGISTER-01.md` (this document)
   - `CLI-SEC-AC-ACCEPTANCE-MATRIX-01.md`
   plus:
   - **Tranche-18 session-log §3** entry (assessment execution record);
   - **tranche-map `:18-cli-sec-01`** entry;
   - **INDEX refresh 472**.
2. All paths staged individually and exactly; no directory-level staging; the 21 pre-existing untracked scratch entries are excluded from staging and preserved untouched (§1(4)).
3. **Local commit only. NO remote push.** No branch is created, no remote is contacted.
4. **Commit-message identity:** `AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01 EXECUTED`.
5. The instrument's verbatim recording (`INSTRUMENT-RECORDED-VERBATIM-01.md`) stands in this directory as the recorded commission text; it is not a product or governance-authority act by the Executor beyond the verbatim copy recorded per instrument §9 step 2.

---

## §5. Authority STOP

**This assessment returns to Authority review and STOPS there.** No implementation, migration, phase release or posture change is authorised by this assessment or by its GREEN verdict.

Pending Authority decisions (each a separate Authority act; none is performed or presumed by this assessment):

1. **CLI-SEC architecture acceptance** — acceptance or rejection of the Option C hybrid architecture as specified in CLI-SEC-D4 and recommended per CTD-1.
2. **MSS contract acceptance** — the minimum secure-service contract (MSS-01..10) is a **separate, outstanding** decision originating from F18-D4; P5-R remains blocked pending it, and the per-command postures of CLI-SEC-D5 §3 are gated on it (P-3). This assessment neither performs nor presumes that acceptance.
3. **F18-1..F18-5 phase releases** — each phase requires its own Authority commission with **no automatic progression** (R-18-8). This assessment releases none of F18-1 through F18-5.

Until the Authority acts, the preserved state of §1 holds: Lattice at baseline `d50c2f8`, thirteen pauses binding, all protected contracts binding, nothing implemented.

---

## §6. Explicit non-effects

Restating instrument §10 faithfully — this commission does not:

1. Implement authentication.
2. Change existing CLI commands.
3. Rewrite tests.
4. Create persistent service accounts.
5. Introduce production credential storage.
6. Open ECOS-G.
7. Release F18-1 through F18-5.
8. Modify security policy.
9. Alter Lattice knowledge storage.
10. Change protected surfaces.
11. Lift standing pauses.

No product, CLI or test-framework change was made or is authorised by this register or by the assessment it records.

---

**Boundaries preserved:** no product/CLI/test change made or authorised; Lattice preserved at `d50c2f8` == `ecos-f17-wsg-accepted-preservation-baseline`; F18-1..F18-5 RESERVED; P5-R blocked pending separate MSS acceptance; thirteen standing pauses binding and UNLIFTED; 21 scratch entries preserved; fail-closed doctrine preserved; recording is local-commit-only with no remote push.

*End of CLI-SEC-D7.*
