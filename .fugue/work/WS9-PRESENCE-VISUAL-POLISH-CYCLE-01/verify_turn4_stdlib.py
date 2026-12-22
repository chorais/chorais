"""Turn 4 verification: ws6d_cluster_cce_live_stdlib.chord (v2)

Mirrors the runtime CLI load pipeline (chorais/cli/runtime_cli.py
_load_effective_ir_parts): parse -> file IR -> scena EffectiveIR, then asserts:
  1. parse + effective build succeed (lowering-time carriage contract holds)
  2. member personas carry full std-lib cognition (verbatim-mirrored content)
  3. customised configs carry the CCE rubric io_schema with descriptions
  4. the __authored_persona__ carriage attaches to member rows with
     name+version+cognition+config (the dispatch boundary requirement)
  5. cluster decision config collates (cce_only / highest_rank_to_typed_decision)
  6. _ws5a_prepare_io_schema preserves rubric descriptions into plan rules
  7. _io_schema_to_native_format keeps the wire format shape-only
"""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))

from chord.ir.builder import IRBuilder  # noqa: E402
from chord.ir.effective_builder import (  # noqa: E402
    AUTHORED_PERSONA_ARGUMENT_KEY,
    EffectiveIRBuilder,
)
from chord.parser.ast import parse_chord_text  # noqa: E402
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from chorais.runtime.stage_executor import DefaultStageExecutor  # noqa: E402

FIXTURE = REPO / "tests/fixtures/cluster/ws6d_cluster_cce_live_stdlib.chord"

failures: list[str] = []


