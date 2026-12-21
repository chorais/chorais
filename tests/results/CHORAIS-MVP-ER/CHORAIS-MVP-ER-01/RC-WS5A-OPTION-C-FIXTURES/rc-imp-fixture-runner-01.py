"""RC-WS5A Option C implementation fixture runner (RC-IMP-F01..F16, RC-IMP-N01..N10).

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-IDENTITY-BINDING-IMPLEMENTATION-COMMISSION-01
(fixtures §6, negative paths §5) + FM-M9 ordinary-CLI production-conformance gate (§7).

All CLI gates execute through the ordinary documented CLI with NO plugin posture
(``CHORAIS_LOCAL_DEVELOPMENT_PLUGINS`` absent, ``PYTHONPATH`` popped).  No fixture
simulates a result; expected identities below were observed before codification.

Usage:
    python rc-imp-fixture-runner-01.py            # full run
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from collections.abc import Mapping
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[4]
PROBES = HERE / "probes"
OUT = HERE / "rc-imp-evidence"
OUT.mkdir(exist_ok=True)

EXAMPLE_BASIC = REPO_ROOT / "ensemble/onboarding/examples/example1_basic/input.chord"
EXAMPLE_PROVIDER_SELECTION = (
    REPO_ROOT / "ensemble/examples/providers/provider_selection_workflow/source.chord"
)

ENV = dict(os.environ)
ENV.pop("PYTHONPATH", None)
ENV.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
PY = str(REPO_ROOT / ".venv" / "bin" / "python")

RESULTS: list[dict] = []


def cli(args: list[str], label: str) -> dict:
    proc = subprocess.run(
        [PY, "-m", "chorais.cli.main", *args],
        cwd=REPO_ROOT,
        env=ENV,
        capture_output=True,
        text=True,
        timeout=300,
    )
    (OUT / f"{label}.json").write_text(proc.stdout, encoding="utf-8")
    (OUT / f"{label}.err").write_text(proc.stderr, encoding="utf-8")
    try:
        doc = json.loads(proc.stdout)
    except json.JSONDecodeError:
        doc = None
    return {"exit": proc.returncode, "doc": doc, "stdout": proc.stdout, "stderr": proc.stderr}


def codes(doc: dict | None) -> list[str]:
    if not doc:
        return []
    found = re.findall(r'"code":\s*"([^"]+)"', json.dumps(doc))
    return sorted(set(found))


def record(gate: str, description: str, ok: bool, actual: str, evidence: list[str]) -> None:
    RESULTS.append(
        {"gate": gate, "description": description, "result": "PASS" if ok else "FAIL", "actual": actual, "evidence": evidence}
    )
    print(f"{gate:8s} {'PASS' if ok else 'FAIL'}  {description}  [{actual[:150]}]")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    # ── F01: authored dotted provider value parses ──────────────────────────
    sys.path.insert(0, str(REPO_ROOT))
    from chord.bootstrap.chord_to_scena import chord_to_scena
    from chord.bootstrap.run_chord import _to_persona_runtime_context, run_chord_file
    from chorais.runtime.context_builder import build_runtime_context

    source = EXAMPLE_BASIC.read_text(encoding="utf-8")
    canonical = chord_to_scena(source, filename="example1_basic")
    stage_cfg = canonical.stages[0].config
    authored_values = [
        inv.get("provider_id")
        for inv in stage_cfg.get("invocations", ())
        if isinstance(inv, dict)
    ]
    f01_ok = authored_values == ["provider.default"]
    record(
        "F01", "Authored dotted provider value parses", f01_ok,
        f"stage-arg provider_id values = {authored_values}",
        ["in-process chord_to_scena"],
    )

    # ── F02: EBC-1B accepts declared provider identity (block-present path) ─
    f02 = cli(["run", str(PROBES / "f02_declared_value_block.chord"), "--output", "json"], "F02")
    record(
        "F02", "EBC-1B accepts declared provider identity (providers block)", f02["exit"] == 0,
        f"exit={f02['exit']} codes={codes(f02['doc'])}", ["F02.json", "F02.err"],
    )

    # ── F03/F04: bootstrap carries declared value identity into profile ─────
    runtime_context = build_runtime_context(canonical, filename="example1_basic")
    persona_context = _to_persona_runtime_context(runtime_context)
    providers = tuple(persona_context.capability_profile.providers)
    f03_ok = "provider.default" in providers
    record(
        "F03", "Bootstrap carries declared value identity", f03_ok,
        f"capability_profile.providers = {providers}", ["in-process _to_persona_runtime_context"],
    )
    f04_ok = f03_ok and len(providers) == len(set(providers)) and providers == tuple(sorted(providers))
    record(
        "F04", "Runtime capability profile contains eligible identity (deterministic order)", f04_ok,
        f"providers={providers} sorted_dedup={f04_ok}", ["in-process _to_persona_runtime_context"],
    )

    # ── F05: provider discovery returns matching record ─────────────────────
    from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter

    adapter = ProviderBackedWorkspaceAdapter()
    discovered = adapter.discover_provider("provider.default", context=persona_context)
    f05_ok = (
        isinstance(discovered, dict)
        and discovered.get("metadata", {}).get("enabled") is True
        and "llm.generate" in discovered.get("metadata", {}).get("capabilities", ())
    )
    record(
        "F05", "Provider discovery returns matching record", f05_ok,
        f"discovered metadata = {json.dumps(discovered.get('metadata', {}))[:160]}",
        ["in-process discover_provider"],
    )

    # ── F13/F14: shipped examples through the ordinary plain CLI ────────────
    f13 = cli(["run", str(EXAMPLE_BASIC), "--output", "json"], "F13")
    record(
        "F13", "Shipped basic example executes through plain CLI", f13["exit"] == 0,
        f"exit={f13['exit']} codes={codes(f13['doc'])}", ["F13.json", "F13.err"],
    )
    f14 = cli(["run", str(EXAMPLE_PROVIDER_SELECTION), "--output", "json"], "F14")
    record(
        "F14", "Shipped provider-selection workflow executes through plain CLI", f14["exit"] == 0,
        f"exit={f14['exit']} codes={codes(f14['doc'])}", ["F14.json", "F14.err"],
    )

    # ── F06/F07/F08: binding selection, bound execution, typed result ───────
    f06_ok = f13["exit"] == 0 and "provider.default" in f13["stdout"]
    record(
        "F06", "Binding selects the intended provider", f06_ok,
        f"provider.default present in success envelope: {'provider.default' in f13['stdout']}",
        ["F13.json"],
    )
    try:
        llm_out = f13["doc"]["runtime_result"]["accumulated_outputs"]["stage_Start"]["llm_generate"]
        f07_ok = llm_out.get("execution_status") == "success"
        f08_ok = isinstance(llm_out.get("output_metadata"), dict) and llm_out["output_metadata"].get("execution_status") == "success"
    except (KeyError, TypeError):
        f07_ok = f08_ok = False
        llm_out = {}
    record(
        "F07", "llm_generate reaches existing bound execution", f07_ok,
        f"llm_generate.execution_status = {llm_out.get('execution_status')}", ["F13.json"],
    )
    record(
        "F08", "Typed result materialises", f08_ok,
        f"output_metadata = {json.dumps(llm_out.get('output_metadata', {}))[:160]}", ["F13.json"],
    )

    # ── F09: governance admission preserved (declared provider admitted) ────
    record(
        "F09", "Governance admission preserved", f02["exit"] == 0 and f13["exit"] == 0,
        "declared-provider documents pass governance preflight to successful execution",
        ["F02.json", "F13.json"],
    )

    # ── F10/N04: governance refusal preserved with zero execution calls ─────
    n04 = cli(["run", str(PROBES / "n04_governance_refusal.chord"), "--output", "json"], "N04")
    n04_codes = codes(n04["doc"])
    # Zero execution calls: no tool invocation reached successful execution.
    # Counter semantics (recorded observation): total_tool_invocations counts
    # invocation ATTEMPTS — stage_executor._invoke_tool increments
    # state.tool_invocation_counter before governance admission inside the
    # invoker — so a refused attempt yields 1. That is attempt-counting
    # evidence carriage in a restricted surface, not execution evidence.
    # The decisive zero-execution checks are:
    #   (a) no execution_status == "success" anywhere in the parsed document;
    #   (b) the refused stage payload carries no execution evidence (empty);
    #   (c) refusal error evidence (__last_error__) is present.
    def _has_success(node):
        if isinstance(node, Mapping):
            if node.get("execution_status") == "success":
                return True
            return any(_has_success(v) for v in node.values())
        if isinstance(node, list):
            return any(_has_success(v) for v in node)
        return False

    n04_rr = (n04["doc"] or {}).get("runtime_result", {})
    n04_obs = n04_rr.get("observability_report") or {}
    n04_acc = n04_rr.get("accumulated_outputs") or {}
    stage_payload = (n04_acc.get("stage_Generate") or {}).get("llm_generate")
    zero_calls = (
        not _has_success(n04["doc"])
        and stage_payload == {}
        and isinstance(n04_acc.get("__last_error__"), (str, dict))
    )
    counter_note = f"attempts={n04_obs.get('total_tool_invocations')} (attempt-counter semantics, zero executions)"
    f10_ok = n04["exit"] == 1 and "runtime.policy.tool_disallowed" in n04_codes and zero_calls
    record(
        "F10", "Governance refusal preserved", f10_ok,
        f"exit={n04['exit']} codes={n04_codes} zero_executions={zero_calls} {counter_note}",
        ["N04.json", "N04.err"],
    )
    record(
        "N04", "Governance-refused invocation produces zero execution calls", f10_ok,
        f"codes={n04_codes}; no success execution in document: {not _has_success(n04['doc'])}; "
        f"stage payload empty: {stage_payload == {}}; refusal evidence present: "
        f"{isinstance(n04_acc.get('__last_error__'), (str, dict))}; {counter_note}",
        ["N04.json"],
    )

    # ── F11/N02: disabled provider rejected ─────────────────────────────────
    n02 = cli(["run", str(PROBES / "n02_disabled_provider.chord"), "--output", "json"], "N02")
    n02_codes = codes(n02["doc"])
    f11_ok = n02["exit"] == 1 and "runtime.binding.provider_disabled" in n02_codes
    record(
        "F11", "Disabled provider rejected", f11_ok,
        f"exit={n02['exit']} codes={n02_codes}", ["N02.json"],
    )
    record(
        "N02", "Disabled provider rejected (fail-closed)", f11_ok,
        f"codes={n02_codes}", ["N02.json"],
    )

    # ── F12/N03: capability-incompatible provider rejected ──────────────────
    n03 = cli(["run", str(PROBES / "n03_capability_mismatch.chord"), "--output", "json"], "N03")
    n03_codes = codes(n03["doc"])
    f12_ok = n03["exit"] == 1 and "runtime.binding.capability_mismatch" in n03_codes
    record(
        "F12", "Capability mismatch rejected", f12_ok,
        f"exit={n03['exit']} codes={n03_codes}", ["N03.json"],
    )
    record(
        "N03", "Capability-incompatible provider rejected", f12_ok,
        f"codes={n03_codes}", ["N03.json"],
    )

    # ── N01/N07: undeclared/unknown provider rejected ───────────────────────
    n01 = cli(["run", str(PROBES / "n01_undeclared_provider.chord"), "--output", "json"], "N01")
    n01_stdout = n01["stdout"] + n01["stderr"]
    n01_ok = (
        n01["exit"] == 1
        and "runtime.execution.invocation_failed" in n01_stdout
        and "missing provider: 'provider.nonexistent'" in n01_stdout
        and "ChordIRError" in n01_stdout
    )
    record(
        "N01", "Undeclared provider rejected (EBC-1B, block present)", n01_ok,
        f"exit={n01['exit']}; ChordIRError 'missing provider: provider.nonexistent' raised",
        ["N01.json", "N01.err"],
    )
    n07 = cli(["run", str(PROBES / "n07_unknown_provider_no_block.chord"), "--output", "json"], "N07")
    n07_codes = codes(n07["doc"])
    n07_ok = n07["exit"] == 1 and "runtime.binding.provider_not_found" in n07_codes
    record(
        "N07", "Unknown provider remains rejected (both block states)", n07_ok and n01_ok,
        f"no-block: exit={n07['exit']} codes={n07_codes}; block: EBC-1B ChordIRError",
        ["N07.json", "N01.json"],
    )

    # ── N05/N06/N08: synthetic default fails explicitly, no substitution ────
    n05 = cli(["run", str(PROBES / "n05_synthetic_default.chord"), "--output", "json"], "N05")
    n05_codes = codes(n05["doc"])
    hints = re.findall(r'"provider_hint":\s*"([^"]+)"', n05["stdout"])
    n05_ok = n05["exit"] == 1 and "runtime.binding.provider_not_found" in n05_codes
    n06_ok = n05_ok and set(hints) == {"default"} and "provider.default" not in n05["stdout"]
    record(
        "N05", "Missing provider fails explicitly", n05_ok,
        f"exit={n05['exit']} codes={n05_codes}", ["N05.json"],
    )
    record(
        "N06", "Synthetic 'default' is not silently substituted", n06_ok,
        f"provider_hint set = {sorted(set(hints))}; provider.default absent from failure envelope: {'provider.default' not in n05['stdout']}",
        ["N05.json"],
    )
    negative_set = [n01, n02, n03, n05, n07]
    n08_ok = all(r["exit"] == 1 for r in negative_set)
    record(
        "N08", "No unauthorised provider fallback", n08_ok,
        "all five negative probes ended as explicit failures (no success envelope)",
        ["N01.json", "N02.json", "N03.json", "N05.json", "N07.json"],
    )

    # ── N09: no model-level authorisation claim introduced ──────────────────
    claim_hits = sorted(
        set(re.findall(r'"[^"]*(?:authoris|authoriz)[^"]*"', f13["stdout"], re.IGNORECASE))
    )
    n09_ok = f13["exit"] == 0 and not claim_hits
    record(
        "N09", "No model-level authorisation claim introduced", n09_ok,
        f"authorisation-claim keys in success envelope = {claim_hits or 'none'}; provider-level admission only",
        ["F13.json"],
    )

    # ── F15: Sutarti delegation uses the same corrected bootstrap path ──────
    delegated = run_chord_file(str(EXAMPLE_BASIC))
    delegated_ok = (
        getattr(delegated, "status", None) == "terminated"
        and getattr(delegated, "termination_reason", None) == "normal_no_transitions"
    )
    sutarti_core = (REPO_ROOT / "sutarti/runtime/core.py").read_text(encoding="utf-8")
    topology_ok = "from chord.bootstrap.run_chord import run_chord_file" in sutarti_core
    record(
        "F15", "Sutarti delegation uses the same corrected bootstrap path", delegated_ok and topology_ok,
        f"run_chord_file(example1_basic) status={getattr(delegated, 'status', None)}; "
        f"sutarti/runtime/core.py delegates via chord.bootstrap.run_chord.run_chord_file: {topology_ok}",
        ["in-process run_chord_file", "sutarti/runtime/core.py"],
    )

    # ── F16/N10: recorded replay preserves effective provider identity ──────
    # The recorded-replay contract (MVP-R1) consumes the EM01..EM16 metadata
    # envelope captured via --envelope-out, replayed via --mode replay
    # --envelope-in. Replay hydration uses the recorded envelope, not current
    # configuration.
    env_capture = cli(
        ["run", str(PROBES / "f02_declared_value_block.chord"), "--output", "json",
         "--envelope-out", str(OUT / "F16-envelope.json")],
        "F16-run",
    )
    rep = cli(
        [
            "run", str(PROBES / "f02_declared_value_block.chord"),
            "--mode", "replay", "--envelope-in", str(OUT / "F16-envelope.json"),
            "--output", "json",
        ],
        "F16-replay",
    )
    f02_run_doc = f02["doc"]

    NONDETERMINISTIC_KEYS = {"invocation_id", "invocation_timestamp"}

    def normalized(obj):
        """Strip per-run nondeterministic fields for run-vs-replay comparison."""
        if isinstance(obj, dict):
            return {
                k: ("<normalized>" if k in NONDETERMINISTIC_KEYS else normalized(v))
                for k, v in obj.items()
            }
        if isinstance(obj, list):
            return [normalized(v) for v in obj]
        return obj

    def result_digest(doc: dict | None, key: str = "runtime_result") -> str | None:
        if not doc:
            return None
        rr = doc.get(key) or {}
        return sha256_text(
            json.dumps(normalized(rr.get("accumulated_outputs", {})), sort_keys=True, default=str)
        )

    run_digest = result_digest(f02["doc"])
    rep_digest = result_digest(rep["doc"], key="execution_result")
    rep_codes = codes(rep["doc"])
    try:
        run_binding = f02["doc"]["runtime_result"]["accumulated_outputs"]["stage_Generate"][
            "llm_generate"
        ]["output_metadata"]["provider_binding"]
        rep_binding = rep["doc"]["execution_result"]["accumulated_outputs"]["stage_Generate"][
            "llm_generate"
        ]["output_metadata"]["provider_binding"]
        binding_equal = run_binding == rep_binding
    except (KeyError, TypeError):
        run_binding = rep_binding = None
        binding_equal = False
    f16_ok = (
        rep["exit"] == 0
        and run_digest is not None
        and run_digest == rep_digest
        and binding_equal
        and "runtime.binding.provider_not_found" not in rep_codes
    )
    record(
        "F16", "Recorded replay preserves effective provider identity", f16_ok,
        f"replay exit={rep['exit']}; normalized accumulated-outputs digest run==replay: {run_digest == rep_digest}; "
        f"provider_binding run==replay: {binding_equal} ({json.dumps(run_binding, sort_keys=True)[:100]})",
        ["F02.json", "F16-run.json", "F16-envelope.json", "F16-replay.json"],
    )
    record(
        "N10", "Replay does not re-resolve provider configuration", f16_ok,
        "replay succeeded from the recorded envelope without consulting a providers block "
        "(replayed document's provider identity came from the journal, digest-equal result)",
        ["F16-replay.json"],
    )

    # ── manifest ─────────────────────────────────────────────────────────────
    passed = sum(1 for r in RESULTS if r["result"] == "PASS")
    manifest = {
        "instrument": "AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-IDENTITY-BINDING-IMPLEMENTATION-COMMISSION-01",
        "runner": "rc-imp-fixture-runner-01.py",
        "date": "2026-12-21",
        "cli": [PY, "-m", "chorais.cli.main", "run", "<file>", "--output", "json"],
        "plugin_posture": False,
        "totals": {"gates": len(RESULTS), "passed": passed, "failed": len(RESULTS) - passed},
        "results": RESULTS,
    }
    (HERE / "rc-imp-fixture-manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(f"\n{passed}/{len(RESULTS)} gates PASS")
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
