"""One-off diagnostic: replicate golden_runtime test for 'simple' + 'host_style'."""
import json
from pathlib import Path

from chord.bootstrap.run_chord import run_chord_source
from chorais.runtime.runtime_classes import to_canonical_dict


def _stable(value):
    return json.dumps(value, sort_keys=True, indent=2)


def first_diffs(a, b, path="$", out=None, limit=40):
    if out is None:
        out = []
    if len(out) >= limit:
        return out
    if type(a) is not type(b):
        out.append(f"{path}: TYPE {type(a).__name__} != {type(b).__name__}")
        return out
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(f"{path}.{k}: MISSING in actual (expected={repr(b[k])[:120]})")
            elif k not in b:
                out.append(f"{path}.{k}: EXTRA in actual (actual={repr(a[k])[:120]})")
            else:
                first_diffs(a[k], b[k], f"{path}.{k}", out, limit)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append(f"{path}: LEN {len(a)} != {len(b)}")
        for i, (x, y) in enumerate(zip(a, b)):
            first_diffs(x, y, f"{path}[{i}]", out, limit)
    elif a != b:
        out.append(f"{path}: {repr(a)[:160]} != {repr(b)[:160]}")
    return out


for fixture in ("simple", "host_style"):
    print("=" * 30, fixture)
    src_path = Path(f"tests/golden/{fixture}/input.chord")
    source = src_path.read_text(encoding="utf-8")
    result = to_canonical_dict(run_chord_source(source, filename=str(src_path)))
    print("status:", result.get("status"))
    print("canonical_errors:", json.dumps(result.get("canonical_errors"))[:600])
    print("has __last_error__ key:", "__last_error__" in result)
    if result.get("__last_error__"):
        print("last_error code:", result["__last_error__"].get("code"))
        print("last_error message:", str(result["__last_error__"].get("message"))[:400])
    expected = json.loads(Path(f"tests/golden/{fixture}/runtime_result.json").read_text())
    diffs = first_diffs(result, expected)
    print(f"first diffs ({len(diffs)} shown):")
    for d in diffs[:25]:
        print("  ", d)