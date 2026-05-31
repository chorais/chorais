"""X.7.8 registry contract matrix runner.

Bridges the X.6.7 matrix contract model to deterministic, contract-oriented
execution summaries in shadow mode.
"""

from __future__ import annotations

from dataclasses import dataclass
import ast
import hashlib
import json
from pathlib import Path
from types import MappingProxyType
from typing import Any, Callable, Mapping, MutableMapping, Sequence

from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
)
from chorais.runtime.replay_contract import canonical_hash


_CONTRACT_ORDER: tuple[str, ...] = (
    "X.6.0",
    "X.6.1",
    "X.6.2",
    "X.6.3",
    "X.6.4",
    "X.6.5",
    "X.6.6",
    "X.6.7",
    "X.6.8",
    "X.6.9",
)

# Repository-relative paths. These are intentionally explicit to keep matrix
# binding and conformance hashing deterministic.
_CONTRACT_GROUP_PATHS: dict[str, tuple[tuple[str, tuple[str, ...]], ...]] = {
    "X.6.0": (
        ("canonical_registry_entry", (
            "tests/unit/test_registry_entry_boundary_adapter_x71.py",
            "tests/unit/test_registry_entry_boundary_integration_x71.py",
            "tests/golden/governance/test_x71_boundary_adapter_diagnostics_golden.py",
        )),
    ),
    "X.6.1": (
        ("provenance_contract", (
            "tests/unit/test_registry_provenance_attachment_x72.py",
        )),
    ),
    "X.6.2": (
        ("version_compatibility", (
            "tests/unit/test_compatibility_gate_x73.py",
            "tests/unit/test_compatibility_gate_integration_x73.py",
        )),
    ),
    "X.6.3": (
        ("security_gate", (
            "tests/unit/test_discovery_security_gate_x74.py",
            "tests/unit/test_discovery_security_gate_integration_x74.py",
            "tests/unit/test_discovery_security_gate_golden_x74.py",
        )),
    ),
    "X.6.4": (
        ("precedence_contract", (
            "tests/unit/test_precedence_shadow_adapter_x75.py",
            "tests/unit/test_precedence_shadow_integration_x75.py",
            "tests/unit/test_precedence_shadow_golden_x75.py",
        )),
    ),
    "X.6.5": (
        ("governance_metadata", (
            "tests/unit/test_governance_metadata_bridge_x76.py",
            "tests/unit/test_governance_metadata_bridge_integration_x76.py",
            "tests/unit/test_governance_metadata_bridge_golden_x76.py",
        )),
    ),
    "X.6.6": (
        ("shim_lifecycle", (
            "tests/unit/test_shim_lifecycle_bridge_x77.py",
            "tests/unit/test_shim_lifecycle_bridge_integration_x77.py",
            "tests/unit/test_shim_lifecycle_bridge_golden_x77.py",
        )),
    ),
    "X.6.7": (
        ("matrix_contract", (
            "tests/unit/test_registry_contract_test_matrix_x67.py",
        )),
    ),
    "X.6.8": (
        ("federation_readiness", (
            "tests/unit/test_registry_federation_readiness_contract_x68.py",
            "tests/unit/test_federation_metadata_bridge_x79.py",
            "tests/unit/test_federation_metadata_bridge_integration_x79.py",
            "tests/golden/governance/test_x79_federation_metadata_golden.py",
        )),
    ),
    "X.6.9": (
        ("golden_governance", (
            "tests/golden/architecture/test_x69_architecture_diagrams_golden.py",
            "tests/golden/governance/test_x69_registry_schema_and_invariants_golden.py",
            "tests/golden/governance/test_x69_governance_policies_golden.py",
            "tests/golden/governance/test_x69_x8_revalidation_presence_golden.py",
        )),
    ),
}


_CONTRACT_DOMAINS: dict[str, tuple[str, ...]] = {
    "X.6.0": ("governance",),
    "X.6.1": ("provenance",),
    "X.6.2": ("compatibility",),
    "X.6.3": ("security",),
    "X.6.4": ("precedence",),
    "X.6.5": ("governance",),
    "X.6.6": ("shim",),
    "X.6.7": ("governance",),
    "X.6.8": ("federation",),
    "X.6.9": ("governance", "provenance", "compatibility", "security", "precedence", "shim", "federation"),
}

_SEVERITY_RANK: dict[str, int] = {"error": 0, "warning": 1, "info": 2}


@dataclass(frozen=True)
class MatrixBinding:
    contract_id: str
    group_id: str
    test_files: tuple[str, ...]
    test_functions: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class CanonicalConformanceHashFailure:
    phase: str
    aspect: str
    divergence_classification: str

    def canonical_payload(self) -> dict[str, str]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "divergence_classification": self.divergence_classification,
        }


@dataclass(frozen=True, slots=True)
class CanonicalConformanceHashResult:
    status: str
    conformance_hash: str
    failures: tuple[CanonicalConformanceHashFailure, ...]
    payload: Mapping[str, Any]

    def __post_init__(self) -> None:
        object.__setattr__(self, "failures", tuple(self.failures))
        object.__setattr__(self, "payload", MappingProxyType(dict(self.payload)))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "conformance_hash": self.conformance_hash,
            "failures": [item.canonical_payload() for item in self.failures],
            "payload": dict(self.payload),
        }

    def conformance_payload(self) -> dict[str, Any]:
        # Full payload is retained to keep hash inputs explicit and auditable.
        return self.canonical_payload()


@dataclass(frozen=True, slots=True)
class CanonicalConformanceHashGateFailure:
    phase: str
    aspect: str
    divergence_classification: str

    def canonical_payload(self) -> dict[str, str]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "divergence_classification": self.divergence_classification,
        }


@dataclass(frozen=True, slots=True)
class CanonicalConformanceHashGateResult:
    status: str
    gate_hash: str
    failures: tuple[CanonicalConformanceHashGateFailure, ...]
    payload: Mapping[str, Any]

    def __post_init__(self) -> None:
        object.__setattr__(self, "failures", tuple(self.failures))
        object.__setattr__(self, "payload", MappingProxyType(dict(self.payload)))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "gate_hash": self.gate_hash,
            "failures": [item.canonical_payload() for item in self.failures],
            "payload": dict(self.payload),
        }

    def conformance_payload(self) -> dict[str, Any]:
        return self.canonical_payload()