def check(label: str, cond: bool, detail: str = "") -> None:
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {label}" + (f" — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def unwrap(o):
    """Recursively convert IR nodes (MapIR/ListIR/StringIR/NumberIR/...) to plain data."""
    import dataclasses

    if isinstance(o, dict):
        return {k: unwrap(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [unwrap(v) for v in o]
    if isinstance(o, (str, bytes, bool, int, float)) or o is None:
        return o
    if isinstance(o, type) or not hasattr(o, "__class__"):
        return repr(o)
    if callable(o):
        return repr(o)
    for attr in ("entries", "items", "value"):
        if hasattr(o, attr):
            return unwrap(getattr(o, attr))
    if dataclasses.is_dataclass(o) and not isinstance(o, type):
        return {
            f.name: unwrap(getattr(o, f.name))
            for f in dataclasses.fields(o)
            if hasattr(o, f.name)
        }
    slots = getattr(o, "__slots__", None)
    if slots:
        d = {}
        for s in slots:
            if isinstance(s, str) and not s.startswith("__"):
                try:
                    d[s] = unwrap(getattr(o, s))
                except AttributeError:
                    pass
        if d:
            return d
    if hasattr(o, "__dict__"):
        return {k: unwrap(v) for k, v in vars(o).items()}
    return str(o)


source = FIXTURE.read_text(encoding="utf-8")
ast = parse_chord_text(source, filename=str(FIXTURE))
file_ir = IRBuilder().build_file_ir(ast)
scena_ir = next(iter(file_ir.scenas.values()))

chorus_keys = list(file_ir.choruses.keys())


class _Reg:
    def __init__(self, keys):
        self.choruses = {k: {} for k in keys}

    def get_chorus(self, key):
        return self.choruses.get(key)

    def merged_registry_entries(self):
        return {}


scena_effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, _Reg(chorus_keys))
print("parse + effective IR build: OK")

# --- 2. file-IR personas carry full std-lib cognition -----------------------
personas = {
    k: {"cognition": unwrap(getattr(v, "cognition", None)), "config": unwrap(getattr(v, "config", None))}
    for k, v in file_ir.personas.items()
}
check("member personas present", set(personas) == {"Analyst@1.0", "DevilsAdvocate@1.0"}, str(set(personas)))


def dig(node, *path):
    cur = node
    for part in path:
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur


for key in ("Analyst@1.0", "DevilsAdvocate@1.0"):
    cog = personas[key].get("cognition", {})
    if key == "Analyst@1.0":
        expects = {
            "weights.base.logical_structure": (dig(cog, "weights", "base", "logical_structure"), 1.0),
            "quantitative_capabilities.can_score": (dig(cog, "quantitative_capabilities", "can_score"), True),
            "consensus_behaviour.vote_type": (dig(cog, "consensus_behaviour", "vote_type"), "weighted"),
            "consensus_behaviour.thresholds": (dig(cog, "consensus_behaviour", "threshold_rules", "veto_threshold"), 0.9),
            "temperament.neutrality": (dig(cog, "temperament", "neutrality"), "high"),
            "behaviour_modes.strict_analysis.output_requirements.include_dissent": (
                dig(cog, "behaviour_modes", "strict_analysis", "output_requirements", "include_dissent"), True),
            "authority_model.default": (dig(cog, "authority_model", "default"), "threshold"),
            "epistemic_operations.allowed_operations": (dig(cog, "epistemic_operations", "allowed_operations"), ["filter", "aggregate", "score_arguments", "normalise", "detect_contradictions"]),
        }
    else:
        expects = {
            "quantitative_capabilities.can_score": (dig(cog, "quantitative_capabilities", "can_score"), False),
            "consensus_behaviour.vote_type": (dig(cog, "consensus_behaviour", "vote_type"), "none"),
            "authority_model.default": (dig(cog, "authority_model", "default"), "pass_through"),
            "temperament.assertiveness": (dig(cog, "temperament", "assertiveness"), "high"),
            "weights.base.assumption_flipping": (dig(cog, "weights", "base", "assumption_flipping"), 1.0),
        }
    for label, (got, want) in expects.items():
        check(f"{key} cognition {label}", got == want, f"got {got!r}, want {want!r}")

check(
    "Analyst cognition description verbatim",
    dig(personas["Analyst@1.0"], "cognition", "description")
    == "A structured, deductive reasoner focused on clarity, decomposition, and logical coherence.",
    repr(dig(personas["Analyst@1.0"], "cognition", "description")),
)
check(
    "DevilsAdvocate cognition description verbatim",
    dig(personas["DevilsAdvocate@1.0"], "cognition", "description")
    == "An adversarial reasoning agent that challenges assumptions, flips premises, and generates counter-arguments to stress-test the cluster's reasoning.",
    repr(dig(personas["DevilsAdvocate@1.0"], "cognition", "description")),
)

# --- 3. customised config io_schema rubric ----------------------------------
RUBRICS = {
    "Analyst@1.0": {
        "verdict": "As the structured analyst: commit to exactly one of 'democracy', 'technocracy', or 'undecided'. Use 'undecided' only if the structural evidence genuinely does not favour either system.",
        "score": "Strength of your preference 0.0-1.0, scored from the decomposition below. Score above 0.5 or below 0.5 only with stated structural grounds; never return 0.5 without explicit justification for the ambivalence.",
        "grounds": "One concise paragraph: your structured assessment - decompose the question, weigh the strengths and weaknesses of each system, and state the reasoning behind your verdict and score.",
    },
    "DevilsAdvocate@1.0": {
        "verdict": "As the devil's advocate: after stress-testing both positions, commit to exactly one of 'democracy', 'technocracy', or 'undecided' - whichever survives your counter-arguments.",
        "score": "Strength of preference 0.0-1.0 AFTER your adversarial pass - score the position that best survives your attacks. Never return 0.5 without explicit justification for the residual ambivalence.",
        "grounds": "One concise paragraph: the strongest counter-arguments you found against EACH position, which position survives them, and why - written as a challenge, not an endorsement.",
    },
}
for key in ("Analyst@1.0", "DevilsAdvocate@1.0"):
    cfg = personas[key].get("config", {})
    fields = dig(cfg, "io_schema", "outputs", "fields") or {}
    verdict = fields.get("verdict", {})
    score = fields.get("score", {})
    grounds = fields.get("grounds", {})
    check(f"{key} config verdict rubric", verdict.get("description") == RUBRICS[key]["verdict"], repr(verdict.get("description")))
    check(f"{key} config score rubric", score.get("description") == RUBRICS[key]["score"], repr(score.get("description")))
    check(f"{key} config grounds field with rubric", grounds.get("description") == RUBRICS[key]["grounds"] and grounds.get("type") == "string", repr(grounds))
    check(f"{key} rubrics persona-distinct", RUBRICS[key]["verdict"].startswith("As the "), repr(verdict.get("description")))
    check(f"{key} config verdict type string", verdict.get("type") == "string")
    check(f"{key} config score type number", score.get("type") == "number")
    check(f"{key} config io_schema has no inputs block", "inputs" not in (cfg.get("io_schema") or {}))
    mr = cfg.get("metadata_requirements", {})
    check(f"{key} config metadata_requirements verbatim (include_confidence)", mr.get("include_confidence") == (key == "Analyst@1.0"))

# --- 4. carriage attaches with cognition+config ------------------------------
eff_tree = unwrap(scena_effective)
found: list[dict] = []


def find_carriage(node):
    if isinstance(node, dict):
        if AUTHORED_PERSONA_ARGUMENT_KEY in node and isinstance(node[AUTHORED_PERSONA_ARGUMENT_KEY], dict):
            found.append(node[AUTHORED_PERSONA_ARGUMENT_KEY])
        for v in node.values():
            find_carriage(v)
    elif isinstance(node, list):
        for v in node:
            find_carriage(v)


find_carriage(eff_tree)
carriage_names = sorted(c.get("name") for c in found)
check("two member carriages attached", len(found) == 2, f"found {len(found)}: {carriage_names}")
names = {c.get("name") for c in found}
check("carriage names match authored personas", names == {"Analyst", "DevilsAdvocate"}, str(names))
for c in found:
    label = c.get("name", "?")
    check(f"{label} carriage has version", bool(c.get("version")), repr(c.get("version")))
    cog = unwrap(c.get("cognition")) or {}
    cfg = unwrap(c.get("config")) or {}
    if label == "Analyst":
        check("Analyst carriage cognition carries weights", dig(cog, "weights", "base", "logical_structure") == 1.0)
        check("Analyst carriage cognition carries can_score", dig(cog, "quantitative_capabilities", "can_score") is True)
    else:
        check("DevilsAdvocate carriage cognition carries adversarial priorities", "assumption_flipping" in (cog.get("cognitive_priorities") or []))
        check("DevilsAdvocate carriage cognition carries can_score false", dig(cog, "quantitative_capabilities", "can_score") is False)
    fields = dig(cfg, "io_schema", "outputs", "fields") or {}
    check(
        f"{label} carriage config carries rubric io_schema",
        (fields.get("verdict") or {}).get("description", "").startswith("As the ")
        and "grounds" in fields
        and (fields.get("grounds") or {}).get("type") == "string",
        repr(fields),
    )

# --- 5. cluster decision config collates ------------------------------------
clusters = {k: unwrap(v) for k, v in getattr(file_ir, "clusters", {}).items()}
check("cluster present in file IR", "CCEStdlibCluster@1.0.0" in clusters, str(set(clusters)))
cluster_cfg = unwrap(clusters.get("CCEStdlibCluster@1.0.0", {}).get("config", {}))
cd = dig(cluster_cfg, "consensus_behaviour", "collective_decision") or {}
check("cluster mode cce_only", cd.get("mode") == "cce_only", repr(cd.get("mode")))
check("cluster ranking policy", dig(cd, "cce", "ranking_policy") == "highest_rank_to_typed_decision")
check("cluster projection field verdict", dig(cd, "decision_projection", "field") == "verdict")
check("cluster projection typed_exact", dig(cd, "decision_projection", "comparison") == "typed_exact")
check("cluster conflict fail_explicit", dig(cd, "conflict_resolution", "strategy") == "fail_explicit")
cluster_effective = unwrap(
    EffectiveIRBuilder(file_ir).build_effective_cluster(file_ir.clusters["CCEStdlibCluster@1.0.0"])
)
check(
    "cluster EFFECTIVE IR collates cce_only",
    json.dumps(cluster_effective, default=str).count("cce_only") >= 1,
)

# --- 6. _ws5a_prepare_io_schema preserves descriptions ----------------------
authored_config = {
    "io_schema": {
        "outputs": {
            "fields": {
                "verdict": {
                    "type": "string",
                    "description": "As the structured analyst: commit to exactly one of 'democracy', 'technocracy', or 'undecided'.",
                },
                "score": {
                    "type": "number",
                    "description": "Strength of your preference 0.0-1.0, scored from the decomposition below.",
                },
                "grounds": {
                    "type": "string",
                    "description": "One concise paragraph: your structured assessment.",
                },
            }
        }
    }
}
executor = DefaultStageExecutor.__new__(DefaultStageExecutor)
plan = executor._ws5a_prepare_io_schema(authored_config, "stage_Deliberate")
check("prepare_io_schema returns plan", isinstance(plan, dict), repr(type(plan)))
plan_raw = json.dumps(plan, default=str)
check(
    "plan preserves rubric descriptions verbatim",
    "As the structured analyst: commit to exactly one of" in plan_raw
    and "Strength of your preference 0.0-1.0" in plan_raw
    and "One concise paragraph: your structured assessment" in plan_raw,
    plan_raw[:400],
)

# --- 7. native wire format stays shape-only ----------------------------------
native, notes = PersonaExecutor._io_schema_to_native_format(authored_config["io_schema"])
native_raw = json.dumps(native, default=str)
check("native format excludes descriptions", "Commit to exactly one of" not in native_raw, native_raw[:400])
check("native format keeps verdict/score fields", "verdict" in native_raw and "score" in native_raw)
print(f"native-format declarative notes: {notes!r}")

print()
if failures:
    print(f"VERIFICATION FAILED: {len(failures)} check(s):")
    for f in failures:
        print(f"  - {f}")
    sys.exit(1)
print("ALL CHECKS PASSED")
