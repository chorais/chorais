#!/usr/bin/env python3
"""U1 verification harness (Batch M, gate G1).

Baseline (U1 ruling): observe real lexer/parser behaviour of the `latest`
implicit literal BEFORE any row-2 mutation. Re-run post-regen to confirm
ratified narrowing. Fixture shapes derived from real fixtures.
"""
import json
import sys

from chord.errors import ChordParseError
from chord.parser.ast import parse_chord_text

PERSONA = "persona > {name}@1.0 {{\n    config {{\n{body}\n    }}\n}}\n"
CHORUS = "assembly Main@1.0 {{}}\nchorus > S@1.0 {{\n  assemblies {{\n    main Main@{ver}\n  }}\n}}\n"

CASES = [
    ("identity_str", PERSONA.format(name="A", body='        identity: "foo"')),
    ("identity_num", PERSONA.format(name="A", body="        identity: 123")),
    ("identity_list", PERSONA.format(name="A", body="        identity: [1]")),
    ("identity_map_nocolon", PERSONA.format(name="A", body='        identity { role "analyst" }')),
    ("identity_map_colon", PERSONA.format(name="A", body='        identity: { role "analyst" }')),
    ("num_int", PERSONA.format(name="A", body="        governance { max_stages 50 }")),
    ("num_neg", PERSONA.format(name="A", body="        governance { max_stages -5 }")),
    ("num_plus", PERSONA.format(name="A", body="        governance { max_stages +5 }")),
    ("num_float", PERSONA.format(name="A", body="        governance { max_stages 5.0 }")),
    ("num_exp", PERSONA.format(name="A", body="        governance { max_stages 5e3 }")),
    ("num_float_exp", PERSONA.format(name="A", body="        governance { max_stages 5.0e3 }")),
    ("providers_str", 'scena > P@1.0 {\n  providers {\n    llm: "openai"\n  }\n}\n'),
    ("providers_list", 'scena > P@1.0 {\n  providers {\n    llm: ["a"]\n  }\n}\n'),
    ("providers_map", 'scena > P@1.0 {\n  providers {\n    llm: {\n      vendor: "openai"\n    }\n  }\n}\n'),
    ("kwarg_timeout", 'scena > K@1.0 {\n  stage Work {\n    tool call_api(timeout: 30)\n  }\n}\n'),
    ("kwarg_timeout_duration", 'scena > K@1.0 {\n  stage Work {\n    tool call_api(timeout: 30s)\n  }\n}\n'),
    ("timeout_clause", 'scena > T@1.0 {\n  stage W > parallel timeout 30s continue {\n    goto End\n  }\n  stage End {}\n}\n'),
    ("timeout_clause_ms", 'scena > T@1.0 {\n  stage W > parallel timeout 750ms freeze {\n    goto End\n  }\n  stage End {}\n}\n'),
    ("kwarg_default_timeout", 'scena > K@1.0 {\n  stage Work {\n    tool call_api(default_timeout: 30)\n  }\n}\n'),
    ("kwarg_plain", 'scena > K@1.0 {\n  stage Work {\n    tool call_api(url: "https://example.com")\n  }\n}\n'),
    ("heredoc_std", 'persona > H@1.0 {\n    config {\n        governance { note <<EOF\nhello\nEOF }\n    }\n}\n'),
    ("heredoc_1char", 'persona > H@1.0 {\n    config {\n        governance { note <<E\nhello\nE }\n    }\n}\n'),
    ("ident_underscore", 'persona > _foo@1.0 {\n    config {\n        _bar: "x"\n    }\n}\n'),
    ("version_latest", CHORUS.format(ver="latest")),
    ("version_single", CHORUS.format(ver="1")),
    ("version_chain", CHORUS.format(ver="1.2.3")),
    ("version_negative", CHORUS.format(ver="-1")),
    ("version_exponent", CHORUS.format(ver="1e3")),
    ("version_float_exp", CHORUS.format(ver="1.5e2")),
    ("latest_as_name", 'persona > latest@1.0 {\n    config {\n        note: "x"\n    }\n}\n'),
    ("latest_as_key", 'persona > L@1.0 {\n    config {\n        latest: "x"\n    }\n}\n'),
    ("inputs_colon", "assembly I@1.0 {\n    inputs: { x 1 }\n}\n"),
    ("inputs_nocolon", "assembly I@1.0 {\n    inputs { x 1 }\n}\n"),
    ("outputs_colon", "assembly I@1.0 {\n    outputs: { y 2 }\n}\n"),
    ("outputs_nocolon", "assembly I@1.0 {\n    outputs { y 2 }\n}\n"),
    ("override_colon", "assembly O@1.0 {\n    overrides {\n        T@1.0: { a 1 }\n    }\n}\nassembly T@1.0 {}\n"),
    ("override_nocolon", "assembly O@1.0 {\n    overrides {\n        T@1.0 { a 1 }\n    }\n}\nassembly T@1.0 {}\n"),
    ("node_models_colon", 'assembly N@1.0 {\n    graph {\n        node n1 using T@1.0 {\n            models: { m "gpt" }\n        }\n    }\n}\nassembly T@1.0 {}\n'),
    ("node_models_nocolon", 'assembly N@1.0 {\n    graph {\n        node n1 using T@1.0 {\n            models { m "gpt" }\n        }\n    }\n}\nassembly T@1.0 {}\n'),
    ("edge_version", "assembly E@1.0 {\n    graph {\n        a -> B@1.0\n    }\n}\nassembly B@1.0 {}\n"),
    ("edge_noversion", "assembly E@1.0 {\n    graph {\n        a -> b\n    }\n}\n"),
]


def dump_nodes_with_key(ast, key):
    out = []

    def walk(node):
        if isinstance(node, dict):
            if key in node:
                out.append(json.dumps(node, sort_keys=True, default=str)[:300])
            for v in node.values():
                walk(v)
        elif isinstance(node, (list, tuple)):
            for item in node:
                walk(item)

    walk(ast)
    return out


def main():
    cases = dict(CASES)
    width = max(len(name) for name, _ in CASES)
    print("case".ljust(width) + "  result  note")
    for name, text in CASES:
        try:
            parse_chord_text(text)
            print(f"{name.ljust(width)}  OK")
        except ChordParseError as exc:
            note = str(exc).splitlines()[0][:110]
            print(f"{name.ljust(width)}  FAIL    {note}")
        except Exception as exc:  # noqa: BLE001
            print(f"{name.ljust(width)}  ERROR   {type(exc).__name__}: {str(exc)[:110]}")

    print("\n--- version AST shapes ---")
    for name in ("version_latest", "version_chain"):
        try:
            ast = parse_chord_text(cases[name])
        except Exception as exc:  # noqa: BLE001
            print(f"{name}: PARSE ERROR {exc}")
            continue
        hits = dump_nodes_with_key(ast, "version")
        print(f"{name}:")
        for hit in hits[:6]:
            print(f"    {hit}")


if __name__ == "__main__":
    main()