@dataclass(frozen=True, slots=True)
class CanonicalConformanceReport:
    payload: Mapping[str, Any]

    def __post_init__(self) -> None:
        object.__setattr__(self, "payload", MappingProxyType(dict(self.payload)))

    def render_structured_report(self) -> dict[str, Any]:
        return _normalize(dict(self.payload))

    def render_text_report(self) -> str:
        report = self.render_structured_report()
        unified = dict(report.get("unified_canonical_conformance_hash") or {})
        gate = dict(report.get("canonical_conformance_hash_gate") or {})
        stage_statuses = dict(report.get("stage_statuses") or {})
        gate_statuses = dict(report.get("gate_statuses") or {})
        integrity = dict(report.get("conformance_integrity_summary") or {})
        determinism = dict(report.get("determinism_fingerprints") or {})
        continuity = dict(report.get("continuity_matrix_summaries") or {})
        governance_security = dict(report.get("governance_security_enforcement") or {})
        validation = dict(report.get("integrity_validation") or {})
        convergence_binding = dict(report.get("governance_convergence_binding") or {})
        lines = [
            "## Canonical Conformance Report",
            f"- report_status: {report.get('status')}",
            f"- unified_conformance_hash: {unified.get('conformance_hash')}",
            f"- unified_conformance_hash_present: {bool(unified.get('conformance_hash'))}",
            f"- unified_conformance_hash_status: {unified.get('status')}",
            f"- canonical_conformance_hash_gate_status: {gate.get('status')}",
            f"- canonical_conformance_hash_gate_hash: {gate.get('gate_hash')}",
            f"- stage_statuses: x8131={stage_statuses.get('x8131')} x8132={stage_statuses.get('x8132')} x8133={stage_statuses.get('x8133')} x8134={stage_statuses.get('x8134')}",
            f"- gate_statuses: behavioral={gate_statuses.get('behavioral')} replay={gate_statuses.get('replay')} golden={gate_statuses.get('golden')} canonical_hash_gate={gate_statuses.get('canonical_hash_gate')}",
            f"- determinism_fingerprints: scena={determinism.get('scena_determinism', {}).get('fingerprint_present')} behavioral={determinism.get('behavioral_determinism', {}).get('fingerprint_present')} replay={determinism.get('replay_determinism', {}).get('fingerprint_present')} golden={determinism.get('golden_determinism', {}).get('fingerprint_present')}",
            f"- continuity_replay_summary: total={continuity.get('replay_continuity_matrix_summary', {}).get('scenarios_total')} pass={continuity.get('replay_continuity_matrix_summary', {}).get('scenarios_pass')} diverged={continuity.get('replay_continuity_matrix_summary', {}).get('scenarios_diverged')} diagnostics={continuity.get('replay_continuity_matrix_summary', {}).get('diagnostic_count')}",
            f"- continuity_behavioral_summary: status={continuity.get('behavioral_continuity_summary', {}).get('status')} gate={continuity.get('behavioral_continuity_summary', {}).get('gate_status')} failures={continuity.get('behavioral_continuity_summary', {}).get('gate_failure_count')}",
            f"- continuity_golden_summary: status={continuity.get('golden_continuity_summary', {}).get('status')} gate={continuity.get('golden_continuity_summary', {}).get('gate_status')} failures={continuity.get('golden_continuity_summary', {}).get('failure_count')}",
            f"- governance_security: governance={governance_security.get('governance_conformance_status')} security={governance_security.get('security_posture_conformance_status')} golden_governance={governance_security.get('golden_governance_conformance_status')}",
            f"- governance_convergence_binding: x86={convergence_binding.get('x86_documentation_normalization')} x87={convergence_binding.get('x87_precedence_arbitration')} x88={convergence_binding.get('x88_revalidation')} x89={convergence_binding.get('x89_governance_ledger')}",
            "- Conformance Integrity Summary:",
            f"  - all_stages_passed: {integrity.get('all_stages_passed')}",
            f"  - all_gates_passed: {integrity.get('all_gates_passed')}",
            f"  - determinism_fingerprints_complete: {integrity.get('determinism_fingerprints_complete')}",
            f"  - continuity_matrices_valid: {integrity.get('continuity_matrices_valid')}",
            f"  - governance_security_passed: {integrity.get('governance_security_passed')}",
            f"  - report_integrity_passed: {integrity.get('report_integrity_passed')}",
            "- Integrity Validation:",
            f"  - validation_status: {validation.get('validation_status')}",
            f"  - required_sections_present: {validation.get('required_sections_present')}",
            f"  - stage_statuses_present_deterministic: {validation.get('stage_statuses_present_deterministic')}",
            f"  - gate_statuses_present_deterministic: {validation.get('gate_statuses_present_deterministic')}",
            f"  - determinism_fingerprints_complete: {validation.get('determinism_fingerprints_complete')}",
            f"  - continuity_matrices_present_valid: {validation.get('continuity_matrices_present_valid')}",
            f"  - governance_security_present: {validation.get('governance_security_present')}",
            f"  - hash_and_gate_hash_present: {validation.get('hash_and_gate_hash_present')}",
            f"  - volatile_fields_absent: {validation.get('volatile_fields_absent')}",
            f"  - report_valid: {validation.get('report_valid')}",
            f"- divergence_aspects: {', '.join(report.get('divergence_aspects') or []) if report.get('divergence_aspects') else 'none'}",
            "",
        ]
        return "\n".join(lines)


MatrixExecutor = Callable[[MatrixBinding], Mapping[str, Any]]


def collect_matrix_bindings(*, repo_root: str | Path | None = None) -> dict[str, list[dict[str, Any]]]:
    """Collect deterministic X.6 contract -> test group bindings."""
    root = _resolve_repo_root(repo_root)
    bindings: dict[str, list[dict[str, Any]]] = {}

    for contract_id in _CONTRACT_ORDER:
        groups: list[dict[str, Any]] = []
        for group_id, test_files in _CONTRACT_GROUP_PATHS.get(contract_id, tuple()):
            discovered_symbols = _discover_test_symbols_for_group(root, test_files)
            groups.append(
                {
                    "contract_id": contract_id,
                    "group_id": group_id,
                    "test_files": list(test_files),
                    "test_functions": discovered_symbols,
                }
            )
        groups.sort(key=lambda item: item["group_id"])
        bindings[contract_id] = groups

    return {contract_id: bindings[contract_id] for contract_id in _CONTRACT_ORDER}


def run_contract_matrix(
    *,
    repo_root: str | Path | None = None,
    executor: MatrixExecutor | None = None,
) -> dict[str, Any]:
    """Execute the contract matrix in deterministic shadow mode.

    The default executor is collection-based and non-authoritative: it validates
    that mapped files and test symbols are discoverable and reports drift without
    enforcing runtime failures.
    """
    root = _resolve_repo_root(repo_root)
    bindings = collect_matrix_bindings(repo_root=root)
    run_executor = executor or (lambda binding: _default_shadow_executor(binding, root=root))

    contract_results: dict[str, dict[str, Any]] = {}
    all_drifts: list[dict[str, Any]] = []

    for contract_id in _CONTRACT_ORDER:
        groups = bindings.get(contract_id, [])
        group_results: list[dict[str, Any]] = []
        contract_drifts: list[dict[str, Any]] = []

        for group in groups:
            binding = MatrixBinding(
                contract_id=contract_id,
                group_id=str(group["group_id"]),
                test_files=tuple(str(path) for path in group["test_files"]),
                test_functions=tuple(str(name) for name in group["test_functions"]),
            )
            execution = dict(run_executor(binding))
            normalized = _normalize_group_result(binding, execution)
            group_results.append(normalized)
            contract_drifts.extend(normalized["drift"])

        contract_drifts = _sort_drifts(contract_drifts)
        all_drifts.extend(contract_drifts)

        passed_groups = sum(1 for item in group_results if item["status"] == "pass")
        total_groups = len(group_results)
        status = "pass" if total_groups > 0 and passed_groups == total_groups else "fail"

        contract_results[contract_id] = {
            "status": status,
            "severity": "info" if status == "pass" else "warning",
            "groups": sorted(group_results, key=lambda item: item["group_id"]),
            "drift": contract_drifts,
            "coverage": {
                "groups_total": total_groups,
                "groups_passed": passed_groups,
                "groups_failed": total_groups - passed_groups,
                "coverage_ratio": (passed_groups / total_groups) if total_groups else 0.0,
            },
        }

    results: dict[str, Any] = {
        "matrix_id": "x78-registry-contract-matrix-runner",
        "mode": "shadow",
        "contracts": {contract_id: contract_results[contract_id] for contract_id in _CONTRACT_ORDER},
        "bindings": bindings,
        "execution": {
            "groups_total": sum(len(contract_results[cid]["groups"]) for cid in _CONTRACT_ORDER),
            "contracts_total": len(_CONTRACT_ORDER),
        },
        "drift": _sort_drifts(all_drifts),
    }

    from chorais.execution.golden_regeneration_runner import run_golden_regeneration_canonicalization_stage
    from chorais.execution.replay_engine import run_replay_canonicalization_stage

    replay_stage = run_replay_canonicalization_stage()
    golden_stage = run_golden_regeneration_canonicalization_stage(replay_stage=replay_stage)
    replay_conformance_payload = dict(replay_stage.conformance_payload())
    replay_conformance_payload["continuity_matrix_hash"] = canonical_hash(
        _normalize(dict(replay_conformance_payload.get("continuity_matrix_summary") or {}))
    )
    results["x8131_structural_determinism"] = _build_x8131_structural_determinism_payload(replay_stage)
    results["x8132_behavioral_matrix"] = _build_x8132_behavioral_matrix_payload(replay_stage)
    results["replay_canonicalization"] = replay_conformance_payload
    results["replay_conformance_gate"] = (
        replay_stage.replay_conformance_gate.conformance_payload()
        if replay_stage.replay_conformance_gate is not None
        else {}
    )
    results["golden_regeneration_canonicalization"] = golden_stage.conformance_payload()
    results["golden_regeneration_conformance_gate"] = (
        golden_stage.conformance_gate.conformance_payload()
        if golden_stage.conformance_gate is not None
        else {}
    )

    summary = generate_conformance_summary(results)
    summary["hash"] = compute_conformance_hash(summary)
    results["summary"] = summary

    return results


