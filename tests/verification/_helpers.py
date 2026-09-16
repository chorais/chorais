from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from cognition.cluster.model import ClusterDefinition
from cognition.engine.contracts import ExecutionContext, GovernanceContext, PersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.persona.model import PersonaDefinition


ROOT = Path(__file__).resolve().parents[2]


def run_module(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        check=False,
        text=True,
        capture_output=True,
    )


def timed_run_module(*args: str) -> tuple[subprocess.CompletedProcess[str], float]:
    start = time.perf_counter()
    result = run_module(*args)
    return result, time.perf_counter() - start


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def adapt_persona(raw: dict[str, Any]) -> dict[str, Any]:
    persona_id = str(raw.get("persona_id") or raw.get("name", "persona")).lower().replace(" ", "-")
    return {
        "persona_id": persona_id,
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {
            "capabilities": raw.get("capabilities", {}),
            "provider_compatibility": raw.get("provider_compatibility", {}),
        },
        "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {"default": {"user_intent": "analysis"}},
        },
        "memory_spec": {
            "scope": "node",
            "retention": "ephemeral",
            "fields": ["working_set"],
        },
        "metadata": raw.get("metadata", {}),
    }


def adapt_cluster(raw: dict[str, Any], persona_ids: list[str]) -> dict[str, Any]:
    return {
        "cluster_id": str(raw.get("cluster_id") or raw.get("name", "default_cognition_cluster")).lower(),
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {"mode": "verification"},
        "config": {"output_type": "cluster_result"},
        "persona_ids": persona_ids,
        "weights": {"base": 1.0},
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
        "metadata": raw.get("metadata", {}),
    }


def default_persona_paths() -> list[Path]:
    return [
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "analyst_core" / "persona.json",
        ROOT / "chorais" / "x10" / "personas" / "bundles" / "operator_guard" / "persona.json",
    ]


def default_cluster_path() -> Path:
    return ROOT / "tests" / "fixtures" / "execution" / "minimal_cluster.json"


def build_context(query: str = "verification query") -> ExecutionContext:
    return ExecutionContext(
        execution_id="verification-execution-001",
        request_id="verification-request-001",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="verification-seed-001",
        routing_metadata={"route": "verification"},
    )


def build_runtime_models(runtime: CognitionEngineRuntime) -> tuple[list[PersonaModel], Any]:
    personas = [
        runtime.load_persona(adapt_persona(load_json(path)))
        for path in default_persona_paths()
    ]
    cluster = runtime.load_cluster(adapt_cluster(load_json(default_cluster_path()), [persona.persona_id for persona in personas]))
    return personas, cluster


def parse_kv_lines(stdout: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for line in stdout.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            parsed[key.strip()] = value.strip()
    return parsed


def minimal_persona_model() -> PersonaModel:
    return PersonaDefinition.load_from_dict(
        {
            "persona_id": "minimal-persona",
            "version": "1.0.0",
            "cognition": {"capabilities": {}},
            "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
            "weights": {"base": 1.0},
            "behaviour_config": {
                "active_modes": ["default"],
                "triggers": {"default": {"user_intent": "analysis"}},
            },
            "memory_spec": {"scope": "node", "retention": "ephemeral", "fields": ["x"]},
        }
    )


def minimal_cluster_model(persona_ids: list[str]) -> Any:
    return ClusterDefinition.load_from_dict(
        {
            "cluster_id": "minimal-cluster",
            "version": "1.0.0",
            "cognition": {"mode": "fastlane"},
            "config": {"output_type": "cluster_result"},
            "persona_ids": persona_ids,
            "weights": {"base": 1.0},
            "memory_spec": {"scope": "cluster", "retention": "ephemeral", "fields": ["x"]},
        }
    )
