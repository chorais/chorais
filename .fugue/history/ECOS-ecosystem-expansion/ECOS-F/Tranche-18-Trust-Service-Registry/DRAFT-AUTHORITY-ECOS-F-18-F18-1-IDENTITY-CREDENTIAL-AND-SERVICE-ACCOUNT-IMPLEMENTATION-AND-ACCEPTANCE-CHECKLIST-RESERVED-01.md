# DRAFT-AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-RESERVED-01 — F18-1 IMPLEMENTATION COMMISSION RECORDED VERBATIM AS DRAFT / RESERVED PENDING ISSUANCE

**Recorded:** 2026-12-24 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Lane:** ECOS-F history
**Status of record:** DRAFT / NOT ISSUED / RESERVED. The Authority's own instrument header states `Status: DRAFT FOR AUTHORITY ISSUANCE` and `Status: DRAFT / NOT ISSUED`; its final disposition states `F18-1: DRAFT / READY FOR AUTHORITY ISSUANCE`, and Instrument 1 §1.2 states "Upon formal issuance, Zed may execute F18-1." Accordingly this recording reserves the draft verbatim and does NOT: execute F18-1.0, record F18-1 as RELEASED / IN EXECUTION, or perform any F18-1 work. Formal issuance is an Authority act. The drafting was performed by the Authority, not by the executor; the executor records it.

---

ECOS-F:18 F18-1 Implementation Commission and Acceptance Checklist

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18

Status: DRAFT FOR AUTHORITY ISSUANCE

Proposed disposition: AUTHORISE BOUNDED F18-1 IMPLEMENTATION / WS-S IDENTITY, CREDENTIAL AND SERVICE-ACCOUNT FOUNDATIONS / STOP AT MILESTONE RETURN

F18-0 has established the accepted security architecture. F18-1 should now implement its minimum identity and credential foundations without prematurely expanding into delegation, federation, network service exposure or distributed registry work.

The commission below separates implementation authority, security acceptance, and future milestone boundaries.

INSTRUMENT 1
AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01
1. Authority and governing baseline

Instrument: AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01

Parent: AUTHORITY-ECOS-F-18-OPENING-01

Status: DRAFT / NOT ISSUED

Proposed disposition: AUTHORISE F18-1 ONLY / IMPLEMENTATION-GATED / STOP AT AUTHORITY REVIEW

1.1 Accepted predecessor evidence

The governing baseline comprises:

Record	Commit
ECOS-F:18 opening	71c160bc
F18-0 design	0fcfc303
CLI-SEC assessment	db8266ce
Authority acceptance	0e6a54d3

The accepted design includes:

WS-S Trust Fabric architecture.
MSS-01 through MSS-10.
Identity, authority and knowledge storage separation.
Argon2id password-hashing direction.
Direct and delegated execution distinction.
CLI-SEC Option C.
TS-01 through TS-16 future test requirements.
1.2 Implementation release

Upon formal issuance, Zed may execute F18-1.0 through F18-1.4 without another routine Authority release.

F18-2 through F18-5 remain NOT RELEASED.

2. F18-1 implementation objective

Establish the minimum secure identity and credential foundation required by WS-S.

F18-1 shall deliver:

Governed principal identity storage.
Separation of identity, authority and knowledge storage.
Secure password verification.
Password reset and credential lifecycle.
Scoped API-key and PAT foundations.
First-class service accounts.
Credential expiry, rotation and revocation.
Identity and credential audit attribution.
Fail-closed authentication foundations.
Security-aware tests.

F18-1 shall not implement general delegated execution or the complete Trust Fabric.

Those remain F18-2 obligations.

3. Authorised implementation scope
F18-1-A: Identity and storage boundaries

Implement the accepted logical separation between:

Store	Responsibility
Identity	Principals, credential verifiers, identity-provider references, account status
Authority	Roles, permissions, grants, delegation references and revocations
Knowledge	Lattice knowledge, relationships, Engrams and provenance
Requirements
Preserve WS-B-3 declared-principal contracts.
Use stable principal identifiers.
Distinguish user and service principals.
Prevent credentials entering knowledge storage.
Prevent knowledge relationships from granting authority.
Preserve historical provenance after account deactivation.
Enforce storage access boundaries.

Separate physical databases are not mandatory unless the accepted architecture requires them.

Logical separation must be enforceable and tested.

F18-1-B: Password security

Implement the accepted password lifecycle.

Mandatory requirements
Argon2id password hashing.
Unique cryptographically secure salts.
Versioned hash parameters.
Governed work factors.
Password verification.
Password change.
Password reset.
Credential compromise handling.
Legacy-hash migration where applicable.
Safe failure behaviour.
Security restrictions
No plaintext password storage.
No reversible password encryption.
No password logging.
No hard-coded recovery credentials.
No unauthorised password-reset bypass.
No automatic privilege restoration following reset.

