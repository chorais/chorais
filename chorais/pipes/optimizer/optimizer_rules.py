from __future__ import annotations

from typing import Any, Mapping


_PROTECTED_CORE_BASE_NAMES = {"sanitize", "extract"}


def _base_name(pipe_name: str) -> str:
    text = str(pipe_name).strip()
    return text.split("@", 1)[0] if "@" in text else text


def _is_protected_core(pipe_name: str) -> bool:
    return _base_name(pipe_name) in _PROTECTED_CORE_BASE_NAMES


def apply_dead_hop_elimination(chain_metadata: Mapping[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    updated = dict(chain_metadata)
    ordered = [str(item).strip() for item in chain_metadata.get("ordered_pipe_list", []) if str(item).strip()]
    noop_names = {"identity", "identity@1.0", "noop", "noop@1.0"}
    identity_hops = {
        str(item).strip()
        for item in chain_metadata.get("identity_hops", [])
        if str(item).strip()
    }

    new_ordered: list[str] = []
    removed: list[str] = []
    for pipe_name in ordered:
        if _is_protected_core(pipe_name):
            new_ordered.append(pipe_name)
            continue
        if pipe_name in noop_names or pipe_name in identity_hops:
            removed.append(pipe_name)
            continue
        new_ordered.append(pipe_name)

    updated["ordered_pipe_list"] = new_ordered
    trace = []
    if removed:
        trace.append(
            {
                "rule": "dead_hop_elimination",
                "action": "remove_noop_hops",
                "details": {"removed_hops": removed},
            }
        )
    return updated, trace


def apply_pipe_fusion(chain_metadata: Mapping[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    updated = dict(chain_metadata)
    ordered = [str(item).strip() for item in chain_metadata.get("ordered_pipe_list", []) if str(item).strip()]
    fusion_hints = chain_metadata.get("fusion_hints")
    if not isinstance(fusion_hints, list) or not ordered:
        return updated, []

    fused: list[dict[str, Any]] = []
    i = 0
    new_ordered: list[str] = []
    while i < len(ordered):
        if i + 1 >= len(ordered):
            new_ordered.append(ordered[i])
            i += 1
            continue

        left = ordered[i]
        right = ordered[i + 1]
        matched_hint = None
        for hint in fusion_hints:
            if not isinstance(hint, Mapping):
                continue
            hint_left = str(hint.get("left") or "").strip()
            hint_right = str(hint.get("right") or "").strip()
            fused_pipe = str(hint.get("fused_pipe") or "").strip()
            if hint_left == left and hint_right == right and fused_pipe:
                if _is_protected_core(left) or _is_protected_core(right):
                    continue
                if not bool(hint.get("schema_compatible", True)):
                    continue
                if not bool(hint.get("execution_contract_allows_fusion", True)):
                    continue
                matched_hint = hint
                break

        if matched_hint is None:
            new_ordered.append(left)
            i += 1
            continue

        fused_pipe_name = str(matched_hint.get("fused_pipe") or "").strip()
        new_ordered.append(fused_pipe_name)
        fused.append({"left": left, "right": right, "fused": fused_pipe_name})
        i += 2

    updated["ordered_pipe_list"] = new_ordered
    if fused:
        updated["fused_hops"] = fused
        return updated, [
            {
                "rule": "pipe_fusion",
                "action": "fuse_adjacent_hops",
                "details": {"fused": fused},
            }
        ]
    return updated, []


def apply_metadata_shortcuts(chain_metadata: Mapping[str, Any]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    updated = dict(chain_metadata)
    ordered = [str(item).strip() for item in chain_metadata.get("ordered_pipe_list", []) if str(item).strip()]
    pairs = chain_metadata.get("redundant_pairs")
    if not isinstance(pairs, list) or not ordered:
        return updated, []

    redundant_pairs = {
        (str(item[0]).strip(), str(item[1]).strip())
        for item in pairs
        if isinstance(item, list) and len(item) == 2 and str(item[0]).strip() and str(item[1]).strip()
    }

    if not redundant_pairs:
        return updated, []

    new_ordered: list[str] = []
    removed: list[str] = []
    i = 0
    while i < len(ordered):
        if i + 1 < len(ordered):
            left = ordered[i]
            right = ordered[i + 1]
            if (left, right) in redundant_pairs and not _is_protected_core(right):
                new_ordered.append(left)
                removed.append(right)
                i += 2
                continue
        new_ordered.append(ordered[i])
        i += 1

    updated["ordered_pipe_list"] = new_ordered
    if removed:
        return updated, [
            {
                "rule": "metadata_shortcuts",
                "action": "collapse_redundant_pairs",
                "details": {"removed_hops": removed},
            }
        ]
    return updated, []


def apply_branching_optimization(
    chain_metadata: Mapping[str, Any],
    execution_metadata: Mapping[str, Any] | None,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    updated = dict(chain_metadata)
    chain_type = str(chain_metadata.get("chain_type") or "").strip().lower()
    if chain_type not in {"branching", "branching_chain"}:
        return updated, []

    branching_map = chain_metadata.get("branching_map")
    if not isinstance(branching_map, Mapping):
        return updated, []

    runtime_meta = dict(execution_metadata or {})
    pruned: dict[str, Any] = {}
    removed_unreachable: list[str] = []
    for branch_id in sorted(str(key).strip() for key in branching_map.keys() if str(key).strip()):
        cfg = branching_map.get(branch_id)
        if not isinstance(cfg, Mapping):
            continue
        predicate = cfg.get("predicate") if isinstance(cfg.get("predicate"), Mapping) else {}
        source = str(predicate.get("source") or "metadata").strip().lower() if predicate else ""
        key = str(predicate.get("key") or "").strip() if predicate else ""
        expected = predicate.get("equals") if predicate else None
        if source == "metadata" and key:
            if key in runtime_meta and runtime_meta.get(key) != expected:
                removed_unreachable.append(branch_id)
                continue
        pruned[branch_id] = dict(cfg)

    alias_map: dict[str, str] = {}
    seen_signatures: dict[tuple[str, tuple[str, ...]], str] = {}
    collapsed: list[dict[str, str]] = []
    for branch_id in sorted(pruned.keys()):
        cfg = pruned[branch_id]
        predicate = cfg.get("predicate") if isinstance(cfg.get("predicate"), Mapping) else {}
        signature = (
            str(sorted(predicate.items())),
            tuple(str(item).strip() for item in cfg.get("ordered_pipe_list", []) if str(item).strip()),
        )
        if signature in seen_signatures:
            alias_map[branch_id] = seen_signatures[signature]
            collapsed.append({"alias": branch_id, "canonical": seen_signatures[signature]})
            continue
        seen_signatures[signature] = branch_id

    optimized_map = {
        branch_id: pruned[branch_id]
        for branch_id in sorted(pruned.keys())
        if branch_id not in alias_map
    }
    updated["branching_map"] = optimized_map
    if alias_map:
        updated["optimized_branch_aliases"] = alias_map

    trace: list[dict[str, Any]] = []
    if removed_unreachable:
        trace.append(
            {
                "rule": "branching_chain_optimization",
                "action": "remove_unreachable_branches",
                "details": {"removed_branches": removed_unreachable},
            }
        )
    if collapsed:
        trace.append(
            {
                "rule": "branching_chain_optimization",
                "action": "collapse_identical_predicates",
                "details": {"collapsed": collapsed},
            }
        )
    if alias_map:
        trace.append(
            {
                "rule": "branching_chain_optimization",
                "action": "deterministic_merge_identical_branch_outputs",
                "details": {"alias_map": alias_map},
            }
        )
    return updated, trace
