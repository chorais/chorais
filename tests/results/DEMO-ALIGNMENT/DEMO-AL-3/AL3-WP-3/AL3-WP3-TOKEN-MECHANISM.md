# AL3-WP-3 Stream A — Governed Token Mechanism

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-3 Capability Completion — Stream A
**Commission:** AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01)
**Origin:** AD-AL3-WP1-REVIEW-01 Q3; AD-AL3-WP2-REVIEW-01 CC-5
**Controls:** DA-P1 Truthfulness; AL3-P1..P14; WS-3 unchanged
**Status:** IMPLEMENTED

---

## 1. Commission Requirement

Stream A of AL3-WP-3-COMMISSION-01 §6:

> Provide a governed mechanism allowing Sutarti CLI operations to
> authenticate to authority-controlled endpoints.

Success condition: the CLI can acquire and present credentials through an
approved authority pathway.

Constraints (commission §6 Stream A): no credential bypasses; no WS-3
exceptions; no RBAC weakening; no anonymous authority escalation.

---

## 2. Design — ONE Credential-Exchange Authority

The mechanism adds a **governed API-token path** alongside the existing
browser session path. It introduces no second identity plane and no second
authorisation model.

### 2.1 Token issuance

`POST /auth/token` (`sutarti/web/security.py:1215-1248`) verifies operator
credentials through the **same** `OperatorAuthService.authenticate` path as
`POST /auth/login` (`sutarti/web/security.py:1177-1197`):

- invalid credentials → `401` (`security.py:1233`);
- credentials verified but subject has no role assignment → `403`
  deny-by-default (`security.py:1227-1232`) — identical to the session path;
- success → token minted by `ApiTokenStore.issue`
  (`sutarti/web/security.py:698-711`) using `secrets.token_urlsafe(32)`;
  the plaintext is returned **exactly once** and never persisted or logged.

Roles are snapshotted **once at issuance** (Session Authority Principle,
`security.py:1236-1242` log record). The issued record
(`ApiTokenRecord`, `security.py:591-634`) carries the same role snapshot a
session carries.

### 2.2 Token presentation and enforcement

The CLI client presents `Authorization: Bearer <token>`
(`sutarti/cli/client.py:45-59`). The middleware
(`sutarti/web/security.py:967-996`) loads the cookie session first (browser
path unchanged) and resolves a presented bearer token to a
**session-shaped authority object** synthesised from the issued role
snapshot. Every downstream enforcement point —

- `require_permission` (`sutarti/web/authorisation.py`),
- the `ROUTE_PERMISSIONS` map (`sutarti/web/authorisation.py:77-145`),
- the WS-3 route-classification parity tests —

is **unchanged**. The token never bypasses the authorisation model.

### 2.3 CSRF scope

CSRF validation applies only when `auth_via == "session"`
(`security.py:1003-1010`). A bearer token is presented explicitly per
request and cannot be cross-site relayed, so the synchronizer-token pattern
does not apply to it. This is a scoping decision documented in the
self-describing mechanism catalog (`security.py:1361-1366`) — **not** a
weakening of `CsrfPolicy`: cookie sessions keep full CSRF validation
(`security.py:1016-1023`).

### 2.4 No ambient credential fabrication

Bearer-authenticated requests never receive session cookies
(`security.py:1035-1038`): the synthetic session is not a session-store
member, and minting cookies for a header-borne credential would fabricate
state.

### 2.5 Revocation

`POST /auth/token/revoke` (`security.py:1252-1271`) revokes by the
**presented credential**: a cookie session (or anonymous caller) cannot
revoke a bearer token it does not hold (`401` "Bearer token required").
Revocation of an unknown or already-revoked token is truthfully `401`
("Invalid or already-revoked token"), not a silent `200`.

### 2.6 Storage

`ApiTokenStore` (`security.py:658-742`) persists **hashes only** (SHA-256,
`hash_api_token` `security.py:636-639`) to a JSON list at
`auth.api_tokens_file` (default `~/.chorais/api_tokens.json`,
`security.py:122`; env override `SUTARTI_API_TOKENS_FILE`,
`security.py:317-324`) with mode `0600`. Loading is lazy: app construction
creates no credential material (`security.py:673-685`), preserving the WS-1
invariant.

### 2.7 CLI integration

- `sutarti login` (`sutarti/cli/main.py:630-651`) exchanges credentials and
  stores the token at `~/.sutarti/token` with mode `0600`
  (`main.py:59-70`); `SUTARTI_TOKEN` env override takes precedence
  (`main.py:72-86`).
- `sutarti logout` (`main.py:654-679`) revokes server-side and removes the
  local credential **regardless of server outcome** — a stale local token
  never outlives a logout attempt.
- All governed commands (`stop`, `status`, `exec`, `registry`, `cluster`,
  `health`, `observe`) build the client through `_authed_client`
  (`main.py:96-106`), attaching the stored token when present.
- CLI HTTP errors now carry structured payloads (`_error_payload`,
  `sutarti/cli/client.py:16-40`): HTTP status errors surface
  `status_code` and the server `detail`, so authority denials (401/403)
  are truthfully rendered instead of collapsed into `{"error": "..."}`.

### 2.8 Route classification