Password expiry must follow the accepted risk-based policy.

F18-1-C: API keys and PATs

Implement the foundational credential lifecycle for API keys and personal access tokens.

Required properties
Property	Requirement
Generation	Cryptographically secure
Storage	Non-recoverable verifier or approved keyed digest
Presentation	Secret revealed once
Ownership	Explicit principal
Scope	Explicit capabilities and resource restrictions
Expiry	Enforced
Rotation	Governed and attributable
Revocation	Fail-closed
Audit	Creation, use, rotation and revocation recorded
Binding limitation

A PAT or API key authenticates a credential-bearing principal.

It must not independently grant permissions beyond the accepted authority model.

Service-owned credentials must not permit arbitrary user impersonation.

F18-1-D: Service accounts

Implement first-class service principals.

Each service account must have:

Stable identity.
Accountable owner.
Explicit purpose.
Governed permissions.
Credential lifecycle.
Suspension and deactivation.
Audit attribution.
Revocation support.
Execution modes

F18-1 may establish the representation of:

Execute as service.
Execute on behalf of user.

However, delegated as-user execution remains F18-2 implementation scope.

F18-1 must not introduce a partially governed impersonation pathway.

F18-1-E: Authentication and authority boundary

Implement authentication foundations without replacing existing governance.

The accepted principle remains:

Identity = Declared. Attribution = Recorded. Authority = Governance Evaluated.

Authentication must establish a principal identity.

Authorisation remains a separate governance decision.

Required behaviour:

Unknown principal fails closed.
Invalid credential fails closed.
Expired credential fails closed.
Revoked credential fails closed.
Suspended principal fails closed.
Missing authority cannot be inferred from authentication.
Credential scope cannot expand effective permissions.
Authentication failures produce controlled, typed dispositions.

No privileged anonymous fallback is authorised.

4. CLI and testing boundary

F18-1 shall reuse the accepted CLI-SEC Option C architecture.

Test layer	Required treatment
L1	Isolated in-process tests for pure functionality
L2	Ephemeral governed test principals
L3	Real authentication and governance enforcement
L4	Anonymous tests only for explicitly public operations
Explicit exclusions

F18-1 does not authorise general implementation of:

~/.lattice profile management.
Global --profile CLI selection.
CI credential infrastructure redesign.
General CLI command migration.

Those remain in the separately reserved CLI/CI successor commission.

However, F18-1 must not introduce a credential architecture that prevents those capabilities from being implemented securely later.

R-1 LAN-IP egress concern

Zed shall assess and correct the recorded WS_D_LLM_* hard-coded LAN-IP default egress concern if it can be remediated through a bounded, directly related configuration correction.

The correction must:

Prevent unintended external connections.
Preserve explicit authorised configuration.
Fail closed when an endpoint is required but absent.
Introduce no new provider integration.
Receive focused negative tests.

If the correction requires a broader configuration or provider-policy change, STOP and return the required Authority decision.

5. Implementation milestones
Milestone	Scope	Acceptance checkpoint
F18-1.0	Entry baseline and implementation design	Source/contract verification
F18-1.1	Identity storage and principal lifecycle	Storage separation and identity tests
F18-1.2	Password and credential lifecycle	Hashing, reset, expiry and revocation tests
F18-1.3	API keys, PATs and service accounts	Scope, ownership and service-principal tests
F18-1.4	Integration, regression and preservation	Complete F18-1 acceptance

Routine progression between these substages is authorised once the commission is issued.

Material governance or protected-surface conflicts require STOP.

6. Implementation restrictions

This commission does not authorise:

F18-2 delegation and full Trust Fabric.
F18-3 P5-R network service exposure.
F18-4 Distributed Registry or PoC Mesh.
F18-5 final integration.
ECOS-G implementation.
General Chorais as-user execution.
OAuth/OIDC federation implementation.
Cross-node trust exchange.
General CLI profile implementation.
New knowledge or Engram semantics.
Changes to accepted WS-B-3 authority contracts.
Unauthorised protected-surface changes.

The thirteen standing pauses remain binding.

INSTRUMENT 2
F18-1 Implementation Acceptance Checklist

Instrument: AUTHORITY-ECOS-F-18-F18-1-ACCEPTANCE-CHECKLIST-01

Parent: AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01

Status: DRAFT / BINDING UPON COMMISSION ISSUANCE

7. Acceptance criteria

The following 20 acceptance gates are proposed.

