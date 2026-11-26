from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from ..communication.signer import CanonicalSigner
from .contracts import canonical_family_name, canonicalize_mapping, version_is_compatible
from .errors import RegistryVerificationError

GovernanceFailureHandler = Callable[..., dict[str, Any] | None]

_FAMILY_TO_CATEGORY: dict[str, str] = {
    "personas": "personas",
    "scenas": "scenas",
    "pipes": "pipes",
    "pipe_chains": "pipe_chains",
    "workspace": "workspace",
    "providers": "providers",
    "memory_providers": "memory",
    "ingress_providers": "ingress",
    "governor_providers": "governors",
    "clusters": "clusters",
    "safety": "safety",
}


@dataclass(slots=True)
class UnifiedRegistryProjection:
    local_instance_id: str = "local"
    chorais_runtime_hub: Any | None = None
    delegation_mode: str = "permissive"
    governance_failure_handler: GovernanceFailureHandler | None = None
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def load_local_projection(self) -> dict[str, dict[str, list[dict[str, Any]]]]:
        projection: dict[str, dict[str, list[dict[str, Any]]]] = {}
        for family in sorted(_FAMILY_TO_CATEGORY.keys()):
            category = _FAMILY_TO_CATEGORY[family]
            projection[family] = {}
            for claim in self._project_local_family_claims(family=family, category=category):
                projection[family].setdefault(str(claim["entry_id"]), []).append(claim)
        return projection

    def lookup(
        self,
        *,
        family: str,
        entry_id: str,
        remote_projection: dict[str, dict[str, list[dict[str, Any]]]],
        requested_version: str | None,
        capability: str | None,
        metadata_requirements: dict[str, Any] | None,
        requester_instance: str | None,
        cross_instance_reference: dict[str, Any] | None,
        allow_private: bool,
    ) -> dict[str, Any]:
        canonical_family = canonical_family_name(family)
        category = _FAMILY_TO_CATEGORY.get(canonical_family)
        if category is None:
            raise RegistryVerificationError(
                code="E-SUT-REG-PROJECTION-FAMILY",
                message="registry projection family unsupported",
                details={"family": canonical_family},
            )

        claims: list[dict[str, Any]] = []
        claims.extend(self._project_local_family_claims(family=canonical_family, category=category, entry_id=entry_id))
        for claim in remote_projection.get(canonical_family, {}).get(entry_id, []):
            if isinstance(claim, dict):
                self._verify_remote_claim_integrity(claim=claim, family=canonical_family, entry_id=entry_id)
                self._verify_remote_projection_metadata(claim=claim, family=canonical_family, entry_id=entry_id)
                claims.append(self._sanitize_remote_claim(claim))

        candidates = [
            claim
            for claim in claims
            if self._matches_constraints(
                claim,
                requested_version=requested_version,
                capability=capability,
                metadata_requirements=metadata_requirements,
                requester_instance=requester_instance,
                allow_private=allow_private,
            )
        ]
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

    def sync_remote_projection(
        self,
        payload: Any,
        *,
        remote_projection: dict[str, dict[str, list[dict[str, Any]]]],
    ) -> dict[str, Any]:
        if not isinstance(payload, dict):
            return {"accepted": 0, "reason": "invalid_payload"}

        family = payload.get("family")
        entry_id = payload.get("entry_id")
        claim = payload.get("claim")
        if not isinstance(family, str) or not isinstance(entry_id, str) or not isinstance(claim, dict):
            return {"accepted": 0, "reason": "invalid_projection_shape"}

        canonical_family = canonical_family_name(family)
        privacy = claim.get("privacy", {}) if isinstance(claim.get("privacy", {}), dict) else {}
        if str(privacy.get("mode", "private")) != "public" or not bool(privacy.get("exported", False)):
            raise RegistryVerificationError(
                code="E-SUT-REG-PROJECTION-PRIVACY",
                message="remote projection must be public and exported",
                details={"family": canonical_family, "entry_id": entry_id},
            )

        self._verify_remote_claim_integrity(claim=claim, family=canonical_family, entry_id=entry_id)
        self._verify_remote_projection_metadata(claim=claim, family=canonical_family, entry_id=entry_id)

        family_bucket = remote_projection.setdefault(canonical_family, {})
        entry_bucket = family_bucket.setdefault(entry_id, [])
        entry_bucket.append(self._sanitize_remote_claim(claim))
        return {
            "accepted": 1,
            "family": canonical_family,
            "entry_id": entry_id,
            "candidate_count": len(entry_bucket),
        }

    def _project_local_family_claims(self, *, family: str, category: str, entry_id: str | None = None) -> list[dict[str, Any]]:
        if self.chorais_runtime_hub is None:
            self._governance_failed(family=family, entry_id=entry_id or "*", error="chorais runtime hub unavailable")
            return []

        claims: list[dict[str, Any]] = []
        if entry_id is not None:
            entry = self._load_entry(category=category, entry_id=entry_id, family=family)
            if entry is None:
                return []
            projected = self._project_entry(entry=entry, family=family)
            if projected is not None:
                claims.append(projected)
            return claims

        try:
            entries = list(self.chorais_runtime_hub.list_entries(category))
        except Exception as exc:
            self._governance_failed(family=family, entry_id="*", error=str(exc))
            return []

        for entry in entries:
            projected = self._project_entry(entry=entry, family=family)
            if projected is not None:
                claims.append(projected)
        return claims

    def _load_entry(self, *, category: str, entry_id: str, family: str) -> Any | None:
        try:
            return self.chorais_runtime_hub.get_entry(category, entry_id)
        except Exception as exc:
            self._governance_failed(family=family, entry_id=entry_id, error=str(exc))
            return None

    def _project_entry(self, *, entry: Any, family: str) -> dict[str, Any] | None:
        metadata_extensions = getattr(entry, "metadata_extensions", None)
        if not isinstance(metadata_extensions, dict):
            metadata_extensions = {}

        visibility = self._visibility_from_metadata(metadata_extensions)
        if not self._is_public_exported(visibility):
            return None

        name = str(getattr(entry, "id", "") or getattr(entry, "name", "")).strip()
        if not name:
            return self._projection_failure(
                family=family,
                entry_id="<unknown>",
                code="E-SUT-REG-PROJECTION-METADATA",
                message="entry missing canonical id/name",
            )

        raw_version = getattr(entry, "version", None)
        if hasattr(raw_version, "major"):
            v = raw_version
            version = f"{v.major}.{v.minor}.{v.patch}"
        else:
            # PC-2 fail-closed versioning (ADR-0151): a projected entry with no
            # declared version routes through the projection-failure path — no
            # fabricated "1.0.0".
            version = str(raw_version or "").strip()
        if not version:
            return self._projection_failure(
                family=family,
                entry_id=name,
                code="E-SUT-REG-VERSION",
                message="projected entry missing declared registry_version",
            )

        identity_contract = metadata_extensions.get("identity_contract", {}) if isinstance(metadata_extensions.get("identity_contract", {}), dict) else {}
        sealing_metadata = metadata_extensions.get("replay_sealing_contract", {}) if isinstance(metadata_extensions.get("replay_sealing_contract", {}), dict) else {}
        replay_metadata = metadata_extensions.get("replay", {}) if isinstance(metadata_extensions.get("replay", {}), dict) else {}
        governance = metadata_extensions.get("governance_contract", {}) if isinstance(metadata_extensions.get("governance_contract", {}), dict) else {}
        security = metadata_extensions.get("security_contract", {}) if isinstance(metadata_extensions.get("security_contract", {}), dict) else {}
        compatibility = metadata_extensions.get("compatibility_contract", metadata_extensions.get("compatibility", {}))
        if not isinstance(compatibility, dict):
            compatibility = {}
        provenance = metadata_extensions.get("provenance_contract", metadata_extensions.get("provenance", {}))
        if not isinstance(provenance, dict):
            provenance = {}

        capabilities = self._extract_capabilities(entry, metadata_extensions)
        constraints = metadata_extensions.get("constraints", [])
        if not isinstance(constraints, list):
            constraints = []

        routing = metadata_extensions.get("routing", {}) if isinstance(metadata_extensions.get("routing", {}), dict) else {}
        distributed_metadata = {
            "visibility": {
                "mode": "public",
                "exported": True,
                "projection": "distributed",
            },
            "projection": {
                "rules": "public_export_only",
                "redaction": "metadata_contract_only",
                "deterministic": True,
            },
            "routing": {
                "cluster_id": str(routing.get("cluster_id", "")),
                "node_id": str(routing.get("node_id", "")),
                "routing_strategy": str(routing.get("routing_strategy", "")),
            },
            "failover_retry": {
                "failover_strategy": str(routing.get("failover_strategy", "")),
                "retry_strategy": str(routing.get("retry_strategy", "")),
                "max_attempts": int(routing.get("max_attempts", 0) or 0),
            },
            "envelope": {
                "schema": "sutarti.registry.projection.v1",
                "family": family,
            },
            "lineage": {
                "source": "chorais",
                "instance_id": self.local_instance_id,
            },
        }

        return canonicalize_mapping(
            {
                "family": family,
                "entry_id": name,
                "version": version,
                "instance_id": self.local_instance_id,
                "source": "chorais",
                "authoritative_rank": 100,
                "capabilities": capabilities,
                "constraints": constraints,
                "privacy": {
                    "mode": "public",
                    "exported": True,
                },
                "metadata": {
                    "distributed": distributed_metadata,
                    "integrity": {
                        "identity_hash": str(identity_contract.get("hash", "")),
                        "sealing_present": bool(sealing_metadata),
                        "replay_present": bool(replay_metadata),
                        "governance_present": bool(governance),
                        "security_present": bool(security),
                        "compatibility_present": bool(compatibility),
                        "provenance_present": bool(provenance),
                    },
                },
            }
        )

    def _verify_remote_claim_integrity(self, *, claim: dict[str, Any], family: str, entry_id: str) -> None:
        claim_hash = str(claim.get("claim_hash", "")).strip()
        signature = str(claim.get("signature", "")).strip()
        signer_id = str(claim.get("signer_id", "")).strip()
        if not claim_hash or not signature or not signer_id:
            raise RegistryVerificationError(
                code="E-SUT-REG-PROJECTION-INTEGRITY",
                message="remote projection claim requires hash, signature, and signer_id",
                details={"family": family, "entry_id": entry_id},
            )
        try:
            self.signer.verify_claim_signature(claim)
        except Exception as exc:
            raise RegistryVerificationError(
                code="E-SUT-REG-PROJECTION-INTEGRITY",
                message="remote projection claim hash/signature mismatch",
                details={"family": family, "entry_id": entry_id},
            ) from exc

    def _verify_remote_projection_metadata(self, *, claim: dict[str, Any], family: str, entry_id: str) -> None:
        metadata = claim.get("metadata", {}) if isinstance(claim.get("metadata", {}), dict) else {}
        disallowed = sorted(
            key
            for key in metadata.keys()
            if str(key) not in {"distributed", "integrity"}
        )
        if disallowed:
            raise RegistryVerificationError(
                code="E-SUT-REG-PROJECTION-METADATA",
                message="remote projection metadata contains disallowed local domains",
                details={"family": family, "entry_id": entry_id, "disallowed_keys": disallowed},
            )

    def _sanitize_remote_claim(self, claim: dict[str, Any]) -> dict[str, Any]:
        canonical = canonicalize_mapping(dict(claim))
        metadata = canonical.get("metadata", {}) if isinstance(canonical.get("metadata", {}), dict) else {}
        canonical["metadata"] = {
            "distributed": metadata.get("distributed", {}) if isinstance(metadata.get("distributed", {}), dict) else {},
            "integrity": metadata.get("integrity", {}) if isinstance(metadata.get("integrity", {}), dict) else {},
        }
        return canonical

    def _visibility_from_metadata(self, metadata_extensions: dict[str, Any]) -> dict[str, Any]:
        visibility = metadata_extensions.get("visibility", {})
        if isinstance(visibility, dict):
            return dict(visibility)

        governance = metadata_extensions.get("governance_contract", {})
        if isinstance(governance, dict):
            gov_visibility = governance.get("visibility", {})
            if isinstance(gov_visibility, dict):
                return dict(gov_visibility)

        payload = metadata_extensions.get("payload", {})
        if isinstance(payload, dict):
            payload_visibility = payload.get("visibility", {})
            if isinstance(payload_visibility, dict):
                return dict(payload_visibility)

        return {}

    def _is_public_exported(self, visibility: dict[str, Any]) -> bool:
        mode = str(visibility.get("mode", "private")).strip().lower()
        exported = bool(visibility.get("exported", False))
        return mode == "public" and exported

    def _extract_capabilities(self, entry: Any, metadata_extensions: dict[str, Any]) -> list[str]:
        capabilities = metadata_extensions.get("capabilities", [])
        if isinstance(capabilities, list):
            return [str(item) for item in capabilities]

        contract = metadata_extensions.get("capabilities_contract")
        if contract is not None and hasattr(contract, "metadata"):
            metadata = getattr(contract, "metadata")
            if isinstance(metadata, dict):
                caps = metadata.get("capabilities", [])
                if isinstance(caps, list):
                    return [str(item) for item in caps]

        getter = getattr(entry, "adapter_config", {})
        if isinstance(getter, dict):
            meta = getter.get("metadata", {})
            if isinstance(meta, dict):
                caps = meta.get("capabilities", [])
                if isinstance(caps, list):
                    return [str(item) for item in caps]
        return []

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
        if requested_version and not version_is_compatible(str(claim.get("version") or ""), requested_version):
            return False

        if capability and capability not in claim.get("capabilities", []):
            return False

        privacy = claim.get("privacy", {}) if isinstance(claim.get("privacy", {}), dict) else {}
        mode = str(privacy.get("mode", "private"))
        exported = bool(privacy.get("exported", False))
        if not allow_private and requester_instance not in {None, self.local_instance_id}:
            if mode != "public" or not exported:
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
                str(claim.get("entry_id", "")),
            ),
            reverse=True,
        )
        return ranked[0]

    def _projection_failure(self, *, family: str, entry_id: str, code: str, message: str) -> None:
        if str(self.delegation_mode).lower() == "strict":
            raise RegistryVerificationError(
                code=code,
                message=message,
                details={"family": family, "entry_id": entry_id},
            )
        return None

    def _governance_failed(self, *, family: str, entry_id: str, error: str) -> None:
        if self.governance_failure_handler is None:
            if str(self.delegation_mode).lower() == "strict":
                raise RegistryVerificationError(
                    code="E-SUT-REG-GOVERNANCE-DELEGATION",
                    message="governance_delegation_failed",
                    details={"family": family, "entry_id": entry_id, "error": error},
                )
            return None
        self.governance_failure_handler(family=family, entry_id=entry_id, error=error)
        return None


__all__ = ["UnifiedRegistryProjection"]
