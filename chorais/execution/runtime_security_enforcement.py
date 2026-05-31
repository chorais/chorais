"""X.8.4.4 — Runtime security posture enforcement (authoritative mode)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping
from chorais.execution.security_diagnostics import (
    SecurityDiagnostic,
    project_to_security_diagnostics,
    security_diagnostic_sort_key,
)


@dataclass(frozen=True, slots=True)
class RuntimeSecurityDiagnostic:
    code: str
    severity: str
    message: str
    evaluator: str = "security"
    posture_domain: str = "security"
    provenance: tuple[str, ...] = ()
    timestamp_recorded: str = ""
    details: Mapping[str, Any] = field(default_factory=dict)

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "severity": self.severity,
            "message": self.message,
            "evaluator": self.evaluator,
            "posture_domain": self.posture_domain,
            "provenance": list(self.provenance),
            "timestamp_recorded": self.timestamp_recorded,
            "details": dict(self.details),
        }


@dataclass(frozen=True, slots=True)
class RuntimeSecurityEnforcementResult:
    allowed: bool
    blocked: bool
    security_level: str
    diagnostics: tuple[RuntimeSecurityDiagnostic, ...] = ()
    security_diagnostics: tuple[SecurityDiagnostic, ...] = ()

    def __post_init__(self) -> None:
        canonical_security = project_to_security_diagnostics(self.diagnostics)
        object.__setattr__(self, "security_diagnostics", canonical_security)
        object.__setattr__(
            self,
            "diagnostics",
            tuple(
                sorted(
                    self.diagnostics,
                    key=lambda item: security_diagnostic_sort_key(
                        SecurityDiagnostic(
                            code=item.code,
                            severity=item.severity,
                            message=item.message,
                            evaluator=item.evaluator,
                            posture_domain=item.posture_domain,
                            provenance=tuple(item.provenance),
                            timestamp_recorded=item.timestamp_recorded,
                        )
                    ),
                )
            ),
        )


def enforce_security_posture(
    subject: Mapping[str, Any],
    metadata: Mapping[str, Any],
    context: Mapping[str, Any],
    posture: Mapping[str, Any],
) -> RuntimeSecurityEnforcementResult:
    """Authoritatively enforce runtime security posture.

    Deterministic inputs must produce deterministic decisions and diagnostics.
    """

    security_posture = _as_mapping(posture.get("security") if isinstance(posture, Mapping) else {})
    if not security_posture:
        security_posture = _as_mapping(posture)
    trust_posture = _as_mapping(posture.get("trust") if isinstance(posture, Mapping) else {})

    security_level = _normalize_security_level(security_posture.get("security_level") or "untrusted")
    diagnostics: list[RuntimeSecurityDiagnostic] = []

    if security_level == "untrusted":
        diagnostics.append(
            _diag(
                "X8440",
                "block",
                "Runtime security posture is untrusted",
                {"security_level": security_level},
            )
        )
        return RuntimeSecurityEnforcementResult(
            allowed=False,
            blocked=True,
            security_level=security_level,
            diagnostics=tuple(diagnostics),
        )

    if security_level == "guest":
        diagnostics.append(
            _diag(
                "X8441",
                "warn",
                "Runtime security posture is guest",
                {"security_level": security_level},
            )
        )

    loader_trust = _trust_scale(security_posture.get("loader_trust"), default=2)
    provider_trust = _trust_scale(security_posture.get("provider_trust"), default=2)
    persona_trust = _trust_scale(security_posture.get("persona_trust"), default=2)
    pipe_trust = _trust_scale(security_posture.get("pipe_trust"), default=2)
    federated_trust = _trust_scale(security_posture.get("federated_trust"), default=2)

    if not (loader_trust >= provider_trust >= persona_trust >= pipe_trust):
        diagnostics.append(
            _diag(
                "X8442",
                "block",
                "Security posture trust chain must be monotonic",
                {
                    "loader_trust": loader_trust,
                    "provider_trust": provider_trust,
                    "persona_trust": persona_trust,
                    "pipe_trust": pipe_trust,
                },
            )
        )

    required_providers = _required_assets(subject, metadata, "providers")
    required_personas = _required_assets(subject, metadata, "personas")
    required_pipes = _required_assets(subject, metadata, "pipes")

    allowed_providers = _as_str_set(security_posture.get("allowed_providers"))
    allowed_personas = _as_str_set(security_posture.get("allowed_personas"))
    allowed_pipes = _as_str_set(security_posture.get("allowed_pipes"))
    allowed_nodes = _as_str_set(security_posture.get("allowed_federated_nodes"))

    _validate_allowed_assets(
        required_assets=required_providers,
        allowed_assets=allowed_providers,
        category="provider",
        code="X8443",
        diagnostics=diagnostics,
    )
    _validate_allowed_assets(
        required_assets=required_personas,
        allowed_assets=allowed_personas,
        category="persona",
        code="X8444",
        diagnostics=diagnostics,
    )
    _validate_allowed_assets(
        required_assets=required_pipes,
        allowed_assets=allowed_pipes,
        category="pipe",
        code="X8445",
        diagnostics=diagnostics,
    )

    scena_trust = _trust_scale(
        trust_posture.get("scena_trust")
        or metadata.get("execution", {}).get("runtime_trust_level")
        or security_level,
        default=2,
    )
    binding_trust = _trust_scale(
        trust_posture.get("binding_trust")
        or security_posture.get("provider_trust")
        or security_level,
        default=2,
    )

    if provider_trust < scena_trust:
        diagnostics.append(
            _diag(
                "X8446",
                "block",
                "Provider trust is below scena trust requirement",
                {"provider_trust": provider_trust, "scena_trust": scena_trust},
            )
        )
    if persona_trust < scena_trust:
        diagnostics.append(
            _diag(
                "X8447",
                "block",
                "Persona trust is below scena trust requirement",
                {"persona_trust": persona_trust, "scena_trust": scena_trust},
            )
        )
    if pipe_trust < scena_trust:
        diagnostics.append(
            _diag(
                "X8448",
                "block",
                "Pipe trust is below scena trust requirement",
                {"pipe_trust": pipe_trust, "scena_trust": scena_trust},
            )
        )
    if binding_trust < scena_trust:
        diagnostics.append(
            _diag(
                "X8449",
                "block",
                "Binding trust is below scena trust requirement",
                {"binding_trust": binding_trust, "scena_trust": scena_trust},
            )
        )

    federation_meta = _as_mapping(metadata.get("federation"))
    federated_context = _as_mapping(context.get("federated_context"))
    routing_policy = _normalize_routing_policy(
        federation_meta.get("routing_policy")
        or federated_context.get("routing_policy")
        or ("remote" if bool(subject.get("remote_execution")) else "local")
    )

    federated = bool(
        federation_meta.get("federated")
        or federated_context.get("federated")
    )
    federated_node = str(
        federation_meta.get("federated_node")
        or federated_context.get("node_id")
        or ""
    ).strip()

    if routing_policy not in {"local", "remote", "hybrid"}:
        diagnostics.append(
            _diag(
                "X8455",
                "block",
                "Federated routing policy is invalid",
                {"routing_policy": routing_policy},
            )
        )

    if not federated and routing_policy in {"remote", "hybrid"}:
        diagnostics.append(
            _diag(
                "X8456",
                "block",
                "Remote or hybrid routing requires federated mode",
                {"routing_policy": routing_policy, "federated": federated},
            )
        )

    federated_provenance = _as_str_tuple(
        federation_meta.get("federated_provenance")
        or federated_context.get("provenance")
        or federation_meta.get("provenance")
    )
    signature_valid = _resolve_signature_valid(
        federation_meta.get("signature_valid")
        if "signature_valid" in federation_meta
        else federation_meta.get("signature_verified")
    )
    trust_authority = str(
        federation_meta.get("trust_authority")
        or federation_meta.get("signature_authority")
        or federated_context.get("trust_authority")
        or ""
    ).strip()
    known_authorities = _as_str_set(security_posture.get("known_federated_authorities"))
    trusted_authorities = _as_str_set(security_posture.get("trusted_federated_authorities"))

    if federated:
        classification = _classify_federated_node(
            signature_valid=signature_valid,
            trust_authority=trust_authority,
            known_authorities=known_authorities,
            trusted_authorities=trusted_authorities,
            federated_node=federated_node,
            federated_provenance=federated_provenance,
            federated_trust=federated_trust,
        )
        if classification == "trusted":
            diagnostics.append(
                _diag(
                    "X8451",
                    "info",
                    "Federated node classified as trusted",
                    {
                        "federated_node": federated_node,
                        "trust_authority": trust_authority,
                        "routing_policy": routing_policy,
                    },
                )
            )
        elif classification == "guest":
            diagnostics.append(
                _diag(
                    "X8452",
                    "warn",
                    "Federated node classified as guest",
                    {
                        "federated_node": federated_node,
                        "trust_authority": trust_authority,
                        "routing_policy": routing_policy,
                    },
                )
            )
        elif classification == "untrusted":
            diagnostics.append(
                _diag(
                    "X8453",
                    "block",
                    "Federated node is untrusted",
                    {
                        "federated_node": federated_node,
                        "trust_authority": trust_authority,
                        "routing_policy": routing_policy,
                    },
                )
            )
        else:
            diagnostics.append(
                _diag(
                    "X8454",
                    "block",
                    "Federated node trust metadata is unknown; fail-closed",
                    {
                        "federated_node": federated_node,
                        "trust_authority": trust_authority,
                        "routing_policy": routing_policy,
                    },
                )
            )

        if federated_context and federated_context.get("node_id") is not None:
            context_node = str(federated_context.get("node_id") or "").strip()
            if federated_node and context_node and federated_node != context_node:
                diagnostics.append(
                    _diag(
                        "X8457",
                        "block",
                        "Federated node identity mismatch between metadata and context",
                        {"metadata_node": federated_node, "context_node": context_node},
                    )
                )

        context_routing = _normalize_routing_policy(federated_context.get("routing_policy"))
        if federated_context.get("routing_policy") is not None and context_routing != routing_policy:
            diagnostics.append(
                _diag(
                    "X8458",
                    "block",
                    "Federated routing policy mismatch between metadata and context",
                    {"metadata_routing_policy": routing_policy, "context_routing_policy": context_routing},
                )
            )

        if not federated_provenance:
            diagnostics.append(
                _diag(
                    "X8459",
                    "block",
                    "Federated provenance is missing",
                    {"federated_node": federated_node},
                )
            )
        elif list(federated_provenance) != sorted(set(federated_provenance)):
            diagnostics.append(
                _diag(
                    "X84510",
                    "error",
                    "Federated provenance is not canonical",
                    {"federated_provenance": list(federated_provenance)},
                )
            )

    if federated:
        if federated_trust < scena_trust:
            diagnostics.append(
                _diag(
                    "X84410",
                    "block",
                    "Federated trust is below scena trust requirement",
                    {"federated_trust": federated_trust, "scena_trust": scena_trust},
                )
            )
        if federated_node and allowed_nodes and federated_node not in allowed_nodes:
            diagnostics.append(
                _diag(
                    "X84411",
                    "block",
                    "Federated node is not allowed by security posture",
                    {"federated_node": federated_node, "allowed_federated_nodes": sorted(allowed_nodes)},
                )
            )

        if routing_policy == "remote" and not federated_node:
            diagnostics.append(
                _diag(
                    "X84511",
                    "block",
                    "Remote federated routing requires a federated node identity",
                    {"routing_policy": routing_policy, "federated_node": federated_node},
                )
            )

        if routing_policy in {"remote", "hybrid"} and allowed_nodes and federated_node not in allowed_nodes:
            diagnostics.append(
                _diag(
                    "X84512",
                    "block",
                    "Federated routing target is not in allowed_federated_nodes",
                    {
                        "routing_policy": routing_policy,
                        "federated_node": federated_node,
                        "allowed_federated_nodes": sorted(allowed_nodes),
                    },
                )
            )

    provenance = _as_str_tuple(security_posture.get("provenance"))
    if not provenance:
        diagnostics.append(
            _diag(
                "X84412",
                "block",
                "Security posture provenance is missing",
                {},
            )
        )

    if list(provenance) != sorted(set(provenance)):
        diagnostics.append(
            _diag(
                "X84413",
                "error",
                "Security posture provenance is not canonical",
                {"provenance": list(provenance)},
            )
        )

    blocked = any(item.severity == "block" for item in diagnostics)
    # X.8.4.6: Validate security provenance chain
    _validate_security_provenance_chain(
        subject=subject,
        metadata=metadata,
        context=context,
        diagnostics=diagnostics,
    )

    if not blocked and security_level == "trusted":
        diagnostics.append(
            _diag(
                "X84414",
                "info",
                "Runtime security posture accepted",
                {"security_level": security_level},
            )
        )

    return RuntimeSecurityEnforcementResult(
        allowed=not blocked,
        blocked=blocked,
        security_level=security_level,
        diagnostics=tuple(diagnostics),
    )


def _required_assets(subject: Mapping[str, Any], metadata: Mapping[str, Any], category: str) -> set[str]:
    key = f"required_{category}"
    values = _as_str_tuple(subject.get(key))
    if values:
        return set(values)
    bindings = _as_mapping(metadata.get("bindings"))
    binding_key = f"{category[:-1]}_metadata"
    binding_payload = _as_mapping(bindings.get(binding_key))
    return set(str(name).strip() for name in binding_payload.keys() if str(name).strip())


def _validate_allowed_assets(
    *,
    required_assets: set[str],
    allowed_assets: set[str],
    category: str,
    code: str,
    diagnostics: list[RuntimeSecurityDiagnostic],
) -> None:
    if not required_assets:
        return
    if not allowed_assets:
        diagnostics.append(
            _diag(
                code,
                "block",
                f"No allowed {category}s are configured for required bindings",
                {"required": sorted(required_assets), "allowed": []},
            )
        )
        return
    missing = sorted(required_assets - allowed_assets)
    if missing:
        diagnostics.append(
            _diag(
                code,
                "block",
                f"Required {category} bindings are not allowed by security posture",
                {"required": sorted(required_assets), "allowed": sorted(allowed_assets), "missing": missing},
            )
        )


def _as_mapping(value: Any) -> Mapping[str, Any]:
    if isinstance(value, Mapping):
        return value
    return {}


def _as_str_tuple(value: Any) -> tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        text = value.strip()
        return (text,) if text else ()
    return tuple(str(item).strip() for item in value if str(item).strip())


def _as_str_set(value: Any) -> set[str]:
    return set(_as_str_tuple(value))


def _normalize_security_level(value: Any) -> str:
    normalized = str(value or "").strip().lower()
    if normalized in {"trusted", "authorized", "high_trust", "hardened", "production"}:
        return "trusted"
    if normalized in {"guest", "permissive", "open"}:
        return "guest"
    return "untrusted"


def _trust_scale(value: Any, *, default: int) -> int:
    normalized = str(value if value is not None else "").strip().lower()
    if normalized in {"2", "trusted", "authorized", "high_trust", "partner", "external"}:
        return 2
    if normalized in {"1", "guest", "permissive", "open"}:
        return 1
    if normalized in {"0", "untrusted", "unknown", "invalid", "missing"}:
        return 0
    return default


def _diag(code: str, severity: str, message: str, details: Mapping[str, Any]) -> RuntimeSecurityDiagnostic:
    return RuntimeSecurityDiagnostic(
        code=code,
        severity=severity,
        message=message,
        evaluator="security",
        posture_domain="security",
        provenance=tuple(_as_str_tuple(details.get("provenance") if isinstance(details, Mapping) else ())),
        timestamp_recorded=str(details.get("timestamp_recorded") or "") if isinstance(details, Mapping) else "",
        details=dict(details),
    )


def _resolve_signature_valid(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    normalized = str(value).strip().lower()
    if normalized in {"true", "1", "yes", "valid", "verified"}:
        return True
    if normalized in {"false", "0", "no", "invalid", "unverified"}:
        return False
    return None


def _normalize_routing_policy(value: Any) -> str:
    normalized = str(value or "").strip().lower()
    if normalized in {"local", "remote", "hybrid"}:
        return normalized
    if not normalized:
        return "local"
    return normalized


def _classify_federated_node(
    *,
    signature_valid: bool | None,
    trust_authority: str,
    known_authorities: set[str],
    trusted_authorities: set[str],
    federated_node: str,
    federated_provenance: tuple[str, ...],
    federated_trust: int,
) -> str:
    if not federated_node or not federated_provenance or signature_valid is None:
        return "unknown"
    if signature_valid is False:
        return "untrusted"
    if trusted_authorities and trust_authority in trusted_authorities:
        return "trusted"
    if known_authorities and trust_authority in known_authorities:
        return "guest"
    if trusted_authorities or known_authorities:
        return "untrusted"
    if federated_trust >= 2:
        return "trusted"
    if federated_trust == 1:
        return "guest"
    return "untrusted"


# X.8.4.6: Security provenance validation


def _validate_security_provenance_chain(
    *,
    subject: Mapping[str, Any],
    metadata: Mapping[str, Any],
    context: Mapping[str, Any],
    diagnostics: list[RuntimeSecurityDiagnostic],
) -> None:
    """Validate security provenance chains in subject, metadata, and context.

    X.8.4.6 security provenance model requires:
    - Provenance chain must be complete and canonical
    - Each link must have valid signature and authority
    - Chain must satisfy monotonic trust constraints
    - Provenance must be deterministically reconstructible for replay
    """
    # Extract provenance chain from metadata
    security_provenance_chain = _as_str_tuple(
        metadata.get("security_provenance_chain")
        or context.get("security_provenance_chain")
        or ()
    )

    if not security_provenance_chain:
        # Provenance chain may be optional depending on security_level
        # but if present, must be valid
        return

    # For now, validate that the chain is canonical (sorted)
    if list(security_provenance_chain) != sorted(set(security_provenance_chain)):
        diagnostics.append(
            _diag(
                "X84415",
                "error",
                "Security provenance chain is not canonical (not sorted)",
                {"security_provenance_chain": list(security_provenance_chain)},
            )
        )