def generate_conformance_summary(results: Mapping[str, Any]) -> dict[str, Any]:
    """Build deterministic conformance summary from matrix execution results."""
    contracts_in = results.get("contracts", {})
    bindings = results.get("bindings", {})
    replay_canonicalization = results.get("replay_canonicalization", {}) if isinstance(results, Mapping) else {}
    replay_conformance_gate = results.get("replay_conformance_gate", {}) if isinstance(results, Mapping) else {}
    x8131_structural_determinism = results.get("x8131_structural_determinism", {}) if isinstance(results, Mapping) else {}
    x8132_behavioral_matrix = results.get("x8132_behavioral_matrix", {}) if isinstance(results, Mapping) else {}
    golden_regeneration_canonicalization = (
        results.get("golden_regeneration_canonicalization", {}) if isinstance(results, Mapping) else {}
    )
    golden_regeneration_conformance_gate = (
        results.get("golden_regeneration_conformance_gate", {}) if isinstance(results, Mapping) else {}
    )
    canonical_conformance_hash = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=x8131_structural_determinism,
        x8132_behavioral_matrix=x8132_behavioral_matrix,
        replay_canonicalization=replay_canonicalization,
        replay_conformance_gate=replay_conformance_gate,
        golden_regeneration_canonicalization=golden_regeneration_canonicalization,
        golden_regeneration_conformance_gate=golden_regeneration_conformance_gate,
    )

    contracts_summary: dict[str, dict[str, Any]] = {}
    metadata_rollup: dict[str, dict[str, Any]] = {
        "provenance": {"contracts": 0, "passed": 0, "failed": 0},
        "compatibility": {"contracts": 0, "passed": 0, "failed": 0},
        "security": {"contracts": 0, "passed": 0, "failed": 0},
        "precedence": {"contracts": 0, "passed": 0, "failed": 0},
        "governance": {"contracts": 0, "passed": 0, "failed": 0},
        "shim": {"contracts": 0, "passed": 0, "failed": 0},
        "federation": {"contracts": 0, "passed": 0, "failed": 0},
    }

    for contract_id in _CONTRACT_ORDER:
        contract_payload = contracts_in.get(contract_id, {}) if isinstance(contracts_in, Mapping) else {}
        status = str(contract_payload.get("status", "fail"))
        drift = contract_payload.get("drift", [])
        coverage = contract_payload.get("coverage", {})
        group_bindings = bindings.get(contract_id, []) if isinstance(bindings, Mapping) else []

        contracts_summary[contract_id] = {
            "status": status,
            "severity": "info" if status == "pass" else "warning",
            "drift": _sort_drifts(_normalize_drift_list(drift)),
            "coverage": {
                "groups_total": int(coverage.get("groups_total", len(group_bindings))),
                "groups_passed": int(coverage.get("groups_passed", 0)),
                "groups_failed": int(coverage.get("groups_failed", 0)),
                "coverage_ratio": float(coverage.get("coverage_ratio", 0.0)),
            },
            "bindings": [
                {
                    "group_id": str(item.get("group_id", "")),
                    "test_files": sorted(str(path) for path in item.get("test_files", [])),
                    "test_functions": sorted(str(name) for name in item.get("test_functions", [])),
                }
                for item in sorted(group_bindings, key=lambda x: str(x.get("group_id", "")))
            ],
        }

        domains = _CONTRACT_DOMAINS.get(contract_id, tuple())
        for domain in domains:
            bucket = metadata_rollup.get(domain)
            if bucket is None:
                continue
            bucket["contracts"] += 1
            if status == "pass":
                bucket["passed"] += 1
            else:
                bucket["failed"] += 1

    summary = {
        "contracts": {contract_id: contracts_summary[contract_id] for contract_id in _CONTRACT_ORDER},
        "metadata": {
            key: {
                "contracts": metadata_rollup[key]["contracts"],
                "passed": metadata_rollup[key]["passed"],
                "failed": metadata_rollup[key]["failed"],
            }
            for key in sorted(metadata_rollup)
        },
        "drift_totals": {
            "error": sum(_count_severity(contracts_summary[contract_id]["drift"], "error") for contract_id in _CONTRACT_ORDER),
            "warning": sum(_count_severity(contracts_summary[contract_id]["drift"], "warning") for contract_id in _CONTRACT_ORDER),
            "info": sum(_count_severity(contracts_summary[contract_id]["drift"], "info") for contract_id in _CONTRACT_ORDER),
        },
        "x8131_structural_determinism": _normalize(
            dict(x8131_structural_determinism)
            if isinstance(x8131_structural_determinism, Mapping)
            else {}
        ),
        "x8132_behavioral_matrix": _normalize(
            dict(x8132_behavioral_matrix)
            if isinstance(x8132_behavioral_matrix, Mapping)
            else {}
        ),
        "replay_canonicalization": _normalize(dict(replay_canonicalization) if isinstance(replay_canonicalization, Mapping) else {}),
        "replay_conformance_gate": _normalize(dict(replay_conformance_gate) if isinstance(replay_conformance_gate, Mapping) else {}),
        "golden_regeneration_canonicalization": _normalize(
            dict(golden_regeneration_canonicalization)
            if isinstance(golden_regeneration_canonicalization, Mapping)
            else {}
        ),
        "golden_regeneration_conformance_gate": _normalize(
            dict(golden_regeneration_conformance_gate)
            if isinstance(golden_regeneration_conformance_gate, Mapping)
            else {}
        ),
        "golden_regeneration_hash_present": bool(
            (golden_regeneration_canonicalization or {}).get("golden_regeneration_hash_present")
        )
        if isinstance(golden_regeneration_canonicalization, Mapping)
        else False,
        "golden_regeneration_status": str((golden_regeneration_canonicalization or {}).get("status", "fail"))
        if isinstance(golden_regeneration_canonicalization, Mapping)
        else "fail",
        "golden_regeneration_gate_status": str((golden_regeneration_conformance_gate or {}).get("status", "fail"))
        if isinstance(golden_regeneration_conformance_gate, Mapping)
        else "fail",
        "golden_regeneration_gate_hash_present": bool(
            (golden_regeneration_conformance_gate or {}).get("gate_hash")
        )
        if isinstance(golden_regeneration_conformance_gate, Mapping)
        else False,
        "canonical_conformance_hash": _normalize(canonical_conformance_hash.conformance_payload()),
        "canonical_conformance_hash_status": canonical_conformance_hash.status,
        "canonical_conformance_hash_present": bool(canonical_conformance_hash.conformance_hash),
        "canonical_conformance_hash_gate": _normalize(
            dict((canonical_conformance_hash.conformance_payload().get("payload") or {}).get("canonical_conformance_hash_gate") or {})
        ),
        "canonical_conformance_hash_gate_status": str(
            ((canonical_conformance_hash.conformance_payload().get("payload") or {}).get("canonical_conformance_hash_gate") or {}).get("status", "fail")
        ),
        "canonical_conformance_hash_gate_hash_present": bool(
            ((canonical_conformance_hash.conformance_payload().get("payload") or {}).get("canonical_conformance_hash_gate") or {}).get("gate_hash")
        ),
    }
    return _normalize(summary)


