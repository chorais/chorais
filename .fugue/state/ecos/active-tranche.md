# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-18-Trust-Service-Registry/session-log.md`

Status: ACTIVE
Tranche: ECOS-F:18
Megatranche/Branch: ECOS-F (ECOS-ecosystem-expansion)
Formal name: ECOS-F:18 — Trust, Secure Service Exposure & Distributed Registry Foundations
Directory of record: Tranche-18-Trust-Service-Registry
Opened: 2026-12-24
Authority grants:
  A1 pause lifts: none required — thirteen standing pauses carried from
    F:13/F:14 remain UNLIFTED; none names ECOS-F:18 or tranche-opening
    (`prior-tranche.md` §Standing Pauses; PATH-01 pause-gating binds)
  A2 opening authorisation: AUTHORITY-ECOS-F-18-OPENING-01 (ISSUED /
    OPERATIVE, consolidated five-instrument package delivered verbatim by
    the Authority figurativelycthulhu) §1 — "The Authority accepts the
    completed ECOS-F:17 closure and authorises the opening of ECOS-F:18."
    Disposition: OPEN ECOS-F:18 / AUTHORISE F18-0 DESIGN AND PLANNING ONLY /
    STOP AT AUTHORITY REVIEW. The package is operative upon receipt, subject
    to its entry conditions; no further routine Authority decision was
    needed to open F:18 and perform F18-0 design. Sixth binding supplement:
    AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01.
  A3 precondition decisions: ENT-01..ENT-10 (the opening instrument's
    entry-condition table replaces the EP table used by draft-charter
    openings) — all ten VERIFIED at receipt (session-log §1 table;
    tranche-open-report.md §4). Entry failure rule honoured: no material
    condition failed, so the opening proceeded directly.
Companion instruments (all ISSUED / BINDING / recorded verbatim):
  AUTHORITY-ECOS-F-18-SECURITY-AND-IDENTITY-ADDENDUM-01
  AUTHORITY-ECOS-F-18-DISTRIBUTED-REGISTRY-ADR-AND-INTEROPERABILITY-ADDENDUM-01
  AUTHORITY-ECOS-F-18-OPENING-ACCEPTANCE-CHECKLIST-01 (26 mandatory gates)
  AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01 (MSS-01..10)
  AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
Charter provenance: TIER-1 instrument-as-charter-authority (OPENING-01
  itself; no separate draft successor charter exists at opening — recorded
  honestly, not invented)
Workstreams (OPENING-01 §3): WS-S — Security, Identity & Trust Fabric ·
  P5-R — Secure Lattice Service Exposure · WS-I — ADR-Governed Distributed
  Registry & PoC Mesh · F18-X — mandatory cross-workstream integration
  acceptance gate (NOT a fourth implementation workstream)
Release posture: F18-0 (architecture, contracts and design) RELEASED;
  F18-1..F18-5 RESERVED — each requires a separate Authority release; no
  automatic progression; GREEN on the 26 opening gates does not authorise
  implementation
Predecessor: ECOS-F:17 — CLOSED 2026-12-24 (GREEN WITH CARRIED SUCCESSOR
  OBLIGATIONS); evidence: WS-G closure `0a258bbe` (WSG-CL 10/10), F:17
  closure `717120cd` (F17-CL 12/12), Authority review `16836734` (both
  closures ACCEPTED GREEN); archive:
  `ECOS-F/state/active-tranche-ECOS-F-17-closed.md`
Location (programme records):
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-18-Trust-Service-Registry/`
Instrument receipt directories:
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-18-*/`
Results location: `tests/results/ECOS/ECOS-F/Tranche-18-Trust-Service-Registry/`

## Entry Conditions (ENT-01..ENT-10 — per OPENING-01 §2)

