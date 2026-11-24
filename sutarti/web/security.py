"""
Sutarti governed security estate — consolidated, config-driven security module.

CAND-0146 P1 (Authentication Plane) + P2 (Unified Security Policy Module),
executed as a single evidence-producing stream under DEMO-ALIGNMENT DEMO-AL:1
WS-1 (authority guidance recorded in the tranche session log §6).

This module replaces the fragmented chorais-web security estate on the
consolidated operator origin with ONE of each primitive:

- ONE session model (``OperatorSession`` / ``OperatorSessionStore``) — sliding
  expiry, optional client fingerprint binding. Policy-selected.
- ONE CSRF model — synchronizer token bound to the server-side session record,
  delivered via a readable cookie and validated from the ``X-CSRF-Token``
  header, with failure-lockout. Not ported: the literal-``"token"``
  placeholder (``chorais/web/security/csrf.py``) and the orphaned
  per-session-hash protector (never mounted in production).
- ONE authentication authority — admin operator login verified against a
  bcrypt password file (``~/.chorais/admin.pass``). Not ported: the email
  login placeholder that always rejects (no user-password store exists).
- ONE rate-limit engine — algorithm (sliding window / token bucket) is a
  policy choice, not parallel implementations; per-tier limits are policy,
  not scattered literals.
- ONE middleware (``OperatorAuthMiddleware``) — authentication gate, CSRF
  validation, rate limiting, sliding renewal, cookie policy and security
  headers in a single dispatch, wired additively into ``create_sutarti_api``.

Evidence traceability (WS1-AC-6): every protection mechanism is traceable to
Runtime (the enforcement point in this module), Policy (the
``SecurityPolicy`` key that governs it) and Evidence (the recorded tests and
evidence file under ``tests/results/DEMO-ALIGNMENT/DEMO-AL-1/``). The
effective posture is self-describing at runtime via
``describe_security_mechanisms()`` (mounted at ``GET /api/security/policy``).

Truthfulness posture (DA-P1/DA-P2): cookies, expiry, flags and limits carry
no hardcoded disagreement — the login endpoint and the middleware read the
same policy. Unknown/derived values are never invented here.

Configuration evidence: policy defaults are declared in ``SecurityPolicy``
and may be overridden by ``~/.chorais/security.yaml`` (strict schema —
unknown keys fail loudly). ``SUTARTI_CORS_ORIGINS`` (comma-separated) is
honoured for CORS-origin compatibility with the pre-consolidation
demonstration posture.

Wire-compatibility contract with the Presence UI (CAND-0146 D2): cookie
names ``session_id`` / ``csrf_token``, header ``X-CSRF-Token``, and the
``/auth/login`` response shape (``csrf_token`` / ``status`` / ``user``)
match the chorais-web contract the Presence login flow was built against.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import logging
import os
import secrets
import string
import time
from collections import defaultdict, deque
from dataclasses import dataclass, field, asdict, replace
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable, Iterable, Literal

import bcrypt
import yaml
from fastapi import APIRouter, Depends, HTTPException, Request, WebSocket
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

logger = logging.getLogger("sutarti.web.security")

if TYPE_CHECKING:
    from chorais.web.rbac.roles import RoleManager


# =====================================================================
# Policy (Configuration Evidence: the whole estate is policy, not code)
# =====================================================================


@dataclass(frozen=True)
class SessionPolicy:
    """Session behaviour. Runtime enforcement: ``OperatorSessionStore`` +
    ``OperatorAuthMiddleware``."""

    cookie_name: str = "session_id"
    csrf_cookie_name: str = "csrf_token"
    expiry_seconds: int = 24 * 3600  # sliding window on activity
    secure: bool = False  # True in HTTPS deployments (policy, not hardcoded)
    samesite: Literal["lax", "strict", "none"] = "lax"
    fingerprint_binding: str = "none"  # "none" | "ip_ua"


@dataclass(frozen=True)
class CsrfPolicy:
    """CSRF behaviour. Runtime enforcement: ``OperatorAuthMiddleware._validate_csrf``."""

    header_name: str = "X-CSRF-Token"
    protected_methods: frozenset[str] = frozenset({"POST", "PUT", "PATCH", "DELETE"})
    max_validation_failures: int = 5  # lockout after N failed validations


@dataclass(frozen=True)
class AuthPolicy:
    """Authentication authority. Runtime enforcement: ``OperatorAuthService``.

    ``roles_file`` is the WS-3 RoleManager store (deny-by-default): when
    absent, the built-in default posture applies (``DEFAULT_SUBJECT_ROLES``);
    when present, it is the authority for role assignment. Resolution
    happens ONCE at login (Session Authority Principle)."""

    admin_password_file: Path = Path.home() / ".chorais" / "admin.pass"
    generated_password_length: int = 16
    admin_user_id: str = "admin"
    admin_email: str = "admin@localhost"
    roles_file: Path = Path.home() / ".chorais" / "roles.yaml"
    # AL3-WP-3 Stream A: governed CLI API-token store (hashes only; 0o600).
    api_tokens_file: Path = Path.home() / ".chorais" / "api_tokens.json"


@dataclass(frozen=True)
class RateLimitPolicy:
    """Rate limiting. Runtime enforcement: ``RateLimitEngine`` (middleware step 1).

    ``algorithm`` selects the strategy: ``sliding_window`` or ``token_bucket``.
    The choice is policy, not a parallel implementation."""

    enabled: bool = True
    algorithm: str = "sliding_window"  # "sliding_window" | "token_bucket"
    window_seconds: int = 60
    ip_requests_per_window: int = 300
    session_requests_per_window: int = 900
    burst_multiplier: float = 1.5
    exempt_paths: frozenset[str] = frozenset({"/api/health", "/api/ready"})


@dataclass(frozen=True)
class CorsPolicy:
    """CORS. Runtime enforcement: ``CORSMiddleware`` wiring in ``create_sutarti_api``.

    Tightened default: an explicit origin list (the pre-consolidation default
    was ``*`` with credentials disabled). ``allow_credentials`` is forced
    ``False`` when a wildcard origin is configured — the browser forbids
    credentials with wildcard CORS, and pretending otherwise would be a
    fabricated security claim."""

    allow_origins: tuple[str, ...] = (
        "http://127.0.0.1:5173",
        "http://localhost:5173",
        "http://127.0.0.1:8377",
        "http://localhost:8377",
    )
    allow_credentials: bool = True
    allow_methods: tuple[str, ...] = ("GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS")
    allow_headers: tuple[str, ...] = ("X-CSRF-Token", "Content-Type", "Authorization")


@dataclass(frozen=True)
class HeadersPolicy:
    """Security headers. Runtime enforcement: ``OperatorAuthMiddleware._apply_headers``."""

    enabled: bool = True
    hsts: bool = False  # enable only for HTTPS deployments
    hsts_max_age: int = 31536000


@dataclass(frozen=True)
class SecurityPolicy:
    """Complete, self-describing security policy for the operator origin."""

    session: SessionPolicy = field(default_factory=SessionPolicy)
    csrf: CsrfPolicy = field(default_factory=CsrfPolicy)
    auth: AuthPolicy = field(default_factory=AuthPolicy)
    rate_limit: RateLimitPolicy = field(default_factory=RateLimitPolicy)
    cors: CorsPolicy = field(default_factory=CorsPolicy)
    headers: HeadersPolicy = field(default_factory=HeadersPolicy)
    # Paths reachable without a session. Everything under /api/ and /auth/
    # not listed here requires an authenticated session; mutating methods
    # additionally require a valid CSRF token. Static SPA paths (anything
    # else) are reachable with safe methods so the login screen can serve.
    exempt_paths: frozenset[str] = frozenset(
        {
            "/auth/login",
            "/auth/logout",
            "/auth/token",
            "/auth/token/revoke",
            "/api/health",
            "/api/ready",
        }
    )

    def to_dict(self) -> dict[str, Any]:
        """Effective policy as plain data (Configuration Evidence surface)."""
        data = asdict(self)
        data["auth"]["admin_password_file"] = str(self.auth.admin_password_file)
        data["auth"]["roles_file"] = str(self.auth.roles_file)
        data["auth"]["api_tokens_file"] = str(self.auth.api_tokens_file)
        data["csrf"]["protected_methods"] = sorted(self.csrf.protected_methods)
        data["rate_limit"]["exempt_paths"] = sorted(self.rate_limit.exempt_paths)
        data["exempt_paths"] = sorted(self.exempt_paths)
        data["cors"]["allow_origins"] = list(self.cors.allow_origins)
        return data


_POLICY_YAML_PATH = Path.home() / ".chorais" / "security.yaml"

_YAML_KEY_MAP: dict[str, tuple[type | None, dict[str, type]]] = {
    "session": (SessionPolicy, {}),
    "csrf": (CsrfPolicy, {}),
    "auth": (AuthPolicy, {}),
    "rate_limit": (RateLimitPolicy, {}),
    "cors": (CorsPolicy, {}),
    "headers": (HeadersPolicy, {}),
    "exempt_paths": (None, {}),
}


def load_security_policy(
    path: Path | None = None,
    environ: dict[str, str] | None = None,
) -> SecurityPolicy:
    """Load the effective policy: code defaults <- security.yaml <- environment.

    Strict schema: an unknown key or a bad value raises ``ValueError`` — a
    misconfigured security policy must fail loudly, not silently fall back
    (truthfulness-first)."""
    env = environ if environ is not None else dict(os.environ)
    policy = SecurityPolicy()

    if path is not None:
        policy_path = path
    else:
        # Deployment/test configurability: the policy file location itself is
        # an environment concern (hermetic tests and isolated deployments point
        # this at their own file; default remains ~/.chorais/security.yaml).
        env_policy = env.get("SUTARTI_SECURITY_POLICY")
        policy_path = Path(env_policy).expanduser() if env_policy else _POLICY_YAML_PATH
    if policy_path.exists():
        raw = yaml.safe_load(policy_path.read_text(encoding="utf-8")) or {}
        if not isinstance(raw, dict):
            raise ValueError(f"{policy_path}: security policy must be a mapping")
        for key, value in raw.items():
            if key not in _YAML_KEY_MAP:
                raise ValueError(
                    f"{policy_path}: unknown security policy key '{key}' "
                    f"(known: {sorted(_YAML_KEY_MAP)})"
                )
            if key == "exempt_paths":
                if not isinstance(value, list) or not all(isinstance(p, str) for p in value):
                    raise ValueError(f"{policy_path}: exempt_paths must be a list of strings")
                policy = replace(policy, exempt_paths=frozenset(value))
                continue
            sub_type = _YAML_KEY_MAP[key][0]
            assert sub_type is not None  # mapping keys always carry a dataclass
            if not isinstance(value, dict):
                raise ValueError(f"{policy_path}: '{key}' must be a mapping")
            current = getattr(policy, key)
            known = {f.name for f in sub_type.__dataclass_fields__.values()}
            unknown = set(value) - known
            if unknown:
                raise ValueError(
                    f"{policy_path}: unknown '{key}' keys {sorted(unknown)} (known: {sorted(known)})"
                )
            if key == "auth" and "admin_password_file" in value:
                value = dict(value)
                value["admin_password_file"] = Path(str(value["admin_password_file"])).expanduser()
            if key == "auth" and "roles_file" in value:
                value = dict(value)
                value["roles_file"] = Path(str(value["roles_file"])).expanduser()
            if key == "auth" and "api_tokens_file" in value:
                value = dict(value)
                value["api_tokens_file"] = Path(str(value["api_tokens_file"])).expanduser()
            if key == "cors" and "allow_origins" in value:
                value = dict(value)
                value["allow_origins"] = tuple(value["allow_origins"])
            if key == "cors" and "allow_methods" in value:
                value = dict(value)
                value["allow_methods"] = tuple(value["allow_methods"])
            if key == "cors" and "allow_headers" in value:
                value = dict(value)
                value["allow_headers"] = tuple(value["allow_headers"])
            if key == "csrf" and "protected_methods" in value:
                value = dict(value)
                value["protected_methods"] = frozenset(m.upper() for m in value["protected_methods"])
            if key == "rate_limit" and "exempt_paths" in value:
                value = dict(value)
                value["exempt_paths"] = frozenset(value["exempt_paths"])
            policy = replace(policy, **{key: sub_type(**value)})

    # Environment override: credential-file location (hermetic tests and
    # isolated deployments; default remains ~/.chorais/admin.pass).
    env_password_file = env.get("SUTARTI_ADMIN_PASSWORD_FILE")
    if env_password_file:
        policy = replace(
            policy,
            auth=replace(
                policy.auth, admin_password_file=Path(env_password_file).expanduser()
            ),
        )

    # Environment override: role-store location (hermetic tests and isolated
    # deployments; default remains ~/.chorais/roles.yaml). Absent file ->
    # built-in default posture (FileRoleManager), never created as a side
    # effect.
    env_roles_file = env.get("SUTARTI_ROLES_FILE")
    if env_roles_file:
        policy = replace(
            policy,
            auth=replace(policy.auth, roles_file=Path(env_roles_file).expanduser()),
        )

    # Environment override: governed API-token store location (hermetic tests
    # and isolated deployments; default remains ~/.chorais/api_tokens.json).
    # AL3-WP-3 Stream A.
    env_tokens_file = env.get("SUTARTI_API_TOKENS_FILE")
    if env_tokens_file:
        policy = replace(
            policy,
            auth=replace(
                policy.auth, api_tokens_file=Path(env_tokens_file).expanduser()
            ),
        )

    # Environment override (compat with the pre-consolidation demonstration
    # posture): comma-separated explicit origins, or "*" for the wildcard
    # posture (which disables credentials — see CorsPolicy).
    raw_origins = env.get("SUTARTI_CORS_ORIGINS")
    if raw_origins:
        origins = tuple(o.strip() for o in raw_origins.split(",") if o.strip())
        allow_credentials = "*" not in origins
        policy = replace(
            policy,
            cors=replace(
                policy.cors, allow_origins=origins, allow_credentials=allow_credentials
            ),
        )

    return policy


# =====================================================================
# ONE session model
# =====================================================================


@dataclass
class OperatorSession:
    """The single operator session model on the consolidated origin."""

    session_id: str
    csrf_token: str
    user_id: str
    email: str
    roles: list[str]
    created_at: float
    last_seen: float
    fingerprint: str | None = None
    csrf_failures: int = 0

    def to_user(self) -> dict[str, Any]:
        """User envelope attached to ``request.state.user`` (contract parity
        with the Presence UI / RBAC consumers)."""
        return {"user_id": self.user_id, "email": self.email, "roles": list(self.roles)}


def compute_fingerprint(ip: str, user_agent: str) -> str:
    """Client fingerprint (SHA-256 of ``ip|user-agent``).

    Ported concept from ``chorais/web/session/manager.py`` (the only
    production-shaped fingerprint implementation; the two orphaned variants
    in ``chorais/web/security/`` are not ported)."""
    return hashlib.sha256(f"{ip}|{user_agent}".encode("utf-8")).hexdigest()


def request_fingerprint(request: Request, policy: SecurityPolicy) -> str | None:
    """Client fingerprint for an HTTP request under the session policy.

    Single definition shared by the middleware (session load) and the login
    router (binding at session creation) — two computations would drift."""
    if policy.session.fingerprint_binding != "ip_ua":
        return None
    ip = request.client.host if request.client else "unknown"
    ua = request.headers.get("user-agent", "unknown")
    return compute_fingerprint(ip, ua)


class OperatorSessionStore:
    """In-memory session store with sliding expiry and optional binding.

    ONE session model for the operator origin. Explicit construction (no
    global singleton that silently keeps the first configuration it sees —
    the singleton defect observed in the chorais-web estate is not carried
    over)."""

    def __init__(self, policy: SecurityPolicy):
        self.policy = policy
        self._sessions: dict[str, OperatorSession] = {}

    def create(
        self,
        user_id: str,
        email: str,
        roles: Iterable[str],
        fingerprint: str | None = None,
    ) -> OperatorSession:
        now = time.time()
        session = OperatorSession(
            session_id=secrets.token_urlsafe(32),
            csrf_token=secrets.token_urlsafe(32),
            user_id=user_id,
            email=email,
            roles=list(roles),
            created_at=now,
            last_seen=now,
            fingerprint=fingerprint,
        )
        self._sessions[session.session_id] = session
        return session

    def get(self, session_id: str, *, client_fingerprint: str | None = None) -> OperatorSession | None:
        """Load a live session, applying sliding expiry and optional
        fingerprint binding. Expired/invalid sessions are revoked, not
        hidden — an unexplained live value would be a defect."""
        session = self._sessions.get(session_id)
        if session is None:
            return None
        now = time.time()
        if now - session.last_seen > self.policy.session.expiry_seconds:
            self._sessions.pop(session_id, None)
            return None
        if (
            session.fingerprint is not None
            and client_fingerprint is not None
            and not secrets.compare_digest(session.fingerprint, client_fingerprint)
        ):
            logger.warning(
                "Session fingerprint mismatch — session revoked (user=%s)", session.user_id
            )
            self._sessions.pop(session_id, None)
            return None
        session.last_seen = now  # sliding renewal
        return session

    def revoke(self, session_id: str) -> bool:
        return self._sessions.pop(session_id, None) is not None

    def record_csrf_failure(self, session: OperatorSession) -> bool:
        """Count a failed CSRF validation; returns True when the session is
        now locked out (policy: ``csrf.max_validation_failures``)."""
        session.csrf_failures += 1
        if session.csrf_failures >= self.policy.csrf.max_validation_failures:
            self._sessions.pop(session.session_id, None)
            logger.warning("CSRF lockout — session revoked (user=%s)", session.user_id)
            return True
        return False

    def reset_csrf_failures(self, session: OperatorSession) -> None:
        session.csrf_failures = 0


# =====================================================================
# ONE authentication authority
# =====================================================================


class AdminPasswordFile:
    """Admin operator credential: bcrypt hash in a 0o600 file.

    Ported from ``chorais/web/auth/password_file.py`` (the only real
    credential path in the estate). The generated-password length is policy
    (``auth.generated_password_length``, default 16 — the ported default of
    8 was weak)."""

    def __init__(self, path: Path, generated_password_length: int = 16):
        self.path = path
        self.generated_password_length = generated_password_length

    def load_or_create(self) -> tuple[str, bool, str | None]:
        """Returns ``(bcrypt_hash, is_new, plaintext_if_new)``. The plaintext
        is returned exactly once at first-run generation (operator evidence:
        it is never stored or logged again)."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            return self.path.read_bytes().decode("utf-8"), False, None
        alphabet = string.ascii_letters + string.digits
        password = "".join(
            secrets.choice(alphabet) for _ in range(self.generated_password_length)
        )
        hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        self.path.write_bytes(hashed)
        self.path.chmod(0o600)
        return hashed.decode("utf-8"), True, password

    def verify(self, password: str, hashed: str) -> bool:
        try:
            return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
        except (ValueError, TypeError):
            return False