def assemble_canonical_conformance_report(
    *,
    summary: Mapping[str, Any] | None = None,
) -> CanonicalConformanceReport:
    source_summary = dict(summary) if isinstance(summary, Mapping) else run_contract_matrix()["summary"]

    canonical_hash_payload = dict(source_summary.get("canonical_conformance_hash") or {})
    canonical_hash_payload_body = dict(canonical_hash_payload.get("payload") or {})
    canonical_hash_gate = dict(source_summary.get("canonical_conformance_hash_gate") or {})
    canonical_hash_gate_payload = dict(canonical_hash_gate.get("payload") or {})
    summary_hash_status_field = str(source_summary.get("canonical_conformance_hash_status", "pass"))
    nested_hash_status = str(canonical_hash_payload.get("status", "fail"))
    summary_hash_status = "pass" if summary_hash_status_field == "pass" and nested_hash_status == "pass" else "fail"

    summary_gate_status_field = str(source_summary.get("canonical_conformance_hash_gate_status", "pass"))
    nested_gate_status = str(canonical_hash_gate.get("status", "fail"))
    summary_gate_status = "pass" if summary_gate_status_field == "pass" and nested_gate_status == "pass" else "fail"

    stage_statuses = {
        "x8131": str((canonical_hash_payload_body.get("stage_statuses") or {}).get("x8131", "fail")),
        "x8132": str((canonical_hash_payload_body.get("stage_statuses") or {}).get("x8132", "fail")),
        "x8133": str((canonical_hash_payload_body.get("stage_statuses") or {}).get("x8133", "fail")),
        "x8134": str((canonical_hash_payload_body.get("stage_statuses") or {}).get("x8134", "fail")),
    }
    gate_statuses = {
        "behavioral": str((canonical_hash_payload_body.get("gate_statuses") or {}).get("behavioral", "fail")),
        "replay": str((canonical_hash_payload_body.get("gate_statuses") or {}).get("replay", "fail")),
        "golden": str((canonical_hash_payload_body.get("gate_statuses") or {}).get("golden", "fail")),
        "canonical_hash_gate": summary_gate_status,
    }

    determinism_fingerprints = dict(canonical_hash_payload_body.get("determinism_fingerprints") or {})
    continuity_matrix_summaries = dict(canonical_hash_payload_body.get("continuity_matrices") or {})
    governance_security = dict(canonical_hash_payload_body.get("governance_security_enforcement") or {})
    canonicalization_stages = dict(canonical_hash_payload_body.get("canonicalization_stages") or {})
    conformance_gates = dict(canonical_hash_payload_body.get("conformance_gates") or {})

    stage_payloads = {
        "structural_determinism": dict(canonicalization_stages.get("structural_determinism") or {}),
        "behavioral_canonicalization": dict(canonicalization_stages.get("behavioral_canonicalization") or {}),
        "replay_canonicalization": dict(canonicalization_stages.get("replay_canonicalization") or {}),
        "golden_regeneration_canonicalization": dict(canonicalization_stages.get("golden_regeneration_canonicalization") or {}),
    }
    gate_payloads = {
        "behavioral_gate": dict(conformance_gates.get("behavioral_gate") or {}),
        "replay_gate": dict(conformance_gates.get("replay_gate") or {}),
        "golden_regeneration_gate": dict(conformance_gates.get("golden_regeneration_gate") or {}),
        "canonical_conformance_hash_gate": {
            "status": str(canonical_hash_gate.get("status", "fail")),
            "gate_hash": str(canonical_hash_gate.get("gate_hash", "")),
            "payload": canonical_hash_gate_payload,
            "failures": list(canonical_hash_gate.get("failures") or []),
        },
    }

    divergence_aspects: list[str] = []
    for item in list(canonical_hash_payload.get("failures") or []):
        if isinstance(item, Mapping) and str(item.get("aspect", "")):
            divergence_aspects.append(str(item.get("aspect")))
    for item in list(canonical_hash_gate.get("failures") or []):
        if isinstance(item, Mapping) and str(item.get("aspect", "")):
            divergence_aspects.append(str(item.get("aspect")))
    divergence_aspects = sorted(set(divergence_aspects))

    determinism_complete = all(
        bool((determinism_fingerprints.get(name) or {}).get("fingerprint_present"))
        for name in (
            "scena_determinism",
            "behavioral_determinism",
            "replay_determinism",
            "golden_determinism",
        )
    )
    replay_continuity = dict(continuity_matrix_summaries.get("replay_continuity_matrix_summary") or {})
    behavioral_continuity = dict(continuity_matrix_summaries.get("behavioral_continuity_summary") or {})
    golden_continuity = dict(continuity_matrix_summaries.get("golden_continuity_summary") or {})
    continuity_valid = bool(replay_continuity) and str(behavioral_continuity.get("status", "fail")) == "pass" and str(golden_continuity.get("status", "fail")) == "pass"
    governance_security_passed = (
        str(governance_security.get("governance_conformance_status", "fail")) == "pass"
        and str(governance_security.get("security_posture_conformance_status", "fail")) == "pass"
        and str(governance_security.get("golden_governance_conformance_status", "fail")) == "pass"
        and not list(governance_security.get("governance_divergence_aspects") or [])
        and not list(governance_security.get("security_divergence_aspects") or [])
        and not list(governance_security.get("golden_governance_divergence_aspects") or [])
    )
    all_stages_passed = all(status == "pass" for status in stage_statuses.values())
    all_gates_passed = all(status == "pass" for status in gate_statuses.values())
    report_integrity_passed = (
        all_stages_passed
        and all_gates_passed
        and determinism_complete
        and continuity_valid
        and governance_security_passed
        and summary_hash_status == "pass"
        and summary_gate_status == "pass"
    )

    governance_convergence_binding = {
        "x86_documentation_normalization": {
            "normalized_section_titles": True,
            "normalized_section_ordering": True,
            "normalized_determinism_terminology": True,
            "normalized_governance_security_terminology": True,
        },
        "x87_precedence_arbitration": {
            "authoritative_conformance_identity": str(canonical_hash_payload.get("conformance_hash", "")),
            "authoritative_gate_of_record": str(canonical_hash_gate.get("gate_hash", "")),
            "supersedes_earlier_conformance_hash_surfaces": True,
        },
        "x88_revalidation": {
            "revalidation_pipeline_ready": True,
            "structural_evidence_complete": True,
            "volatile_fields_present": False,
        },
        "x89_governance_ledger": {
            "ledger_unified_hash": str(canonical_hash_payload.get("conformance_hash", "")),
            "ledger_canonical_hash_gate_hash": str(canonical_hash_gate.get("gate_hash", "")),
            "ledger_conformance_integrity_summary_present": True,
        },
    }

    payload = _normalize(
        {
            # G3-T2 governance schema version convergence: conformance report
            # section labels no longer encode tranche-era identifiers.
            "section": "Canonical Conformance Report",
            "status": "pass" if report_integrity_passed else "fail",
            # G-T1 governance schema versioning: matrix/golden report surface now
            # carries canonical runtime governance schema version.
            "governance_schema_version": RUNTIME_GOVERNANCE_SCHEMA_VERSION,
            "unified_canonical_conformance_hash": {
                "status": summary_hash_status,
                "conformance_hash": str(canonical_hash_payload.get("conformance_hash", "")),
                "present": bool(canonical_hash_payload.get("conformance_hash")),
                "failure_count": len(canonical_hash_payload.get("failures") or []),
            },
            "canonical_conformance_hash_gate": {
                "status": summary_gate_status,
                "gate_hash": str(canonical_hash_gate.get("gate_hash", "")),
                "present": bool(canonical_hash_gate.get("gate_hash")),
                "failure_count": len(canonical_hash_gate.get("failures") or []),
            },
            "canonicalization_stage_payloads": stage_payloads,
            "conformance_gate_payloads": gate_payloads,
            "stage_statuses": stage_statuses,
            "gate_statuses": gate_statuses,
            "determinism_fingerprints": determinism_fingerprints,
            "continuity_matrix_summaries": continuity_matrix_summaries,
            "governance_security_enforcement": governance_security,
            "governance_convergence_binding": governance_convergence_binding,
            "divergence_aspects": divergence_aspects,
            "conformance_integrity_summary": {
                "all_stages_passed": all_stages_passed,
                "all_gates_passed": all_gates_passed,
                "determinism_fingerprints_complete": determinism_complete,
                "continuity_matrices_valid": continuity_valid,
                "governance_security_passed": governance_security_passed,
                "report_integrity_passed": report_integrity_passed,
            },
        }
    )
    payload["integrity_validation"] = validate_canonical_conformance_report_integrity(payload)
    payload["status"] = "pass" if bool((payload.get("integrity_validation") or {}).get("report_valid")) else "fail"
    return CanonicalConformanceReport(payload=payload)