Gate	Requirement	Evidence
F18-1-AC-01	Accepted F18-0 baseline verified	Commits, contracts, protected-surface ledger
F18-1-AC-02	Identity, authority and knowledge storage separated	Storage-boundary tests
F18-1-AC-03	User and service principals represented distinctly	Principal lifecycle tests
F18-1-AC-04	WS-B-3 identity/authority contracts preserved	Contract regression
F18-1-AC-05	Argon2id and unique salting implemented	Hashing tests
F18-1-AC-06	Password change and reset secure	Reset and invalidation tests
F18-1-AC-07	Credential expiry and revocation enforced	Dark tests
F18-1-AC-08	API keys/PATs generated and stored securely	Generation/storage tests
F18-1-AC-09	Credential scopes and ownership preserved	Scope and attribution tests
F18-1-AC-10	Credential rotation governed	Rotation tests
F18-1-AC-11	Service-account lifecycle implemented	Create/suspend/revoke tests
F18-1-AC-12	Authentication cannot grant additional authority	Governance-negative tests
F18-1-AC-13	Unknown, suspended and invalid principals fail closed	Typed-error tests
F18-1-AC-14	Secrets excluded from knowledge, logs and replay	Disclosure tests
F18-1-AC-15	Identity and credential audit attribution preserved	Audit evidence
F18-1-AC-16	R-1 LAN-IP egress dispositioned	Configuration and negative tests
F18-1-AC-17	CLI-SEC Option C testing architecture preserved	Test isolation evidence
F18-1-AC-18	Security regression and existing Lattice functionality preserved	Regression ledger
F18-1-AC-19	Protected surfaces and repository integrity preserved	Diff, pins, commits, scratch
F18-1-AC-20	Milestone return complete and Authority STOP	GREEN/AMBER/RED report

GREEN requires 20/20 evidenced PASS.

No acceptance criterion may be satisfied by weakening security-negative tests.

8. Mandatory test matrix

The implementation shall disposition the following 28 tests.

Identity and storage
Test	Requirement
ID-01	User principal creation and stable identity
ID-02	Service principal creation and stable identity
ID-03	Identity and knowledge storage separation
ID-04	Authority assignments cannot be inferred from knowledge
ID-05	Deactivated principal cannot authenticate
Password security
Test	Requirement
PW-01	Identical passwords produce different salted hashes
PW-02	Correct password verifies
PW-03	Incorrect password fails
PW-04	Password reset invalidates previous verifier
PW-05	Hash parameters are versioned and migration-compatible
API keys and PATs
Test	Requirement
KEY-01	Generated secrets are cryptographically random
KEY-02	Plaintext secret is not recoverable from storage
KEY-03	Expired credential fails
KEY-04	Revoked credential fails
KEY-05	Rotation preserves only authorised overlap
KEY-06	Credential scope cannot exceed principal authority
Service accounts
Test	Requirement
SA-01	Service principal has explicit owner
SA-02	Service credential authenticates only its principal
SA-03	Suspended service account fails closed
SA-04	Service key cannot impersonate arbitrary users
Governance and disclosure
Test	Requirement
GOV-01	Authentication does not bypass governance
GOV-02	Insufficient authority produces refusal
GOV-03	Secrets absent from logs and error payloads
GOV-04	Credential material absent from knowledge records
GOV-05	Actor and credential attribution preserved
Regression and preservation
Test	Requirement
REG-01	Existing Lattice feature tests remain compatible
REG-02	Existing WS-B-3 and governance contracts preserved
REG-03	No unintended LAN-IP egress under default configuration

Matrix total: 28 cases.

The existing SEC-01 through SEC-16 and TS-01 through TS-16 specifications remain binding where applicable.

Zed shall crosswalk those requirements against the F18-1 tests rather than duplicating test implementations unnecessarily.

9. Regression requirements

Zed shall execute:

New F18-1 identity and credential tests.
Existing Lattice principal and authority tests.
WS-B-3 contract tests.
Layer-A admission tests.
Existing knowledge and Engram tests affected by storage separation.
Relevant CLI compatibility tests.
Existing governance and provenance tests.
Protected-surface checks.

The regression report must identify:

Exact command.
Exact HEAD.
Test population.
Passed, failed and skipped counts.
New versus standing failures.
Any intentionally changed security behaviour.
Full-suite execution or justified deferral.

No unexplained regression may remain for GREEN.

10. Required deliverables
Deliverable	Content
F18-1-D1	Entry baseline and implementation impact ledger
F18-1-D2	Identity/authority/knowledge storage implementation
F18-1-D3	Password hashing and reset evidence
F18-1-D4	API-key/PAT lifecycle and service-account evidence
F18-1-D5	Authentication, governance, audit and disclosure evidence
F18-1-D6	Security tests, regression and protected-surface ledger
F18-1-D7	AC-01 through AC-20 acceptance report
F18-1-D8	Fugue recording, commits, scratch preservation and STOP
11. Material-conflict STOP conditions

Zed must STOP if:

Identity storage requires changes to protected knowledge schemas.
WS-B-3 authority contracts would be weakened.
Credential material cannot be securely isolated.
Password hashing or token storage cannot meet the accepted design.
A service credential could enable arbitrary impersonation.
New unauthorised public service exposure becomes necessary.
Existing governance refusal precedence changes.
A material regression cannot be attributed.
The implementation requires F18-2 delegation semantics.
A protected surface requires unauthorised modification.

Ordinary implementation decisions within the issued scope do not require further Authority approval.

12. Recording and execution

Upon issuance, Zed shall:

Record the commission and checklist verbatim.
Verify entry conditions.
Record F18-1 as RELEASED / IN EXECUTION.
Execute F18-1.0 through F18-1.4.
Produce F18-1-D1 through D8.
Disposition all 20 acceptance gates.
Disposition all 28 test cases.
Preserve F18-0 history.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at Authority review.
Final Proposed Disposition

F18-1: DRAFT / READY FOR AUTHORITY ISSUANCE.

WS-S IDENTITY AND CREDENTIAL FOUNDATIONS: PROPOSED IMPLEMENTATION RELEASE.

F18-2 THROUGH F18-5: NOT RELEASED.

CLI/CI SUCCESSOR: SEPARATELY GOVERNED.

ECOS-G: NOT OPENED / NOT CHARTERED.


Authority: figurativelycthulhu

Drafting rationale

The commission focuses F18-1 on secure identity and credential foundations, with concrete security-negative tests and a strict boundary against premature service exposure or delegated execution.

The 20-gate acceptance checklist ensures that successful implementation means more than simply creating users and tokens: it must demonstrate storage separation, revocation, governance preservation, auditability and regression compatibility.

---

## Executor draft-receipt determinations

1. **Draft recorded verbatim; NOT issued; NOT executed.** The commission's own text makes issuance the trigger for execution: "Upon formal issuance, Zed may execute F18-1.0 through F18-1.4" (§1.2) and "Upon issuance, Zed shall … Record F18-1 as RELEASED / IN EXECUTION" (§12). None of those acts is performed by this recording. F18-1 remains NOT RELEASED. No F18-1.0 entry-baseline work, no lattice write, no test implementation, and no `WS_D_LLM_*` egress correction is commenced on the strength of this draft.
2. **Drafting provenance of record.** The commission was drafted by the Authority (figurativelycthulhu), satisfying the prior review's next-controlled-action recommendation ("Prepare the bounded F18-1 implementation commission") which the executor had recorded but not acted upon. The draft is consistent with that recommendation's required incorporations: MSS-01..10 (§1.1), WS-S storage separation (F18-1-A), the accepted Option C architecture (§4), the R-1 LAN-IP egress concern (§4, F18-1-AC-16, REG-03), security-negative tests (§8), and explicit protected-surface gates (F18-1-AC-19, §11).
3. **Binding-upon-issuance structure preserved.** Instrument 2 is `DRAFT / BINDING UPON COMMISSION ISSUANCE`. The 20 acceptance gates (F18-1-AC-01..20), the 28-case test matrix (ID-01..05, PW-01..05, KEY-01..06, SA-01..04, GOV-01..05, REG-01..03), the deliverables F18-1-D1..D8, the material-conflict STOP conditions (§11), and the crosswalk requirement against SEC-01..16 / TS-01..16 are recorded as the proposed future acceptance framework — none of which is operative against the executor until issuance.
4. **Boundary discipline preserved.** The draft's own exclusions are recorded and pre-committed to: no F18-2 delegation/full Trust Fabric, no F18-3 service exposure, no F18-4 registry/Mesh, no ECOS-G work, no general CLI-profile implementation (that remains with the separately reserved CLI/CI successor commission), no WS-B-3 contract change, no new knowledge/Engram semantics, thirteen standing pauses binding. The representation-only permission for the two execution modes in F18-1-D (delegated as-user execution remains F18-2 scope; no partially governed impersonation pathway) is noted as a key design constraint for any future execution.
5. **R-1 corrective destination noted.** The draft routes the `WS_D_LLM_*` LAN-IP egress concern into F18-1 with a bounded-correction test (prevent unintended external connections, preserve explicit authorised configuration, fail closed when a required endpoint is absent, no new provider integration, focused negative tests; broader changes require STOP and an Authority decision). This is consistent with CLI-SEC-D2/D4 and the ratified review. The assessment and correction itself remain un-executed pending issuance.
6. **Posture:** ECOS-F:18 OPEN · ACTIVE · F18-0 ACCEPTED GREEN · F18-1 DRAFT / RESERVED PENDING ISSUANCE · F18-2..F18-5 NOT RELEASED · CLI/CI successor DRAFT / NOT ISSUED · ECOS-G NOT opened/chartered · thirteen standing pauses UNLIFTED · lattice untouched (`d50c2f8`). Per-path staging; local commit only; NO remote push. STOP at Authority review — awaiting formal issuance of this commission as a separate operative Authority act.