| Gate | Requirement | State | Evidence |
|---|---|---|---|
| ENT-01 | F:17 formally CLOSED | MET | `717120cd` (F17-CL-01..12 12/12 PASS); Authority review `16836734` ACCEPTED GREEN |
| ENT-02 | WS-G formally CLOSED | MET | `0a258bbe` (WSG-CL-01..10 10/10 PASS); recorded, not inferred |
| ENT-03 | Accepted closure evidence and commits present | MET | Full chain in git log: `9bbb164c` → `ed89851f` → `c25269c4` → `0a258bbe` → `717120cd` → `16836734` |
| ENT-04 | Lattice preservation baseline unchanged | MET | Lattice HEAD `d50c2f8` == tag `ecos-f17-wsg-accepted-preservation-baseline`; no lattice writes |
| ENT-05 | WS-S and WS-I successor routing verified | MET | Ratified at F:17 closure and accepted at `16836734`: WS-S → F:18 Trust Fabric; WS-I → F:18 Distributed Registry and Mesh |
| ENT-06 | P5-D accepted; P5-R remains governance-gated | MET | P5-D accepted (SCD-D1..D10); P5-R NOT RELEASED (OPENING-01 §3.2) |
| ENT-07 | DP/ISR/DR/CF-PFR obligations intact | MET | DP-6/DP-10, ISR-1..5, DR-1..10, CF-PFR-1, DP-4 preserved; mapped in F18-D7 |
| ENT-08 | Protected surfaces and thirteen pauses preserved | MET | Pause inventory of record (#9 protects `docs/adr/`); none lifted; no protected surface touched |
| ENT-09 | HEAD, branch, working tree and scratch inventoried | MET | Chorais HEAD `16836734` (main) at receipt; tracked tree clean; 21 pre-existing scratch entries preserved |
| ENT-10 | No superseding Authority conflict | MET | No Authority act between `16836734` and receipt conflicts with the opening |

## Binding Opening Boundaries

- Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.
- P5-R implementation blocked until the minimum secure-service contract
  (MSS-01..MSS-10) is specified (F18-D4) and separately Authority-accepted.
- WS-I implements the accepted Distributed Registry ADR architecture
  (ADR-0151..0159); no simplified node-discovery registry; `lattice://`
  illustrative only, no final addressing syntax authorised.
- Storage separation: Identity Store / Authority Store / Knowledge Store;
  credential material never enters knowledge records or Engrams.
- No test-mode authority bypass; test framework fails closed (R-18-2).
- ECOS-G/H/I/J and RC boundaries preserved; ECOS-G NOT opened/chartered.
- No product implementation, CLI change, test-framework change,
  security-policy mutation or protected-surface modification authorised by
  the opening or by F18-0.
- All thirteen standing pauses UNLIFTED; no inherited concern silently
  retired or activated.

## Dated Additive Record

### 2026-12-24 — AUTHORITY REVIEW OF THE ECOS-F:18 OPENING AND F18-0 DESIGN RECORDED:

**Review recorded verbatim** at
`Tranche-18-Trust-Service-Registry/AUTHORITY-REVIEW-ECOS-F-18-OPENING-AND-F18-0-DESIGN-RECEIPT-01.md`
(executor receipt determinations included). **Disposition: GREEN / ACCEPT OPENING
AND DESIGN / RATIFY SECURITY ARCHITECTURE DIRECTION / IMPLEMENTATION RESERVED.**

- **Opening and design ACCEPTED** as three distinct activities: F:18 opening
  (`71c160bc`, ENT 10/10) · F18-0 design (`0fcfc303`, 26/26 PASS) · CLI-SEC
  assessment (`db8266ce`, 12/12 PASS). Records historically intact; additive
  acceptance recording only — no supersession of any accepted record.
- **Architecture determinations (governing design baseline of record):** WS-S —
  identity/authority/knowledge storage logically separate; Argon2id preferred
  (D-1); user and service principals distinct; direct vs delegated execution
  separate authority modes (D-2); authentication establishes identity,
  governance evaluates authority. P5-R — **MSS-01..10 ACCEPTED AS DESIGN
  BASELINE; design prerequisite DISCHARGED; P5-R implementation NOT RELEASED**;
  contract must be verified through implementation tests before network
  exposure is accepted. WS-I — ADR-governed Distributed Registry design
  ACCEPTED; U-1..U-4 remain visible and must be dispositioned before affected
  implementation slices.
- **CLI-SEC Option C RATIFIED** (L1 in-process credential-free · L2 ephemeral
  governed principals · L3 real security enforcement · L4 anonymous only where
  the accepted contract permits); TS-01..16 remain binding future requirements;
  risks R-1..R-7 remain CARRIED — acceptance is not remediation; R-1
  (WS_D_LLM_* LAN-IP default egress) keeps its F18-1 corrective destination.
- **CLI/CI successor: RETAINED / REQUIRE DEDUPLICATED ISSUANCE** — future
  commission reuses CLI-SEC-D1..D7 as baseline, focuses on CI-SEC-01..12 and
  TM-01..16, establishes ~/.lattice / --profile architecture, reconciles
  TS-01..16 with PROF-01..12; CLI-SEC instrument remains accepted and
  historically intact; no silent supersession.
- **Sequencing of record:** F18-0 ACCEPTED GREEN; F18-1..F18-5 NOT RELEASED;
  CLI/CI successor DRAFT / NOT ISSUED. Next appropriate implementation
  candidate: F18-1 (WS-S identity, credential and service-account
  foundations), whose commission should incorporate MSS-01..10, the WS-S
  storage-separation requirements, the accepted Option C architecture, the
  R-1 egress concern, relevant security-negative tests and explicit
  protected-surface gates.
- **Executor governance note:** the review's next-controlled-action
  recommendations (record acceptance; prepare F18-1 commission; prepare
  CLI/CI successor commission) are RECORDED, NOT executed — instrument
  drafting and issuance remain Authority acts; no F18-1 implementation and no
  CLI/CI successor execution authorised by this review.

**Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN; F18-1..F18-5
NOT RELEASED; CLI/CI successor DRAFT / NOT ISSUED; ECOS-G NOT opened/chartered;
thirteen standing pauses UNLIFTED. Session-log §4; tranche-map
`:18-opening-review-01`; registry refresh-473 (row unchanged — review
recording only). NO remote push; STOP at Authority review — awaiting F18-1
and/or the deduplicated CLI/CI successor commission if issued.

### 2026-12-24 — AUTHORITY ACKNOWLEDGEMENT RECORDED; F18-1 IMPLEMENTATION
COMMISSION RESERVED AS DRAFT / NOT ISSUED:

**Authority acknowledgement recorded verbatim** at
`Tranche-18-Trust-Service-Registry/AUTHORITY-ACK-ECOS-F-18-REVIEW-RECORDING-RECEIPT-01.md`
— **Disposition: GREEN / ACCEPT AUTHORITY REVIEW RECORDING / IMPLEMENTATION
RESERVED.** Confirms the review recording at `0e6a54d3` and the confirmed
programme-state table (ECOS-F:18 OPEN / ACTIVE · F18-0 ACCEPTED GREEN · WS-S
architecture RATIFIED · P5-R MSS-01..10 ACCEPTED as design baseline · WS-I
ADR architecture ACCEPTED, U-1..U-4 reserved · CLI-SEC Option C RATIFIED ·
F18-1..F18-5 NOT RELEASED · CLI/CI successor DRAFT / NOT ISSUED · ECOS-G NOT
OPENED / NOT CHARTERED). Expressly: **"the accepted design does not
constitute implementation authority."** Ten outstanding obligations bind all
future implementation planning (WS-S identity/credential/service-account
foundations; storage separation; Argon2id and governed credential lifecycles;
direct vs delegated execution; MSS-01..10; Option C; R-1..R-7 incl. LAN-IP
egress; TS-01..16; U-1..U-4 for affected registry slices; thirteen pauses and
protected-surface restrictions).

**F18-1 Implementation Commission and Acceptance Checklist recorded verbatim
as DRAFT / NOT ISSUED / RESERVED** at
`Tranche-18-Trust-Service-Registry/DRAFT-AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-RESERVED-01.md`
— Instrument 1 AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01
(DRAFT / NOT ISSUED) + Instrument 2 AUTHORITY-ECOS-F-18-F18-1-ACCEPTANCE-CHECKLIST-01
(DRAFT / BINDING UPON COMMISSION ISSUANCE). Final disposition in the draft:
**"F18-1: DRAFT / READY FOR AUTHORITY ISSUANCE."** Execution trigger is formal
issuance (§1.2; §12 "Record F18-1 as RELEASED / IN EXECUTION") — NOT performed.
Reserved content: scope F18-1-A..F18-1-E (storage separation; Argon2id
lifecycle; API-key/PAT foundations; first-class service accounts;
fail-closed authentication, no privileged anonymous fallback); Option C reuse
with ~/.lattice / --profile / CI-credential / CLI-migration excluded (CLI/CI
successor); R-1 `WS_D_LLM_*` LAN-IP egress corrective destination (bounded
correction; broader change = STOP); milestones F18-1.0..F18-1.4; gates
F18-1-AC-01..20; 28-case test matrix (ID/PW/KEY/SA/GOV/REG); deliverables
F18-1-D1..D8; §11 material-conflict STOP conditions; SEC-01..16 / TS-01..16
crosswalk without duplicated tests. Drafting performed by the Authority — the
prior "prepare the F18-1 commission" recommendation is thereby satisfied of
record.

**Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN; acknowledgement
RECORDED; **F18-1 DRAFT / RESERVED PENDING ISSUANCE — NOT RELEASED, NOT
EXECUTED**; F18-2..F18-5 NOT RELEASED; CLI/CI successor DRAFT / NOT ISSUED;
ECOS-G NOT opened/chartered; thirteen pauses UNLIFTED; lattice untouched
`d50c2f8`. Session-log §5; tranche-map `:18-f18-1-draft-01`; registry
refresh-474 (row unchanged — acknowledgement + draft recording, no lifecycle
change). NO remote push; STOP at Authority review — awaiting formal issuance
of F18-1 and/or the deduplicated CLI/CI successor commission as separate
Authority acts.

### 2026-12-24 — F18-1 COMMISSION AND CHECKLIST FORMALLY ISSUED — F18-1 RELEASED / IN EXECUTION:

**Authority release recorded verbatim** at
`Tranche-18-Trust-Service-Registry/AUTHORITY-ECOS-F-18-F18-1-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-RECEIPT-01.md`
— **AUTHORITY-ECOS-F-18-F18-1-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-01,
ISSUED / OPERATIVE. Disposition: ACCEPT F18-1 COMMISSION AND CHECKLIST /
FORMALLY ISSUE BOTH / AUTHORISE F18-1.0 THROUGH F18-1.4 / STOP AT MILESTONE
RETURN.** Both instruments — AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01
and AUTHORITY-ECOS-F-18-F18-1-ACCEPTANCE-CHECKLIST-01 — are now **ISSUED /
BINDING / OPERATIVE**, linked to their unchanged draft texts (reserved-draft
record remains historical evidence; no text modified). **Entry conditions
REL-01..REL-10 verified 10/10 PASS** (chorais HEAD `c02675bb`; draft file
byte-unchanged; thirteen pauses UNLIFTED; 21 scratch / 0 tracked changes;
no conflicting later act).

**F18-1 is RELEASED / IN EXECUTION.** F18-1.0 (entry baseline, implementation
impact, contract verification) → F18-1.1 (identity storage, principal
lifecycle, separation) → F18-1.2 (password hashing, reset, credential
lifecycle) → F18-1.3 (API keys, PATs, service accounts) → F18-1.4 (security
integration, regression, preservation) are authorised with routine
progression; deliverables F18-1-D1..D8; 20 gates F18-1-AC-01..20; 28-case
matrix; GREEN requires 20/20 evidenced PASS with no unexplained regression
and no security-negative test weakened. Security boundaries binding: storage
separation; Argon2id + unique salts; governed reset/expiry/rotation/revocation;
scoped API keys/PATs; first-class service principals; no arbitrary
impersonation; authentication distinct from governance-evaluated authority;
attribution; no secret leakage; fail-closed. R-1 egress correction bounded to
the commission's corrective test (broader provider-policy redesign = STOP).
Exclusions binding: no F18-2..F18-5, no ECOS-G, no CLI/CI successor work, no
~/.lattice profile management, no pause lift.

**Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN · **F18-1
RELEASED / IN EXECUTION** · F18-2..F18-5 NOT RELEASED · CLI/CI successor NOT
ISSUED · ECOS-G NOT opened/chartered · thirteen pauses UNLIFTED. Session-log
§6; tranche-map `:18-f18-1-release-01`; registry refresh-475. Per-path
staging; local commits (chorais governance lane + lattice implementation
lane); NO remote push; STOP at F18-1 milestone return.

### 2026-12-24 — F18-1 IMPLEMENTATION EXECUTED — MILESTONE RETURN GREEN:

**F18-1.0..F18-1.4 complete; 20/20 acceptance gates PASS; milestone return
GREEN; STOP at Authority review.**

- **Lattice lane** (local commits over intact baseline `d50c2f8`, tag
  `ecos-f17-wsg-accepted-preservation-baseline`): `48b055d` — WS-S identity,
  credential and service-account foundations (F18-1-A..E): `internal/identity`
  adds principal kinds/lifecycle (service principals require owner ≠ self +
  purpose; deactivation terminal with stable identifiers), file-backed
  IdentityStore with `EnforceStorageSeparation`, closed identity class set,
  restrictive permissions and a fixed-struct append-only audit stream with no
  secret-accepting field; Argon2id PHC passwords (unique crypto/rand salts,
  versioned work factors, needsRehash migration signal); 256-bit reveal-once
  `latt_` credentials with verifier-only SHA-256 storage, mandatory expiry,
  explicit scopes, rotation bounded by original expiry, terminal revocation;
  `Authenticate` folding all failure paths into ONE uniform typed ET-1 refusal
  (no state oracle) with an authority-free `AuthContext` (WS-B-3 structural:
  Identity = Declared · Attribution = Recorded · Authority = Governance
  Evaluated) and `ModeOnBehalfOfUser` refused everywhere (F18-2 scope); 37
  identity tests incl. 3 in an external `identity_test` package driving a real
  `operator` session (governance-negative GOV-01/GOV-02/ID-04). `f3edf0e` —
  R-1 LAN-IP egress correction: `llmEndpointDefault` retired;
  undeclared-endpoint configuration fails closed naming `WS_D_LLM_ENDPOINT`
  (explicit configuration preserved; intentional documented posture change;
  tests updated, never weakened; REG-03).
- **Regression:** full suite at `f3edf0e` = 3629 PASS / 3 SKIP / 1 FAIL — the
  failure (`TestAbsenceGoldenEstate`) is **standing, verified pre-existing at
  pristine baseline `d50c2f8`** (AB-3 excluded-plane "stem federat",
  `internal/iceberg`); carried for Authority adjudication, not an F18-1
  regression; no new failures. Zero `docs/adr/` / `tests/results/**` paths
  touched; thirteen pauses UNLIFTED.
- **Governance lane:** F18-1-D1..D8 recorded at
  `ECOS-F/AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01/`
  (D6: 28/28 matrix dispositioned + SEC-01..16/TS-01..16 crosswalk with open
  destinations — SEC-08/09 → F18-2, TS-12 → CLI/CI successor, TS-15 →
  F18-3/P5-R; D7: 20/20 gates PASS → GREEN with standing-failure note).
- **Posture:** ECOS-F:18 OPEN · ACTIVE · **F18-1 IMPLEMENTATION COMPLETE —
  MILESTONE RETURN GREEN, STOP AT AUTHORITY REVIEW** · F18-2..F18-5 NOT
  RELEASED · CLI/CI successor DRAFT / NOT ISSUED · ECOS-G NOT
  opened/chartered. Session-log §7; tranche-map `:18-f18-1-milestone-01`;
  registry refresh-476 (ECOS row unchanged). Per-path staging; local commits;
  NO push; **STOP — awaiting Authority review of the F18-1 milestone return;
  no F18-2 or CLI/CI successor work commenced.**

### 2026-12-24 — CLI/CI-1 COMMISSION AND CHECKLIST DIRECTION RECORDED VERBATIM — CLI/CI-1 RELEASED /
  IN EXECUTION:

**AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE) + the ISSUED /
  BINDING CLI/CI-1 Implementation Checklist and Test Matrix direction recorded verbatim; CLI/CI-1
  RELEASED / IN EXECUTION; STOP at CLI/CI-1 milestone return.**

- **Recorded verbatim** at Tranche-18-Trust-Service-Registry/: `CLI-CI-1-COMMISSION-INSTRUMENT-RECORDED-VERBATIM-01.md`
  + `CLI-CI-1-CHECKLIST-AND-TEST-MATRIX-DIRECTION-RECORDED-VERBATIM-01.md`; receipt determinations and
  entry-baseline verification at `AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-RECEIPT-01.md`.
- **Disposition of the commission:** AUTHORISE CLI/CI-1 IMPLEMENTATION / CLI/CI-2 RESERVED / NO FURTHER
  ROUTINE AUTHORITY RELEASE REQUIRED / STOP AT MILESTONE RETURN. Authorised implementation: `~/.lattice`
  profile architecture; global `--profile` selection; developer-specific test identities; CI ephemeral
  profiles and isolation; binding CI-SEC-01..12 (STOP on unavailable external identity service rather
  than hard-coded secret or bypass); stages CLI/CI-1.0..1.5 with routine progression.
- **Threat model first:** TM-01..16 completed BEFORE security-sensitive implementation; each threat needs
  mitigation, residual-risk classification and verification test; unresolved HIGH/CRITICAL residual risk
  on an implemented surface = Authority adjudication before that surface's implementation proceeds.
- **Acceptance framework:** 18 gates CLI1-AC-01..18; 61 checklist items CK-01..61 ("Do not mark an item
  PASS merely because its design exists"); 52-case matrix (PROF-01..12, CI-T01..12, NEG-01..12,
  CLI-T01..08, REG-T01..08); TS-01..16 crosswalk — **TS-15 (real authenticated CLI-to-service
  integration) DEFERRED to CLI/CI-2 / F18-3 and must not be reported passing during CLI/CI-1**;
  TM-01..16 linked to verification evidence; GREEN = 18/18 + all items + all cases + no unresolved
  HIGH/CRITICAL on implemented surfaces + no unexplained regression + no weakened security-negative test
  + no unauthorised protected-surface change; `TestAbsenceGoldenEstate` remains carried, never waived or
  silently counted as passing.