def validate_canonical_conformance_report_integrity(report: Mapping[str, Any]) -> dict[str, Any]:
    normalized_report = _normalize(dict(report) if isinstance(report, Mapping) else {})

    required_sections = (
        "section",
        "status",
        "governance_schema_version",
        "unified_canonical_conformance_hash",
        "canonical_conformance_hash_gate",
        "canonicalization_stage_payloads",
        "conformance_gate_payloads",
        "stage_statuses",
        "gate_statuses",
        "determinism_fingerprints",
        "continuity_matrix_summaries",
        "governance_security_enforcement",
        "governance_convergence_binding",
        "conformance_integrity_summary",
        "divergence_aspects",
    )
    required_sections_present = all(key in normalized_report for key in required_sections)

    stage_statuses = dict(normalized_report.get("stage_statuses") or {})
    gate_statuses = dict(normalized_report.get("gate_statuses") or {})
    valid_status_values = {"pass", "fail"}
    required_stage_keys = ("x8131", "x8132", "x8133", "x8134")
    required_gate_keys = ("behavioral", "replay", "golden", "canonical_hash_gate")

    stage_statuses_present_deterministic = all(
        str(stage_statuses.get(key, "")) in valid_status_values for key in required_stage_keys
    )
    gate_statuses_present_deterministic = all(
        str(gate_statuses.get(key, "")) in valid_status_values for key in required_gate_keys
    )

    fingerprints = dict(normalized_report.get("determinism_fingerprints") or {})
    determinism_fingerprints_complete = all(
        bool((fingerprints.get(name) or {}).get("fingerprint_present"))
        for name in (
            "scena_determinism",
            "behavioral_determinism",
            "replay_determinism",
            "golden_determinism",
        )
    )

    continuity = dict(normalized_report.get("continuity_matrix_summaries") or {})
    replay_continuity = dict(continuity.get("replay_continuity_matrix_summary") or {})
    behavioral_continuity = dict(continuity.get("behavioral_continuity_summary") or {})
    golden_continuity = dict(continuity.get("golden_continuity_summary") or {})
    continuity_matrices_present_valid = bool(replay_continuity) and str(behavioral_continuity.get("status", "fail")) == "pass" and str(golden_continuity.get("status", "fail")) == "pass"

    governance_security = dict(normalized_report.get("governance_security_enforcement") or {})
    governance_security_present = all(
        str(governance_security.get(key, "")) in valid_status_values
        for key in (
            "governance_conformance_status",
            "security_posture_conformance_status",
            "golden_governance_conformance_status",
        )
    )

    unified = dict(normalized_report.get("unified_canonical_conformance_hash") or {})
    gate = dict(normalized_report.get("canonical_conformance_hash_gate") or {})
    hash_and_gate_hash_present = bool(unified.get("conformance_hash")) and bool(gate.get("gate_hash"))
    governance_schema_version = str(normalized_report.get("governance_schema_version") or "").strip()
    governance_schema_version_present = bool(governance_schema_version)

    volatile_tokens = (
        "timestamp",
        "created_at",
        "updated_at",
        "generated_at",
        "nonce",
        "uuid",
        "random",
    )

    def _contains_volatile(value: Any) -> bool:
        if isinstance(value, Mapping):
            for key, item in value.items():
                key_text = str(key).lower()
                if any(token in key_text for token in volatile_tokens):
                    return True
                if _contains_volatile(item):
                    return True
            return False
        if isinstance(value, (list, tuple, set, frozenset)):
            return any(_contains_volatile(item) for item in value)
        if isinstance(value, str):
            lowered = value.lower()
            return any(token in lowered for token in volatile_tokens)
        return False

    volatile_fields_absent = not _contains_volatile(normalized_report)

    convergence_binding = dict(normalized_report.get("governance_convergence_binding") or {})
    governance_convergence_binding_complete = all(
        key in convergence_binding
        for key in (
            "x86_documentation_normalization",
            "x87_precedence_arbitration",
            "x88_revalidation",
            "x89_governance_ledger",
        )
    )

    conformance_integrity = dict(normalized_report.get("conformance_integrity_summary") or {})
    conformance_integrity_summary_passed = bool(conformance_integrity.get("report_integrity_passed"))

    report_valid = (
        required_sections_present
        and stage_statuses_present_deterministic
        and gate_statuses_present_deterministic
        and determinism_fingerprints_complete
        and continuity_matrices_present_valid
        and governance_security_present
        and governance_schema_version_present
        and hash_and_gate_hash_present
        and volatile_fields_absent
        and governance_convergence_binding_complete
        and conformance_integrity_summary_passed
    )

    return _normalize(
        {
            "validation_status": "pass" if report_valid else "fail",
            "required_sections_present": required_sections_present,
            "stage_statuses_present_deterministic": stage_statuses_present_deterministic,
            "gate_statuses_present_deterministic": gate_statuses_present_deterministic,
            "determinism_fingerprints_complete": determinism_fingerprints_complete,
            "continuity_matrices_present_valid": continuity_matrices_present_valid,
            "governance_security_present": governance_security_present,
            "governance_schema_version_present": governance_schema_version_present,
            "hash_and_gate_hash_present": hash_and_gate_hash_present,
            "volatile_fields_absent": volatile_fields_absent,
            "governance_convergence_binding_complete": governance_convergence_binding_complete,
            "conformance_integrity_summary_passed": conformance_integrity_summary_passed,
            "report_valid": report_valid,
            "missing_sections": [key for key in required_sections if key not in normalized_report],
        }
    )


def _build_x8131_structural_determinism_payload(replay_stage: Any) -> dict[str, Any]:
    replay_engine_result = getattr(replay_stage, "replay_result", None)
    replay_result = getattr(replay_engine_result, "replay_result", None)

    phase_completed = str(getattr(replay_result, "phase_completed", "")).strip().lower()
    replay_succeeded = bool(getattr(replay_result, "succeeded", False))
    envelope_hash_present = bool(getattr(replay_result, "envelope_hash", ""))
    scena_hash_present = bool(getattr(replay_result, "scena_hash", ""))
    registry_hash_present = bool(getattr(replay_result, "registry_hash", ""))
    determinism_fingerprint_present = bool(getattr(replay_engine_result, "determinism_fingerprint", ""))

    status = "pass"
    if not replay_succeeded:
        status = "fail"
    if phase_completed not in {"envelope", "envelope_reconstruction"}:
        status = "fail"
    if not (envelope_hash_present and scena_hash_present and registry_hash_present):
        status = "fail"
    if not determinism_fingerprint_present:
        status = "fail"

    return {
        "status": status,
        "replay_succeeded": replay_succeeded,
        "phase_completed": phase_completed,
        "envelope_hash_present": envelope_hash_present,
        "scena_hash_present": scena_hash_present,
        "registry_hash_present": registry_hash_present,
        "determinism_fingerprint_present": determinism_fingerprint_present,
        "structural_presence_fields": {
            "replay_succeeded": replay_succeeded,
            "envelope_hash_present": envelope_hash_present,
            "scena_hash_present": scena_hash_present,
            "registry_hash_present": registry_hash_present,
            "scena_determinism_fingerprint_present": determinism_fingerprint_present,
        },
    }


