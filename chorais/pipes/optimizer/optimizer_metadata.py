from __future__ import annotations

from typing import Any, Mapping

from chorais.core_identity import compute_identity_hash, serialize_identity


def normalize_optimizer_trace(trace: list[Mapping[str, Any]]) -> list[dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    for item in trace:
        normalized.append(
            {
                "rule": str(item.get("rule") or "").strip(),
                "action": str(item.get("action") or "").strip(),
                "details": dict(item.get("details") or {}),
            }
        )
    return normalized


def compute_optimizer_identity_hash(
    *,
    chain_metadata: Mapping[str, Any],
    optimized_chain_metadata: Mapping[str, Any],
    optimizer_trace: list[Mapping[str, Any]],
) -> str:
    payload = {
        "chain_name": chain_metadata.get("chain_name"),
        "chain_version": chain_metadata.get("chain_version"),
        "chain_type": chain_metadata.get("chain_type"),
        "ordered_pipe_list": list(optimized_chain_metadata.get("ordered_pipe_list") or []),
        "branching_map": dict(optimized_chain_metadata.get("branching_map") or {}),
        "merge_strategy": optimized_chain_metadata.get("merge_strategy"),
        "optimizer_trace": normalize_optimizer_trace(list(optimizer_trace)),
    }
    serialize_identity(payload)
    return compute_identity_hash(payload)


def build_optimizer_metadata(
    *,
    chain_metadata: Mapping[str, Any],
    optimized_chain_metadata: Mapping[str, Any],
    optimizer_trace: list[Mapping[str, Any]],
) -> dict[str, Any]:
    normalized_trace = normalize_optimizer_trace(list(optimizer_trace))
    optimizer_identity_hash = compute_optimizer_identity_hash(
        chain_metadata=chain_metadata,
        optimized_chain_metadata=optimized_chain_metadata,
        optimizer_trace=normalized_trace,
    )
    return {
        "optimizer_version": "1.0",
        "optimizer_trace": normalized_trace,
        "optimizer_identity_hash": optimizer_identity_hash,
        "optimized_hop_list": list(optimized_chain_metadata.get("ordered_pipe_list") or []),
    }