- **Entry baseline verified** (receipt evidence table): F18-0 `0fcfc303` 26/26 ACCEPTED GREEN; F18-1
  ACCEPTED GREEN (lattice `48b055d` + `f3edf0e` over intact `d50c2f8`; 20/20 gates recorded); CLI-SEC
  `db8266ce` 12/12 with D1..D7 reused by reference, not repeated (AC-02); Option C RATIFIED; MSS-01..10
  ACCEPTED; thirteen pauses UNLIFTED; lattice scratch 27 unchanged; chorais scratch 22 = 21 recorded +
  **ONE flagged new untracked** (`F18-1-ALL_DELIVERABLES.md` in the F18-1 deliverable dir, preserved
  untouched, flagged for Authority review as unattributed); no superseding conflict.
- **Predecessor reconciliation (§1.2 / CK-02, CK-03):** executed CLI-SEC instrument INTACT / NOT
  superseded; earlier reserved draft `AUTHORITY-ECOS-F-18-CLI-CI-CREDENTIAL-AND-TEST-ISOLATION-ASSESSMENT-01`
  verified NOT RECORDED in chorais and NEVER ACTIVATED — superseded as a proposed commissioning approach
  by the issued successor's own text, nothing rewritten, no silent supersession; the Authority's
  profile-architecture proposal (~/.lattice, --profile, developer/CI profiles, PROF-01..12) was
  incorporated before issuance and is operative inside the recorded commission.
- **CI posture honesty pre-committed (CK-05, CI-T01..12):** no CI workflow exists in the lattice
  repository (no `.github/`, zero workflow files verified at entry) — CI-SEC safeguards that would live
  in workflow configuration are dispositioned as application-level controls plus specifications for
  future CI adoption, never claimed implemented-in-CI; no workflow file created without that being an
  intentional recorded in-scope decision with negative-path evidence.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN · F18-1 ACCEPTED GREEN · **CLI/CI-1
  RELEASED / IN EXECUTION — STOP AT MILESTONE RETURN** · CLI/CI-2 RESERVED for F18-3 · F18-2..F18-5 NOT
  RELEASED · ECOS-G NOT opened/chartered · thirteen pauses UNLIFTED. Session-log §8; tranche-map
  `:18-cli-ci-1-release-01`; INDEX refresh 477 (ECOS row unchanged). Per-path staging; local commits;
  NO push; **STOP — implementation executes under the issued commission; next routine gate is the
  CLI/CI-1 milestone return.**

### 2026-12-24 — CLI/CI-1 IMPLEMENTATION EXECUTED — MILESTONE RETURN GREEN:

- **CLI/CI-1.0..1.5 executed in full under the issued commission AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE) and its ISSUED / BINDING checklist-and-test-matrix direction. Milestone return: GREEN — STOP at Authority review.**
- **Lattice implementation lane** — one local commit on top of the F18-1 baseline (`48b055d` + `f3edf0e`),
  preservation baseline `d50c2f8` and tag intact; NO push; commit-integrity correction of record — the
  initial `9b3924a` staged only 2/5 `internal/profile` files and was **amended to `4d149ff`
  (`4d149ffa6e433111f029e23dd46e535051e1fc2c`) with all eight implementation paths** (8 files, 1968
  insertions), verified by clean-`git worktree` `go build ./...` + both targeted suites ok; no content
  change beyond the three missing files:
  - **`4d149ff` — secure profile foundation and CLI profile selection (CLI/CI-1.1..1.3).** New
    `internal/profile` package: `~/.lattice` default user-local root with a `LATTICE_HOME` override
    accepted verbatim as the root plus path-traversal containment (CK-17/PROF-11 — override cannot
    escape its boundary); named profiles outside the repository by default; 0600 non-secret metadata
    separated from 0600 secret material and from identity records (per-profile IdentityStore at
    `<root>/identities/<name>` reusing the F18-1 `internal/identity` store); profile names are identity
    context, never authority (KindUser per profile, fixed test scope `lattice:test`, test environment,
    720h default expiry, deterministic `PrincipalID(name)` across roots with isolation over
    credential/secret material); create/delete/list with delete refusing without `-yes` and never
    touching unrelated profiles; missing/malformed/revoked/suspended/expired all FAIL CLOSED with typed
    ET-1 refusals — no silent fallback, no implicit privilege elevation, no default profile (without
    `--profile`, commands run exactly as before). CLI (`cmd/lattice/profile.go` + `main.go`): global
    `lattice profile` family + global `--profile` in dispatch; established exit-code convention
    (usage 2, runtime refusal 1 `LATTICE: FAIL (profile): %v`); secrets never printed (reveal-once).
    Developer test identities: crypto-secure reveal-once `latt_` credentials, independent CredentialID
    per profile (TestCrossDeveloperIsolation — A's credential cannot authenticate against B's store);
    expiry/rotation/revocation inherited from F18-1.
  - **CI posture honesty (CLI/CI-1.4, CK-04/05):** no CI workflow exists in lattice (no `.github/`,
    zero workflow files verified at entry) — CI-SEC-01..12 dispositioned at application level plus a
    BINDING CI-ADOPTION SPECIFICATION (`ECOS-F18-CLI1-CI-SEC-SAFEGUARDS-RECONCILIATION-01.md`); CI
    execution evidence NOT claimed — PROF-09/PROF-10 and CI-T01..12 dispositioned spec-bound; TS-15 and
    CLI-T02 DEFERRED to CLI/CI-2 / F18-3, never reported passing.
- **Threat model first (CLI/CI-1.0, AC-03):** TM-01..16 completed BEFORE security-sensitive
  implementation (`ECOS-F18-CLI1-THREAT-MODEL-TM01-16-01.md`); residual register R-CLI1-1..4 (MEDIUM /
  MEDIUM→LOW / MEDIUM / LOW-now-HIGH-if-CI-adopted) — **no HIGH/CRITICAL residual risk on any
  implemented surface**; mitigation verification at `ECOS-F18-CLI1-THREAT-MITIGATION-CROSSWALK-01.md`
  (per-threat verification columns + 9-group rollup).
- **Evidence corpus (CLI1-D1..D8 + three named artefacts):** six files at
  `ECOS-F/AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01/` — THREAT-MODEL-TM01-16-01
  (D2) · IMPLEMENTATION-CHECKLIST-01 (**CK-01..61: 49 PASS + 12 PASS/DISPOSITIONED spec-bound, 0
  FAIL/BLOCKED**) · ACCEPTANCE-TEST-MATRIX-01 (**52/52: PROF 10 PASS + 2 DISPOSITIONED, CI-T 5 PASS + 7
  DISPOSITIONED, NEG 12/12 PASS, CLI-T 7 PASS + 1 DEFERRED, REG 8/8 PASS; TS-01..16 crosswalk with
  TS-15 DEFERRED**) · THREAT-MITIGATION-CROSSWALK-01 · CI-SEC-SAFEGUARDS-RECONCILIATION-01 (D5) ·
  DELIVERABLES-INDEX-01 (§3 **AC-01..18 = 18/18 PASS**; §4 CLI/CI-2 handover; §5 **GREEN return**).
  Disposition vocabulary: PASS / DEFERRED / DISPOSITIONED (spec-bound; never claims CI-execution
  evidence).
- **Regression:** targeted `GOPROXY=off go test ./cmd/lattice ./internal/profile` ok; vet/gofmt/`-race`
  clean. Full suite `GOPROXY=off go test ./... -v` at `4d149ff`: **1831 top-level = 1827 PASS / 3 SKIP
  (gated live-LLM, attributed) / 1 FAIL** — the standing `TestAbsenceGoldenEstate`, carried under its
  governing authority, NOT waived/deleted/silently passing; 1657 subtests all passing; no new
  regression; no security-negative test weakened; `docs/adr/` and `tests/results/**` untouched
  (REG-T05/T06 by diff).
- **Recording:** session-log §9; tranche-map `:18-cli-ci-1-milestone-01`; INDEX refresh 478 (ECOS row
  unchanged). `cli1-evidence/` removed from lattice after the copy; lattice scratch returns to the
  pre-existing set (implementation paths now tracked); chorais scratch 22 preserved incl. the flagged
  `F18-1-ALL_DELIVERABLES.md` (remains flagged, untouched). Per-path staging; local commit; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN · F18-1 ACCEPTED GREEN · **CLI/CI-1
  IMPLEMENTATION COMPLETE — MILESTONE RETURN GREEN, STOP AT AUTHORITY REVIEW** · CLI/CI-2 RESERVED for
  F18-3 (handover in DELIVERABLES-INDEX §4) · F18-2..F18-5 NOT RELEASED · ECOS-G NOT opened/chartered ·
  thirteen pauses UNLIFTED · lattice `4d149ff` (3 commits over intact `d50c2f8`) · chorais at `99d6a765`
  + this recording. **STOP — no F18-2..F18-5, CLI/CI-2, or ECOS-G work authorised or commenced.**

### 2026-12-24 — AUTHORITY REVIEW OF THE CLI/CI-1 MILESTONE RECORDED — CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS:

- **Disposition of record:** GREEN / ACCEPT CLI/CI-1 WITH CARRIED QUALIFICATIONS / IMPLEMENTATION COMPLETE / CLI/CI-2 RESERVED. Combined Authority transmission recorded verbatim at Tranche-18-Trust-Service-Registry/
  `AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-AND-F18-2-DRAFT-RECORDED-VERBATIM-01.md` (review header → F18-2 commission Instruments 1–3 → review body §1..8) with receipt at
  `AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-RECEIPT-01.md`.
- **Acceptance:** CLI1-AC-01..18 = 18/18 PASS · checklist 61/61 · matrix 52/52 · TM-01..16 complete · zero new regressions · zero protected-surface violations · lattice `4d149ff` accepted as the definitive
  implementation record · preservation (tag `d50c2f8`, ADRs, pauses, scratch) verified intact.
- **CI safeguards — qualified acceptance of record:** CI-SEC-01..12 **ACCEPTED AS RECONCILED, NOT CERTIFIED AS RUNNING CI CONTROLS** (no CI workflow exists; controls are binding prerequisites for
  future CI adoption, never representable as operational CI controls).
- **Deferred obligations:** TS-15 (real authenticated CLI-to-service integration) and CLI-T02 (protected commands require valid profiles) DEFERRED to CLI/CI-2 / F18-3 — never passing during CLI/CI-1.
- **Regression:** 1827 PASS / 3 SKIP / 1 standing failure (`TestAbsenceGoldenEstate` — attributed, unwaived, carried) + 1657 subtests; no new regression.
- **Threat model:** TM-01..16 accepted with R-CLI1-1..4 dispositions; R-CLI1-4 LOW-now-HIGH-if-CI-adopted — **reassessment required before CI adoption or authenticated service exposure.**
- **Recording authorisation (review §7) EXECUTED:** receipt + state-lane updates + local per-path commit; F:17 baseline tag intact; thirteen pauses UNLIFTED; NO push.
- **F18-2 DRAFT RESERVED:** three F18-2 instruments (delegation and Trust Fabric commission + acceptance checklist + test matrix) recorded verbatim — **DRAFT / NOT ISSUED / RESERVED**; execution trigger
  = formal issuance; the commission's "Recommended next action" is an Authority next action, NOT executed; **no F18-2.0 work commenced; no lattice changes this session.** Baselines for eventual
  issuance verification: F18-0 `0fcfc303` · F18-1 `48b055d`+`f3edf0e` · CLI/CI-1 `4d149ff` · governance `29dfa3d2`+`69d54804`.