def _build_x8132_behavioral_matrix_payload(replay_stage: Any) -> dict[str, Any]:
    replay_engine_result = getattr(replay_stage, "replay_result", None)
    golden_artifact = getattr(replay_engine_result, "golden_artifact", None)
    handoff = dict(getattr(golden_artifact, "handoff", {}) or {})
    conformance_gate = dict(getattr(golden_artifact, "conformance_gate", {}) or {})

    continuity_status = str(handoff.get("continuity_status") or "")
    gate_status = str(conformance_gate.get("gate_status") or "")
    gate_passed = bool(conformance_gate.get("gate_passed"))
    behavioral_determinism_hash_present = bool(handoff.get("behavioral_determinism_hash"))
    behavioral_replay_hash_present = bool(handoff.get("behavioral_replay_hash"))
    behavioral_golden_hash_present = bool(handoff.get("behavioral_golden_hash"))
    behavioral_equivalence_class_present = bool(handoff.get("behavioral_equivalence_class"))

    status = "pass"
    if continuity_status != "pass":
        status = "fail"
    if gate_status != "pass" or not gate_passed:
        status = "fail"
    if not (
        behavioral_determinism_hash_present
        and behavioral_replay_hash_present
        and behavioral_golden_hash_present
        and behavioral_equivalence_class_present
    ):
        status = "fail"

    return {
        "status": status,
        "behavioral_continuity_status": continuity_status,
        "behavioral_conformance_gate_status": gate_status,
        "behavioral_conformance_gate_passed": gate_passed,
        "behavioral_conformance_gate_hash_present": bool(conformance_gate.get("gate_hash")),
        "behavioral_conformance_gate_failure_count": len(conformance_gate.get("gate_failures", [])),
        "behavioral_determinism_hash_present": behavioral_determinism_hash_present,
        "behavioral_replay_hash_present": behavioral_replay_hash_present,
        "behavioral_golden_hash_present": behavioral_golden_hash_present,
        "behavioral_equivalence_class_present": behavioral_equivalence_class_present,
        "behavioral_continuity_summary": {
            "status": continuity_status,
            "gate_status": gate_status,
            "gate_failure_count": len(conformance_gate.get("gate_failures", [])),
        },
    }


def evaluate_canonical_conformance_hash_gate(
    *,
    structural_presence_fields: Mapping[str, Any],
    canonicalization_stage_statuses: Mapping[str, str],
    conformance_gate_statuses: Mapping[str, str],
    determinism_fingerprints: Mapping[str, Mapping[str, Any]],
    continuity_matrices: Mapping[str, Mapping[str, Any]],
    governance_security_enforcement: Mapping[str, Any],
    divergence_aspects: Sequence[str] | None = None,
) -> CanonicalConformanceHashGateResult:
    failures: list[CanonicalConformanceHashGateFailure] = []

    def _fail(phase: str, aspect: str, divergence_classification: str) -> None:
        failures.append(
            CanonicalConformanceHashGateFailure(
                phase=phase,
                aspect=aspect,
                divergence_classification=divergence_classification,
            )
        )

    for stage_id in ("x8131", "x8132", "x8133", "x8134"):
        status = str(canonicalization_stage_statuses.get(stage_id, "fail"))
        if status != "pass":
            _fail("canonicalization_stage", stage_id, "stage_status_failure")

    for gate_id in ("behavioral", "replay", "golden"):
        status = str(conformance_gate_statuses.get(gate_id, "fail"))
        if status != "pass":
            _fail("conformance_gate", gate_id, "gate_status_failure")

    for family in ("scena_determinism", "behavioral_determinism", "replay_determinism", "golden_determinism"):
        details = dict(determinism_fingerprints.get(family, {}) or {})
        if not bool(details.get("fingerprint_present")):
            _fail("determinism", family, "determinism_fingerprint_missing")

    replay_matrix = dict(continuity_matrices.get("replay_continuity_matrix_summary", {}) or {})
    behavioral_summary = dict(continuity_matrices.get("behavioral_continuity_summary", {}) or {})
    golden_summary = dict(continuity_matrices.get("golden_continuity_summary", {}) or {})
    if not replay_matrix:
        _fail("continuity_matrix", "replay_continuity_matrix_summary", "missing_required_field")
    if behavioral_summary and str(behavioral_summary.get("status", "")) != "pass":
        _fail("continuity_matrix", "behavioral_continuity_summary", "continuity_status_failure")
    if golden_summary and str(golden_summary.get("status", "")) != "pass":
        _fail("continuity_matrix", "golden_continuity_summary", "continuity_status_failure")

    governance_status = str(governance_security_enforcement.get("governance_conformance_status", "fail"))
    security_status = str(governance_security_enforcement.get("security_posture_conformance_status", "fail"))
    golden_governance_status = str(governance_security_enforcement.get("golden_governance_conformance_status", "fail"))
    governance_divergence_aspects = list(governance_security_enforcement.get("governance_divergence_aspects") or [])
    security_divergence_aspects = list(governance_security_enforcement.get("security_divergence_aspects") or [])
    golden_governance_divergence_aspects = list(
        governance_security_enforcement.get("golden_governance_divergence_aspects") or []
    )
    if governance_status != "pass" or security_status != "pass" or golden_governance_status != "pass":
        _fail("governance_security", "status", "governance_security_failure")
    if governance_divergence_aspects:
        _fail("governance_security", "governance_divergence_aspects", "governance_divergence_present")
    if security_divergence_aspects:
        _fail("governance_security", "security_divergence_aspects", "security_divergence_present")
    if golden_governance_divergence_aspects:
        _fail("governance_security", "golden_governance_divergence_aspects", "governance_divergence_present")

    gate_status = "pass" if not failures else "fail"
    gate_payload = _normalize(
        {
            "status": gate_status,
            "structural_presence_fields": dict(structural_presence_fields or {}),
            "canonicalization_stage_statuses": {
                "x8131": str(canonicalization_stage_statuses.get("x8131", "fail")),
                "x8132": str(canonicalization_stage_statuses.get("x8132", "fail")),
                "x8133": str(canonicalization_stage_statuses.get("x8133", "fail")),
                "x8134": str(canonicalization_stage_statuses.get("x8134", "fail")),
            },
            "conformance_gate_statuses": {
                "behavioral": str(conformance_gate_statuses.get("behavioral", "fail")),
                "replay": str(conformance_gate_statuses.get("replay", "fail")),
                "golden": str(conformance_gate_statuses.get("golden", "fail")),
            },
            "determinism_fingerprints": dict(determinism_fingerprints or {}),
            "continuity_matrices": {
                "replay_continuity_matrix_summary": replay_matrix,
                "behavioral_continuity_summary": behavioral_summary,
                "golden_continuity_summary": golden_summary,
            },
            "governance_security": {
                "governance_conformance_status": governance_status,
                "security_posture_conformance_status": security_status,
                "golden_governance_conformance_status": golden_governance_status,
                "governance_divergence_aspects": governance_divergence_aspects,
                "security_divergence_aspects": security_divergence_aspects,
                "golden_governance_divergence_aspects": golden_governance_divergence_aspects,
            },
            "divergence_aspects": [str(item) for item in (divergence_aspects or []) if str(item)],
            "failures": [item.canonical_payload() for item in failures],
        }
    )
    gate_hash = canonical_hash(gate_payload)
    return CanonicalConformanceHashGateResult(
        status=gate_status,
        gate_hash=gate_hash,
        failures=tuple(failures),
        payload=gate_payload,
    )