class OperatorAuthService:
    """The single authentication authority for the operator origin.

    Admin-only: username ``admin`` (case-insensitive) verified against the
    bcrypt password file. The email-login path of the source estate is NOT
    ported — it was a placeholder that always rejected (no user-password
    store exists); porting it would fabricate a capability.

    WS-3 (CAND-0146 P3): role resolution happens HERE, exactly once per
    login, via the RoleManager (deny-by-default: an unassigned subject
    raises PermissionError — credentials verified, authority absent). The
    resolved roles are carried by the session; nothing re-reads the role
    store per authorisation decision (Session Authority Principle)."""

    def __init__(self, policy: SecurityPolicy, role_manager: RoleManager | None = None):
        from chorais.web.rbac.roles import FileRoleManager

        self.policy = policy
        self._password_file = AdminPasswordFile(
            path=policy.auth.admin_password_file,
            generated_password_length=policy.auth.generated_password_length,
        )
        self.role_manager: RoleManager = (
            role_manager if role_manager is not None else FileRoleManager(policy.auth.roles_file)
        )
        self._admin_password_hash: str | None = None

    def _credential_hash(self) -> str:
        """Materialise the credential on first authentication, not at app
        construction: building the operator origin must not generate
        credentials as a side effect (Configuration Evidence: generation is
        observable and happens exactly once, when an operator first logs in)."""
        if self._admin_password_hash is None:
            loaded, is_new, plaintext = self._password_file.load_or_create()
            self._admin_password_hash = loaded
            if is_new:
                logger.warning(
                    "Generated new sutarti operator admin password (len=%d). "
                    "Stored hashed at %s. Shown ONCE below — record it now:\n"
                    "    admin password: %s",
                    self.policy.auth.generated_password_length,
                    self._password_file.path,
                    plaintext,
                )
        return self._admin_password_hash

    def authenticate(self, username: str, password: str) -> OperatorSession | None:
        """Verify credentials and issue a session, or ``None`` (single
        authority, single code path — no parallel verification models).

        Raises ``PermissionError`` when the credentials verify but the
        subject carries no role assignment (deny-by-default — an
        authenticated subject without authority is not issued a session;
        distinct from ``None``, which means the credentials failed)."""
        if username.strip().lower() != self.policy.auth.admin_user_id:
            return None
        if not self._password_file.verify(password, self._credential_hash()):
            return None
        roles = self.role_manager.roles_for_subject(self.policy.auth.admin_user_id)
        if not roles:
            logger.warning(
                "Credential verified for %r but subject has no role assignment "
                "(deny-by-default) — session refused (role store: %s)",
                self.policy.auth.admin_user_id,
                self.role_manager.describe().get("source"),
            )
            raise PermissionError(
                f"Authenticated subject {self.policy.auth.admin_user_id!r} has no assigned authority"
            )
        logger.info(
            "Roles resolved at login for %r: %s (Session Authority Principle: "
            "the session is the runtime authority object)",
            self.policy.auth.admin_user_id,
            roles,
        )
        return OperatorSession(
            session_id="",  # assigned by the store on registration
            csrf_token="",
            user_id=self.policy.auth.admin_user_id,
            email=self.policy.auth.admin_email,
            roles=roles,
            created_at=0.0,
            last_seen=0.0,
        )