- **Scratch delta receipt:** chorais scratch 23 = 22 recorded + ONE flagged new untracked `F18-CLI-ALL_DELIVERABLES.md` (external provenance aggregate of the recorded `ECOS-F18-CLI1-*` corpus;
  preserved untouched, flagged for Authority adjudication, consistent with the still-flagged `F18-1-ALL_DELIVERABLES.md` precedent).
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN · F18-1 ACCEPTED GREEN · **CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS (recorded)** · CLI/CI-2 RESERVED for F18-3 ·
  **F18-2 DRAFT / RESERVED pending formal issuance** · F18-2..F18-5 NOT RELEASED · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED. **STOP — awaiting the F18-2 issuance act; no F18-2
  execution performed.**

### 2026-12-24 — F18-2 IMPLEMENTATION RELEASE ISSUED — F18-2 RELEASED / IN EXECUTION:

- **Disposition of record:** ISSUED / OPERATIVE — ACCEPT F18-2 COMMISSION AND ACCEPTANCE INSTRUMENTS / FORMALLY ISSUE ALL THREE / AUTHORISE F18-2.0 THROUGH F18-2.5 / STOP AT MILESTONE RETURN.
  Release recorded verbatim at Tranche-18-Trust-Service-Registry/
  `AUTHORITY-ECOS-F-18-F18-2-IMPLEMENTATION-RELEASE-RECORDED-VERBATIM-01.md` with receipt/REL verification at
  `AUTHORITY-ECOS-F-18-F18-2-IMPLEMENTATION-RELEASE-RECEIPT-01.md`.
- **Issuance:** the three F18-2 draft instruments (DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 + ACCEPTANCE-CHECKLIST-01 +
  TEST-MATRIX-01) are **ISSUED / BINDING / OPERATIVE without modification**; the draft record at `74f6b95d` is preserved untouched as historical evidence.
- **Entry conditions REL-01..11: all eleven PASS** (verified before any product change) — ECOS-F:18 OPEN/ACTIVE; F18-0 `0fcfc303`; F18-1 `48b055d`+`f3edf0e`;
  CLI/CI-1 `4d149ff`; drafts unchanged at `74f6b95d`; chorais HEAD equals the cited draft recording commit; MSS-01..10 accepted; WS-B-3 binding;
  protected surfaces + thirteen pauses unchanged; inventory clean (chorais 23 = 21 recorded + 2 flagged aggregates; lattice 27); no superseding conflict.
- **F18-2 RECORDED AS RELEASED / IN EXECUTION** — stages F18-2.0..2.5 authorised with routine progression: entry baseline/contract map/threat
  assessment → delegation records and lifecycle → delegation-chain validation and authority intersection → direct/delegated execution and attribution →
  trust evaluation, attestation and revocation → security integration, regression and preservation.
- **Binding acceptance framework:** 20 gates F18-2-AC-01..20 · 46 CK items · 48 test cases (DEL/CHAIN/EXEC/TRUST/SEC2/REG2) · F18-2-D1..D8 at
  `ECOS-F/AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01/` · GREEN = 20/20 evidenced PASS + no unexplained regression +
  no unauthorised protected-surface change + no weakened security-negative test + complete successor/risk attribution.
