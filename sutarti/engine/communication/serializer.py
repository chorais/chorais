from __future__ import annotations

import json
import math
import unicodedata
from dataclasses import asdict, is_dataclass
from decimal import Decimal, InvalidOperation
from typing import Any

from .errors import CommunicationContractError


_ALLOWED_EXPORT_MODES: frozenset[str] = frozenset({"private", "public", "explicit_export"})


def _normalize_number(value: float | int) -> int | str:
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value
    if not math.isfinite(value):
        raise CommunicationContractError(
            code="E-SUT-SAFE-COMM-SERIALIZATION",
            message="non-finite numbers are not canonical",
            details={"value": repr(value)},
        )
    try:
        decimal_value = Decimal(str(value)).normalize()
    except (InvalidOperation, ValueError) as exc:
        raise CommunicationContractError(
            code="E-SUT-SAFE-COMM-SERIALIZATION",
            message="numeric normalization failed",
            details={"value": repr(value)},
        ) from exc
    if decimal_value == decimal_value.to_integral():
        return int(decimal_value)
    return format(decimal_value, "f").rstrip("0").rstrip(".")


def _normalize_string(value: str) -> str:
    text = unicodedata.normalize("NFKC", value)
    return text.replace("\r\n", "\n")


def _redact_private_fields(payload: dict[str, Any]) -> dict[str, Any]:
    metadata = payload.get("metadata", {})
    if not isinstance(metadata, dict):
        return payload
    visibility = metadata.get("visibility", {})
    if not isinstance(visibility, dict):
        return payload
    mode = visibility.get("mode", "private")
    if mode not in _ALLOWED_EXPORT_MODES:
        raise CommunicationContractError(
            code="E-SUT-SAFE-COMM-ENVELOPE",
            message="invalid privacy mode",
            details={"mode": mode},
        )
    if mode in {"public", "explicit_export"}:
        return payload

    private_fields = visibility.get("private_fields", [])
    if not isinstance(private_fields, list):
        raise CommunicationContractError(
            code="E-SUT-SAFE-COMM-ENVELOPE",
            message="private_fields must be a list",
        )
    sanitized = dict(payload)
    for key in private_fields:
        if isinstance(key, str) and key in sanitized:
            sanitized[key] = "[REDACTED]"
    return sanitized


class CanonicalSerializer:
    def canonicalize(self, payload: Any, *, apply_redaction: bool = True) -> Any:
        if is_dataclass(payload):
            payload = asdict(payload)

        normalized = self._normalize(payload)
        if apply_redaction and isinstance(normalized, dict):
            normalized = _redact_private_fields(normalized)
        return normalized

    def serialize(self, payload: Any, *, apply_redaction: bool = True) -> bytes:
        canonical = self.canonicalize(payload, apply_redaction=apply_redaction)
        text = json.dumps(canonical, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        return text.encode("utf-8")

    def deserialize(self, payload: bytes, *, reject_non_canonical: bool = True) -> Any:
        try:
            decoded = json.loads(payload.decode("utf-8"))
        except json.JSONDecodeError as exc:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SERIALIZATION",
                message="invalid JSON envelope",
            ) from exc

        canonical = self.canonicalize(decoded)
        if reject_non_canonical:
            canonical_bytes = json.dumps(canonical, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode(
                "utf-8"
            )
            if payload.strip() != canonical_bytes:
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SERIALIZATION",
                    message="non-canonical serialization rejected",
                )
        return canonical

    def canonical_projection(self, payload: Any) -> dict[str, Any]:
        canonical = self.canonicalize(payload)
        if not isinstance(canonical, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="canonical envelope projection must be a mapping",
            )
        return canonical

    def _normalize(self, value: Any) -> Any:
        if is_dataclass(value):
            return self._normalize(asdict(value))
        if isinstance(value, dict):
            return {str(k): self._normalize(value[k]) for k in sorted(value.keys(), key=lambda item: str(item))}
        if isinstance(value, list):
            return [self._normalize(item) for item in value]
        if isinstance(value, tuple):
            return [self._normalize(item) for item in value]
        if isinstance(value, set):
            normalized_items = [self._normalize(item) for item in value]
            return sorted(normalized_items, key=lambda item: json.dumps(item, sort_keys=True, separators=(",", ":"), ensure_ascii=True))
        if isinstance(value, str):
            return _normalize_string(value)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return _normalize_number(value)
        if value is None or isinstance(value, bool):
            return value
        raise CommunicationContractError(
            code="E-SUT-SAFE-COMM-SERIALIZATION",
            message="non-canonical value type",
            details={"type": type(value).__name__},
        )


__all__ = ["CanonicalSerializer"]
