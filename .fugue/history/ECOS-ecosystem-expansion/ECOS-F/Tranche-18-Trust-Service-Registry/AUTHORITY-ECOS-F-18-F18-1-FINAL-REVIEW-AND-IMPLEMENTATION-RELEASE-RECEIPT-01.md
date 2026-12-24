# AUTHORITY-ECOS-F-18-F18-1-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-RECEIPT-01 — AUTHORITY RELEASE RECORDED VERBATIM; F18-1 COMMISSION AND CHECKLIST FORMALLY ISSUED; F18-1 RELEASED / IN EXECUTION

**Recorded:** 2026-12-24 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Lane:** ECOS-F history
**Receipt:** ISSUED / OPERATIVE Authority release — recorded verbatim below; not amended, not paraphrased.

## Issued identities linked to the preserved draft

Per the release §1: the Authority formally issues both instruments and their "complete previously recorded texts govern implementation without modification"; "the preserved drafts remain historical evidence"; the executor "shall record the issued identities separately and link them to this Authority release."

| Issued identity (ISSUED / BINDING / OPERATIVE) | Preserved draft text (unchanged, historical evidence) |
|---|---|
| AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 | Instrument 1 of `DRAFT-AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-RESERVED-01.md` (this directory, commit `c02675bb`) |
| AUTHORITY-ECOS-F-18-F18-1-ACCEPTANCE-CHECKLIST-01 | Instrument 2 of the same reserved-draft record |

No text of either instrument is modified by issuance; the draft record remains intact and historical. **F18-1 is recorded RELEASED / IN EXECUTION** as of this receipt, per release §7.

---

AUTHORITY DISPOSITION
ECOS-F:18 F18-1 Final Review, Commission Issuance and Implementation Release

Instrument: AUTHORITY-ECOS-F-18-F18-1-FINAL-REVIEW-AND-IMPLEMENTATION-RELEASE-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-1, Identity, Credential and Service-Account Foundations
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: ISSUED / OPERATIVE

Disposition: ACCEPT F18-1 COMMISSION AND CHECKLIST / FORMALLY ISSUE BOTH / AUTHORISE F18-1.0 THROUGH F18-1.4 / STOP AT MILESTONE RETURN

Signed: figurativelycthulhu

1. Authority determination

The Authority accepts the bounded F18-1 implementation commission and its companion acceptance checklist, previously recorded as:

DRAFT-AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-RESERVED-01.md

Draft recording commit: c02675bb

The Authority hereby formally issues:

AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01
AUTHORITY-ECOS-F-18-F18-1-ACCEPTANCE-CHECKLIST-01

Both instruments become ISSUED / BINDING / OPERATIVE through this disposition.

Their complete previously recorded texts govern implementation without modification.

The preserved drafts remain historical evidence. Zed shall record the issued identities separately and link them to this Authority release.

This disposition is sufficient implementation authority.

2. Entry conditions

Before product changes, Zed shall verify:

Gate	Requirement
REL-01	ECOS-F:18 remains OPEN / ACTIVE
REL-02	F18-0 design remains ACCEPTED GREEN
REL-03	F18-1 draft instruments are present and unchanged
REL-04	Current HEAD descends from c02675bb
REL-05	MSS-01 through MSS-10 remain accepted as the design baseline
REL-06	CLI-SEC Option C remains ratified
REL-07	WS-B-3 authority contracts remain binding
REL-08	Protected surfaces and thirteen pauses remain unchanged
REL-09	Current repository state and scratch are inventoried
REL-10	No later Authority act materially conflicts with this release

If all ten conditions pass, Zed may proceed.

A material conflict requires STOP before implementation.

3. Authorised implementation

Zed is authorised to execute:

Stage	Scope
F18-1.0	Entry baseline, implementation impact and contract verification
F18-1.1	Identity storage, principal lifecycle and separation
F18-1.2	Password hashing, reset and credential lifecycle
F18-1.3	API keys, PATs and service accounts
F18-1.4	Security integration, regression and preservation

Implementation must remain within the issued F18-1 commission.

Routine progression between these stages does not require additional Authority approval.

4. Binding acceptance requirements

The issued companion checklist establishes:

20 mandatory acceptance gates: F18-1-AC-01 through F18-1-AC-20.
28 mandatory test cases: ID, PW, KEY, SA, GOV and REG populations.
Applicable SEC-01 through SEC-16 requirements.
Applicable TS-01 through TS-16 requirements.
Regression and protected-surface preservation.
Complete F18-1-D1 through D8 evidence.
Acceptance rule

GREEN requires 20/20 evidenced PASS, complete test-matrix disposition and no unexplained regression or unauthorised protected-surface change.

No security-negative test may be weakened or bypassed to obtain GREEN.

5. Security boundaries

The following remain mandatory:

Identity, authority and knowledge storage separation.
Argon2id password hashing with unique salts.
Governed credential reset, expiry, rotation and revocation.
Scoped API keys and PATs.
First-class service principals.
No arbitrary impersonation through service credentials.
Authentication distinct from governance-evaluated authority.
Credential and actor attribution.
No secret leakage into knowledge, logs or replay.
Fail-closed authentication and admission.

The R-1 LAN-IP egress concern remains within the bounded corrective scope established by the F18-1 commission.

Any broader provider-policy redesign requires STOP.

6. Explicit exclusions

This release does not authorise:

F18-2 delegation and full Trust Fabric.
F18-3 P5-R network service exposure.
F18-4 Distributed Registry or PoC Mesh.
F18-5 integrated acceptance.
General Chorais as-user implementation.
ECOS-G opening.
CLI/CI successor implementation.
General ~/.lattice profile management.
New Chord grammar.
Unauthorised changes to protected surfaces or pins.
Lifting any standing pause.
7. Recording instructions

Zed shall:

Record this Authority release verbatim.
Verify REL-01 through REL-10.
Record both F18-1 instruments as ISSUED / OPERATIVE, preserving their previously recorded draft texts.
Record F18-1 as RELEASED / IN EXECUTION.
Execute F18-1.0 through F18-1.4.
Produce F18-1-D1 through D8.
Disposition all twenty acceptance gates.
Disposition the complete 28-case test matrix.
Preserve historical Fugue records.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at Authority review.
Final Authority Disposition

F18-1 COMMISSION: FORMALLY ISSUED.

F18-1 ACCEPTANCE CHECKLIST: FORMALLY ISSUED.

F18-1.0 THROUGH F18-1.4: IMPLEMENTATION AUTHORISED.

F18-2 THROUGH F18-5: NOT RELEASED.

CLI/CI SUCCESSOR: NOT ISSUED.

ECOS-G: NOT OPENED / NOT CHARTERED.

Zed may now begin F18-1 implementation without another routine Authority decision.

Signed: figurativelycthulhu

Issuance rationale

This disposition converts the two previously recorded F18-1 drafts into operative instruments without changing their scope. It preserves the 20-gate acceptance framework, the 28-case test matrix and the strict security boundaries, while allowing Zed to proceed directly into implementation.

---

## Executor receipt determinations and REL-01..REL-10 entry evidence (verified 2026-12-24, chorais HEAD `c02675bb`, lattice HEAD `d50c2f8` = `ecos-f17-wsg-accepted-preservation-baseline`)

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| REL-01 | ECOS-F:18 remains OPEN / ACTIVE | `.fugue/state/ecos/active-tranche.md`: `Status: ACTIVE / Tranche: ECOS-F:18` | PASS |
| REL-02 | F18-0 design remains ACCEPTED GREEN | F18-0 recording `0fcfc303` (26/26); review acceptance `0e6a54d3`; acknowledgement receipt (this directory) | PASS |
| REL-03 | F18-1 draft instruments present and unchanged | `DRAFT-AUTHORITY-ECOS-F-18-F18-1-...-RESERVED-01.md` present; `git diff HEAD` on the path is empty (no working-tree modification); recorded at `c02675bb` | PASS |
| REL-04 | Current HEAD descends from c02675bb | chorais HEAD = `c02675bb` (the release is recorded at this HEAD; all subsequent implementation commits descend from it) | PASS |
| REL-05 | MSS-01..10 remain accepted as design baseline | Review receipt §2 (`AUTHORITY-REVIEW-ECOS-F-18-OPENING-AND-F18-0-DESIGN-RECEIPT-01.md`) + acknowledgement confirmation | PASS |
| REL-06 | CLI-SEC Option C remains ratified | Review receipt §3 + acknowledgement confirmation | PASS |
| REL-07 | WS-B-3 authority contracts remain binding | F18-D3/D7 of record; acknowledgement obligation inventory; no superseding act | PASS |
| REL-08 | Protected surfaces and thirteen pauses unchanged | active-tranche: pause inventory of record intact; "thirteen standing pauses carried from F:13/F:14 remain UNLIFTED"; pause #9 protects `docs/adr/`; no pin or protected-surface change in `git status` | PASS |
| REL-09 | Repository state and scratch inventoried | 21 pre-existing `??` scratch entries, 0 tracked modifications, tracked tree clean at `c02675bb`; lattice tree clean at `d50c2f8` | PASS |
| REL-10 | No later Authority act materially conflicts | This release is the latest Authority act in the chain `…→0e6a54d3→c02675bb→this release`; no intervening or later act identified | PASS |

**REL-01..REL-10: 10/10 PASS — no material conflict. Implementation proceeds.**

1. **Release recorded verbatim; issued identities linked to preserved draft.** Both F18-1 instruments are recorded ISSUED / BINDING / OPERATIVE through this release, linked in the table above to their unchanged draft texts. The draft record is preserved as historical evidence; no instrument text is modified.
2. **F18-1 recorded RELEASED / IN EXECUTION** as of this receipt. F18-1.0 through F18-1.4 execution is authorised without further routine Authority approval; material governance or protected-surface conflicts require STOP per the issued commission §11.
3. **Scope discipline pre-committed.** F18-2..F18-5 NOT RELEASED; CLI/CI successor NOT ISSUED; ECOS-G NOT opened/chartered; no general ~/.lattice profile management; no lifting of any standing pause; R-1 egress correction bounded to the commission's corrective test (broader provider-policy redesign = STOP).
4. **Recording artefacts (this act):** release receipt (this file, new); active-tranche dated additive section recording F18-1 RELEASED / IN EXECUTION; tranche-map `:18-f18-1-release-01`; INDEX refresh 475 (ECOS row unchanged — issuance recording, no lifecycle change). Implementation artefacts follow as separate commits in the lattice repository plus the F18-1-D1..D8 evidence return in this lane. Per-path staging; local commits only; NO remote push.