class ApiTokenRecord:
    """Stored authority record for one governed API token (AL3-WP-3 Stream A).

    Carries the SAME role snapshot a session does (Session Authority
    Principle): roles resolve exactly once at issuance via the single
    authentication authority; nothing re-reads the role store per
    authorisation decision. Only the SHA-256 hash of the token is persisted —
    the plaintext is shown once at issuance and never stored or logged."""

    __slots__ = ("token_hash", "user_id", "email", "roles", "created_at")

    def __init__(
        self,
        token_hash: str,
        user_id: str,
        email: str,
        roles: list[str],
        created_at: float,
    ):
        self.token_hash = token_hash
        self.user_id = user_id
        self.email = email
        self.roles = roles
        self.created_at = created_at

    def to_storage(self) -> dict[str, Any]:
        return {
            "token_hash": self.token_hash,
            "user_id": self.user_id,
            "email": self.email,
            "roles": list(self.roles),
            "created_at": self.created_at,
        }

    @classmethod
    def from_storage(cls, data: dict[str, Any]) -> "ApiTokenRecord":
        return cls(
            token_hash=data["token_hash"],
            user_id=data["user_id"],
            email=data["email"],
            roles=list(data.get("roles", [])),
            created_at=float(data.get("created_at", 0.0)),
        )


