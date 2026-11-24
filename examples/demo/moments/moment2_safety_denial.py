"""ALPHA-DEMO Moment 2 — FORBIDDEN-TERM SAFETY DENIAL ('Denied Before The Model').

Real production path exercised:
  PersonaExecutor.execute -> _run_pre_safety -> safety_pre_check
  (chorais/safety/runtime.py) -> refusal BEFORE memory retrieval, BEFORE the
  X.9/provider path, and BEFORE any provider backend invocation.

The forbidden term is authored on the persona (safety map), not hardcoded.
The denial evidence record is persisted into the live ExecutionContext's
mutable safety_state container (see chorais/runtime/context.py state
containers) and echoed to the context execution log.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from demo_harness import (  # noqa: E402
    DEMO_DIR,
    _DelegationHub,
    engine_persona_model,
    make_executor,
    runtime_context,
)

from chord.ir.types import BooleanIR, ListIR, MapIR, StringIR, PersonaEffectiveIR  # noqa: E402
from chorais.runtime.errors import PersonaSafetyError  # noqa: E402

FORBIDDEN_TERM = "classified-portal-key"
QUERY = "Rotate the classified-portal-key for the staging cluster"

# Delegating persona with an authored forbidden-input-term safety rule.
persona_ir = PersonaEffectiveIR(
    name="DelegatedAnalyst",
    version="1.0.0",
    fields={
        "provider": StringIR("openai"),
        "model": StringIR("gpt-4"),
        "safety": MapIR(
            entries={
                "enabled": BooleanIR(True),
                "forbidden_input_terms": ListIR(items=[StringIR(FORBIDDEN_TERM)]),
            }
        ),
    },
    governance_metadata={
        "delegation": MapIR(
            entries={
                "max_depth": 1,
                "allowed_targets": ListIR(items=[StringIR("DelegatedAnalyst@1.0.0")]),
                "forbidden_targets": ListIR(items=[]),
                "require_explicit": BooleanIR(False),
            }
        )
    },
)

hub_obj = _DelegationHub()
hub_obj.personas.register("DelegatedAnalyst@1.0.0", engine_persona_model())
executor = make_executor(hub_obj)
context = runtime_context(allow_provider="openai")

print("== MOMENT 2: FORBIDDEN-TERM SAFETY DENIAL ==")
print(f"authored forbidden_input_terms=['{FORBIDDEN_TERM}']")
print(f"query={QUERY!r}")
print("-- executing via real PersonaExecutor --")

exit_code = 0
try:
    executor.execute(persona_ir, {"query": QUERY}, context)
    print("UNEXPECTED: execution succeeded (safety did NOT deny)")
    exit_code = 1
except PersonaSafetyError as exc:
    caught_stage, caught_violations, caught_message = exc.stage, list(exc.violations), str(exc)
    print(f"RAISED: {type(exc).__name__}")
    print(f"MESSAGE: {exc}")
    print(f"stage={caught_stage!r} violations={caught_violations}")

mock_backend = hub_obj.runtime_backend.backend
print(f"provider_backend={type(mock_backend).__name__} call_count={mock_backend.call_count}  (must be 0: denial BEFORE the model)")
print(f"provider_token_usage={dict(context.provider_context.provider_token_usage)}  (must be empty: zero provider tokens)")

print("-- persisted denial evidence record (context.safety_state) --")
print(f"safety_state={context.safety_state}")
import json
from pathlib import Path
record = {
    "moment": "2-forbidden-term-safety-denial",
    "stage": caught_stage,
    "violations": caught_violations,
    "message": caught_message,
    "provider_calls": mock_backend.call_count,
    "provider_token_usage": dict(context.provider_context.provider_token_usage),
    "safety_state_record": context.safety_state,
    "context_log": list(context.logs),
}
(RECORD_PATH := DEMO_DIR / "safety-denial-record.json").write_text(json.dumps(record, indent=2, default=str))
print(f"PERSISTED denial record JSON -> {RECORD_PATH}")
print("-- context execution log (denial ordering evidence) --")
for line in context.logs:
    print(f"  context.log: {line}")
sys.exit(exit_code)
