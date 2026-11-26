from __future__ import annotations

from dataclasses import dataclass, field
import warnings
from typing import Callable
from typing import Any

from .contracts import canonical_family_name
from .errors import RegistrySafetyError, RegistryVerificationError
from .registry_projection import UnifiedRegistryProjection
from .sync_adapter import RegistrySyncAdapter

VerificationHook = Callable[[dict[str, Any]], None]
SafetyHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class RegistryHubRuntime:
    families: dict[str, dict[str, Any]] = field(default_factory=dict)
    local_instance_id: str = "local"
    chorais_runtime_hub: Any | None = None
    delegation_mode: str = "permissive"
    telemetry: Any | None = None
    remote_projection: dict[str, dict[str, list[dict[str, Any]]]] = field(default_factory=dict)
    delegation_diagnostics: list[dict[str, Any]] = field(default_factory=list)
    projection_runtime: UnifiedRegistryProjection = field(init=False)
    sync_adapter: RegistrySyncAdapter = field(init=False)
    verification_hooks: dict[str, list[VerificationHook]] = field(init=False)
    safety_hooks: dict[str, list[SafetyHook]] = field(init=False)

    def __post_init__(self) -> None:
        if self.chorais_runtime_hub is not None:
            try:
                from chorais.execution.hub import RuntimeRegistryHub

                if isinstance(self.chorais_runtime_hub, RuntimeRegistryHub):
                    pass
            except Exception:
                # Keep the injected hub as-is when Chorais hub types are unavailable.
                pass
        self.verification_hooks = {"pre": [], "post": []}
        self.safety_hooks = {"pre": [], "post": []}
        self.projection_runtime = UnifiedRegistryProjection(
            local_instance_id=self.local_instance_id,
            chorais_runtime_hub=self.chorais_runtime_hub,
            delegation_mode=self.delegation_mode,
            governance_failure_handler=self._governance_delegation_failed,
        )
        self.sync_adapter = RegistrySyncAdapter(local_instance_id=self.local_instance_id)

    def load(self) -> dict[str, dict[str, list[dict[str, Any]]]]:
        local_projection = self.projection_runtime.load_local_projection()
        merged: dict[str, dict[str, list[dict[str, Any]]]] = {}
        for family, payload in local_projection.items():
            merged[family] = {entry_id: [dict(claim) for claim in claims] for entry_id, claims in payload.items()}
        for family, payload in self.remote_projection.items():
            family_bucket = merged.setdefault(family, {})
            for entry_id, claims in payload.items():
                entry_bucket = family_bucket.setdefault(entry_id, [])
                entry_bucket.extend(dict(claim) for claim in claims if isinstance(claim, dict))
        return merged

    def lookup(
        self,
        family: str,
        entry_id: str,
        *,
        requested_version: str | None = None,
        capability: str | None = None,
        metadata_requirements: dict[str, Any] | None = None,
        requester_instance: str | None = None,
        cross_instance_reference: dict[str, Any] | None = None,
        allow_private: bool = False,
    ) -> dict[str, Any]:
        context = {
            "family": canonical_family_name(family),
            "entry_id": entry_id,
            "requested_version": requested_version,
            "capability": capability,
            "metadata_requirements": metadata_requirements or {},
            "requester_instance": requester_instance or self.local_instance_id,
            "cross_instance_reference": cross_instance_reference or {},
            "allow_private": allow_private,
        }
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        try:
            resolved = self.projection_runtime.lookup(
                family=family,
                entry_id=entry_id,
                remote_projection=self.remote_projection,
                requested_version=requested_version,
                capability=capability,
                metadata_requirements=metadata_requirements,
                requester_instance=requester_instance,
                cross_instance_reference=cross_instance_reference,
                allow_private=allow_private,
            )
        except RegistryVerificationError as exc:
            if exc.envelope.code != "E-SUT-REG-PROJECTION-UNRESOLVED":
                raise
            resolved = self._lookup_synced_family_claim(
                family=family,
                entry_id=entry_id,
                requested_version=requested_version,
                capability=capability,
                metadata_requirements=metadata_requirements,
                requester_instance=requester_instance,
                cross_instance_reference=cross_instance_reference,
                allow_private=allow_private,
            )
        context["resolved"] = resolved
        self._run_verification("post", context)
        self._run_safety("post", context)
        return resolved

    def _lookup_synced_family_claim(
        self,
        *,
        family: str,
        entry_id: str,
        requested_version: str | None,
        capability: str | None,
        metadata_requirements: dict[str, Any] | None,
        requester_instance: str | None,
        cross_instance_reference: dict[str, Any] | None,
        allow_private: bool,
    ) -> dict[str, Any]:
        canonical_family = canonical_family_name(family)
        family_bucket = self.families.get(canonical_family, {})
        raw_entries = family_bucket.get(entry_id, []) if isinstance(family_bucket, dict) else []

        candidates: list[dict[str, Any]] = []
        for raw in raw_entries:
            if not isinstance(raw, dict):
                continue
            # PC-2 fail-closed versioning (ADR-0151): a raw entry without a
            # non-empty declared registry_version is not a valid claim
            # candidate; no phantom "0.0.0" is fabricated for it.
            raw_registry_version = str(raw.get("registry_version") or "").strip()
            if not raw_registry_version:
                continue
            raw_metadata = raw.get("metadata", {}) if isinstance(raw.get("metadata", {}), dict) else {}
            raw_visibility = raw_metadata.get("visibility", {}) if isinstance(raw_metadata.get("visibility", {}), dict) else {}
            claim = {
                "family": canonical_family,
                "entry_id": str(raw.get("registry_id", entry_id)),
                "version": raw_registry_version,
                "registry_id": str(raw.get("registry_id", entry_id)),
                "registry_version": raw_registry_version,
                "instance_id": str(raw.get("instance_id", self.local_instance_id)),
                "authoritative_rank": int(
                    (raw_metadata.get("precedence", {}) if isinstance(raw_metadata.get("precedence", {}), dict) else {}).get("rank", 0) or 0
                ),
                "capabilities": list(raw_metadata.get("capabilities", [])) if isinstance(raw_metadata.get("capabilities", []), list) else [],
                "privacy": {
                    "mode": str(raw_visibility.get("mode", "private")),
                    "exported": bool(raw_visibility.get("exported", False)),
                    "owner_instance": str(raw.get("instance_id", self.local_instance_id)),
                },
                "metadata": dict(raw_metadata),
            }
            if self._matches_constraints(
                claim,
                requested_version=requested_version,
                capability=capability,
                metadata_requirements=metadata_requirements,
                requester_instance=requester_instance,
                allow_private=allow_private,
            ):
                candidates.append(claim)

        if not candidates:
            raise RegistryVerificationError(
                code="E-SUT-REG-PROJECTION-UNRESOLVED",
                message="no projected registry candidate satisfies constraints",
                details={"family": canonical_family, "entry_id": entry_id},
            )

        winner = self._choose_winner(candidates)
        return {
            "family": canonical_family,
            "entry_id": entry_id,
            "resolved": winner,
            "distributed_metadata": {
                "lineage": {
                    "source": winner.get("instance_id", self.local_instance_id),
                    "cross_instance_reference": cross_instance_reference or {},
                    "candidate_count": len(candidates),
                },
                "privacy": winner.get("privacy", {"mode": "private", "exported": False}),
                "conflict_resolution": {
                    "mode": "deterministic_authoritative_rank",
                    "winner_instance": winner.get("instance_id", self.local_instance_id),
                },
            },
        }

    def sync(self, payload: Any) -> dict[str, Any]:
        family_name = ""
        if isinstance(payload, dict) and "family" in payload:
            try:
                family_name = canonical_family_name(str(payload.get("family", "")))
            except Exception:
                family_name = ""
        context = {
            "family": family_name,
            "sync_payload": payload,
        }
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        result = self._sync_projection(payload)
        context["sync_result"] = result
        self._run_verification("post", context)
        self._run_safety("post", context)
        return result

    def enforce_safety(self, payload: Any) -> None:
        context = payload if isinstance(payload, dict) else {"payload": payload}
        self._run_safety("pre", context)
        self._run_safety("post", context)

    def verify(self, payload: Any) -> None:
        context = payload if isinstance(payload, dict) else {"payload": payload}
        self._run_verification("pre", context)
        self._run_verification("post", context)

    def register_safety_hook(self, phase: str, hook: SafetyHook) -> None:
        if phase not in self.safety_hooks:
            raise RegistrySafetyError(
                code="E-SUT-SAFE-IDENTITY",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: VerificationHook) -> None:
        if phase not in self.verification_hooks:
            raise RegistryVerificationError(
                code="E-SUT-REG-VERIFY-IDENTITY",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.safety_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise RegistrySafetyError(
                    code="E-SUT-SAFE-PRECEDENCE-CONFLICT",
                    message="safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.verification_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise RegistryVerificationError(
                    code="E-SUT-REG-VERIFY-ENVELOPE",
                    message="verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _resolve_distributed(
        self,
        *,
        family: str,
        entry_id: str,
        requested_version: str | None,
        capability: str | None,
        metadata_requirements: dict[str, Any] | None,
        requester_instance: str | None,
        cross_instance_reference: dict[str, Any] | None,
        allow_private: bool,
    ) -> dict[str, Any]:
        return self.projection_runtime.lookup(
            family=family,
            entry_id=entry_id,
            remote_projection=self.remote_projection,
            requested_version=requested_version,
            capability=capability,
            metadata_requirements=metadata_requirements,
            requester_instance=requester_instance,
            cross_instance_reference=cross_instance_reference,
            allow_private=allow_private,
        )

    def _lookup_local_claim(self, family: str, entry_id: str) -> dict[str, Any] | None:
        category = self._map_family_to_chorais_category(family)
        claims = self.projection_runtime._project_local_family_claims(
            family=canonical_family_name(family),
            category=category,
            entry_id=entry_id,
        )
        return claims[0] if claims else None

    def _governance_delegation_failed(self, *, family: str, entry_id: str, error: str) -> dict[str, Any] | None:
        diagnostic = {
            "code": "governance_delegation_failed",
            "family": canonical_family_name(family),
            "entry_id": entry_id,
            "error": error,
            "mode": self.delegation_mode,
        }
        self.delegation_diagnostics.append(dict(diagnostic))
        if self.telemetry is not None and hasattr(self.telemetry, "emit_governance_delegation_failure"):
            try:
                self.telemetry.emit_governance_delegation_failure(
                    logical_time=0,
                    error=error,
                    metadata={
                        "family": canonical_family_name(family),
                        "entry_id": entry_id,
                        "mode": self.delegation_mode,
                    },
                )
            except Exception:
                pass

        if str(self.delegation_mode).lower() == "strict":
            raise RegistryVerificationError(
                code="E-SUT-REG-GOVERNANCE-DELEGATION",
                message="governance_delegation_failed",
                details=diagnostic,
            )
        warnings.warn(
            f"governance delegation failed for {canonical_family_name(family)}:{entry_id}; falling back to distributed projection",
            RuntimeWarning,
            stacklevel=2,
        )
        return None

    def _map_family_to_chorais_category(self, family: str) -> str:
        normalized = canonical_family_name(family)
        mapping = {
            "providers": "providers",
            "memory_providers": "memory",
            "ingress_providers": "ingress",
            "governor_providers": "governors",
            "personas": "personas",
            "scenas": "scenas",
            "clusters": "clusters",
            "pipes": "pipes",
            "pipe_chains": "pipe_chains",
            "workspace": "workspace",
            "safety": "safety",
        }
        return mapping.get(normalized, normalized)

    def _matches_constraints(
        self,
        claim: dict[str, Any],
        *,
        requested_version: str | None,
        capability: str | None,
        metadata_requirements: dict[str, Any] | None,
        requester_instance: str | None,
        allow_private: bool,
    ) -> bool:
        if requested_version and str(claim.get("version", "")) != requested_version:
            return False
        if capability:
            capabilities = claim.get("capabilities", [])
            if capability not in capabilities:
                return False

        privacy = claim.get("privacy", {})
        mode = privacy.get("mode", "public") if isinstance(privacy, dict) else "public"
        owner = privacy.get("owner_instance") if isinstance(privacy, dict) else None
        if mode == "private" and not allow_private and owner not in {None, requester_instance, self.local_instance_id}:
            return False

        requirements = metadata_requirements if isinstance(metadata_requirements, dict) else {}
        metadata = claim.get("metadata", {}) if isinstance(claim.get("metadata", {}), dict) else {}
        for key, expected in requirements.items():
            if metadata.get(key) != expected:
                return False
        return True

    def _choose_winner(self, claims: list[dict[str, Any]]) -> dict[str, Any]:
        ranked = sorted(
            claims,
            key=lambda claim: (
                int(claim.get("authoritative_rank", 0)),
                str(claim.get("version") or ""),
                str(claim.get("instance_id", "")),
            ),
            reverse=True,
        )
        return ranked[0]

    def _sync_projection(self, payload: Any) -> dict[str, Any]:
        if isinstance(payload, dict) and "message_type" in payload and "mode" in payload:
            return self.sync_adapter.sync(payload, families=self.families)
        return self.projection_runtime.sync_remote_projection(
            payload,
            remote_projection=self.remote_projection,
        )


__all__ = ["RegistryHubRuntime"]