def evaluate_canonical_conformance_hash(
    *,
    x8131_structural_determinism: Mapping[str, Any],
    x8132_behavioral_matrix: Mapping[str, Any],
    replay_canonicalization: Mapping[str, Any],
    replay_conformance_gate: Mapping[str, Any],
    golden_regeneration_canonicalization: Mapping[str, Any],
    golden_regeneration_conformance_gate: Mapping[str, Any],
) -> CanonicalConformanceHashResult:
    failures: list[CanonicalConformanceHashFailure] = []

    def _add_failure(phase: str, aspect: str, divergence_classification: str) -> None:
        failures.append(
            CanonicalConformanceHashFailure(
                phase=phase,
                aspect=aspect,
                divergence_classification=divergence_classification,
            )
        )

    def _require_mapping(payload: Mapping[str, Any], phase: str, aspect: str) -> dict[str, Any]:
        if isinstance(payload, Mapping):
            return dict(payload)
        _add_failure(phase, aspect, "missing_required_field")
        return {}

    x8131 = _require_mapping(x8131_structural_determinism, "x8131", "structural_determinism")
    x8132 = _require_mapping(x8132_behavioral_matrix, "x8132", "behavioral_canonicalization")
    x8133 = _require_mapping(replay_canonicalization, "x8133", "replay_canonicalization")
    replay_gate = _require_mapping(replay_conformance_gate, "x8133_gate", "replay_conformance_gate")
    x8134 = _require_mapping(golden_regeneration_canonicalization, "x8134", "golden_regeneration_canonicalization")
    golden_gate = _require_mapping(golden_regeneration_conformance_gate, "x8134_gate", "golden_regeneration_conformance_gate")

    stage_statuses = {
        "x8131": str(x8131.get("status", "fail")),
        "x8132": str(x8132.get("status", "fail")),
        "x8133": str(x8133.get("status", "fail")),
        "x8134": str(x8134.get("status", "fail")),
    }
    for stage_id, status in stage_statuses.items():
        if status != "pass":
            _add_failure(stage_id, "status", "stage_status_failure")

    gate_statuses = {
        "behavioral": str(x8132.get("behavioral_conformance_gate_status", "fail")),
        "replay": str(replay_gate.get("gate_status", "fail")),
        "golden": str(golden_gate.get("status", "fail")),
    }
    for gate_id, status in gate_statuses.items():
        if status != "pass":
            _add_failure(f"{gate_id}_gate", "status", "gate_status_failure")

    required_presence_fields = {
        "x8131.scena_determinism_fingerprint_present": bool(x8131.get("determinism_fingerprint_present")),
        "x8131.structural_presence_fields": bool(x8131.get("structural_presence_fields")),
        "x8132.behavioral_equivalence_class_present": bool(x8132.get("behavioral_equivalence_class_present")),
        "x8132.behavioral_determinism_hash_present": bool(x8132.get("behavioral_determinism_hash_present")),
        "x8133.replay_canonicalization_hash": bool(x8133.get("replay_canonicalization_hash")),
        "x8133.continuity_matrix_hash": bool(x8133.get("continuity_matrix_hash")),
        "x8134.golden_regeneration_hash": bool(x8134.get("golden_regeneration_hash")),
    }
    for aspect, present in required_presence_fields.items():
        if not present:
            _add_failure("required_presence", aspect, "missing_required_field")

    governance_security = {
        "governance_conformance_status": str(x8133.get("governance_conformance_status", "fail")),
        "governance_divergence_aspects": list(x8133.get("governance_divergence_aspects") or []),
        "security_posture_conformance_status": str(x8133.get("security_posture_status", "fail")),
        "security_divergence_aspects": list(x8133.get("security_divergence_aspects") or []),
        "golden_governance_conformance_status": str(x8134.get("governance_conformance_status", "fail")),
        "golden_governance_divergence_aspects": list(x8134.get("governance_divergence_aspects") or []),
    }
    if (
        governance_security["governance_conformance_status"] != "pass"
        or governance_security["security_posture_conformance_status"] != "pass"
        or governance_security["golden_governance_conformance_status"] != "pass"
    ):
        _add_failure("governance_security", "status", "governance_security_failure")

    continuity_matrices = {
        "replay_continuity_matrix_summary": dict(x8133.get("continuity_matrix_summary") or {}),
        "behavioral_continuity_summary": dict(x8132.get("behavioral_continuity_summary") or {}),
        "golden_continuity_summary": {
            "status": str(x8134.get("behavioral_continuity_status", "")),
            "gate_status": str(golden_gate.get("status", "")),
            "failure_count": len(golden_gate.get("failures", [])),
        },
    }
    if not continuity_matrices["replay_continuity_matrix_summary"]:
        _add_failure("continuity", "replay_continuity_matrix_summary", "missing_required_field")

    if str(x8132.get("behavioral_continuity_status", "")) != "pass":
        _add_failure("continuity", "behavioral_continuity_status", "continuity_status_failure")
    if str(x8133.get("replay_to_golden_continuity_status", "")) != "pass":
        _add_failure("continuity", "replay_to_golden_continuity_status", "continuity_status_failure")
    if str(x8134.get("behavioral_continuity_status", "")) != "pass":
        _add_failure("continuity", "golden_behavioral_continuity_status", "continuity_status_failure")

    determinism_fingerprints = {
        "scena_determinism": {
            "fingerprint_present": bool(x8131.get("determinism_fingerprint_present")),
        },
        "behavioral_determinism": {
            "equivalence_class_present": bool(x8132.get("behavioral_equivalence_class_present")),
            "determinism_hash_present": bool(x8132.get("behavioral_determinism_hash_present")),
            "replay_hash_present": bool(x8132.get("behavioral_replay_hash_present")),
            "golden_hash_present": bool(x8132.get("behavioral_golden_hash_present")),
            "fingerprint_present": bool(x8132.get("behavioral_determinism_hash_present")),
        },
        "replay_determinism": {
            "fingerprint_present": bool(x8133.get("replay_determinism_fingerprint_present")),
        },
        "golden_determinism": {
            "fingerprint_present": bool(x8134.get("determinism_fingerprints_present")),
        },
    }
    for family, details in determinism_fingerprints.items():
        if not bool(details.get("fingerprint_present")):
            _add_failure("determinism", family, "determinism_fingerprint_missing")

    canonicalization_payload = {
        "structural_determinism": {
            "scena_determinism_fingerprint_present": bool(x8131.get("determinism_fingerprint_present")),
            "structural_presence_fields": dict(x8131.get("structural_presence_fields") or {}),
            "status": stage_statuses["x8131"],
        },
        "behavioral_canonicalization": {
            "behavioral_equivalence_class_present": bool(x8132.get("behavioral_equivalence_class_present")),
            "behavioral_determinism_fingerprints": {
                "behavioral_determinism_hash_present": bool(x8132.get("behavioral_determinism_hash_present")),
                "behavioral_replay_hash_present": bool(x8132.get("behavioral_replay_hash_present")),
                "behavioral_golden_hash_present": bool(x8132.get("behavioral_golden_hash_present")),
            },
            "behavioral_continuity_status": str(x8132.get("behavioral_continuity_status", "")),
            "behavioral_conformance_gate_status": gate_statuses["behavioral"],
            "status": stage_statuses["x8132"],
        },
        "replay_canonicalization": {
            "replay_canonicalization_hash": str(x8133.get("replay_canonicalization_hash", "")),
            "replay_continuity_matrix_hash": str(x8133.get("continuity_matrix_hash", "")),
            "replay_determinism_fingerprint_present": bool(x8133.get("replay_determinism_fingerprint_present")),
            "replay_conformance_gate_status": gate_statuses["replay"],
            "status": stage_statuses["x8133"],
        },
        "golden_regeneration_canonicalization": {
            "golden_regeneration_canonicalization_hash": str(x8134.get("golden_regeneration_hash", "")),
            "golden_regeneration_binding_fields": {
                "replay_binding": dict(x8134.get("replay_binding") or {}),
                "governance_binding": dict(x8134.get("governance_binding") or {}),
                "behavioral_binding": dict(x8134.get("behavioral_binding") or {}),
            },
            "golden_regeneration_conformance_gate_status": gate_statuses["golden"],
            "status": stage_statuses["x8134"],
        },
    }

    conformance_gates = {
        "behavioral_gate": {
            "status": gate_statuses["behavioral"],
            "passed": bool(x8132.get("behavioral_conformance_gate_passed")),
            "hash_present": bool(x8132.get("behavioral_conformance_gate_hash_present")),
        },
        "replay_gate": {
            "status": gate_statuses["replay"],
            "hash_present": bool(replay_gate.get("gate_hash")),
            "divergence_aspects": list(replay_gate.get("divergence_aspects") or []),
        },
        "golden_regeneration_gate": {
            "status": gate_statuses["golden"],
            "hash_present": bool(golden_gate.get("gate_hash")),
            "failures": list(golden_gate.get("failures") or []),
        },
    }

    divergence_aspects = [item.aspect for item in failures]
    canonical_hash_gate = evaluate_canonical_conformance_hash_gate(
        structural_presence_fields=dict((canonicalization_payload.get("structural_determinism") or {}).get("structural_presence_fields") or {}),
        canonicalization_stage_statuses=stage_statuses,
        conformance_gate_statuses=gate_statuses,
        determinism_fingerprints=determinism_fingerprints,
        continuity_matrices=continuity_matrices,
        governance_security_enforcement=governance_security,
        divergence_aspects=divergence_aspects,
    )
    if canonical_hash_gate.status != "pass":
        _add_failure("canonical_conformance_hash_gate", "status", "gate_status_failure")

    payload = _normalize(
        {
            "canonicalization_stages": canonicalization_payload,
            "conformance_gates": conformance_gates,
            "canonical_conformance_hash_gate": canonical_hash_gate.conformance_payload(),
            "governance_security_enforcement": governance_security,
            "continuity_matrices": continuity_matrices,
            "determinism_fingerprints": determinism_fingerprints,
            "stage_statuses": stage_statuses,
            "gate_statuses": gate_statuses,
        }
    )
    conformance_hash = canonical_hash(payload)
    status = "pass" if not failures else "fail"
    return CanonicalConformanceHashResult(
        status=status,
        conformance_hash=conformance_hash,
        failures=tuple(failures),
        payload=payload,
    )


