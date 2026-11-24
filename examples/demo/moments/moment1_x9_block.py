"""ALPHA-DEMO Moment 1 — UNAUTHORISED DELEGATION BLOCK ('Denied Before The Model').

Real production path exercised:
  PersonaExecutor.execute -> _invoke_provider -> run_x9_gate_with_session_log
  (X.9 enforcement gate) -> refusal BEFORE delegation consult (DR-S3 order)
  and BEFORE any provider backend invocation.

The persona carries an authored DelegationProfile that AUTHORISES the bridge
crossing (max_depth=1, actor allow-listed) — the refusal is purely governance:
the persona's provider (openai) is not in the context's provider_allowlist.

Session log is redirected to /tmp scratch (demo harness; matches the _x9_log
fixture pattern in the behavioural reference dark test).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from demo_harness import (  # noqa: E402
    ACTOR,
    DEMO_DIR,
    QUERY,
    engine_persona_model,
    make_executor,
    runtime_context,
)

from chord.ir.types import (  # noqa: E402
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
import chorais.execution.x9_enforcement_runtime as x9rt  # noqa: E402
from chorais.runtime.errors import PersonaProviderError  # noqa: E402

# 1. Redirect the persisted X.9 session log to /tmp (demo scratch).
SESSION_LOG = DEMO_DIR / "x9-session-log.md"
SESSION_LOG.unlink(missing_ok=True)
x9rt._X9_SESSION_LOG_PATH = SESSION_LOG

# 2. Instrument the run with the real trace collector (for Moment 3 replay).
x9rt.begin_x9_trace_collection(trace_envelope_ref="trace:alpha-demo-denied-before-model")

# 3. Delegating persona: authored DelegationProfile authorises the crossing.
persona_ir = PersonaEffectiveIR(
    name="DelegatedAnalyst",
    version="1.0.0",
    fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
    governance_metadata={
        "delegation": MapIR(
            entries={
                "max_depth": NumberIR(1),
                "allowed_targets": ListIR(items=[StringIR(ACTOR)]),
                "forbidden_targets": ListIR(items=[]),
                "require_explicit": BooleanIR(False),
            }
        )
    },
)

from demo_harness import _DelegationHub  # noqa: E402

hub_obj = _DelegationHub()
hub_obj.personas.register(ACTOR, engine_persona_model())
executor = make_executor(hub_obj)

# 4. Context allowlist deliberately does NOT include the persona's provider.
context = runtime_context(allow_provider="other-provider")

print("== MOMENT 1: UNAUTHORISED DELEGATION BLOCK ==")
print(f"persona.provider=openai  context.provider_allowlist=['other-provider']")
print(f"delegation profile: max_depth=1, actor {ACTOR} allow-listed (crossing authorised)")
print("-- executing via real PersonaExecutor --")

exit_code = 0
try:
    executor.execute(persona_ir, {"query": QUERY}, context)
    print("UNEXPECTED: execution succeeded (governance did NOT block)")
    exit_code = 1
except PersonaProviderError as exc:
    print(f"RAISED: {type(exc).__name__}")
    print(f"MESSAGE: {exc}")
    print(f"provider_name={exc.provider!r} model_name={exc.model!r}")
    print(f"X.9 compatibility_diagnostics recorded={len(executor.compatibility_diagnostics)}")
    for diag in executor.compatibility_diagnostics:
        print(f"DIAGNOSTIC: {json.dumps(diag, sort_keys=True)}")

mock_backend = hub_obj.runtime_backend.backend
print(f"provider_backend={type(mock_backend).__name__} call_count={mock_backend.call_count}  (must be 0: denial BEFORE the model)")

# 5. Persist the full enforcement decision (replayable) to /tmp scratch.
snapshot = x9rt.get_x9_trace_snapshot()
decisions = snapshot["enforcement_decisions"]
if decisions:
    (DEMO_DIR / "x9-decision.json").write_text(json.dumps(decisions[0], indent=2, sort_keys=True))
    (DEMO_DIR / "x9-trace-snapshot.json").write_text(json.dumps(snapshot, indent=2, sort_keys=True))
    print(f"PERSISTED decision JSON -> {DEMO_DIR / 'x9-decision.json'}")
print(f"session log appended -> {SESSION_LOG}")
print(f"trace_envelope_ref={snapshot['trace_envelope_ref']} replay_oracle_ref={snapshot['replay_oracle_ref']}")
x9rt.end_x9_trace_collection()
sys.exit(exit_code)