`/auth/token` and `/auth/token/revoke` are **authentication mechanics** of
the same kind as `/auth/login` and `/auth/logout` (exempt paths,
`security.py:186-193`) and remain deliberately unclassified in
`ROUTE_PERMISSIONS` — the same treatment AL3-WP-2 applied to the identity
plane (`tests/unit/test_sutarti_operator_authorisation_x146.py:42-56`).
No operator capability route was added or reclassified; the WS-3 parity
test `test_no_unclassified_operator_route` continues to demand exact
set-equality and passes.

---

## 3. Truthfulness Assessment

| Question | Answer | Evidence |
|---|---|---|
| Does the CLI execute the path it claims? | YES — bearer credential resolved by the same middleware and RBAC as sessions | `security.py:967-996`; `test_bearer_rbac_enforced_on_mutating_route` |
| Any fabricated producer? | NO — tokens are minted only from verified credentials | `security.py:1215-1248` |
| Any RBAC weakening? | NO — `require_permission`/`ROUTE_PERMISSIONS` untouched | `authorisation.py:77-145`; parity test passes |
| Any credential bypass? | NO — exchange requires verified credentials; viewer token denied ADMIN_ACTION | `test_token_exchange_no_role_assignment_403`; `test_bearer_rbac_enforced_on_mutating_route` |
| Unknown preferred to invention? | YES — unconfigured token authority is absent (`token_store=None`), unknown token = absent authority (401) | `api.py:312`; `security.py:713-724` |

---

## 4. Runtime Evidence

Test suite: `tests/unit/test_sutarti_cli_token_mechanism_al3wp3.py` —
**17 passed** (this execution).

Coverage map (test → criterion):

| Test | Proves |
|---|---|
| `test_token_exchange_valid_credentials` | AC-2 happy-path exchange; no session cookie minted |
| `test_token_exchange_invalid_credentials_401` | AC-2 invalid credentials refused |
| `test_token_exchange_no_role_assignment_403` | AC-2 deny-by-default preserved (WS-3 Ruling 1) |
| `test_bearer_get_classified_route_cookieless_200` | AC-3 bearer resolves through RBAC; catalog publishes `api_token` |
| `test_bearer_rbac_enforced_on_mutating_route` | AC-3/AC-4 CSRF-skip does not weaken RBAC; viewer token denied `admin_action` |
| `test_bearer_unknown_token_401` | AC-4 unknown token = absent authority |
| `test_bearer_roles_frozen_at_issuance` | AC-3 Session Authority Principle for tokens |
| `test_bearer_request_never_receives_session_cookie` | AC-5 no ambient credential fabrication |
| `test_revoke_flow_use_revoke_reuse` | AC-2 revoke lifecycle |
| `test_revoke_without_bearer_401` / `test_revoke_invalid_token_401` | AC-4 revocation authority boundaries |
| `test_token_store_file_hash_only_and_0600` | AC-7 hash-only `0600` storage; no plaintext persisted |
| `test_app_construction_creates_no_token_file` | AC-7 lazy store (WS-1 invariant) |
| `test_cli_client_sends_bearer_header_when_token_configured` | AC-6 CLI presents credential |
| `test_cli_client_omits_header_without_token` | AC-6 no credential invented when none stored |
| `test_cli_client_401_renders_structured_error` | AC-8 truthful CLI error surfaces |
| `test_cli_client_issue_and_revoke_roundtrip` | AC-6 CLI login/logout round trip |

Regression guards (this execution): WS-3 authorisation parity, security
mechanism catalog, RBAC (`test_auth_rbac_x27`), DPI provenance surface,
AL4-WP-4 fabric, AL4-WP-1 telemetry, AL4-WP-5 performance, P6 truthfulness —
**173 passed**.

Acceptance criteria touched: AL3-WP3-AC-1, AC-2, AC-6, AC-8, AC-9, AC-10
(see `AL3-WP3-ACCEPTANCE.md`).

---

## 5. Capability Ledger (Stream A entry)

| Field | Value |
|---|---|
| Capability before | CLI sends no credentials; governed endpoints unreachable from the CLI under authentication enforcement (documented gap, AD-AL3-WP1-REVIEW-01 Q3) |
| Capability after | CLI authenticates through a governed token path; RBAC enforced unchanged; CLI errors truthfully structured |
| Net change | **IMPROVED** |

No REDUCED finding. Delegated authority remains unsuspended.

---

## 6. Documentation Alignment

- `docs/cli/sutarti/index.md` — Authentication section rewritten: two
  governed credential paths (session, CLI token); `login`/`logout` command
  sections added.
- `docs/cli/sutarti/start.md`, `stop.md`, `cluster.md`,
  `docs/user/sutarti/05-cluster-commands.md` — stale "CLI does not
  currently acquire or attach credentials" wording corrected to describe
  the implemented mechanism.

The documentation correction authorised as interim direction under
AD-AL3-WP1-REVIEW-01 Q3 is thereby superseded by capability completion —
the Q3 ruling's preferred outcome ("the estate shall ultimately be improved
rather than explained away").

---

## 7. Provenance

- Commission: AD-AL3-SCCD-01 / AL3-WP-3-COMMISSION-01 §6 Stream A
- Origin rulings: AD-AL3-WP1-REVIEW-01 Q3; AD-AL3-WP2-REVIEW-01 CC-5
- Predecessor evidence: AL3-WP1-RISK-REGISTER.md (R-03 CLI authentication);
  AL3-WP2-CAPABILITY-LEDGER.md (L-16 successor candidate)
- Runtime evidence: this document §4; suite
  `tests/unit/test_sutarti_cli_token_mechanism_al3wp3.py`