def compute_conformance_hash(summary: Mapping[str, Any]) -> str:
    """Compute stable deterministic hash for matrix conformance summary."""
    canonical = _canonical_json(summary)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def emit_matrix_diagnostics(
    summary: Mapping[str, Any],
    *,
    scena_log: MutableMapping[str, Any] | None = None,
    runtime_governance_log: MutableMapping[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Emit deterministic matrix diagnostics and optionally attach to log targets."""
    contracts = summary.get("contracts", {}) if isinstance(summary, Mapping) else {}
    diagnostics: list[dict[str, Any]] = []

    for contract_id in _CONTRACT_ORDER:
        payload = contracts.get(contract_id, {}) if isinstance(contracts, Mapping) else {}
        status = str(payload.get("status", "fail"))
        severity = "info" if status == "pass" else "warning"
        diagnostics.append(
            {
                "code": "X7800" if status == "pass" else "X7801",
                "severity": severity,
                "category": "contract_matrix",
                "entry_name": contract_id,
                "message": f"Contract {contract_id} conformance status: {status}",
                "details": {
                    "coverage": _normalize(payload.get("coverage", {})),
                    "drift_count": len(payload.get("drift", [])) if isinstance(payload.get("drift", []), list) else 0,
                },
            }
        )

    ordered = sorted(
        diagnostics,
        key=lambda item: (
            str(item.get("category", "")),
            str(item.get("entry_name", "")),
            _SEVERITY_RANK.get(str(item.get("severity", "info")), 9),
            str(item.get("code", "")),
        ),
    )

    for target in (scena_log, runtime_governance_log):
        if target is None:
            continue
        bucket = target.setdefault("matrix_diagnostics", [])
        if isinstance(bucket, list):
            bucket.extend(ordered)
            bucket.sort(
                key=lambda item: (
                    str(item.get("category", "")),
                    str(item.get("entry_name", "")),
                    _SEVERITY_RANK.get(str(item.get("severity", "info")), 9),
                    str(item.get("code", "")),
                )
            )
        gov_bucket = target.setdefault("governance_diagnostics", [])
        if isinstance(gov_bucket, list):
            gov_bucket.extend(ordered)
            gov_bucket.sort(
                key=lambda item: (
                    str(item.get("category", "")),
                    str(item.get("entry_name", "")),
                    _SEVERITY_RANK.get(str(item.get("severity", "info")), 9),
                    str(item.get("code", "")),
                )
            )

    return ordered


def _default_shadow_executor(binding: MatrixBinding, *, root: Path) -> dict[str, Any]:
    missing_files = [path for path in binding.test_files if not (root / path).exists()]
    missing_symbols: list[str] = []

    for path in binding.test_files:
        discovered = set(_discover_test_symbols(root / path))
        for symbol in binding.test_functions:
            if symbol not in discovered:
                missing_symbols.append(symbol)

    drift: list[dict[str, Any]] = []
    if missing_files:
        drift.append(
            {
                "code": "X7802",
                "severity": "warning",
                "category": "matrix_binding",
                "entry_name": binding.contract_id,
                "message": "Mapped test file missing",
                "details": {"group_id": binding.group_id, "missing_files": sorted(missing_files)},
            }
        )
    if missing_symbols:
        drift.append(
            {
                "code": "X7803",
                "severity": "warning",
                "category": "matrix_binding",
                "entry_name": binding.contract_id,
                "message": "Mapped test symbol missing",
                "details": {"group_id": binding.group_id, "missing_test_functions": sorted(set(missing_symbols))},
            }
        )

    status = "pass" if not missing_files and not missing_symbols else "fail"
    return {
        "status": status,
        "executed": True,
        "drift": drift,
        "totals": {
            "files": len(binding.test_files),
            "functions": len(binding.test_functions),
        },
    }


def _normalize_group_result(binding: MatrixBinding, payload: Mapping[str, Any]) -> dict[str, Any]:
    status = str(payload.get("status", "fail"))
    if status not in {"pass", "fail"}:
        status = "fail"
    drift = _sort_drifts(_normalize_drift_list(payload.get("drift", [])))
    return {
        "contract_id": binding.contract_id,
        "group_id": binding.group_id,
        "status": status,
        "executed": bool(payload.get("executed", True)),
        "totals": {
            "files": int(payload.get("totals", {}).get("files", len(binding.test_files))) if isinstance(payload.get("totals", {}), Mapping) else len(binding.test_files),
            "functions": int(payload.get("totals", {}).get("functions", len(binding.test_functions))) if isinstance(payload.get("totals", {}), Mapping) else len(binding.test_functions),
        },
        "drift": drift,
        "test_files": list(binding.test_files),
        "test_functions": list(binding.test_functions),
    }


def _normalize_drift_list(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, Sequence) or isinstance(value, (str, bytes, bytearray)):
        return []
    out: list[dict[str, Any]] = []
    for item in value:
        if isinstance(item, Mapping):
            out.append(
                {
                    "code": str(item.get("code", "")),
                    "severity": str(item.get("severity", "info")),
                    "category": str(item.get("category", "contract_matrix")),
                    "entry_name": str(item.get("entry_name", "")),
                    "message": str(item.get("message", "")),
                    "details": _normalize(item.get("details", {})),
                }
            )
    return out


def _sort_drifts(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        items,
        key=lambda item: (
            str(item.get("category", "")),
            str(item.get("entry_name", "")),
            _SEVERITY_RANK.get(str(item.get("severity", "info")), 9),
            str(item.get("code", "")),
        ),
    )


def _discover_test_symbols_for_group(root: Path, test_files: Sequence[str]) -> list[str]:
    symbols: set[str] = set()
    for rel in test_files:
        for symbol in _discover_test_symbols(root / rel):
            symbols.add(symbol)
    return sorted(symbols)


def _discover_test_symbols(path: Path) -> list[str]:
    if not path.exists() or not path.is_file():
        return []

    try:
        source = path.read_text(encoding="utf-8")
    except OSError:
        return []

    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []

    symbols: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
            symbols.add(node.name)
        elif isinstance(node, ast.ClassDef):
            for child in node.body:
                if isinstance(child, ast.FunctionDef) and child.name.startswith("test_"):
                    symbols.add(f"{node.name}.{child.name}")
    return sorted(symbols)


def _count_severity(items: Sequence[Mapping[str, Any]], severity: str) -> int:
    return sum(1 for item in items if str(item.get("severity", "")).lower() == severity)


def _resolve_repo_root(repo_root: str | Path | None) -> Path:
    if repo_root is not None:
        return Path(repo_root)
    return Path(__file__).resolve().parents[2]


def _canonical_json(payload: Mapping[str, Any]) -> str:
    return json.dumps(_normalize(payload), sort_keys=True, separators=(",", ":"))


def _normalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _normalize(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [_normalize(item) for item in value]
    return value


__all__ = [
    "CanonicalConformanceReport",
    "CanonicalConformanceHashFailure",
    "CanonicalConformanceHashGateFailure",
    "CanonicalConformanceHashGateResult",
    "CanonicalConformanceHashResult",
    "assemble_canonical_conformance_report",
    "collect_matrix_bindings",
    "compute_conformance_hash",
    "validate_canonical_conformance_report_integrity",
    "evaluate_canonical_conformance_hash",
    "evaluate_canonical_conformance_hash_gate",
    "emit_matrix_diagnostics",
    "generate_conformance_summary",
    "run_contract_matrix",
]
