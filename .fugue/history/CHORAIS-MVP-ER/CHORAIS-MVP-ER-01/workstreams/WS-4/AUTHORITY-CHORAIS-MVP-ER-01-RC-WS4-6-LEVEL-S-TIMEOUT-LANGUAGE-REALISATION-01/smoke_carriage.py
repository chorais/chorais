"""RC-WS4-6 carriage smoke test (not an acceptance test; evidence aid).

Chain: Chord source -> parse -> AST -> StageIR -> EffectiveIR -> raising -> re-parse.
"""

from dataclasses import dataclass

from chord.parser import parse_chord_text
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_scena_to_chord
from chord.ir.effective_builder import EffectiveIRBuilder


@dataclass
class _ScenaRegistry:
    choruses: dict
    registry_entries: dict | None = None

    def get_chorus(self, key):
        return self.choruses.get(key)

    def merged_registry_entries(self):
        return dict(self.registry_entries or {})

BASE = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > EchoChorus@1.0.0 {
  assemblies {
    main Main@1.0
  }
}

scena > Smoke@1.0.0 {
  run { chorus: EchoChorus@1.0.0 }

  stage A {
    tool Echo(text: "a")
  }

  stage B {
    tool Echo(text: "b")
  }

  stage W1 > wait A, B timeout 500ms continue {
  }

  stage W2 > wait A timeout 1s partial {
  }

  stage W3 > wait A timeout 1s freeze {
  }

  stage AGG > aggregate timeout 2m continue {
  }

  stage SEQ {
    tool Echo(text: "seq")
  }
}
"""

failures = []


def check(label, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {label} {detail}")
    if not cond:
        failures.append(label)


ast = parse_chord_text(BASE)
scena = next(d for d in ast["declarations"] if d.get("type") == "scena")
stages = next(b["stages"] for b in scena["body"] if "stages" in b)
by_name = {s["name"]: s for s in stages}

# --- AST carriage (LST-11) ---
w1 = by_name["W1"]["qualifier"]
check("AST W1 wait qualifier", w1["type"] == "wait" and w1["stages"] == ["A", "B"], str(w1))
check("AST W1 timeout_ms == 500", w1.get("timeout_ms") == 500, repr(w1.get("timeout_ms")))
check("AST W1 timeout_mode == continue", w1.get("timeout_mode") == "continue", repr(w1.get("timeout_mode")))
w2 = by_name["W2"]["qualifier"]
check("AST W2 timeout_ms == 1000, partial", w2.get("timeout_ms") == 1000 and w2.get("timeout_mode") == "partial")
w3 = by_name["W3"]["qualifier"]
check("AST W3 timeout_ms == 1000, freeze", w3.get("timeout_ms") == 1000 and w3.get("timeout_mode") == "freeze")
agg = by_name["AGG"]["qualifier"]
check("AST AGG timeout_ms == 120000, continue", agg.get("timeout_ms") == 120000 and agg.get("timeout_mode") == "continue")
seq = by_name["SEQ"]
check("AST SEQ has no qualifier", "qualifier" not in seq or seq.get("qualifier") is None)
check("AST W1 raises no spurious qualifier fields", set(w1) == {"type", "stages", "timeout_ms", "timeout_mode"}, str(sorted(w1)))

# --- StageIR carriage (LST-12) ---
ir = IRBuilder().build_scena_ir(scena)
ir_stages = {s.name: s for s in ir.stages.values()}
check("IR W1 timeout_ms == 500", ir_stages["W1"].timeout_ms == 500, repr(ir_stages["W1"].timeout_ms))
check("IR W1 timeout_mode == continue", ir_stages["W1"].timeout_mode == "continue", repr(ir_stages["W1"].timeout_mode))
check("IR W2 timeout_ms == 1000/partial", ir_stages["W2"].timeout_ms == 1000 and ir_stages["W2"].timeout_mode == "partial")
check("IR W3 timeout_ms == 1000/freeze", ir_stages["W3"].timeout_ms == 1000 and ir_stages["W3"].timeout_mode == "freeze")
check("IR AGG timeout_ms == 120000/continue", ir_stages["AGG"].timeout_ms == 120000 and ir_stages["AGG"].timeout_mode == "continue")
check("IR SEQ timeout is None", ir_stages["SEQ"].timeout_ms is None and ir_stages["SEQ"].timeout_mode is None)
check("IR W1 wait_for preserved", ir_stages["W1"].wait_for == ["A", "B"], str(ir_stages["W1"].wait_for))
check("IR AGG aggregate_mode preserved", ir_stages["AGG"].aggregate_mode is True)
check("IR A parallel_mode untouched", ir_stages["A"].parallel_mode is False)

# --- EffectiveIR carriage (LST-13) ---
file_ir = IRBuilder().build_file_ir(ast)
scena_ir = next(iter(file_ir.scenas.values()))
eff = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
    scena_ir, _ScenaRegistry(choruses=file_ir.choruses)
)
eff_stages = {s.name: s for s in eff.stages.values()}
check("EffIR W1 timeout carried", eff_stages["W1"].timeout_ms == 500 and eff_stages["W1"].timeout_mode == "continue")
check("EffIR AGG timeout carried", eff_stages["AGG"].timeout_ms == 120000 and eff_stages["AGG"].timeout_mode == "continue")
check("EffIR SEQ timeout None", eff_stages["SEQ"].timeout_ms is None)

# --- Raising round-trip (LST-14/15) ---
raised = raise_scena_to_chord(ir)
print("--- raised source ---")
print(raised)
print("---------------------")
check("Raised W1 contains timeout", "stage W1 > wait A, B timeout 500ms continue" in raised)
check("Raised W2 contains timeout", "stage W2 > wait A timeout 1s partial" in raised)
check("Raised AGG contains timeout", "stage AGG > aggregate timeout 2m continue" in raised)

re_ast = parse_chord_text(raised)
re_scena = next(d for d in re_ast["declarations"] if d.get("type") == "scena")
re_stages = next(b["stages"] for b in re_scena["body"] if "stages" in b)
re_by_name = {s["name"]: s for s in re_stages}
check("Re-parse W1 qualifier equivalent", re_by_name["W1"]["qualifier"] == w1, str(re_by_name["W1"]["qualifier"]))
check("Re-parse AGG qualifier equivalent", re_by_name["AGG"]["qualifier"] == agg, str(re_by_name["AGG"]["qualifier"]))

re_ir = IRBuilder().build_scena_ir(re_scena)
re_ir_stages = {s.name: s for s in re_ir.stages.values()}
check("Re-IR W1 timeout equivalent", re_ir_stages["W1"].timeout_ms == 500 and re_ir_stages["W1"].timeout_mode == "continue")

# --- Negative forms (LST-27/28 pre-gate: parse-level) ---
for label, src in [
    ("LST-27 invalid duration", "> wait A timeout abc continue"),
    ("LST-28 invalid mode token handled by grammar/AST", "> wait A timeout 1s yolo"),
]:
    try:
        parse_chord_text(f"scena > Neg@1.0.0 {{\n  run {{ chorus: EchoChorus@1.0.0 }}\n  stage A {{ tool Echo(text: \"a\") }}\n  stage N {src} {{}}\n}}")
        print(f"[INFO] {label}: parsed (mode token is IDENTIFIER-backed; see D3/D6 analysis)")
    except Exception as exc:
        print(f"[INFO] {label}: rejected -> {type(exc).__name__}: {str(exc)[:120]}")

print()
if failures:
    print(f"SMOKE RESULT: {len(failures)} FAILURE(S): {failures}")
    raise SystemExit(1)
print("SMOKE RESULT: ALL CARRIAGE CHECKS PASS")
