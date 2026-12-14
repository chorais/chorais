#!/usr/bin/env python3
"""Reconcile spec/chord.ebnf with scripts/generate_chord_g4_from_spec.py grammar.

The inline `grammar_text` inside generate_chord_g4_from_spec.py is the
authoritative source for the ANTLR G4 grammar (Runtime Wins directive);
spec/chord.ebnf is the language specification. This tool runs the M.1
reconcile-lint guard set that keeps the two surfaces converged and converts
every drift discovery into permanent regression infrastructure.

Guards:
  G1 keyword-surface   G4 <-> EBNF word-keyword/punctuation surface equality.
  G2 persona-freeze    Persona grammar family pinned (C-Q3 freeze).
  G3 reserved-words    G4 word-literal reservation set pinned (C-6).
  G4 mapkey-reference  G4 mapKey words == EBNF ReferencePart keyword words;
                       EBNF MapEntry and ReferencePart must use the same
                       keyword-list production.
  G5 colon-policy      Per-rule colon policy (none/optional/required/mixed)
                       must match across G4/EBNF name pairs. Missing
                       counterparts are warnings (evidence-led hardening).
  G6 orphan-rules      No unreachable G4 parser rules, no dead lexer tokens,
                       no unreachable EBNF productions, no undefined refs.
  G7 heredoc-parity    G4 HEREDOC char-class spans == EBNF TagStart/TagChar
                       sets; C-4 comment anchors present.

Usage:
  python scripts/reconcile_grammar.py --check           # run all guards (default)
  python scripts/reconcile_grammar.py --only g1,g5      # run a guard subset
  python scripts/reconcile_grammar.py --pin-persona     # (re)record persona pin
  python scripts/reconcile_grammar.py --pin-reserved-words
  python scripts/reconcile_grammar.py --extract         # G4 literals
  python scripts/reconcile_grammar.py --extract-ebnf    # EBNF word keywords
  python scripts/reconcile_grammar.py --extract-mapkey  # mapKey words (F-1 input)

On failure the tool reports findings and exits 1. It NEVER auto-fixes:
mutations go through the M-S7 pause protocol and tech-lead ratification.
`scripts/rebuild_chord_parser.sh` runs `--check` as its step-1 hard gate.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "chord.ebnf"
GENERATOR = ROOT / "scripts" / "generate_chord_g4_from_spec.py"
PIN_PERSONA = ROOT / "spec" / "grammar-guards-persona.pin"
PIN_RESERVED = ROOT / "spec" / "grammar-guards-reserved-words.pin"

# Escape characters that legitimately appear in the G4 but not as EBNF
# literals (the EBNF describes escapes in a comment). Informational only.
_ACCEPTABLE_G4_ONLY = {"\\"}

# Lexer rules allowed to be unreferenced (whitespace / comment skipping).
LEXER_SKIP_WHITELIST = {"WS", "LINE_COMMENT", "BLOCK_COMMENT"}

# ANTLR char-class escape sequences (for G7 char-set resolution).
_ESCAPES = {"t": "\t", "n": "\n", "r": "\r", "\\": "\\", "-": "-"}

PERSONA_FAIL_MSG = (
    "Persona grammar family changed (C-Q3 freeze). Re-record only after "
    "tech-lead ratification via --pin-persona."
)
RESERVED_WORDS_FAIL_MSG = (
    "Reserved-word set changed. Classification required: "
    "Spec Wins / Runtime Wins / Historical Artifact. "
    "Update m1-drift-classification.md before ratification."
)
MS7_NOTE = (
    "M-S7 pause protocol: findings are reported to the tech lead; this tool "
    "never self-fixes. Mutations require explicit ratification."
)


# ---------------------------------------------------------------------------
# Literal extraction (G1 surface)
# ---------------------------------------------------------------------------

def _extract_g4_literals(grammar_text: str) -> set[str]:
    """Extract single-quoted string literals from the G4 grammar body.

    Correctly skips `//` line comments and `/* */` block comments, and handles
    backslash escapes inside literals, so that `'/*'`, `'*/'` and `'//'`
    (which appear in the lexer rules) are captured as literals rather than
    being mistaken for comment markers.
    """
    literals: set[str] = set()
    i, n = 0, len(grammar_text)
    while i < n:
        c = grammar_text[i]
        if c == "/" and i + 1 < n and grammar_text[i + 1] == "/":
            j = grammar_text.find("\n", i)
            i = j if j >= 0 else n
            continue
        if c == "/" and i + 1 < n and grammar_text[i + 1] == "*":
            j = grammar_text.find("*/", i + 2)
            i = j + 2 if j >= 0 else n
            continue
        if c == "'":
            j = i + 1
            buf: list[str] = []
            while j < n:
                if grammar_text[j] == "\\":
                    buf.append(grammar_text[j])
                    if j + 1 < n:
                        buf.append(grammar_text[j + 1])
                    j += 2
                    continue
                if grammar_text[j] == "'":
                    break
                buf.append(grammar_text[j])
                j += 1
            literals.add("".join(buf))
            i = j + 1
            continue
        i += 1
    return literals


def _extract_ebnf_word_keywords(ebnf_text: str) -> set[str]:
    """Extract word keywords (double-quoted, length >= 2) from the EBNF.

    Single-char literals from char ranges (`"a".."z"`, `"0".."9"`) and
    exponent/duration markers are filtered out because they are not reserved
    words.
    """
    return {
        k
        for k in re.findall(r'"([A-Za-z_][A-Za-z0-9_]*)"', ebnf_text)
        if len(k) >= 2
    }


def _is_word_keyword(s: str) -> bool:
    """A reserved word: alphabetic/underscore identifier of length >= 2."""
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", s)) and len(s) >= 2


# ---------------------------------------------------------------------------
# Comment blanking and quote masking
# ---------------------------------------------------------------------------

def _blank_comments(text: str, quote_ch: str, line_marker: str | None) -> str:
    """Blank `//` (optional) and `/* */` comments outside quoted literals.

    Quote literals are skipped first so markers that are themselves literals
    (e.g. `'//'` in the G4 LINE_COMMENT rule, `"//"` in the EBNF Comment
    production) survive. Newlines inside block comments are preserved so
    offsets stay valid.
    """
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == quote_ch:
            j = i + 1
            while j < n and text[j] != quote_ch:
                if text[j] == "\\":
                    j += 1
                j += 1
            j = min(j + 1, n)
            out.append(text[i:j])
            i = j
            continue
        if line_marker and text.startswith(line_marker, i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            end = n if j < 0 else j + 2
            out.append("".join(ch if ch == "\n" else " " for ch in text[i:end]))
            i = end
            continue
        out.append(c)
        i += 1
    return "".join(out)


def _mask_quotes(body: str, quote_ch: str) -> tuple[str, list[tuple[int, str]]]:
    """Replace quoted literals (quotes included) with spaces.

    Returns (masked, literals) where literals are (offset, content) pairs into
    the ORIGINAL body, so structural scanning sees only unquoted characters
    while literal contents remain addressable.
    """
    masked = list(body)
    lits: list[tuple[int, str]] = []
    i, n = 0, len(body)
    while i < n:
        if body[i] == quote_ch:
            j = i + 1
            buf: list[str] = []
            while j < n and body[j] != quote_ch:
                if body[j] == "\\":
                    buf.append(body[j])
                    if j + 1 < n:
                        buf.append(body[j + 1])
                    j += 2
                    continue
                buf.append(body[j])
                j += 1
            lits.append((i, "".join(buf)))
            for k in range(i, min(j + 1, n)):
                masked[k] = " "
            i = j + 1
            continue
        i += 1
    return "".join(masked), lits


# ---------------------------------------------------------------------------
# G4 parsing (from comment-blanked grammar_text)
# ---------------------------------------------------------------------------

_G4_INLINE_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$")
_G4_NAME_ALONE_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)$")


def _scan_g4_body(text_nc: str, start: int) -> tuple[str, int]:
    """Scan from start to the terminating ';' (outside single-quoted literals).

    Returns (body, line_index_of_semicolon). Input is comment-blanked, so no
    comment handling is required here.
    """
    i, n = start, len(text_nc)
    while i < n:
        c = text_nc[i]
        if c == "'":
            i += 1
            while i < n and text_nc[i] != "'":
                if text_nc[i] == "\\":
                    i += 1
                i += 1
            i += 1
            continue
        if c == ";":
            return text_nc[start:i].strip(), text_nc.count("\n", 0, i)
        i += 1
    return text_nc[start:].strip(), len(text_nc.split("\n")) - 1


def parse_g4(text_nc: str) -> tuple[dict[str, str], dict[str, str]]:
    """Parse G4 rules from comment-blanked grammar text.

    Returns (rules, kinds) with kinds in {'parser', 'lexer'} (by name case).
    The generator emits rules as name-on-its-own-line followed by an indented
    `: body ;` (parser rules), and lexer rules as `NAME : body ;` on one line.
    `fragment` rules are written inline in the lexer prologue and are not
    extracted (only `fragment INT` exists; it is not part of the guarded
    surface).
    """
    lines = text_nc.split("\n")
    offsets: list[int] = []
    off = 0
    for ln in lines:
        offsets.append(off)
        off += len(ln) + 1
    rules: dict[str, str] = {}
    kinds: dict[str, str] = {}
    i, n = 0, len(lines)
    while i < n:
        stripped = lines[i].strip()
        if not stripped:
            i += 1
            continue
        m = _G4_INLINE_RE.match(stripped)
        if m:
            name = m.group(1)
            raw = lines[i]
            lead = len(raw) - len(raw.lstrip())
            body_start = offsets[i] + lead + stripped.index(":") + 1
            body, end_line = _scan_g4_body(text_nc, body_start)
            rules[name] = body
            kinds[name] = "lexer" if name[:1].isupper() else "parser"
            i = end_line + 1
            continue
        if _G4_NAME_ALONE_RE.match(stripped):
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and lines[j].lstrip().startswith(":"):
                name = stripped
                raw_j = lines[j]
                lead_j = len(raw_j) - len(raw_j.lstrip())
                body_start = offsets[j] + lead_j + 1
                body, end_line = _scan_g4_body(text_nc, body_start)
                rules[name] = body
                kinds[name] = "lexer" if name[:1].isupper() else "parser"
                i = end_line + 1
                continue
        i += 1
    return rules, kinds


# ---------------------------------------------------------------------------
# EBNF parsing (from comment-blanked spec text)
# ---------------------------------------------------------------------------

_EBNF_PROD_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*::=")


def _dq_mask(text_nc: str) -> list[bool]:
    """Mark characters inside double-quoted literals (escape-aware)."""
    mask = [False] * len(text_nc)
    i, n = 0, len(text_nc)
    in_q = False
    while i < n:
        c = text_nc[i]
        if in_q:
            mask[i] = True
            if c == "\\" and i + 1 < n:
                mask[i + 1] = True
                i += 2
                continue
            if c == '"':
                in_q = False
            i += 1
            continue
        if c == '"':
            in_q = True
            mask[i] = True
        i += 1
    return mask


def parse_ebnf(text_nc: str) -> tuple[dict[str, str], dict[str, tuple[int, int]]]:
    """Parse EBNF productions from comment-blanked spec text.

    Returns (prods, body_spans) where body_spans maps name -> (start, end)
    offsets of the body in text_nc (end exclusive of the terminator ';').
    Production names may sit on the line before `::=`; comment blanking keeps
    offsets aligned with the original file.
    """
    prods: dict[str, str] = {}
    spans: dict[str, tuple[int, int]] = {}
    qmask = _dq_mask(text_nc)
    for m in _EBNF_PROD_RE.finditer(text_nc):
        if qmask[m.start(1)]:
            continue
        name = m.group(1)
        start = m.end()
        i, n = start, len(text_nc)
        while i < n:
            c = text_nc[i]
            if c == '"':
                i += 1
                while i < n and text_nc[i] != '"':
                    if text_nc[i] == "\\":
                        i += 1
                    i += 1
                i += 1
                continue
            if c == ";":
                break
            i += 1
        prods[name] = text_nc[start:i].strip()
        spans[name] = (start, i)
    return prods, spans


# ---------------------------------------------------------------------------
# Pins
# ---------------------------------------------------------------------------

def _load_pin(path: Path) -> dict | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _persona_family_g4(
    rules: dict[str, str], kinds: dict[str, str], g4_masked: dict[str, tuple]
) -> dict[str, str]:
    """C-Q3 persona family: `^persona` G4 rules + Field-suffixed rules they
    directly reference (one level; all intermediates are persona-prefixed)."""
    parser = {n for n, k in kinds.items() if k == "parser"}
    persona = sorted(n for n in parser if n.startswith("persona"))
    fam = set(persona)
    for n in persona:
        masked, _ = g4_masked[n]
        for ref in set(re.findall(r"\b[a-z][A-Za-z0-9_]*\b", masked)):
            if ref in parser and ref.endswith("Field"):
                fam.add(ref)
    return {n: " ".join(rules[n].split()) for n in sorted(fam)}


def _persona_family_ebnf(
    prods: dict[str, str], ebnf_masked: dict[str, str]
) -> dict[str, str]:
    """EBNF counterpart of the persona family (`^Persona` + Field refs)."""
    persona = sorted(p for p in prods if p.startswith("Persona"))
    fam = set(persona)
    for p in persona:
        masked = ebnf_masked[p]
        for ref in set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", masked)):
            if ref in prods and ref.endswith("Field"):
                fam.add(ref)
    return {p: " ".join(prods[p].split()) for p in sorted(fam)}


def record_persona_pin(fam_g4: dict[str, str], fam_ebnf: dict[str, str]) -> None:
    pin = {
        "guard": "G2-persona-freeze",
        "note": (
            "C-Q3 persona grammar freeze; re-record only after ratified "
            "mutation (--pin-persona)."
        ),
        "g4": fam_g4,
        "ebnf": fam_ebnf,
    }
    PIN_PERSONA.write_text(
        json.dumps(pin, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"recorded {PIN_PERSONA.relative_to(ROOT)}: g4={len(fam_g4)} ebnf={len(fam_ebnf)}")
    print("G4 family: " + ", ".join(sorted(fam_g4)))
    print("EBNF family: " + ", ".join(sorted(fam_ebnf)))


def record_reserved_words_pin(words: list[str]) -> None:
    pin = {
        "guard": "G3-reserved-words",
        "note": (
            "C-6 reservation set (G4 word literals). Any change requires "
            "M.1A classification + tech-lead ratification."
        ),
        "words": words,
    }
    PIN_RESERVED.write_text(
        json.dumps(pin, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"recorded {PIN_RESERVED.relative_to(ROOT)}: words={len(words)}")
    print("Reserved words: " + ", ".join(words))


def guard_g2(fam_g4: dict[str, str], fam_ebnf: dict[str, str]):
    pin = _load_pin(PIN_PERSONA)
    lines = [
        f"G4 persona family: {len(fam_g4)}   EBNF persona family: {len(fam_ebnf)}"
    ]
    if pin is None:
        return False, lines + ["pin missing — record baseline with --pin-persona"], []
    ok = True
    for side, fam in (("g4", fam_g4), ("ebnf", fam_ebnf)):
        pinned = pin.get(side, {})
        extra = sorted(set(pinned) - set(fam))
        missing = sorted(set(fam) - set(pinned))
        changed = sorted(n for n in set(pinned) & set(fam) if pinned[n] != fam[n])
        if extra or missing or changed:
            ok = False
            lines.append(f"{side}: added={extra} removed={missing} changed={changed}")
    if not ok:
        lines.append(PERSONA_FAIL_MSG)
    return ok, lines, []


def guard_g3(g4_text: str):
    words = sorted(w for w in _extract_g4_literals(g4_text) if _is_word_keyword(w))
    pin = _load_pin(PIN_RESERVED)
    lines = [f"G4 word-literal reservation set: {len(words)} words"]
    if pin is None:
        return False, lines + ["pin missing — record baseline with --pin-reserved-words"], []
    pinned = pin.get("words", [])
    added = sorted(set(words) - set(pinned))
    removed = sorted(set(pinned) - set(words))
    ok = not added and not removed
    if added:
        lines.append("added: " + ", ".join(added))
    if removed:
        lines.append("removed: " + ", ".join(removed))
    if not ok:
        lines.append(RESERVED_WORDS_FAIL_MSG)
    return ok, lines, []


# ---------------------------------------------------------------------------
# Guards
# ---------------------------------------------------------------------------

def guard_g1(g4_text: str, ebnf_text: str):
    g4_literals = _extract_g4_literals(g4_text)
    ebnf_words = _extract_ebnf_word_keywords(ebnf_text)
    g4_words = {l for l in g4_literals if _is_word_keyword(l)}
    g4_punct = g4_literals - g4_words
    g4_word_missing = g4_words - ebnf_words
    ebnf_word_missing = ebnf_words - g4_words
    g4_punct_missing = {
        p for p in g4_punct
        if p not in ebnf_text and p not in _ACCEPTABLE_G4_ONLY
    }
    lines = [
        f"G4 word literals: {len(g4_words)}   EBNF word keywords: {len(ebnf_words)}"
    ]
    ok = not g4_word_missing and not ebnf_word_missing
    if g4_word_missing:
        lines.append("in G4 but missing from EBNF: " + ", ".join(sorted(g4_word_missing)))
    if ebnf_word_missing:
        lines.append("in EBNF but missing from G4: " + ", ".join(sorted(ebnf_word_missing)))
    warns = []
    if g4_punct_missing:
        warns.append(
            "G4 punctuation/escape not found in EBNF (informational): "
            + ", ".join(sorted(repr(p) for p in g4_punct_missing))
        )
    return ok, lines, warns


def _kw_shaped(masked: str) -> bool:
    """A keyword-list production: body (minus literals/comments) contains
    only `|` separators and whitespace."""
    compact = re.sub(r"\s+", "", masked)
    return bool(compact) and set(compact) <= {"|"}


def _ebnf_kw_refs(ebnf_masked: dict[str, str], prods: dict, anchor: str) -> set[str]:
    refs = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", ebnf_masked[anchor])) & set(prods)
    return {r for r in refs if _kw_shaped(ebnf_masked[r])}


def _ebnf_kw_words(
    ebnf_masked: dict[str, str],
    ebnf_lits: dict[str, list],
    prods: dict,
    anchors: set[str],
) -> set[str]:
    """Transitively collect word literals from keyword-list productions."""
    words: set[str] = set()
    visited: set[str] = set()
    todo = list(anchors)
    while todo:
        p = todo.pop()
        if p in visited:
            continue
        visited.add(p)
        words |= {c for _, c in ebnf_lits[p] if _is_word_keyword(c)}
        refs = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", ebnf_masked[p])) & set(prods)
        todo += [r for r in refs if _kw_shaped(ebnf_masked[r])]
    return words


def guard_g4(rules, kinds, g4_masked, ebnf_masked, ebnf_lits, prods):
    lines: list[str] = []
    warns: list[str] = []
    if "mapKey" not in rules:
        return False, ["G4 rule 'mapKey' not found"], []
    if "ReferencePart" not in prods:
        return False, ["EBNF production 'ReferencePart' not found"], []

    mk_masked, _ = g4_masked["mapKey"]
    mk_toks = set(re.findall(r"\b[A-Z_][A-Z0-9_]*\b", mk_masked))
    mk_words: set[str] = set()
    for t in mk_toks:
        if kinds.get(t) != "lexer":
            warns.append(f"mapKey token {t} has no lexer rule")
            continue
        _, lits = g4_masked[t]
        mk_words |= {c for _, c in lits if _is_word_keyword(c)}

    rp_refs = _ebnf_kw_refs(ebnf_masked, prods, "ReferencePart")
    rp_words = _ebnf_kw_words(ebnf_masked, ebnf_lits, prods, rp_refs)

    lines.append(
        f"G4 mapKey words: {len(mk_words)}   "
        f"EBNF ReferencePart keyword words: {len(rp_words)} (via {sorted(rp_refs) or '-'})"
    )
    ok = True
    delta_g4 = sorted(mk_words - rp_words)
    delta_ebnf = sorted(rp_words - mk_words)
    if delta_g4:
        ok = False
        lines.append("in G4 mapKey but not EBNF ReferencePart: " + ", ".join(delta_g4))
    if delta_ebnf:
        ok = False
        lines.append("in EBNF ReferencePart but not G4 mapKey: " + ", ".join(delta_ebnf))

    me_refs = (
        _ebnf_kw_refs(ebnf_masked, prods, "MapEntry") if "MapEntry" in prods else set()
    )
    if me_refs != rp_refs:
        ok = False
        lines.append(
            "EBNF MapEntry keyword-list productions "
            f"{sorted(me_refs) or '{}'} != ReferencePart {sorted(rp_refs) or '{}'}"
        )
    return ok, lines, warns


def _colon_class(opt: int, req: int) -> str:
    if opt == 0 and req == 0:
        return "none"
    if req == 0:
        return "optional"
    if opt == 0:
        return "required"
    return "mixed"


def _g4_colon_class(masked: str) -> str:
    """Colon policy of a G4 parser rule body (literals/comments masked).

    A COLON token inside a `(...)` group whose `)` is followed by `?` counts
    as optional (covers both `(COLON)?` and `(COLON scenaTypeAnchor)?`).
    """
    spans: list[tuple[int, int]] = []
    stack: list[int] = []
    for i, c in enumerate(masked):
        if c == "(":
            stack.append(i)
        elif c == ")":
            if stack:
                op = stack.pop()
                if i + 1 < len(masked) and masked[i + 1] == "?":
                    spans.append((op, i + 1))
    opt = req = 0
    for m in re.finditer(r"\bCOLON\b", masked):
        if any(a <= m.start() <= b for a, b in spans):
            opt += 1
        else:
            req += 1
    return _colon_class(opt, req)


def _ebnf_colon_class(masked: str, lits: list) -> str:
    """Colon policy of an EBNF production body (literals blanked).

    A `":"` literal inside an unquoted `[...]` group counts as optional.
    """
    spans: list[tuple[int, int]] = []
    stack: list[int] = []
    for i, c in enumerate(masked):
        if c == "[":
            stack.append(i)
        elif c == "]":
            if stack:
                spans.append((stack.pop(), i))
    opt = req = 0
    for off, content in lits:
        if content == ":":
            if any(a < off < b for a, b in spans):
                opt += 1
            else:
                req += 1
    return _colon_class(opt, req)


def guard_g5(rules, kinds, g4_masked, ebnf_masked, ebnf_lits, prods):
    g4_classes = {}
    for n, k in kinds.items():
        if k == "parser":
            g4_classes[n] = _g4_colon_class(g4_masked[n][0])
    ebnf_classes = {}
    for p in prods:
        ebnf_classes[p] = _ebnf_colon_class(ebnf_masked[p], ebnf_lits[p])

    failures: list[str] = []
    warns: list[str] = []
    compared = 0
    for gn in sorted(g4_classes):
        en = gn[0].upper() + gn[1:]
        gc = g4_classes[gn]
        if en in ebnf_classes:
            ec = ebnf_classes[en]
            if gc != ec:
                compared += 1
                failures.append(f"'{gn}' ({gc}) != '{en}' ({ec})")
            elif gc != "none":
                compared += 1
        elif gc != "none":
            warns.append(f"G4 '{gn}' colon policy {gc}: no EBNF counterpart '{en}'")
    for en in sorted(ebnf_classes):
        gn = en[0].lower() + en[1:]
        if gn not in g4_classes and ebnf_classes[en] != "none":
            warns.append(
                f"EBNF '{en}' colon policy {ebnf_classes[en]}: no G4 counterpart '{gn}'"
            )
    lines = [
        f"compared {compared} colon-bearing G4/EBNF pairs; "
        f"G4 colon rules: {sum(1 for c in g4_classes.values() if c != 'none')}, "
        f"EBNF colon productions: {sum(1 for c in ebnf_classes.values() if c != 'none')}"
    ]
    lines += [f"MISMATCH {f}" for f in failures]
    return (not failures), lines, warns


def guard_g6(rules, kinds, g4_masked, ebnf_masked, prods):
    lines: list[str] = []
    failures: list[str] = []
    parser_rules = {n for n, k in kinds.items() if k == "parser"}
    lexer_rules = {n for n, k in kinds.items() if k == "lexer"}

    # G4 parser reachability + undefined refs
    refs: dict[str, set[str]] = {}
    all_refs: set[str] = set()
    for n in parser_rules:
        masked, _ = g4_masked[n]
        r = set(re.findall(r"\b[a-z][A-Za-z0-9_]*\b", masked))
        refs[n] = r & parser_rules
        all_refs |= r
    undef_g4 = all_refs - parser_rules
    if undef_g4:
        failures.append("G4 undefined rule refs: " + ", ".join(sorted(undef_g4)))
    if "chordFile" in parser_rules:
        reach: set[str] = set()
        stack = ["chordFile"]
        while stack:
            cur = stack.pop()
            if cur in reach:
                continue
            reach.add(cur)
            stack += sorted(refs.get(cur, set()) - reach)
        unreachable = parser_rules - reach
        if unreachable:
            failures.append(
                "G4 unreachable parser rules: " + ", ".join(sorted(unreachable))
            )
    else:
        failures.append("G4 root rule 'chordFile' not found")

    # G4 lexer liveness: referenced by name in another rule body, or its
    # literal is used inline in a parser body, or skip-whitelisted.
    parser_lits: set[str] = set()
    for n in parser_rules:
        _, lits = g4_masked[n]
        parser_lits |= {c for _, c in lits}
    dead = []
    for tok in sorted(lexer_rules):
        if tok in LEXER_SKIP_WHITELIST:
            continue
        alive = False
        for other in parser_rules | lexer_rules:
            if other == tok:
                continue
            masked_o, _ = g4_masked[other]
            if re.search(r"\b" + re.escape(tok) + r"\b", masked_o):
                alive = True
                break
        if not alive:
            _, lits = g4_masked[tok]
            if any(c and c in parser_lits for _, c in lits):
                alive = True
        if not alive:
            dead.append(tok)
    if dead:
        failures.append("G4 dead lexer tokens (unreferenced): " + ", ".join(dead))

    # EBNF reachability + undefined refs
    ebnf_refs: dict[str, set[str]] = {}
    ebnf_all: set[str] = set()
    for p in prods:
        masked = ebnf_masked[p]
        r = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", masked))
        ebnf_refs[p] = r & set(prods)
        ebnf_all |= r
    undef_ebnf = ebnf_all - set(prods)
    if undef_ebnf:
        failures.append(
            "EBNF undefined production refs: " + ", ".join(sorted(undef_ebnf))
        )
    if "ChordFile" in prods:
        reach_e: set[str] = set()
        stack = ["ChordFile"]
        while stack:
            cur = stack.pop()
            if cur in reach_e:
                continue
            reach_e.add(cur)
            stack += sorted(ebnf_refs.get(cur, set()) - reach_e)
        unreach_e = set(prods) - reach_e
        if unreach_e:
            failures.append(
                "EBNF unreachable productions: " + ", ".join(sorted(unreach_e))
            )
    else:
        failures.append("EBNF root production 'ChordFile' not found")

    lines.append(
        f"G4: {len(parser_rules)} parser / {len(lexer_rules)} lexer rules; "
        f"EBNF: {len(prods)} productions"
    )
    lines += failures
    return (not failures), lines, []


def _char_class_set(content: str) -> set[str]:
    """Expand an ANTLR char-class body (ranges, escapes) into a char set."""
    chars: set[str] = set()
    i, n = 0, len(content)
    while i < n:
        if content[i] == "\\" and i + 1 < n:
            lo = _ESCAPES.get(content[i + 1], content[i + 1])
            i += 2
        else:
            lo = content[i]
            i += 1
        if i + 1 < n and content[i] == "-" and content[i + 1] != "]":
            i += 1
            if content[i] == "\\" and i + 1 < n:
                hi = _ESCAPES.get(content[i + 1], content[i + 1])
                i += 2
            else:
                hi = content[i]
                i += 1
            for o in range(ord(lo), ord(hi) + 1):
                chars.add(chr(o))
        else:
            chars.add(lo)
    return chars


def _g4_char_spans(masked: str) -> list[tuple[str, str, bool]]:
    """Extract (content, quantifier, negated) for unquoted [...] spans."""
    spans: list[tuple[str, str, bool]] = []
    i, n = 0, len(masked)
    while i < n:
        if masked[i] == "[":
            j = i + 1
            while j < n and masked[j] != "]":
                j += 1
            content = masked[i + 1 : j]
            negated = i > 0 and masked[i - 1] == "~"
            k = j + 1
            quant = ""
            if k < n and masked[k] in "*+?":
                quant = masked[k]
            spans.append((content, quant, negated))
            i = k
            continue
        i += 1
    return spans


def _ebnf_char_set(
    prods: dict, ebnf_masked: dict, ebnf_lits: dict, name: str, depth: int = 0
) -> set[str] | None:
    """Resolve an EBNF production into a character set (ranges + refs)."""
    if depth > 8 or name not in prods:
        return None
    body = prods[name]
    chars: set[str] = set()
    for m in re.finditer(r'"([^"\\])"\s*\.\.\s*"([^"\\])"', body):
        chars |= {chr(o) for o in range(ord(m.group(1)), ord(m.group(2)) + 1)}
    chars |= {c for _, c in ebnf_lits[name] if len(c) == 1}
    refs = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", ebnf_masked[name])) & set(prods)
    for r in refs:
        sub = _ebnf_char_set(prods, ebnf_masked, ebnf_lits, r, depth + 1)
        if sub is None:
            return None
        chars |= sub
    return chars


def guard_g7(rules, kinds, g4_masked, prods, ebnf_masked, ebnf_lits, ebnf_text):
    lines: list[str] = []
    failures: list[str] = []
    if kinds.get("HEREDOC") != "lexer":
        return False, ["G4 lexer rule 'HEREDOC' not found"], []
    masked, lits = g4_masked["HEREDOC"]
    spans = _g4_char_spans(masked)
    if len(spans) != 5:
        failures.append(
            f"expected 5 HEREDOC char-class spans, found {len(spans)}: {spans}"
        )
    else:
        tagstart = _ebnf_char_set(prods, ebnf_masked, ebnf_lits, "TagStart")
        tagchar = _ebnf_char_set(prods, ebnf_masked, ebnf_lits, "TagChar")
        if tagstart is None or tagchar is None:
            failures.append("could not resolve EBNF TagStart/TagChar char sets")
        else:
            s1, s2, s3, s4, s5 = (set(_char_class_set(c)) for c, _, _ in spans)
            if s1 != tagstart:
                failures.append(
                    f"HEREDOC span1 {sorted(s1)} != EBNF TagStart {sorted(tagstart)}"
                )
            if s2 != tagchar or spans[1][1] != "+":
                failures.append(
                    f"HEREDOC span2 {sorted(s2)} quant '{spans[1][1]}' != "
                    f"EBNF TagChar {sorted(tagchar)} with '+'"
                )
            if s3 != {" ", "\t"}:
                failures.append(
                    f"HEREDOC span3 (indent) {sorted(s3)} != {{space, tab}}"
                )
            if s4 != tagstart:
                failures.append(
                    f"HEREDOC span4 {sorted(s4)} != EBNF TagStart {sorted(tagstart)}"
                )
            if s5 != tagchar:
                failures.append(
                    f"HEREDOC span5 {sorted(s5)} != EBNF TagChar {sorted(tagchar)}"
                )
            if any(neg for _, _, neg in spans):
                failures.append("HEREDOC contains a negated char class (unexpected)")
    g4_lt = any(c == "<<" for _, c in lits)
    ebnf_lt = any(c == "<<" for _, c in ebnf_lits.get("HeredocHeader", []))
    if not g4_lt or not ebnf_lt:
        failures.append("'<<' heredoc opener missing (G4 HEREDOC / EBNF HeredocHeader)")
    for anchor in ("trimmed content", "tab/space", "upper/underscore lead"):
        if anchor not in ebnf_text:
            failures.append(f"C-4 anchor missing from spec: {anchor!r}")
    lines.append(
        f"HEREDOC spans: {len(spans)}; span/TagStart-TagChar parity checked; "
        "C-4 anchors checked"
    )
    lines += failures
    return (not failures), lines, []


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(
        description="Reconcile spec/chord.ebnf with generate_chord_g4_from_spec.py"
    )
    ap.add_argument(
        "--check", action="store_true",
        help="Run the reconcile-lint guard set (default when no flags given)",
    )
    ap.add_argument("--only", default="", help="Comma-separated guard ids (e.g. g1,g5)")
    ap.add_argument("--extract", action="store_true", help="Print G4 literals from generator")
    ap.add_argument("--extract-ebnf", action="store_true", help="Print EBNF word keywords")
    ap.add_argument(
        "--extract-mapkey", action="store_true",
        help="Print G4 mapKey words in rule order (F-1 KeyWord input)",
    )
    ap.add_argument("--pin-persona", action="store_true", help="Record persona-freeze pin")
    ap.add_argument(
        "--pin-reserved-words", action="store_true", help="Record reserved-words pin"
    )
    args = ap.parse_args()

    ebnf_text = SPEC.read_text(encoding="utf-8")
    generator_text = GENERATOR.read_text(encoding="utf-8")
    match = re.search(r'grammar_text\s*=\s*r"""(.*?)"""', generator_text, re.DOTALL)
    if not match:
        print(
            "ERROR: could not locate grammar_text in generate_chord_g4_from_spec.py",
            file=sys.stderr,
        )
        return 1
    g4_text = match.group(1)

    if args.extract:
        print("G4 literals from generator:")
        for k in sorted(_extract_g4_literals(g4_text)):
            print(f"  {k!r}")
        return 0
    if args.extract_ebnf:
        print("EBNF word keywords:")
        for k in sorted(_extract_ebnf_word_keywords(ebnf_text)):
            print(f"  {k!r}")
        return 0

    g4_nc = _blank_comments(g4_text, "'", "//")
    ebnf_nc = _blank_comments(ebnf_text, '"', None)
    rules, kinds = parse_g4(g4_nc)
    prods, _body_spans = parse_ebnf(ebnf_nc)
    g4_masked = {n: _mask_quotes(b, "'") for n, b in rules.items()}
    ebnf_masked: dict[str, str] = {}
    ebnf_lits: dict[str, list] = {}
    for p, b in prods.items():
        # EBNF permits single-quoted literals (e.g. '"' in StringLiteral).
        # Mask those first: otherwise the quote inside '"' opens a dq span
        # that only closes at the next '"', blanking the production body and
        # orphaning references (observed: StringChar unreachable).
        msk, sq_lits = _mask_quotes(b, "'")
        msk, dq_lits = _mask_quotes(msk, '"')
        ebnf_masked[p] = msk
        ebnf_lits[p] = sq_lits + dq_lits

    if args.extract_mapkey:
        mk_masked, _ = g4_masked["mapKey"]
        toks = re.findall(r"\b[A-Z_][A-Z0-9_]*\b", mk_masked)
        words: list[str] = []
        for t in toks:
            if kinds.get(t) != "lexer":
                continue
            _, lits = g4_masked[t]
            words.extend(c for _, c in lits if _is_word_keyword(c))
        print(f"mapKey words ({len(words)}):")
        for w in words:
            print(f"  {w}")
        return 0

    if args.pin_persona:
        fam_g4 = _persona_family_g4(rules, kinds, g4_masked)
        fam_ebnf = _persona_family_ebnf(prods, ebnf_masked)
        record_persona_pin(fam_g4, fam_ebnf)
        return 0
    if args.pin_reserved_words:
        words = sorted(w for w in _extract_g4_literals(g4_text) if _is_word_keyword(w))
        record_reserved_words_pin(words)
        return 0

    selected = None
    if args.only:
        selected = {s.strip().lower() for s in args.only.split(",") if s.strip()}

    results = []
    if selected is None or "g1" in selected:
        results.append(("G1", "keyword-surface", guard_g1(g4_text, ebnf_text)))
    if selected is None or "g2" in selected:
        fam_g4 = _persona_family_g4(rules, kinds, g4_masked)
        fam_ebnf = _persona_family_ebnf(prods, ebnf_masked)
        results.append(("G2", "persona-freeze", guard_g2(fam_g4, fam_ebnf)))
    if selected is None or "g3" in selected:
        results.append(("G3", "reserved-words", guard_g3(g4_text)))
    if selected is None or "g4" in selected:
        results.append(
            ("G4", "mapkey-reference", guard_g4(rules, kinds, g4_masked, ebnf_masked, ebnf_lits, prods))
        )
    if selected is None or "g5" in selected:
        results.append(
            ("G5", "colon-policy", guard_g5(rules, kinds, g4_masked, ebnf_masked, ebnf_lits, prods))
        )
    if selected is None or "g6" in selected:
        results.append(("G6", "orphan-rules", guard_g6(rules, kinds, g4_masked, ebnf_masked, prods)))
    if selected is None or "g7" in selected:
        results.append(
            ("G7", "heredoc-parity", guard_g7(rules, kinds, g4_masked, prods, ebnf_masked, ebnf_lits, ebnf_text))
        )

    print("=" * 80)
    print("GRAMMAR RECONCILE-LINT — guards G1-G7")
    print("=" * 80)
    print("Source of truth : scripts/generate_chord_g4_from_spec.py (inline grammar_text)")
    print("Specification   : spec/chord.ebnf")
    print(
        f"G4 rules: {sum(1 for k in kinds.values() if k == 'parser')} parser / "
        f"{sum(1 for k in kinds.values() if k == 'lexer')} lexer    "
        f"EBNF productions: {len(prods)}"
    )
    failed: list[str] = []
    warn_total = 0
    for gid, title, (ok, lines, warns) in results:
        status = "PASS" if ok else "FAIL"
        print(f"\n[{gid}] {title} — {status}")
        for ln in lines:
            print(f"  {ln}")
        for w in warns:
            warn_total += 1
            print(f"  WARN: {w}")
        if not ok:
            failed.append(gid)
    print("\n" + "=" * 80)
    if failed:
        print(
            f"RESULT: FAIL — {len(failed)} guard(s) failed: {', '.join(failed)}"
            f"  ({warn_total} warnings)"
        )
        print(MS7_NOTE)
        return 1
    print(f"RESULT: PASS — all guards green ({warn_total} warnings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())