- **Binding security constraints:** delegation records in the authority/trust domain, never the knowledge store; effective authority ≤
  intersection(delegator's current authority, every delegation scope, credential scope, resource policy); no anonymous/self-authorising delegation;
  bounded chains + cycle detection + scope/expiry intersection + revocation propagation; execute-as-service vs execute-on-behalf-of-user with full
  attribution; service keys cannot impersonate arbitrary users; trust decisions attributable/explainable, never a single unqualified Boolean;
  fail-closed everywhere; secrets excluded from trust/knowledge/audit/replay; governance refusal precedence preserved.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1 ACCEPTED GREEN · CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS · **F18-2 RELEASED /
  IN EXECUTION** · F18-3..F18-5 NOT RELEASED · CLI/CI-2 RESERVED for F18-3 · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED.
  Per-path staging; local commit; NO push. **Next Authority gate: the F18-2 milestone return — STOP at that review.**

### 2026-12-24 — F18-2 IMPLEMENTATION EXECUTED — MILESTONE RETURN RED — MATERIAL-CONFLICT STOP §16:

- **Disposition of record: RED / MILESTONE RETURN COMPLETE / §16 MATERIAL-CONFLICT STOP — STOP AT AUTHORITY REVIEW.**
- **Implementation:** new lattice package `internal/trustfabric/` (9 files, 3005 lines) — delegation lifecycle (governed issuance/expiry/revocation, AT-DELEGATION), bounded delegation chains (depth bound `MaxDelegationChainDepth`, cycle detection, scope/expiry intersection, revocation propagation), effective authority ≤ intersection(delegator's current authority, every delegation scope, credential scope, resource policy), direct (execute-as-service) vs delegated (execute-on-behalf-of-user) execution with full calling-service/credential/delegating-principal/acting-principal attribution, Trust Fabric foundations (Service/System/Trust Exchange/L2L/Provider Trust, attestation, trust policies, 5-component TrustDecision, uniform refusal suffix `delegated execution refused: the presented execution context is not accepted`) — committed as `e6ed43b` (per-path staging, local only, NO push); **zero modifications to existing lattice files**.
- **Evidence of record:** trustfabric 40 tests = 39 PASS + SEC2-01 FAIL/BLOCKED; full suite 1871 top-level = 1866 PASS / 3 SKIP / 2 FAIL + 1657 subtests PASS (F:18 baseline 1831 top = 1827/3/1 + 1657) — failures: SEC2-01 (blocker, attributed) + standing `TestAbsenceGoldenEstate` (AB-3, unwaived); zero unexplained regressions; `gofmt`/`go vet` clean.
- **Acceptance:** 19/20 gates PASS · 45/46 CK PASS · 47/48 matrix PASS · REG2-01..08 dispositioned via the full regression. **AC-13 / CK-34 / SEC2-01 BLOCKED — never weakened.**
- **§16 material-conflict STOP — the defect:** accepted F18-1 `VerifyPassword` (`internal/identity/password.go`) conflates verification success with the needsRehash signal: a **correct** password hashed under `DefaultPasswordParams` (64MiB/t3/p2, the production of record) returns `(false, nil)` — byte-identical to a wrong password; the API cannot express verification success. F18-1 tests PW-02/03/04 mask it by hashing with sub-default params (8MiB/t1/p1). No production callers (grep-verified, tests only); latent for F18-2, material for F18-1-B "Password verification" and F18-3+ password wiring. Repro: `GOPROXY=off go test ./internal/trustfabric -run 'TestSEC201' -v` → `lifecycle_test.go:44: the reset password must verify`.
- **Zed did not fix it:** `internal/identity` is an accepted F18-1 surface preserved by construction; the only in-scope "fix" would be weakening SEC2-01 to sub-default params, which is forbidden. **Zero changes to `internal/identity`.**
- **Deliverables recorded:** F18-2-D1..D8 + `ECOS-F18-F18-2-IMPLEMENTATION-CHECKLIST-01.md` at `ECOS-F/AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01/`; D7 §3 carries the three-option Authority decision (ratify RED attributions / bounded corrective instrument on the R-1 precedent / alternative disposition e.g. AMBER-with-carried-defect).
- **Scratch receipt:** chorais scratch 23 pre-existing entries preserved (incl. both flagged `*ALL_DELIVERABLES.md` aggregates) + the new 9-file F18-2 instrument corpus; lattice 27 scratch untouched; protected surfaces (docs/adr/, tests/results/**, pins), F:17 baseline tag `d50c2f8` and thirteen pauses intact.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1 ACCEPTED GREEN · CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS · **F18-2 EXECUTED — MILESTONE RETURN RED — STOP** · F18-3..F18-5 NOT RELEASED · CLI/CI-2 RESERVED for F18-3 · ECOS-G NOT OPENED / NOT CHARTERED. Per-path staging; local commit; NO push. **Next Authority gate: the F18-2 milestone return review — STOP at that review.**

### 2026-12-24 — F18-2 MATERIAL-CONFLICT RETURN REVIEWED — BOUNDED PASSWORD-VERIFICATION CORRECTIVE RELEASE ISSUED:

- **Disposition of record: ISSUED / OPERATIVE — RED RETURN ACCEPTED / MATERIAL DEFECT CONFIRMED / BOUNDED CORRECTIVE IMPLEMENTATION AUTHORISED / F18-2 ACCEPTANCE RESERVED — STOP AT AUTHORITY REVIEW.** Recorded verbatim at
  `ECOS-F/AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01/AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-RECORDED-VERBATIM-01.md` with receipt/verification at
  `AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-RECEIPT-01.md`.
- **Review determinations:** F18-2 RED return ACCEPTED AS ACCURATE (19/20 gates + AC-13 BLOCKED · 45/46 CK · 47/48 matrix · zero unexplained regressions · zero protected-surface violations · no weakened security-negative tests).
  `VerifyPassword` defect CONFIRMED (verification success conflated with needsRehash; correct password under 64MiB/t3/p2 returns `(false, nil)`; F18-1 tests masked it with 8MiB/t1/p1).
- **Corrective scope:** minimal F18-1 password-verification result correction — preferred contract `PasswordVerificationResult{Verified, NeedsRehash}`; separation mandatory (correct ⇒ Verified true, incorrect ⇒ Verified false, rehash independently reported, malformed verifier ⇒ typed failure; a correct password must never be reported incorrect merely because its parameters are current); caller/test inspection first; ambiguous-Boolean retention not permitted merely to avoid a justified API correction.
- **Acceptance framework:** 12 gates PW-COR-01..12 · 12-test matrix PWX-01..12 · GREEN = 12/12 PASS · no reduced-work-factor substitution as sole evidence for production-default correctness.
  Post-correction: SEC2-01 PASS; no new unexplained failures; F18-1/CLI/CI-1/F18-2 populations preserved; `TestAbsenceGoldenEstate` still attributed (outside scope). §7 restrictions binding; broader change ⇒ STOP.
- **Scratch receipt:** chorais scratch 24 = 23 pre-existing + ONE new flagged untracked `F18-2-ALL_DELIVERABLES.md` (external-provenance aggregate referenced by the Authority review §1; preserved untouched, NOT staged, flagged for adjudication alongside the `F18-1`/`F18-CLI` aggregates). Entry baselines verified: lattice `e6ed43b` (tag `d50c2f8` intact, 27 scratch); chorais `5888fa1d`; F18-1 `48b055d` verified as ancestor.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1 ACCEPTED GREEN · CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS · F18-2 RED RETURN ACCEPTED · **CORRECTIVE RELEASE ISSUED / OPERATIVE — EXECUTION COMMENCED** · SEC2-01/CK-34/AC-13 REMAIN BLOCKED UNTIL VERIFIED · F18-2 GREEN ACCEPTANCE RESERVED · F18-3..F18-5 NOT RELEASED · CLI/CI-2 RESERVED for F18-3 · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED. Per-path staging; local commit; NO push. **Next Authority gate: the corrective evidence return — STOP at that review.**

### 2026-12-24 — F18-2 PASSWORD-VERIFICATION CORRECTIVE EXECUTED — CORRECTIVE EVIDENCE RETURN SUBMITTED — STOP AT AUTHORITY REVIEW:

- **Execution of record:** bounded corrective implementation under AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01 (ISSUED / OPERATIVE) complete. Lattice corrective commit `dd87774` (exactly 4 paths: `internal/identity/password.go`, `internal/identity/wsfoundation_test.go`, `internal/identity/password_corrective_test.go` NEW, `internal/trustfabric/lifecycle_test.go`; 235 insertions / 34 deletions; per-path staging; local only, NO push).
- **Corrected contract:** `VerifyPassword` now returns `PasswordVerificationResult{Verified, NeedsRehash}` — correct password under `DefaultPasswordParams` (64MiB/t3/p2) verifies `{true, NeedsRehash: params weaker than defaults}`; incorrect password `{false,false}, nil`; malformed verifier zero result + typed ET-1; Argon2id/PHC/versioned params/unique salts/constant-time compare preserved unchanged. A correct password can never again be reported incorrect merely because its parameters are current.
- **Acceptance: PW-COR-01..12 12/12 PASS · PWX-01..12 12/12 PASS** (production-default evidence mandated; no reduced-work-factor substitution as sole evidence). SEC2-01 UNBLOCKED and PASSING (0.26s; trustfabric 40/40). PW-01..05 reconciled under the corrected contract, never weakened.
- **Regression of record:** 1881 top-level = 1877 PASS / 1 FAIL / 3 SKIP + 1657 subtests. Delta vs F18-2 RED baseline: +10 top-level (PWX), +11 PASS, −1 FAIL (SEC2-01). Sole failure remains `TestAbsenceGoldenEstate` — standing, unwaived, AB-3-attributed, outside corrective scope.
- **F18-2 evidence complete:** 20/20 gates · 46/46 CK · 48/48 matrix dispositioned; zero unexplained regression; zero protected-surface change; no security-negative test weakened. **F18-2 GREEN ACCEPTANCE REMAINS RESERVED for the Authority.**
- **§7 compliance:** no other F18-1 identity changes; no policy/credential-store/delegation/WS-B-3/F18-3..5/CLI-CI-2/ECOS-G/protected-surface/pin/pause changes; STOP condition not triggered.
- **Chorais evidence:** `F18-2-CORRECTIVE-EVIDENCE-REPORT-01.md` at the corrective-release instrument dir. Scratch preserved incl. all flagged `*ALL_DELIVERABLES.md` aggregates — NOT staged. Local commit; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1 ACCEPTED GREEN · CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS · **F18-2 CORRECTIVE EXECUTED — EVIDENCE COMPLETE — RETURN SUBMITTED** · F18-2 GREEN ACCEPTANCE RESERVED FOR THE AUTHORITY · F18-3..F18-5 NOT RELEASED · CLI/CI-2 RESERVED for F18-3 · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED. **Next Authority gate: the F18-2 corrective-evidence review and GREEN acceptance decision — STOP at that review.**

### 2026-12-24 — F18-2 CORRECTIVE EVIDENCE REVIEWED — F18-2 ACCEPTED GREEN / CLOSED — STOP PENDING NEXT AUTHORITY ISSUANCE:

- **Disposition of record:** AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01 (ISSUED / OPERATIVE) — CORRECTIVE ACCEPTED GREEN / F18-2 ACCEPTED GREEN / MILESTONE CLOSED / F18-3 RELEASE RESERVED. Recorded verbatim + receipt at `ECOS-F/AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01/`. The historical RED disposition is superseded by GREEN acceptance and remains preserved, not rewritten.
- **Accepted corrective:** `dd87774` is the definitive corrective implementation; `PasswordVerificationResult{Verified, NeedsRehash}` accepted as a bounded repair to the F18-1 foundation (NOT a reopening of F18-1 scope). SEC2-01 / CK-34 / AC-13 recorded PASS / UNBLOCKED.
- **Accepted F18-2 implementation (combined):** `e6ed43b` + `dd87774`. Acceptance of record: PW-COR 12/12 · PWX 12/12 · F18-2-AC 20/20 · CK 46/46 · matrix 48/48 · zero unexplained regressions · zero protected-surface violations · zero weakened security-negative tests. F18-2 is an implemented Trust Fabric foundation; production federation / network service exposure / distributed registry operations are NOT certified by this acceptance.
- **Regression:** 1881 top = 1877/1/3 + 1657 subtests accepted against the established baseline. `TestAbsenceGoldenEstate` remains AB-3-attributed, unwaived, carried into successor work — F18-2 GREEN is NOT a waiver.
- **Recording chain accepted:** e6ed43b → 5888fa1d → d0541260 → dd87774 → 13ae9b54. Preservation binding: pauses UNLIFTED, surfaces/pins unchanged, scratch preserved, RED evidence intact, local commits, NO push. Flagged `*ALL_DELIVERABLES.md` aggregates untouched — reserved for separate adjudication, status unchanged.
- **Successor boundary:** F18-2 is an accepted dependency for **F18-3: P5-R Secure Service Foundation** (NOT RELEASED). The F18-3 commission must address: authenticated service admission; service-principal authentication; delegated user execution; credential/delegation revocation at service boundaries; effective-authority enforcement; service trust and attestation; secure request attribution; secret-excluding operational evidence; CLI/CI-2 authenticated integration; TS-15 and CLI-T02 deferred acceptance; R-CLI1-4 reassessment before authenticated service exposure. None of these are authorised for implementation by this disposition.
- **Authorisation character: GOVERNANCE-RECORDING ONLY** — no additional Lattice implementation changes (lattice HEAD remains `dd87774`); 6 paths staged per-path; scratch preserved; local commit; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · **F18-2 ACCEPTED GREEN / CLOSED** · F18-3 NOT RELEASED / NEXT CANDIDATE · CLI/CI-2 RESERVED for F18-3 · F18-4/F18-5 NOT RELEASED · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED · standing AB-3 failure CARRIED / NOT WAIVED. **STOP PENDING THE NEXT AUTHORITY ISSUANCE — the F18-3 secure-service implementation commission.**

### 2026-12-24 — IMPLEMENTATION-MOVEMENT GRANT RECORDED — F18-3 COMMISSION PACKAGE DRAFTED / READY FOR ISSUANCE:

- **Grant of record:** Authority postscript recorded verbatim — "Auhtority is granted to move towards implmentation directly" (`...CLOSURE-ADDENDUM-IMPLEMENTATION-MOVEMENT-GRANT-01.md` at the F18-2 closure instrument dir).
- **Conflict adjudication:** grant (later act, same transmission) supersedes disposition §7 STOP for the limited purpose of F18-3 movement; it does NOT constitute an F18-3 commission (none exists; §6 requires the commission to address the eleven successor obligations) and does NOT authorise self-issuance — issuance remains a signed Authority act binding recorded texts (F18-1/F18-2 precedent).
- **Grant executed:** complete F18-3 P5-R Secure Service Foundation package drafted and recorded immediately — `DRAFT-AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-COMMISSION-AND-ACCEPTANCE-RESERVED-01.md`: commission (scope F18-3-A..E: fail-closed admission with R-1 posture projected; F18-1 authentication projection; F18-2 delegated-execution semantics with revocation at the boundary; per-request effective-authority + attribution; CLI/CI-2 activation incl. TS-15, CLI-T02, R-CLI1-4 reassessment) + 20 gates F18-3-AC-01..20 + 44 CK + 46-case matrix (ADM/SVC/DEX/EFF/ATTR/INT/SEC3/REG3). Stages F18-3.0..3.5.
- **Boundaries:** F18-4/F18-5 NOT RELEASED; ECOS-G NOT OPENED; no Lattice changes until issuance (lattice HEAD `dd87774`); pauses binding; standing AB-3 failure carried.
- **Posture:** F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · F18-2 ACCEPTED GREEN / CLOSED · **F18-3 DRAFTED / READY FOR ISSUANCE** · implementation proceeds directly upon issuance to the milestone return. Per-path staging; local commit; NO push.

### 2026-12-24 — F18-3 FORMALLY ISSUED — RELEASED / IN EXECUTION — F18-3.0 THROUGH F18-3.5 RELEASED FOR IMMEDIATE EXECUTION:

- **Issuance of record:** AUTHORITY ISSUANCE — ECOS-F:18 F18-3 (ISSUED / OPERATIVE) recorded verbatim with receipt at `ECOS-F/AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01/`. The three F18-3 instruments recorded at draft commit `60659ddc` — implementation commission, acceptance checklist (20 gates F18-3-AC-01..20, 44 CK items) and test matrix (46 cases) — are **ISSUED / BINDING / OPERATIVE without modification**; the draft record preserved untouched as historical evidence.
- **Execution release:** F18-3.0 through F18-3.5 RELEASED FOR IMMEDIATE EXECUTION, no further routine approval; subject to all recorded scope restrictions, security requirements, material-conflict STOP conditions and preservation obligations. **F18-3 RECORDED AS RELEASED / IN EXECUTION.**
- **Entry verification (receipt):** all entry conditions PASS before any product change — chorais `60659ddc` (HEAD equals the draft recording commit), lattice `dd87774`, zero tracked modifications on either lane, scratch preserved (chorais 24 / lattice 27 incl. flagged `*ALL_DELIVERABLES.md` aggregates), F:17 baseline tag present, protected surfaces and pins unchanged, thirteen pauses UNLIFTED, standing AB-3 failure carried unwaived.
- **Binding constraints honoured:** explicit declared listener configuration, NO implicit default binding (R-1 posture at the boundary); identity before dispatch; typed edge refusals with exact reasons in audit only; F18-1 credential verification projected unchanged (corrected `PasswordVerificationResult{Verified, NeedsRehash}`); no anonymous privileged fallback; a service key alone can never act as a user; revocation effective for subsequent requests; per-request effective authority = accepted intersection with governance grants caller-supplied (WS-B-3 preserved); full attribution, secrets excluded from refusals/logs/evidence/audit; transport per accepted design — new external dependency or unimplemented TLS requirement ⇒ STOP. CLI/CI-2 activated within F18-3 (INT population discharges TS-15 and CLI-T02); R-CLI1-4 reassessment with evidence mandatory before authenticated service exposure is enabled (AC-15).
- **Boundaries:** F18-4/F18-5 NOT RELEASED; ECOS-G NOT OPENED / NOT CHARTERED; no WS-B-3/F18-2 contract changes; no protected-surface or pin modification; no pause lifted; commit local only; NO remote push.
- **Recording:** issuance verbatim + receipt at the F18-3 instrument dir; session-log §17; tranche-map `:18-f18-3-release-01`; INDEX refresh 486.
- **Posture:** F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · F18-2 ACCEPTED GREEN / CLOSED · **F18-3 RELEASED / IN EXECUTION** · CLI/CI-2 ACTIVATED WITHIN F18-3 · F18-4/F18-5 NOT RELEASED · ECOS-G NOT OPENED · thirteen pauses UNLIFTED · standing AB-3 failure CARRIED / NOT WAIVED. Per-path staging; local commit; NO push. **Next Authority gate: THE F18-3 MILESTONE RETURN — STOP AT THAT REVIEW.**

### 2026-12-24 — F18-3 IMPLEMENTED — F18-3.0 THROUGH F18-3.5 EXECUTED — MILESTONE RETURN GREEN SUBMITTED — STOP AT AUTHORITY REVIEW:

- **Disposition of record:** F18-3 P5-R Secure Service Foundation IMPLEMENTED; all stages F18-3.0..3.5 executed; milestone return submitted **GREEN** — 20/20 gates F18-3-AC-01..20 PASS · 44/44 CK PASS · 46/46 matrix cases PASS (ADM 9 · SVC 6 · DEX 6 · EFF 4 · ATTR 4 · INT 6 · SEC3 8 · REG3 6) with no security-negative test weakened; evidence F18-3-D1..D8 + implementation checklist recorded at `ECOS-F/AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01/` (chorais recording commit pending, sha to be cited in the tranche-map entry of this recording).
- **Evidence:** lattice implementation commit `5ebd1e5` (13 paths, 2,378 insertions, per-path staging, local only) — admission edge with closed envelope refusals and loopback-only bind; ServiceAuditEvent with CLOSED field set and secret-excluding JSONL audit (0700/0600); loopback-only client; additive `internal/profile/resolvesecret.go` (ResolveSecret deviation of record: instrument-sketched time return omitted — resolution performs no authentication and consumes no clock input; recorded in D1); `lattice service call` CLI with explicit --profile required (CLI-T02). TS-15 (INT-01, real authenticated CLI-to-service integration) and CLI-T02 (INT-02) DISCHARGED in the real runtime. R-CLI1-4 reassessed WITH EVIDENCE (AC-15): loopback-by-construction — non-HIGH/CRITICAL residual on the implemented surface; external/transport exposure RESERVED to successors.
- **Regression:** 1922 top-level = 1918 PASS / 1 FAIL / 3 SKIP + 1657 subtests (GOPROXY=off clean testcache, verbose) — delta vs the accepted F18-2 baseline (1881 = 1877/1/3 + 1657): +41 top-level fully attributed (35 internal/service + 6 cmd/lattice INT new tests), zero subtest delta. Sole failure `TestAbsenceGoldenEstate`, cause byte-identical to the standing baselines (AB-3 exclusion-plane, TestIRT18NoNetworkNoFederation, stem federat) — CARRIED, NOT WAIVED.
- **Recording:** 9 F18-3 deliverable files + session-log §18 + this dated section + tranche-map `:18-f18-3-milestone-01` + INDEX refresh 487; no `*ALL_DELIVERABLES.md` aggregate created or staged; scratch preserved; per-path staging; commit local only; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · F18-2 ACCEPTED GREEN / CLOSED · **F18-3 IMPLEMENTED — MILESTONE RETURN GREEN SUBMITTED** · CLI/CI-2 obligations discharged within F18-3 · F18-4/F18-5 NOT RELEASED · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED · standing AB-3 failure CARRIED / NOT WAIVED. **STOP AT THE F18-3 MILESTONE REVIEW.**

### 2026-12-24 — F18-3 ACCEPTED GREEN / CLOSED — CLI/CI-2 ACCEPTED — F18-4 ISSUED / RELEASED / IN EXECUTION — DIRECT IMPLEMENTATION AUTHORISED:

- **Disposition of record:** F18-3 ACCEPTED GREEN / CLOSED (Instrument 1, recorded verbatim at the F18-3 instrument dir); CLI/CI-2 ACCEPTED / OBLIGATIONS DISCHARGED (TS-15 + CLI-T02 PASS/CLOSED; R-CLI1-4 accepted for the implemented surface); lattice `5ebd1e5` definitive implementation, chorais `542d1bcc` milestone evidence; F18-3 matrix-count discrepancy reconciled ADDITIVELY per §1.1 — 46/46 canonical cases evidenced (ADM-01b/04b supplementary; ATTR-04 via INT-01 assertion; REG3 evidence population), NO unexecuted mandatory security test, NO STOP, original return preserved unmodified.
- **F18-4 release:** Instruments 2–5 ISSUED / BINDING / OPERATIVE, recorded verbatim at the new F18-4 instrument dir `ECOS-F/AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/` with receipt and entry verification; **F18-4 RECORDED AS ISSUED / RELEASED / IN EXECUTION**; direct-progression rule releases F18-4.0..4.6 without further routine Authority release; stage checkpoints executor-controlled; fourteen §23 STOP conditions binding.
- **Binding F18-4 constraints:** DISTRIBUTION MUST NOT CREATE AUTHORITY (§8); the accepted F18-3 loopback-only service boundary is not weakened and not converted into a remotely accessible service — a separate explicitly scoped local Mesh transport adapter is permitted (§9); registry/discovery/Mesh membership never confers execution authority; anti-rollback and conflict-quarantine rules binding (§10-F18-4-C); no public-network deployment; three-node PoC topology with unauthorised + revoked peers, partition and conflicting update mandatory (§10-F18-4-D); at least one end-to-end population over actual transport and authentication boundaries.
- **Acceptance framework:** 28 gates F18-4-AC-01..28 · 60 CK · 62-case matrix (REG4/SYNC/MESH/AUTH4/FAIL4 10 each · SEC4 6 · REGRESS4 6) · TM4-01..18 with executed negative tests · deliverables F18-4-D1..D11 · regression baseline 1922 top = 1918/1/3 + 1657 with `TestAbsenceGoldenEstate` carried unwaived.
- **Recording:** session-log §19; this dated section; tranche-map `:18-f18-3-closure-01` + `:18-f18-4-release-01`; INDEX refresh 488; scratch preserved incl. flagged aggregates; per-path staging; commit local only; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · F18-2 ACCEPTED GREEN / CLOSED · **F18-3 ACCEPTED GREEN / CLOSED** · **F18-4 ISSUED / RELEASED / IN EXECUTION — F18-4.0..4.6 AUTHORISED** · F18-5 NOT RELEASED · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED · standing AB-3 failure CARRIED / NOT WAIVED. **Next mandatory Authority decision: the final F18-4 milestone review (GREEN / AMBER / RED), unless a material-conflict STOP triggers earlier.**

### 2026-12-24 — F18-4 IMPLEMENTED — F18-4.0 THROUGH F18-4.6 EXECUTED — MILESTONE RETURN GREEN SUBMITTED — STOP AT AUTHORITY REVIEW:

- **Execution of record:** all seven stages F18-4.0..4.6 executed under the five ISSUED / BINDING / OPERATIVE F18-4 instruments (chorais chain `9d733203` ← `d1cf1943` ← `542d1bcc`) via the §7 direct-progression rule — entry verification, contract crosswalk and TM4-01..18 threat model (F18-4.0); registry records and local lifecycle (F18-4.1); discovery and synchronisation (F18-4.2); authenticated three-node PoC Mesh (F18-4.3); distributed governance and delegation (F18-4.4); partition, recovery and security hardening (F18-4.5); full regression, evidence and preservation (F18-4.6). Executor-controlled checkpoints recorded at each stage boundary; NO material-conflict STOP triggered.
- **Lattice implementation commit of record: `f6c1663`** (10 paths, 4,225 insertions, per-path staging, local only, NO push): `internal/distregistry` (record.go closed 11-field SHA-256-digested schema with mandatory expiry and trust provenance; store.go isolated registry root with co-location refusal, governed publication behind RegistryPolicy, deterministic closed resolution set, terminal Withdraw/Revoke, secret-free audit; sync.go bounded Ingest with anti-rollback, conflict quarantine and revocation propagation) + `internal/mesh` (node.go independently identified isolated-root nodes with loopback-only bind and test-only environment; transport.go separate explicitly scoped loopback-only Mesh transport adapter consuming the F18-3 service surface unchanged — NOT made remotely accessible; authority.go local governance decisive over trust; client.go strict loopback-only client).
- **Governing principle enforced (§8): DISTRIBUTION MUST NOT CREATE AUTHORITY** — peer authentication, trust, registry presence and Mesh membership never confer execution permission; every protected distributed operation establishes authenticated caller, receiving node, trust relationship, valid delegation, effective credential scope and local governance decision; RegistryPolicy gates publication while ResourcePolicy gates receiving-node record admission.
- **Acceptance of record: 28/28 gates F18-4-AC-01..28 · 60/60 CK-01..60 · 62/62 matrix cases (REG4 10 · SYNC 18-test/10-case · MESH 10 · AUTH4 10 · FAIL4 10 · SEC4 8-test/6-case · REGRESS4 6) · TM4-01..18 all mitigated / residual LOW** — no security-negative test weakened; no unmitigated HIGH/CRITICAL risk on implemented surfaces; ADR-0151..0159 conformance audited clean (D1 addendum).
- **Regression of record: 1,988 top-level = 1,984 PASS / 1 FAIL / 3 SKIP + 1,657 subtests** — delta vs the accepted F18-3 baseline (1,922 = 1,918/1/3 + 1,657): +66 fully attributed as the new distregistry (20) and mesh (46) populations; zero subtest delta. Sole failure `TestAbsenceGoldenEstate` — standing, unwaived, AB-3-attributed exclusion-plane — CARRIED, NOT WAIVED.
- **Evidence:** F18-4-D2..D11 + implementation checklist + D1 ADR addendum recorded at `ECOS-F/AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/` (D1 committed `9d733203`). No `*ALL_DELIVERABLES.md` aggregate created or staged; flagged aggregates untouched under separate adjudication; scratch preserved both lanes; per-path staging; local commit; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · F18-2 ACCEPTED GREEN / CLOSED · F18-3 ACCEPTED GREEN / CLOSED · CLI/CI-2 ACCEPTED / OBLIGATIONS DISCHARGED · **F18-4 IMPLEMENTED — MILESTONE RETURN GREEN SUBMITTED** · F18-5 NOT RELEASED · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED · standing AB-3 failure CARRIED / NOT WAIVED · **STOP AT THE FINAL F18-4 MILESTONE AUTHORITY REVIEW.**

### 2026-12-24 — F18-4 ACCEPTED GREEN / CLOSED — TM4-08/TM4-10 MEDIUM/CARRIED — F18-5 DRAFT PACKAGE RECORDED / NOT RELEASED — STOP PENDING F18-5 ISSUANCE

- **F18-4 ACCEPTED GREEN / CLOSED** (issued `AUTHORITY-ECOS-F-18-F18-4-MILESTONE-REVIEW-AND-ACCEPTANCE-01`, recorded verbatim at the F18-4 instrument dir with receipt): implementation of record lattice `f6c1663` / chorais evidence `f0a23b44`; 28/28 gates · 60/60 CK · 62/62 matrix cases · 66 new top-level tests · TM4-01..18 assessed · ADR-0151..0159 conformance 9/9 assessed; zero unexplained regressions; zero protected-surface violations; no material-conflict STOP. CLI/CI-2 ACCEPTED / CLOSED. Distributed registry + three-node PoC Mesh accepted for the commissioned PoC scope; **production federation and external exposure NOT authorised**.
- **TM4-08 (cross-node principal confusion) and TM4-10 (partition-induced stale trust): MEDIUM / CARRIED** per Authority adjudication — recorded additively in `F18-4-D7-ADDENDUM-TM4-08-TM4-10-RESIDUAL-RISK-RECONCILIATION-01.md`; the conservative D1 assessment governs, D7 LOW summaries superseded additively, original D1/D7 evidence untouched. Remaining threats LOW. No unresolved HIGH/CRITICAL risk on implemented PoC surfaces.
- **Five ADR conformance observations preserved (O-1..O-5):** ET1/ET2 failure-vocabulary semantic equivalence; distributed provenance with deeper enrichment carried; bounded declared-state discovery metadata; JSON-over-loopback transport implementation-class (not a production federation protocol); explicit governed peer enrolment. Must not disappear from successor planning.
- **SHA-256 = record integrity only, never publisher authenticity** — authenticity rests on the surrounding authenticated transport, peer identity binding, trust evaluation and governance controls; no production authenticity guarantee inferred from the digest alone; F18-5 must explicitly test integrity ≠ authenticity.
- **F18-5 successor obligations recorded** (P0: end-to-end chain; cross-node revocation/recovery under realistic failure injection; no authority through discovery or Mesh membership; SHA-256 authenticity test; TM4-08/10 reconciliation; WS-B-3 refusal precedence — P1: cross-node provenance reconstruction; concurrent sync/duplicate/conflict quarantine; baseline reconciliation; production-readiness exclusion ledger). F18-5 must not silently expand into production federation, public-network deployment, anti-entropy scheduling, new conflict-merge algorithms, OAuth/OIDC infrastructure, new Chord/Engram semantics, or protected-contract changes.
- **F18-5 DRAFT PACKAGE RECORDED / NOT RELEASED:** four instruments + ADDENDUM 01 recorded verbatim at `ECOS-F/AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-ACCEPTANCE-IMPLEMENTATION-COMMISSION-01/` with receipt. DRAFT / READY FOR ISSUANCE / NOT RELEASED — issuance is a separate signed Authority act binding the recorded texts (F18-1/F18-2/F18-3 precedent); no self-issuance; implementation NOT authorised. Combined draft population upon issuance: 38 gates · 74 CK · 84 cases · TM5-01..20 · 12 deliverables · 7 stages · 12 invariants. Risk register `.fugue/future/risks/LATTICE-F-18-SECURITY.md` NOT created — binds upon issuance only.
- **Preservation:** thirteen pauses UNLIFTED; protected surfaces, pins, test-result surfaces and WS-B-3 contracts unchanged; F18-1..F18-4 accepted foundations intact; historical RED evidence preserved; scratch untouched (flagged `*ALL_DELIVERABLES.md` aggregates still reserved for separate adjudication, NOT staged); lattice HEAD `f6c1663` tracked-clean and untouched; per-path staging; local commit; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1/CLI-CI-1 ACCEPTED GREEN · F18-2 ACCEPTED GREEN / CLOSED · F18-3 ACCEPTED GREEN / CLOSED · CLI/CI-2 ACCEPTED / CLOSED · **F18-4 ACCEPTED GREEN / CLOSED — TM4-08 + TM4-10 MEDIUM / CARRIED** · **F18-5 DRAFT RECORDED / NOT RELEASED / AWAITING ISSUANCE** · ECOS-G NOT OPENED / NOT CHARTERED · standing AB-3 failure CARRIED / NOT WAIVED. **STOP PENDING F18-5 ISSUANCE.**

### 2026-12-24 — F18-5 FORMALLY ISSUED — RELEASED / IN EXECUTION — STOP AT MILESTONE RETURN

- **Issuance recorded verbatim** (`AUTHORITY-ECOS-F-18-F18-5-FINAL-IMPLEMENTATION-RELEASE-01-RECORDED-VERBATIM-01.md` + receipt with entry verification): all five F18-5 instruments recorded in chorais `0ac39218` are **ISSUED / BINDING / OPERATIVE without modification** — draft record preserved untouched (SHA-256 byte-identical). Entry verification PASS: chorais `0ac39218` clean; Lattice HEAD `f6c1663` (accepted F18-4 product baseline) tracked-clean; predecessor baselines of record verified; thirteen pauses UNLIFTED; protected surfaces unchanged; no material conflict.
- **Security-risk register ESTABLISHED** at `.fugue/future/risks/LATTICE-F-18-SECURITY.md` — binding F18-5 deliverable: 12 risks registered (SEC-001 TM4-08 MEDIUM/CARRIED · SEC-002 TM4-10 MEDIUM/CARRIED · SEC-003 CI-SEC SPECIFICATION-BOUND · SEC-004 transport/exposure DEFERRED · SEC-005 enrolment/attestation DEFERRED · SEC-006 anti-entropy DEFERRED · SEC-007 conflict-resolution expansion DEFERRED · SEC-008 rate limits/quotas DEFERRED · SEC-009 provenance enrichment CARRIED · SEC-010 production federation NOT IMPLEMENTED/SUCCESSOR-REQUIRED · SEC-011 record-level authenticity CARRIED · SEC-012 AB-3 cross-reference CARRIED/NOT WAIVED). Bidirectional references complete for ED-29 (SEC-001/002/006/007 — additive note in ED-29); unestablished-destination backlink notes recorded in `.fugue/future/unestablished/future-concerns.md` for the remainder (OPEN conditions). No destination invented; no risk closed.
- **F18-5 RECORDED AS RELEASED / IN EXECUTION:** F18-5.0..5.6 authorised under §2 direct progression, executor-controlled checkpoints, immediate STOP on material conflict. Binding population: 38 gates · 74 CK · 84 cases · TM5-01..20 · F18-5-D1..D12 · 12 invariants. Per-path staging; local commit; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0..F18-4 ACCEPTED GREEN / CLOSED · **F18-5 ISSUED / RELEASED / IN EXECUTION** · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED · AB-3 CARRIED / NOT WAIVED. **EXECUTING F18-5.0..5.6 — STOP AT THE FINAL F18-5 MILESTONE AUTHORITY REVIEW.**

### 2026-12-24 — F18-5 MATERIAL-CONFLICT STOP — EXECUTION HALTED UNDER §2/§19 — STOP RETURN RECORDED — STOP PENDING AUTHORITY ADJUDICATION

- **Material conflict captured at F18-5.3 (commission §2 / §19):** duplicate same-revision republication through the node boundary is NOT idempotent under the process clock — `internal/distregistry` `Publish` re-stamps `PublishedAt` and recomputes the digest on every publication call (store.go ~L127) while `admitLocked` quarantines any digest difference at equal revision (sync.go ~L160-172); a node's own live record resolves `ResolutionConflicting` after republishing its own identical record. Reproduced by `TestRI507DuplicatePublicationDeterministic` (PASS-as-captured). Responsible contract: accepted F18-4 REG4-07 (evidence held only under a fixed test clock); touches F18-5-AC-17, RI5-07, SYNC-04. **Security impact NONE — fail-closed; availability/correctness only. No product line modified; minimum corrective scope PROPOSED ONLY.**
- **STOP return recorded** (`F18-5-MATERIAL-CONFLICT-STOP-RETURN-01.md` at the F18-5 instrument dir): all §19 requirements plus the adjudicated-NOT-material observations and ADR-0157 PR-1/PR-2/PR-5 provenance gaps recorded as executed `t.Logf` evidence. **Not a milestone return — D1..D12 NOT produced; no GREEN/AMBER/RED disposition; 38 gates / 74 CK / 84 cases remain OPEN.**
- **Execution status:** F18-5.0..5.3 executed and checkpointed (IA5-01..12, E2E5-01..10 over real boundaries incl. the real CLI binary, RI5-01..12); MR5-01..14 and PS5/RISK5 populations executed; **F18-5.5 §F18-5-F reassessment and F18-5.6 milestone return NOT executed.** Lattice test-infrastructure commit of record `9d370b0` (6 paths, 4,714 insertions, zero product-line changes; lineage `f6c1663` ← `9d370b0`).
- **Risk register updated additively:** `LATTICE-F18-SEC-013` (LOW availability/correctness; OPEN / AUTHORITY ADJUDICATION REQUIRED; destination `.fugue/future/unestablished`, pending backlink); SEC-001/002/009/011 last-review refreshed with executed F18-5 evidence — **TM4-08 and TM4-10 remain MEDIUM / CARRIED** (executed evidence does not justify reduction).
- **Full regression of record (definitive, post-rename): 2,054 top-level = 2,050 PASS / 1 FAIL / 3 SKIP + 1,835 subtests PASS** — +66 top-level +178 subtests vs the F18-4 baseline (1,988 = 1,984/1/3 + 1,657), all attributed to `internal/f18integration`; sole failure `TestAbsenceGoldenEstate` with the baseline 2-occurrence iceberg signature — CARRIED, NOT WAIVED.
- **Preservation:** accepted F18-1..F18-4 product surfaces completely untouched; thirteen pauses UNLIFTED; protected surfaces unchanged; historical RED evidence preserved; scratch untouched (flagged `*ALL_DELIVERABLES.md` aggregates NOT staged); per-path staging; local commits; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0..F18-4 ACCEPTED GREEN / CLOSED · CLI/CI-1 + CLI/CI-2 ACCEPTED · **F18-5 EXECUTION STOPPED — MATERIAL-CONFLICT STOP RETURN RECORDED (SEC-013 OPEN / AUTHORITY ADJUDICATION REQUIRED)** · TM4-08 + TM4-10 MEDIUM / CARRIED · ECOS-G NOT OPENED / NOT CHARTERED · thirteen pauses UNLIFTED · AB-3 CARRIED / NOT WAIVED. **STOP PENDING AUTHORITY ADJUDICATION OF THE MATERIAL CONFLICT OR ISSUANCE OF A BOUNDED CORRECTIVE INSTRUMENT.**

### 2026-12-24 — F18-5 BOUNDED CORRECTIVE IMPLEMENTATION EXECUTED — DUP-COR-01..12 AND DUPX-01..12 PASS — SEC-013 MITIGATED / PENDING AUTHORITY ACCEPTANCE — RESUMPTION PROCEEDING

- **Corrective instrument `AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01` recorded verbatim** (chorais `b678213e`): material-conflict STOP accepted; bounded Option B correction to `internal/distregistry/store.go` equal-revision duplicate-publication handling within `Publish` authorised; conditional F18-5 resumption granted after 12/12 corrective pass.
- **DUP-COR-01 PASS:** defect reproduced pre-correction (advancing-clock republication quarantined the publisher's own live record as `ResolutionConflicting`).
- **Correction implemented exactly within scope:** `internal/distregistry/store.go` only — semantic-identical equal-revision duplicate disposition inside `Publish`'s lock BEFORE the PublishedAt re-stamp and digest recompute; existing record returned unchanged (original PublishedAt/digest/revision preserved, no conflict, one suppression audit event); semantic identity over every governed field excluding only server-generated PublishedAt + derived digest; `sync.go` untouched (not authorised); stale rejection, conflict quarantine and terminal revocation/withdrawal protections preserved.
- **Corrective evidence:** DUPX-01..12 all PASS (`internal/distregistry/duplicate_correction_test.go`); DUP-COR-10 reconciliation REG4-07 PASS, SYNC-04 PASS, RI5-07 converted from captured observation to a genuine acceptance assertion (not deleted/bypassed/weakened); 12/12 corrective gates PASS.
- **Full regression of record:** 2,066 top-level = 2,062 PASS / 1 FAIL / 3 SKIP + 1,835 subtests PASS — delta vs the STOP baseline exactly +12 (DUPX), zero unexplained regression; sole failure `TestAbsenceGoldenEstate` AB-3-attributed CARRIED / NOT WAIVED.
- **Lattice corrective commit of record `e41f5ad`** (lineage `f6c1663` ← `9d370b0` ← `e41f5ad`; product-line change confined to `internal/distregistry/store.go`; local only, NO push).
- **DUP-COR-12:** `LATTICE-F18-SEC-013` updated to **LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE** — NOT closed; the Authority determines final closure at the F18-5 milestone return; reciprocal unestablished holding note updated (backlink condition OPEN).
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0..F18-4 ACCEPTED GREEN / CLOSED · **F18-5 CORRECTIVE COMPLETE — RESUMPTION PROCEEDING (F18-5.4 → F18-5.6)** · TM4-08 + TM4-10 MEDIUM / CARRIED · thirteen pauses UNLIFTED · AB-3 CARRIED / NOT WAIVED · ECOS-G NOT OPENED / NOT CHARTERED. **STOP AT THE FINAL F18-5 AUTHORITY REVIEW.**

### 2026-12-24 — F18-5 INTEGRATED ACCEPTANCE IMPLEMENTED — MILESTONE RETURN GREEN SUBMITTED (WITH CARRIED QUALIFICATIONS) — STOP AT AUTHORITY REVIEW:

- **All seven stages F18-5.0..5.6 executed and checkpointed** under the issued commission (chorais `0ac39218`) and the corrective instrument (chorais `b678213e`); the 12/12 corrective-gate pass released conditional resumption (instrument §5) and F18-5.4/5.5/5.6 completed post-correction. Deliverables **F18-5-D1..D12 produced and committed** at the F18-5 instrument dir (12 files, per-path staging, this commit).
- **Acceptance population:** 38/38 gates (incl. RISK-AC-01..08) · 74/74 CK · 84/84 matrix cases (IA5 12 · E2E5 10 · RI5 12 · MR5 14 · PS5 12 · RISK5 6 · REG5 10 · RREG 8) · 12/12 DUP-COR · 12/12 DUPX · TM5-01..20 assessed 15 LOW / 5 MEDIUM carried (TM5-05/07/12/17/19 → SEC-001/011/002/009) · no unresolved HIGH/CRITICAL on implemented surfaces · INV-01..12 evidenced.
- **TM4-08 and TM4-10 retained MEDIUM / CARRIED** (D7) — executed evidence does not justify LOW; RISK5-06 explicitly records "LOW is NOT claimed here". **SEC-013 LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE — NOT closed**; the Authority determines final closure.
- **Regression of record:** 2,066 top = 2,062 PASS / 1 FAIL / 3 SKIP (gated live-LLM) + 1,835 subtests — sole failure `TestAbsenceGoldenEstate` AB-3-attributed CARRIED / NOT WAIVED; zero unexplained regression. **Lattice of record `e41f5ad`** (lineage `f6c1663` ← `9d370b0` ← `e41f5ad`); product-line change confined to `internal/distregistry/store.go` Publish duplicate handling under the corrective instrument.
- **Preservation:** accepted F18-1..F18-4 surfaces untouched; schema and WS-B-3 authority unchanged; thirteen pauses UNLIFTED; scratch preserved; flagged `*ALL_DELIVERABLES.md` aggregates reserved for separate adjudication; per-path staging; local commits; NO push.
- **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0..F18-4 ACCEPTED GREEN / CLOSED · **F18-5 IMPLEMENTED — MILESTONE RETURN GREEN SUBMITTED — AWAITING AUTHORITY REVIEW** · TM4-08 + TM4-10 MEDIUM / CARRIED · ECOS-F:18 closure RESERVED · ECOS-G NOT OPENED / NOT CHARTERED. **STOP — NO FURTHER PRODUCT OR GOVERNANCE ACT UNTIL THE AUTHORITY DETERMINES.**

### 2026-12-24 — ECOS-F:18 ACCEPTED GREEN AND CLOSED — F18-5 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS — SEC-013 CLOSED / AUTHORITY ACCEPTED — ECOS-G NOT RELEASED — STOP PENDING THE NEXT AUTHORITY COMMISSION:

- **AUTHORITY-ECOS-F-18-F18-5-FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE-01** (ISSUED / BINDING / OPERATIVE) recorded verbatim + receipt at the F18-5 instrument dir. F18-5 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS on the submitted evidence (stages 7/7 · gates 38/38 · CK 74/74 · matrix 84/84 · corrective 12/12 + 12/12 · TM5 20/20 · INV 12/12 · D1..D12 12/12 · zero unresolved HIGH/CRITICAL · zero unexplained regression · zero protected-surface violation). Integrated foundation accepted across F18-1..F18-4 + CLI/CI-1/CLI/CI-2: identity, authentication, trust, delegation, discovery and Mesh membership do not independently create execution authority; registry-record integrity ≠ publisher authenticity accepted as executed.
- **Corrective accepted:** definitive implementation `e41f5ad` (lineage `f6c1663` ← `9d370b0` ← `e41f5ad`); `9d370b0` preserved as the original integration implementation; `33943ac6` preserved as the final milestone evidence commit; historical material-conflict STOP preserved. **LATTICE-F18-SEC-013 CLOSED / MITIGATED / AUTHORITY ACCEPTED** — register updated additively, history intact, entry and provenance NOT deleted; pending-backlink condition terminated by closure.
- **Seven MEDIUM risk references CARRIED / NOT WAIVED** (TM4-08, TM4-10, TM5-05, TM5-07, TM5-12, TM5-17, TM5-19 → SEC-001/002/009/011); no reduction to LOW; `.fugue/future/risks/LATTICE-F-18-SECURITY.md` remains binding; unassigned destinations remain AUTHORITY DETERMINATION REQUIRED.
- **Regression of record accepted:** 2,066 top = 2,062 PASS / 1 FAIL / 3 SKIP + 1,835 subtests. Sole failure `TestAbsenceGoldenEstate` — **AB-3 CARRIED / NOT WAIVED**, standing exclusion-plane condition, not closed by tranche acceptance; three gated live-LLM skips and two pre-existing formatting deviations remain attributed.
- **Production-readiness:** integrated-foundation acceptance, NOT production deployment certification; twelve excluded capability areas remain outside accepted scope; exclusion ledger (F18-5-D8) preserved; no excluded capability may be represented as production-ready.
- **ECOS-F:18 ACCEPTED GREEN / CLOSED** — closure does NOT lift any standing pause, waive AB-3, close carried MEDIUM risks, certify operational CI controls, authorise production deployment, adjudicate the three flagged external-provenance aggregates, or open ECOS-G. **ECOS-G remains NOT OPENED / NOT CHARTERED; no automatic successor release.**
- **Programme posture:** ECOS OPEN · INTER-TRANCHE (INDEX refresh 495; no active tranche). Preservation: no further Lattice product change; lattice `e41f5ad` tracked-clean; thirteen pauses UNLIFTED; scratch and flagged aggregates preserved; per-path staging; local commits; NO push. **STOP PENDING THE NEXT AUTHORITY COMMISSION.**

### 2026-12-27 — ECOS-F PROGRAMME CLOSURE PACKAGE RECORDED — PROGRAMME-WIDE FUTURE-CONCERN RECONCILIATION COMPLETE — CLOSE-AC-01..16 16/16 PASS — ECOS-F ACCEPTED GREEN / CLOSED / RESIDUAL CONCERNS ALLOCATED OR EXPLICITLY PENDING DETERMINATION — PRESERVATION CONDITIONAL — PHASE C PRES-01..16 NEXT:

- **AUTHORITY-ECOS-F-PROGRAMME-FINAL-CLOSURE-AND-SUCCESSOR-ALLOCATION-01, -PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01 and -FINAL-PRESERVATION-AND-GITHUB-HANDOVER-COMMISSION-01** (all ISSUED / OPERATIVE) recorded verbatim + receipt at `ECOS-F/AUTHORITY-ECOS-F-PROGRAMME-CLOSURE-PACKAGE-01/` (14 files). Entry verification: chorais `dedaf6ef`, lattice `e41f5ad`, remotes verified, accepted baselines `f6c1663` / `9d370b0` / `e41f5ad` / `33943ac6` intact.
- **Phase A + B executed evidence-only (zero product change):** D1..D10 produced — full ECOS-F historical audit (309 stable concern IDs `ECOSF-H-001..309` = 269 ledger rows + 40 anomaly rows; 62 live future-concern records, 0 duplicates; tranche ladder F:1..F:18 + POST-7-RESTART inventoried from actual records); allocation validated against the ratified realignment (ECOS-G = Knowledge & Content Providers, ECOS-H = Data & Flow, ECOS-I = Identity & Trust, ECOS-J = Plugin Formalisation — preserved, not redefined); SEC register reconciled byte-faithful (SEC-013 CLOSED/AUTHORITY ACCEPTED history intact; seven MEDIUM carried refs unreduced); bidirectional references verified (D7) with PENDING-HELD reciprocals for SEC-003/004/005/008/009/010/011; D8 verified the F12 canonical pause list and F14-RC-D3 matrix paths; D9 records 9 UNASSIGNED destinations each carrying all five zero-orphan elements; conflicts (BC-5 three-way, SEC-010 unassigned, SEC-003 no CI owner, ED-31/32 lapsed) recorded, not overwritten.
- **CLOSE-AC-01..16 = 16/16 PASS (D10).** Final closure posture: **ECOS-F ACCEPTED GREEN / CLOSED / RESIDUAL CONCERNS ALLOCATED OR EXPLICITLY PENDING DETERMINATION** — zero unaccounted concerns (not zero outstanding concerns); closure lifts no standing pause, waives no AB-3, closes no carried MEDIUM risk, adjudicates none of the three flagged external-provenance aggregates, and opens no ECOS-G; R-32 remains OPEN/DEFERRED FCQR-owned with deadline NOT reached (closure ≠ ECOS programme completion); ECOS remains OPEN · INTER-TRANCHE (INDEX refresh 496).
- **Preservation and GitHub handover remain CONDITIONAL (Instrument 3):** PRES-01..16, PR-01..24, handover manifest `ECOS-F-FINAL-GITHUB-COPILOT-HANDOVER-01.md` and fast-forward-only pushes of BOTH repos to verified remotes authorised only after all preservation gates pass; divergence → STOP; no force-push/rewrite/tag-move; no flagged aggregate staged.
- **Preservation:** no Lattice product change; lattice `e41f5ad` tracked-clean and untouched; thirteen pauses UNLIFTED; AB-3 CARRIED / NOT WAIVED; scratch preserved (27/27 both lanes); flagged `*ALL_DELIVERABLES.md` aggregates untracked and reserved; per-path staging; local commit; NO push. **PROCEEDING TO PHASE C PRESERVATION VERIFICATION UNDER THE ISSUED CONDITIONAL AUTHORITY.**

## DECOR anchor

DECOR-ECOS.F-18 — rulings R-18-1..R-18-10 of record at
`Tranche-18-Trust-Service-Registry/DECOR.md` (staging mirror:
`.fugue/state/ecos/tranche-decor.md`).