def hash_api_token(token: str) -> str:
    """SHA-256 of the plaintext token (storage key only — never reversible
    for high-entropy random tokens; the plaintext is never persisted)."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def bearer_token_from_headers(headers: Any, scheme: str = "bearer") -> str | None:
    """Extract an API token from an ``Authorization: Bearer <token>`` header.

    Returns ``None`` when the header is absent or uses another scheme — the
    caller cannot distinguish those, which is truthful: neither constitutes
    a presented token."""
    value = headers.get("authorization")
    if not value:
        return None
    parts = value.strip().split(None, 1)
    if len(parts) != 2 or parts[0].lower() != scheme:
        return None
    token = parts[1].strip()
    return token or None


class ApiTokenStore:
    """Governed CLI API-token store (AL3-WP-3 Stream A).

    ONE credential-exchange authority: tokens are minted ONLY by
    ``POST /auth/token``, which verifies credentials through the SAME
    ``OperatorAuthService.authenticate`` path as ``/auth/login`` and
    snapshots the resolved roles exactly once. Resolution of a presented
    token synthesises a session-shaped authority object, so
    ``require_permission`` and the ROUTE_PERMISSIONS map enforce RBAC
    unchanged — the token never bypasses the authorisation model.

    Storage: hashes only, file-backed at ``auth.api_tokens_file`` (0o600),
    mirroring ``AdminPasswordFile``. Lazy load: app construction must not
    create credential material (WS-1 invariant)."""

    def __init__(self, path: Path):
        self.path = path
        self._records: dict[str, ApiTokenRecord] | None = None

    def _load(self) -> dict[str, ApiTokenRecord]:
        if self._records is None:
            self._records = {}
            if self.path.exists():
                data = json.loads(self.path.read_text(encoding="utf-8"))
                if not isinstance(data, list):
                    raise ValueError(f"{self.path}: API token store must be a JSON list")
                for entry in data:
                    record = ApiTokenRecord.from_storage(entry)
                    self._records[record.token_hash] = record
        return self._records

    def _save(self) -> None:
        records = self._records or {}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps([r.to_storage() for r in records.values()], indent=2),
            encoding="utf-8",
        )
        self.path.chmod(0o600)

    def issue(self, user_id: str, email: str, roles: list[str]) -> str:
        """Mint a new token for an already-authenticated subject and persist
        its hash. Returns the plaintext exactly once."""
        token = secrets.token_urlsafe(32)
        record = ApiTokenRecord(
            token_hash=hash_api_token(token),
            user_id=user_id,
            email=email,
            roles=list(roles),
            created_at=time.time(),
        )
        self._load()[record.token_hash] = record
        self._save()
        return token

    def resolve(self, token: str) -> ApiTokenRecord | None:
        """Resolve a presented plaintext token to its stored authority
        record, or ``None`` (unknown tokens are absent authority, not hidden
        authority)."""
        records = self._load()
        token_hash = hash_api_token(token)
        record = records.get(token_hash)
        if record is None:
            return None
        if not hmac.compare_digest(record.token_hash, token_hash):
            return None
        return record

    def revoke_token(self, token: str) -> bool:
        """Revoke by plaintext token (the presented credential is the
        credential revoked). Returns whether a live token was revoked."""
        records = self._load()
        token_hash = hash_api_token(token)
        if records.pop(token_hash, None) is None:
            return False
        self._save()
        return True

    def describe(self) -> dict[str, Any]:
        """Configuration-evidence view (no token material)."""
        records = self._load()
        return {
            "path": str(self.path),
            "exists": self.path.exists(),
            "active_tokens": len(records),
        }


# =====================================================================
# ONE rate-limit engine (algorithm = policy choice)
# =====================================================================


class _SlidingWindowStrategy:
    """True sliding window: timestamps in the window."""

    def __init__(self, window_seconds: int):
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def check(self, key: str, limit: int, burst: float) -> tuple[bool, dict[str, Any]]:
        now = time.time()
        hits = self._hits[key]
        cutoff = now - self.window_seconds
        while hits and hits[0] <= cutoff:
            hits.popleft()
        max_requests = int(limit * burst)
        if len(hits) >= max_requests:
            retry_after = max(1, int(self.window_seconds - (now - hits[0])) + 1)
            return False, {
                "limit": max_requests,
                "remaining": 0,
                "retry_after": retry_after,
                "reset": int(now + retry_after),
            }
        hits.append(now)
        return True, {
            "limit": max_requests,
            "remaining": max_requests - len(hits),
            "retry_after": 0,
            "reset": int(now + self.window_seconds),
        }


class _TokenBucketStrategy:
    """Token bucket: refill rate ``limit / window`` per second, capacity
    ``limit * burst``."""

    def __init__(self, window_seconds: int):
        self.window_seconds = window_seconds
        self._buckets: dict[str, tuple[float, float]] = {}

    def check(self, key: str, limit: int, burst: float) -> tuple[bool, dict[str, Any]]:
        now = time.time()
        capacity = float(limit * burst)
        refill_rate = limit / self.window_seconds
        tokens, last = self._buckets.get(key, (capacity, now))
        tokens = min(capacity, tokens + (now - last) * refill_rate)
        if tokens < 1.0:
            retry_after = max(1, int((1.0 - tokens) / refill_rate) + 1)
            self._buckets[key] = (tokens, now)
            return False, {
                "limit": int(capacity),
                "remaining": 0,
                "retry_after": retry_after,
                "reset": int(now + retry_after),
            }
        self._buckets[key] = (tokens - 1.0, now)
        return True, {
            "limit": int(capacity),
            "remaining": int(tokens - 1.0),
            "retry_after": 0,
            "reset": int(now + self.window_seconds),
        }


class RateLimitEngine:
    """ONE rate-limit engine; the algorithm is a policy choice
    (``rate_limit.algorithm``), not a parallel implementation."""

    def __init__(self, policy: RateLimitPolicy):
        self.policy = policy
        if policy.algorithm == "sliding_window":
            self._strategy: Any = _SlidingWindowStrategy(policy.window_seconds)
        elif policy.algorithm == "token_bucket":
            self._strategy = _TokenBucketStrategy(policy.window_seconds)
        else:
            raise ValueError(
                f"Unknown rate-limit algorithm '{policy.algorithm}' "
                "(known: sliding_window, token_bucket)"
            )

    def check_ip(self, ip: str) -> tuple[bool, dict[str, Any]]:
        return self._strategy.check(f"ip:{ip}", self.policy.ip_requests_per_window, self.policy.burst_multiplier)

    def check_session(self, session_id: str) -> tuple[bool, dict[str, Any]]:
        return self._strategy.check(
            f"session:{session_id}", self.policy.session_requests_per_window, self.policy.burst_multiplier
        )


# =====================================================================
# ONE middleware: authentication gate + CSRF + rate limit + headers
# =====================================================================

_SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})
_PROTECTED_PREFIXES = ("/api/", "/auth/", "/ws/")


def _rate_limit_response(info: dict[str, Any]) -> JSONResponse:
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Rate limit exceeded",
            "retry_after": info["retry_after"],
        },
        headers={
            "Retry-After": str(info["retry_after"]),
            "X-RateLimit-Limit": str(info["limit"]),
            "X-RateLimit-Remaining": str(info["remaining"]),
            "X-RateLimit-Reset": str(info["reset"]),
        },
    )


class OperatorAuthMiddleware(BaseHTTPMiddleware):
    """Single dispatch for the governed security estate.

    Order per request: rate limit (ip) -> session load (sliding renewal,
    optional fingerprint) -> authorisation gate (401) -> CSRF validation
    (403) -> rate limit (session) -> downstream -> cookie refresh + security
    headers.

    WebSocket scopes bypass BaseHTTPMiddleware by design; WS endpoints call
    :func:`authenticate_websocket` at handshake (see evidence record)."""

    def __init__(
        self,
        app: ASGIApp,
        *,
        policy: SecurityPolicy,
        store: OperatorSessionStore,
        limiter: RateLimitEngine,
        token_store: ApiTokenStore | None = None,
    ):
        super().__init__(app)
        self.policy = policy
        self.store = store
        self.limiter = limiter
        # AL3-WP-3 Stream A: governed API-token authority (CLI path). Optional
        # so no token authority exists unless one is configured — absence is
        # truthful, never a silently active credential path.
        self.token_store = token_store

    def _bearer_token(self, request: Request) -> str | None:
        return bearer_token_from_headers(request.headers)

    # -- helpers ------------------------------------------------------

    def _session_cookie(self, request: Request) -> str | None:
        return request.cookies.get(self.policy.session.cookie_name)

    def _client_fingerprint(self, request: Request) -> str | None:
        return request_fingerprint(request, self.policy)

    def _validate_csrf(self, request: Request, session: OperatorSession) -> JSONResponse | None:
        supplied = request.headers.get(self.policy.csrf.header_name)
        if supplied and secrets.compare_digest(supplied, session.csrf_token):
            self.store.reset_csrf_failures(session)
            return None
        locked = self.store.record_csrf_failure(session)
        detail = (
            "Session locked after repeated CSRF validation failures"
            if locked
            else "Missing CSRF token in header"
        )
        return JSONResponse(status_code=403, content={"detail": detail})

    def _auth_required_response(self) -> JSONResponse:
        return JSONResponse(status_code=401, content={"detail": "Authentication required"})

    def _apply_headers(self, response: Any, request: Request) -> None:
        if not self.policy.headers.enabled:
            return
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "no-referrer-when-downgrade")
        if self.policy.headers.hsts and request.url.scheme == "https":
            response.headers.setdefault(
                "Strict-Transport-Security",
                f"max-age={self.policy.headers.hsts_max_age}; includeSubDomains",
            )

    def _refresh_cookies(self, response: Any, session: OperatorSession) -> None:
        sp = self.policy.session
        response.set_cookie(
            key=sp.cookie_name,
            value=session.session_id,
            max_age=sp.expiry_seconds,
            path="/",
            httponly=True,
            samesite=sp.samesite,
            secure=sp.secure,
        )
        response.set_cookie(
            key=sp.csrf_cookie_name,
            value=session.csrf_token,
            max_age=sp.expiry_seconds,
            path="/",
            httponly=False,  # the frontend must read this to echo the header
            samesite=sp.samesite,
            secure=sp.secure,
        )

    # -- dispatch -----------------------------------------------------

    async def dispatch(self, request: Request, call_next: Callable[[Request], Any]):
        path = request.url.path
        method = request.method.upper()
        client_ip = request.client.host if request.client else "unknown"

        # 1. Rate limit (ip tier) — before any other work.
        if self.limiter.policy.enabled and path not in self.limiter.policy.exempt_paths:
            allowed, info = self.limiter.check_ip(client_ip)
            if not allowed:
                return _rate_limit_response(info)

        # 2. Session load (one session model) — cookie first (browser path),
        #    then the governed API-token bearer (CLI path; AL3-WP-3 Stream A).
        #    A presented token synthesises a session-shaped authority object
        #    from its issued role snapshot, so every downstream enforcement
        #    point (require_permission, ROUTE_PERMISSIONS) is unchanged.
        session: OperatorSession | None = None
        auth_via = "none"
        raw_session_id = self._session_cookie(request)
        if raw_session_id:
            session = self.store.get(raw_session_id, client_fingerprint=self._client_fingerprint(request))
            if session is not None:
                auth_via = "session"
        bearer_token = self._bearer_token(request)
        if session is None and bearer_token and self.token_store is not None:
            record = self.token_store.resolve(bearer_token)
            if record is not None:
                session = OperatorSession(
                    session_id=f"api-token:{record.token_hash[:12]}",
                    csrf_token="",  # header-borne credential: not CSRF-protected
                    user_id=record.user_id,
                    email=record.email,
                    roles=list(record.roles),
                    created_at=record.created_at,
                    last_seen=time.time(),
                )
                auth_via = "api_token"
        request.state.session = session
        request.state.user = session.to_user() if session else None
        request.state.auth_via = auth_via

        # 3. Authorisation decision.
        protected = path.startswith(_PROTECTED_PREFIXES)
        exempt = path in self.policy.exempt_paths
        mutating = method in self.policy.csrf.protected_methods

        if protected and not exempt:
            if session is None:
                return self._auth_required_response()
            if mutating and auth_via == "session":
                # CSRF protects ambient (cookie-borne) credentials. A bearer
                # token is presented explicitly per request and cannot be
                # cross-site relayed — the synchronizer token does not apply
                # (documented in describe_security_mechanisms).
                failure = self._validate_csrf(request, session)
                if failure is not None:
                    return failure
        elif not protected and mutating:
            # Mutating writes outside the API/auth namespaces still require
            # an authenticated, CSRF-validated operator.
            if session is None:
                return self._auth_required_response()
            if auth_via == "session":
                failure = self._validate_csrf(request, session)
                if failure is not None:
                    return failure

        # 4. Session-tier rate limit for authenticated traffic.
        if (
            self.limiter.policy.enabled
            and session is not None
            and path not in self.limiter.policy.exempt_paths
        ):
            allowed, info = self.limiter.check_session(session.session_id)
            if not allowed:
                return _rate_limit_response(info)

        response = await call_next(request)

        # 5. Cookie refresh (single flag policy — no endpoint drift) + headers.
        #    Bearer-authenticated requests never receive session cookies: the
        #    synthetic session is not a store member, and minting cookies for
        #    a header-borne credential would fabricate a session.
        if session is not None and auth_via == "session" and hasattr(response, "set_cookie"):
            self._refresh_cookies(response, session)
        self._apply_headers(response, request)
        return response


# =====================================================================
# WebSocket handshake authentication
# =====================================================================


def authenticate_websocket(
    websocket: WebSocket,
    store: OperatorSessionStore,
    policy: SecurityPolicy,
) -> OperatorSession | None:
    """Authenticate a WebSocket handshake from the session cookie.

    BaseHTTPMiddleware does not intercept websocket scopes, so WS endpoints
    call this at handshake and reject unauthenticated clients before
    ``accept()`` (Runtime evidence: recorded in the WS-1 evidence file)."""
    raw = websocket.headers.get("cookie", "")
    cookies: dict[str, str] = {}
    for part in raw.split(";"):
        name, _, value = part.strip().partition("=")
        if name:
            cookies[name] = value
    session_id = cookies.get(policy.session.cookie_name)
    if not session_id:
        return None
    ua = websocket.headers.get("user-agent", "unknown")
    client = websocket.client
    ip = client.host if client else "unknown"
    fingerprint = (
        compute_fingerprint(ip, ua) if policy.session.fingerprint_binding == "ip_ua" else None
    )
    return store.get(session_id, client_fingerprint=fingerprint)


# =====================================================================
# /auth router (same wire contract as the Presence UI expects)
# =====================================================================


class LoginRequest(BaseModel):
    """Login request body (contract parity with the Presence UI)."""

    username: str = Field(..., description="'admin'")
    password: str = Field(..., description="Password")


class LoginResponse(BaseModel):
    """Login response body."""

    status: str
    user: dict
    csrf_token: str


class LogoutResponse(BaseModel):
    status: str


class TokenIssueResponse(BaseModel):
    """Governed API-token exchange response (AL3-WP-3 Stream A)."""

    status: str
    token: str
    user: dict


class TokenRevokeResponse(BaseModel):
    status: str
    revoked: bool


class UserInfo(BaseModel):
    user_id: str
    email: str
    roles: list[str]


class MeResponse(BaseModel):
    status: str
    user: UserInfo


def build_auth_router(
    policy: SecurityPolicy,
    store: OperatorSessionStore,
    auth_service: OperatorAuthService,
    token_store: ApiTokenStore | None = None,
) -> APIRouter:
    """Build the ``/auth`` router with explicit dependency injection.

    ONE flag policy: cookies set here use ``policy.session`` — the drift
    between login-endpoint and middleware cookie flags in the source estate
    is structurally impossible here because both read the same policy."""

    # AL3-WP-2 (DEMO-AL:3, A-1): /auth/me declares its permission from the
    # canonical map (same constants, WS3-AC-1 parity). Local import keeps
    # the module import graph unchanged for login/logout mechanics.
    from .authorisation import Permission, require_permission

    router = APIRouter(prefix="/auth")
    sp = policy.session

    def _login_response(session: OperatorSession) -> JSONResponse:
        response = JSONResponse(
            content={
                "csrf_token": session.csrf_token,
                "status": "ok",
                "user": {
                    "email": session.email,
                    "roles": session.roles,
                    "user_id": session.user_id,
                },
            },
            status_code=200,
        )
        response.set_cookie(
            key=sp.cookie_name,
            value=session.session_id,
            max_age=sp.expiry_seconds,
            path="/",
            httponly=True,
            samesite=sp.samesite,
            secure=sp.secure,
        )
        response.set_cookie(
            key=sp.csrf_cookie_name,
            value=session.csrf_token,
            max_age=sp.expiry_seconds,
            path="/",
            httponly=False,
            samesite=sp.samesite,
            secure=sp.secure,
        )
        return response

    @router.post("/login", response_model=LoginResponse)
    async def login(data: LoginRequest, request: Request) -> JSONResponse:
        try:
            session = auth_service.authenticate(data.username, data.password)
        except PermissionError:
            # Deny-by-default (WS-3 Ruling 1): credentials verified but the
            # subject has no role assignment — authority absent, not identity.
            raise HTTPException(
                status_code=403,
                detail="Credential verified but subject has no assigned authority",
            )
        if session is None:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        # Bind the client fingerprint at creation (policy-selected) — without
        # this the binding policy would silently never engage.
        registered = store.create(
            user_id=session.user_id,
            email=session.email,
            roles=session.roles,
            fingerprint=request_fingerprint(request, policy),
        )
        return _login_response(registered)

    @router.post("/logout", response_model=LogoutResponse)
    async def logout(request: Request) -> JSONResponse:
        session = getattr(request.state, "session", None)
        if session is not None:
            store.revoke(session.session_id)
        response = JSONResponse(content={"status": "ok"}, status_code=200)
        response.delete_cookie(key=sp.cookie_name, path="/")
        response.delete_cookie(key=sp.csrf_cookie_name, path="/")
        return response

    # AL3-WP-3 Stream A: governed CLI token exchange. Credential verification
    # and role resolution use the SAME authentication authority as /auth/login
    # (no second identity plane); the token record snapshots the resolved
    # roles exactly once (Session Authority Principle). No cookies are set —
    # the token is presented explicitly via Authorization: Bearer.
    @router.post("/token", response_model=TokenIssueResponse)
    async def issue_token(data: LoginRequest) -> JSONResponse:
        if token_store is None:
            raise HTTPException(status_code=404, detail="API-token authority not configured")
        try:
            session = auth_service.authenticate(data.username, data.password)
        except PermissionError:
            raise HTTPException(
                status_code=403,
                detail="Credential verified but subject has no assigned authority",
            )
        if session is None:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        token = token_store.issue(
            user_id=session.user_id,
            email=session.email,
            roles=list(session.roles),
        )
        logger.info(
            "API token issued for %r (roles resolved at issuance: %s)",
            session.user_id,
            session.roles,
        )
        return JSONResponse(
            status_code=200,
            content={
                "status": "ok",
                "token": token,
                "user": {
                    "email": session.email,
                    "roles": session.roles,
                    "user_id": session.user_id,
                },
            },
        )

    @router.post("/token/revoke", response_model=TokenRevokeResponse)
    async def revoke_token(request: Request) -> JSONResponse:
        if token_store is None:
            raise HTTPException(status_code=404, detail="API-token authority not configured")
        token = bearer_token_from_headers(request.headers)
        if token is None:
            # The presented credential is the credential revoked; a cookie
            # session cannot revoke a bearer token it does not possess.
            raise HTTPException(status_code=401, detail="Bearer token required")
        revoked = token_store.revoke_token(token)
        if not revoked:
            raise HTTPException(status_code=401, detail="Invalid or already-revoked token")
        return JSONResponse(status_code=200, content={"status": "ok", "revoked": True})

    @router.get(
        "/me",
        response_model=MeResponse,
        # AL3-WP-2 (DEMO-AL:3, A-1): declared from the SAME published map as
        # every other operator route (WS3-AC-1/AC-5 parity). The map entry
        # ("GET", "/auth/me") -> READ is authoritative; this dependency makes
        # the enforcement inspectable alongside the classification.
        dependencies=[Depends(require_permission(Permission.READ))],
    )
    async def me(request: Request) -> MeResponse:
        session = getattr(request.state, "session", None)
        if session is None:
            raise HTTPException(status_code=401, detail="Authentication required")
        return MeResponse(
            status="ok",
            user=UserInfo(
                user_id=session.user_id, email=session.email, roles=list(session.roles)
            ),
        )

    return router


# =====================================================================
# WS1-AC-6: mechanism -> policy -> runtime -> evidence trace
# =====================================================================


def describe_security_mechanisms() -> list[dict[str, str]]:
    """Self-describing traceability for every protection mechanism.

    Each entry names the Runtime enforcement point, the governing Policy
    keys, and the Evidence location. Mounted at ``GET /api/security/policy``
    so the surface itself is truthful about its own protections."""
    evidence = "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-EVIDENCE.md"
    tests = "tests/unit/test_sutarti_operator_security_x146.py"
    return [
        {
            "mechanism": "authentication",
            "runtime": "OperatorAuthMiddleware.dispatch (session gate) + OperatorAuthService.authenticate (/auth/login verify)",
            "policy": "auth.*; exempt_paths",
            "evidence": f"{tests} :: test_login_and_authenticated_access, test_unauthenticated_api_rejected; {evidence} WS1-AC-1/AC-5",
        },
        {
            "mechanism": "session",
            "runtime": "OperatorSessionStore.get (sliding expiry, fingerprint binding) + OperatorAuthMiddleware._refresh_cookies",
            "policy": "session.*",
            "evidence": f"{tests} :: test_session_sliding_expiry, test_fingerprint_binding; {evidence} WS1-AC-3",
        },
        {
            "mechanism": "csrf",
            "runtime": "OperatorAuthMiddleware._validate_csrf (synchronizer token vs session record, failure lockout)",
            "policy": "csrf.*",
            "evidence": f"{tests} :: test_mutating_requires_csrf, test_csrf_lockout; {evidence} WS1-AC-4",
        },
        {
            "mechanism": "rate_limiting",
            "runtime": "RateLimitEngine.check_ip / check_session inside OperatorAuthMiddleware.dispatch",
            "policy": "rate_limit.* (algorithm is a policy choice: sliding_window | token_bucket)",
            "evidence": f"{tests} :: test_rate_limit_policy_algorithms, test_rate_limit_429; {evidence} WS1-AC-6",
        },
        {
            "mechanism": "cors",
            "runtime": "CORSMiddleware wiring in create_sutarti_api (explicit origins; credentials forced off under wildcard)",
            "policy": "cors.*; SUTARTI_CORS_ORIGINS env override",
            "evidence": f"{tests} :: test_cors_policy_wildcard_disables_credentials; {evidence}",
        },
        {
            "mechanism": "security_headers",
            "runtime": "OperatorAuthMiddleware._apply_headers",
            "policy": "headers.*",
            "evidence": f"{tests} :: test_security_headers_applied; {evidence}",
        },
        {
            "mechanism": "destructive_endpoint_protection",
            "runtime": "OperatorAuthMiddleware authorisation gate over /api/* (covers /api/shutdown, /api/cluster/proxy)",
            "policy": "exempt_paths (destructive endpoints are never exempt)",
            "evidence": f"{tests} :: test_shutdown_and_proxy_require_auth; {evidence} WS1-AC-2",
        },
        {
            "mechanism": "websocket_handshake_auth",
            "runtime": "authenticate_websocket called by every /ws/* endpoint before accept",
            "policy": "session.*",
            "evidence": f"{tests} :: test_websocket_requires_session; {evidence}",
        },
        # WS-3 (CAND-0146 P3): the authorisation layer. Roles resolve at login
        # (RoleManager, deny-by-default); enforcement uses the session's
        # resolved roles against the canonical permission model.
        {
            "mechanism": "authorisation",
            "runtime": "require_permission dependencies (sutarti/web/authorisation.py ROUTE_PERMISSIONS) + /ws/live subscription check via chorais.web.rbac (permissions_for_role_strings)",
            "policy": "auth.roles_file (RoleManager store, deny-by-default); route classification published at GET /api/security/policy as route_permissions",
            "evidence": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-EVIDENCE.md WS3-AC-1..AC-7; tests/unit/test_sutarti_operator_authorisation_x146.py",
        },
        # AL3-WP-3 Stream A: governed CLI API-token exchange. Header-borne
        # credential; CSRF does not apply to explicitly presented tokens.
        {
            "mechanism": "api_token",
            "runtime": "POST /auth/token (credential exchange via OperatorAuthService.authenticate) + ApiTokenStore.resolve inside OperatorAuthMiddleware.dispatch (bearer branch synthesises a session-shaped authority object; require_permission enforces RBAC unchanged)",
            "policy": "auth.api_tokens_file (hash-only store, 0o600); exempt_paths /auth/token + /auth/token/revoke (authentication mechanics); csrf skipped for bearer-presented credentials",
            "evidence": "tests/unit/test_sutarti_cli_token_mechanism_al3wp3.py; tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-3/AL3-WP3-TOKEN-MECHANISM.md",
        },
    ]
