#!/usr/bin/env python3
"""Generate deterministic AST model artifacts from spec/chord.ebnf.

Outputs:
- chord/parser/generated/ast_model_v2.json
- chord/parser/generated/ast_model_v2.py

The generated model is authoritative for C.B regeneration and captures one AST
node schema per grammar production, preserving optional and repeated structure.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "chord.ebnf"
OUT_DIR = ROOT / "chord" / "parser" / "generated"
OUT_JSON = OUT_DIR / "ast_model_v2.json"
OUT_PY = OUT_DIR / "ast_model_v2.py"


@dataclass(frozen=True, slots=True)
class Tok:
    kind: str
    value: str


def _strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r"#[^\n]*", "", text)
    return text


def _collect_productions(spec_text: str) -> list[tuple[str, str]]:
    cleaned = _strip_comments(spec_text)
    lines = cleaned.splitlines()

    productions: list[tuple[str, str]] = []
    current_name: str | None = None
    rhs_parts: list[str] = []

    def flush() -> None:
        nonlocal current_name, rhs_parts
        if current_name is None:
            return
        rhs = " ".join(part.strip() for part in rhs_parts if part.strip())
        productions.append((current_name, rhs.strip()))
        current_name = None
        rhs_parts = []

    for raw_line in lines:
        line = raw_line.rstrip()
        if not line.strip():
            continue

        m = re.match(r"^\s*([A-Za-z][A-Za-z0-9_]*)\s*::=\s*(.*)$", line)
        if m:
            flush()
            current_name = m.group(1)
            rest = m.group(2)
            if rest.endswith(";"):
                rhs_parts.append(rest[:-1])
                flush()
            else:
                rhs_parts.append(rest)
            continue

        if current_name is not None:
            segment = line
            if segment.endswith(";"):
                rhs_parts.append(segment[:-1])
                flush()
            else:
                rhs_parts.append(segment)

    flush()
    return productions


def _tokenize(rhs: str) -> list[Tok]:
    tokens: list[Tok] = []
    i = 0
    n = len(rhs)

    while i < n:
        ch = rhs[i]
        if ch.isspace():
            i += 1
            continue

        if ch in "()[]{}|":
            tokens.append(Tok(kind=ch, value=ch))
            i += 1
            continue

        if rhs.startswith("...", i):
            tokens.append(Tok(kind="ELLIPSIS", value="..."))
            i += 3
            continue

        if ch == '"':
            j = i + 1
            escaped = False
            while j < n:
                c = rhs[j]
                if c == '"' and not escaped:
                    j += 1
                    break
                escaped = (c == "\\" and not escaped)
                if c != "\\":
                    escaped = False
                j += 1
            tokens.append(Tok(kind="LITERAL", value=rhs[i:j]))
            i = j
            continue

        m = re.match(r"[A-Za-z_][A-Za-z0-9_]*", rhs[i:])
        if m:
            word = m.group(0)
            tokens.append(Tok(kind="IDENT", value=word))
            i += len(word)
            continue

        # Keep punctuation-like lexemes deterministic as literals.
        tokens.append(Tok(kind="LITERAL", value=ch))
        i += 1

    return tokens


class ExprParser:
    def __init__(self, tokens: list[Tok]) -> None:
        self.tokens = tokens
        self.pos = 0

    def _peek(self) -> Tok | None:
        if self.pos >= len(self.tokens):
            return None
        return self.tokens[self.pos]

    def _take(self) -> Tok:
        tok = self._peek()
        if tok is None:
            raise ValueError("Unexpected EOF in expression")
        self.pos += 1
        return tok

    def _eat(self, kind: str) -> bool:
        tok = self._peek()
        if tok and tok.kind == kind:
            self.pos += 1
            return True
        return False

    def parse(self) -> dict[str, Any]:
        expr = self._parse_choice(stop_kinds=set())
        if self._peek() is not None:
            raise ValueError(f"Unexpected token trailing expression: {self._peek()}")
        return expr

    def _parse_choice(self, stop_kinds: set[str]) -> dict[str, Any]:
        options = [self._parse_sequence(stop_kinds | {"|"})]
        while self._eat("|"):
            options.append(self._parse_sequence(stop_kinds | {"|"}))

        if len(options) == 1:
            return options[0]
        return {"kind": "choice", "options": options}

    def _parse_sequence(self, stop_kinds: set[str]) -> dict[str, Any]:
        items: list[dict[str, Any]] = []
        while True:
            tok = self._peek()
            if tok is None or tok.kind in stop_kinds:
                break
            items.append(self._parse_atom())

        if not items:
            return {"kind": "empty"}
        if len(items) == 1:
            return items[0]
        return {"kind": "sequence", "items": items}

    def _parse_atom(self) -> dict[str, Any]:
        tok = self._take()

        if tok.kind == "IDENT":
            return {"kind": "ref", "name": tok.value}

        if tok.kind in {"LITERAL", "ELLIPSIS"}:
            return {"kind": "literal", "value": tok.value}

        if tok.kind == "(":
            inner = self._parse_choice(stop_kinds={")"})
            if not self._eat(")"):
                raise ValueError("Missing closing ')' in expression")
            return {"kind": "group", "value": inner}

        if tok.kind == "[":
            inner = self._parse_choice(stop_kinds={"]"})
            if not self._eat("]"):
                raise ValueError("Missing closing ']' in expression")
            return {"kind": "optional", "value": inner}

        if tok.kind == "{":
            inner = self._parse_choice(stop_kinds={"}"})
            if not self._eat("}"):
                raise ValueError("Missing closing '}' in expression")
            return {"kind": "repeat", "value": inner}

        raise ValueError(f"Unexpected token in atom: {tok}")


def _collect_field_specs(expr: dict[str, Any]) -> list[dict[str, Any]]:
    fields: list[dict[str, Any]] = []

    def walk(node: dict[str, Any], *, required: bool, repeated: bool) -> None:
        kind = node.get("kind")
        if kind == "ref":
            fields.append(
                {
                    "name": node["name"],
                    "required": required,
                    "repeated": repeated,
                }
            )
            return
        if kind == "optional":
            walk(node["value"], required=False, repeated=repeated)
            return
        if kind == "repeat":
            walk(node["value"], required=False, repeated=True)
            return
        if kind == "group":
            walk(node["value"], required=required, repeated=repeated)
            return
        if kind == "sequence":
            for child in node["items"]:
                walk(child, required=required, repeated=repeated)
            return
        if kind == "choice":
            for child in node["options"]:
                walk(child, required=False, repeated=repeated)
            return

    walk(expr, required=True, repeated=False)
    # Preserve deterministic unique order.
    seen: set[tuple[str, bool, bool]] = set()
    unique: list[dict[str, Any]] = []
    for item in fields:
        key = (item["name"], item["required"], item["repeated"])
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
    return unique


def _snake_case(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _render_python_module(model: dict[str, Any], spec_hash: str) -> str:
    lines: list[str] = []
    lines.append('"""Generated AST model from spec/chord.ebnf. Do not edit manually."""')
    lines.append("")
    lines.append("from __future__ import annotations")
    lines.append("")
    lines.append("from dataclasses import dataclass")
    lines.append("from typing import Any")
    lines.append("")
    lines.append(f"SPEC_SHA256 = \"{spec_hash}\"")
    lines.append("")
    lines.append("@dataclass(frozen=True, slots=True)")
    lines.append("class ProductionNode:")
    lines.append("    production: str")
    lines.append("    value: Any")
    lines.append("")

    for production in model["productions"]:
        cls = production["ast_node"]
        lines.append("@dataclass(frozen=True, slots=True)")
        lines.append(f"class {cls}(ProductionNode):")
        lines.append(f"    production: str = \"{production['name']}\"")
        lines.append("    value: Any = None")
        lines.append("")

    lines.append("PRODUCTION_INDEX = {")
    for production in model["productions"]:
        name = production["name"]
        cls = production["ast_node"]
        lines.append(f"    \"{name}\": {cls},")
    lines.append("}")
    lines.append("")
    lines.append("def make_node(production: str, value: Any = None) -> ProductionNode:")
    lines.append("    cls = PRODUCTION_INDEX[production]")
    lines.append("    return cls(value=value)")
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    spec_text = SPEC.read_text(encoding="utf-8")
    spec_hash = hashlib.sha256(spec_text.encode("utf-8")).hexdigest()

    productions = _collect_productions(spec_text)

    model_productions: list[dict[str, Any]] = []
    for name, rhs in productions:
        tokens = _tokenize(rhs)
        expr = ExprParser(tokens).parse()
        fields = _collect_field_specs(expr)
        model_productions.append(
            {
                "name": name,
                "ast_node": f"{name}AstNode",
                "rhs": rhs,
                "expression": expr,
                "fields": [
                    {
                        "name": _snake_case(item["name"]),
                        "source": item["name"],
                        "required": item["required"],
                        "repeated": item["repeated"],
                    }
                    for item in fields
                ],
            }
        )

    payload: dict[str, Any] = {
        "schema_version": "ast-model-v2/1.0",
        "source": "spec/chord.ebnf",
        "spec_sha256": spec_hash,
        "production_count": len(model_productions),
        "productions": model_productions,
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    OUT_PY.write_text(_render_python_module(payload, spec_hash) + "\n", encoding="utf-8")

    print(f"wrote {OUT_JSON.relative_to(ROOT)}")
    print(f"wrote {OUT_PY.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
