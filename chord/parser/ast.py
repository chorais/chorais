from __future__ import annotations

import ast as _pyast
import math
import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple, Union

from antlr4 import CommonTokenStream, InputStream, TerminalNode
from antlr4.Token import Token
from antlr4.error.ErrorListener import ErrorListener
from antlr4.error.ErrorStrategy import DefaultErrorStrategy
from antlr4.error.Errors import InputMismatchException, NoViableAltException, RecognitionException

from chord.errors import ChordParseError

from .generated.ChordLexer import ChordLexer
from .generated.ChordParser import ChordParser
from .generated.ChordVisitor import ChordVisitor


@dataclass(slots=True)
class ParserDiagnostic:
    kind: str
    line: int | None
    column: int | None
    offending_token: str
    expected_tokens: list[str]
    snippet: str


def _normalize_source_text(source: str) -> str:
    return source.replace("\r\n", "\n").replace("\r", "\n")


def _token_name(recognizer: Any, token_type: int) -> str:
    if token_type == Token.EOF:
        return "EOF"

    literal_names = getattr(recognizer, "literalNames", [])
    symbolic_names = getattr(recognizer, "symbolicNames", [])

    literal = literal_names[token_type] if 0 <= token_type < len(literal_names) else None
    if literal and literal != "<INVALID>":
        return str(literal)

    symbolic = symbolic_names[token_type] if 0 <= token_type < len(symbolic_names) else None
    if symbolic and symbolic != "<INVALID>":
        return str(symbolic)

    return str(token_type)


def _expected_tokens(recognizer: Any) -> list[str]:
    try:
        interval_set = recognizer.getExpectedTokens()
    except Exception:
        return []

    token_types: list[int] = []
    intervals = getattr(interval_set, "intervals", None)
    if intervals is not None:
        for interval in intervals:
            start = getattr(interval, "start", None)
            stop = getattr(interval, "stop", None)
            if start is None or stop is None:
                continue
            token_types.extend(range(int(start), int(stop) + 1))
    elif hasattr(interval_set, "toList"):
        token_types.extend(int(value) for value in interval_set.toList())

    names = {_token_name(recognizer, token_type) for token_type in token_types}
    names.discard("<INVALID>")
    return sorted(names)


def _canonical_token_text(offending_symbol: Any, recognizer: Any) -> str:
    if offending_symbol is None:
        return "<unknown>"

    text = getattr(offending_symbol, "text", None)
    if text is None:
        token_type = getattr(offending_symbol, "type", None)
        if isinstance(token_type, int):
            return _token_name(recognizer, token_type)
        return "<unknown>"

    if text == "<EOF>":
        return "EOF"
    return str(text).replace("\r", "\\r").replace("\n", "\\n")


def _error_kind(message: str, exception: RecognitionException | None) -> str:
    if isinstance(exception, NoViableAltException):
        return "no_viable_alternative"
    if isinstance(exception, InputMismatchException):
        return "mismatched_input"

    lowered = message.lower()
    if "missing" in lowered:
        return "missing_token"
    if "extraneous input" in lowered:
        return "unexpected_token"
    if "mismatched input" in lowered:
        return "mismatched_input"
    return "syntax_error"


def _diagnostic_message(kind: str, offending_token: str, expected_tokens: list[str]) -> str:
    kind_prefix = {
        "missing_token": "missing token",
        "unexpected_token": "unexpected token",
        "mismatched_input": "mismatched input",
        "no_viable_alternative": "no viable alternative",
    }.get(kind, "syntax error")

    parts = [kind_prefix]
    if offending_token:
        parts.append(f"near '{offending_token}'")
    if expected_tokens:
        parts.append("expected " + ", ".join(expected_tokens[:8]))
    return " ".join(parts)


def _extract_snippet(source: str, line: int | None, column: int | None, *, window: int = 100) -> str:
    if line is None or line < 1:
        return ""

    lines = source.split("\n")
    if line > len(lines):
        return ""

    raw = lines[line - 1].replace("\t", "    ").rstrip()
    if not raw:
        return ""

    caret_column = max(column or 0, 0)
    start = max(caret_column - (window // 2), 0)
    end = min(start + window, len(raw))
    snippet = raw[start:end]
    caret_index = min(max(caret_column - start, 0), len(snippet))
    pointer = " " * caret_index + "^"
    return snippet + "\n" + pointer


class StructuredChordErrorListener(ErrorListener):
    def __init__(self, source: str):
        super().__init__()
        self._source = _normalize_source_text(source)
        self.diagnostics: list[ParserDiagnostic] = []

    def syntaxError(
        self,
        recognizer: Any,
        offendingSymbol: Any,
        line: int,
        column: int,
        msg: str,
        e: RecognitionException | None,
    ) -> None:
        kind = _error_kind(msg or "", e)
        expected = _expected_tokens(recognizer)
        token_text = _canonical_token_text(offendingSymbol, recognizer)
        snippet = _extract_snippet(self._source, line, column)
        self.diagnostics.append(
            ParserDiagnostic(
                kind=kind,
                line=int(line) if line is not None else None,
                column=int(column) if column is not None else None,
                offending_token=token_text,
                expected_tokens=expected,
                snippet=snippet,
            )
        )

    def has_errors(self) -> bool:
        return bool(self.diagnostics)

    def to_chord_parse_error(self, *, filename: str | None = None) -> ChordParseError:
        if not self.diagnostics:
            return ChordParseError("syntax error", filename=filename)

        first = min(
            self.diagnostics,
            key=lambda item: (
                item.line if item.line is not None else 10**9,
                item.column if item.column is not None else 10**9,
                item.kind,
            ),
        )
        return ChordParseError(
            _diagnostic_message(first.kind, first.offending_token, first.expected_tokens),
            filename=filename,
            line=first.line,
            column=first.column,
            error_kind=first.kind,
            offending_token=first.offending_token,
            expected_tokens=first.expected_tokens,
            snippet=first.snippet,
        )


class DeterministicRecoveryStrategy(DefaultErrorStrategy):
    """Deterministic parser recovery to avoid silent broad token skipping."""

    _MAP_FALLBACK = {ChordParser.COMMA, ChordParser.RBRACE, ChordParser.RBRACKET, Token.EOF}
    _VALUE_FALLBACK = {ChordParser.COMMA, ChordParser.RBRACE, ChordParser.RBRACKET, Token.EOF}
    _BLOCK_FALLBACK = {ChordParser.RBRACE, Token.EOF}
    _GOVERNANCE_FALLBACK = {ChordParser.RBRACE, ChordParser.COMMA, Token.EOF}

    def recover(self, recognizer: Any, e: RecognitionException) -> None:
        self.beginErrorCondition(recognizer)
        fallback = self._fallback_tokens(recognizer)
        stream = recognizer.getInputStream()

        la = stream.LA(1)
        while la not in fallback and la != Token.EOF:
            recognizer.consume()
            la = stream.LA(1)

    def sync(self, recognizer: Any) -> None:
        # Keep deterministic behavior: no speculative sync that consumes
        # context-dependent token sets beyond explicit recover() fallbacks.
        return None

    def _fallback_tokens(self, recognizer: Any) -> set[int]:
        stack = [rule.lower() for rule in recognizer.getRuleInvocationStack()]
        if any("governance" in rule for rule in stack):
            return set(self._GOVERNANCE_FALLBACK)
        if any("mapentry" in rule or "mapvalue" in rule for rule in stack):
            return set(self._MAP_FALLBACK)
        if any(rule == "value" or "value" in rule for rule in stack):
            return set(self._VALUE_FALLBACK)
        if any("block" in rule for rule in stack):
            return set(self._BLOCK_FALLBACK)
        return set(self._BLOCK_FALLBACK)


def _unquote_string(text: str) -> str:
    if text.startswith('"') and text.endswith('"'):
        try:
            return _pyast.literal_eval(text)
        except Exception:
            return text[1:-1]
    return text


def _parse_number(text: str) -> Union[int, float]:
    try:
        if '.' in text or 'e' in text.lower():
            value = float(text)
        else:
            return int(text)
    except Exception:
        return text
    # WS6-D D2 (IMP-09 / LANG-AP40): numeric literals must be finite. This closes
    # the "1e400" hazard where float() returned inf and silently leaked a
    # non-finite value into the AST, IR and replay chain.
    if not math.isfinite(value):
        raise ChordParseError(
            f"numeric literal {text!r} is not a finite number: "
            "Chord rejects NaN, infinity and out-of-range numeric literals"
        )
    return value


def _reference_node_from_string(ref: str) -> Dict[str, Any]:
    parts = [p.strip() for p in ref.split('.') if p.strip()]
    return {'type': 'reference', 'path': parts}


def _scalar_value_type(value: Any) -> str:
    """Classify a Python value into one of the five Chord scalar categories.

    WS6-D D2 (LANG-AP33..AP36): bool must be tested before int because Python
    treats True/False as 1/0; Chord's typed-value model does not.
    """
    if isinstance(value, bool):
        return 'boolean'
    if isinstance(value, int):
        return 'integer'
    if isinstance(value, float):
        return 'number'
    if value is None:
        return 'null'
    return 'string'


def _reference_segments(
    ctx: 'ChordParser.ReferenceContext',
    visitor: Any = None,
) -> Tuple[List[Dict[str, str]], List[Any]]:
    """Extract typed path segments (and computed-index operands) from the
    regenerated reference rule.

    Grammar shape: ``reference : mapKey referenceSuffix*`` where each suffix
    is ``DOT mapKey`` (field), ``LBRACKET NUMBER_LITERAL RBRACKET`` (literal
    ordinal index, LANG-AP25..AP30) or ``LBRACKET expression RBRACKET``
    (computed index, WS-LE LE-M1 addendum-01). Index segments keep their raw
    token text so downstream validation can reject leading-zero / fractional
    indices fail-closed (WS6C_SEQUENCE_INDEX_RE).

    Returns ``(segments, index_operands)``. ``index_operands`` is aligned
    with ``segments``: ``None`` at non-computed positions and at computed
    positions when ``visitor`` is None (dotted-string consumers reject
    computed segments before operands matter); otherwise the typed operand
    dict visited from the suffix expression through the single existing
    expression machinery (complexity bounds included).
    """
    root = ctx.mapKey()
    if root is None:
        # Defensive: legacy shape where reference was IDENTIFIER-based.
        return [{'kind': 'field', 'text': t.getText()} for t in ctx.IDENTIFIER()], []
    segments: List[Dict[str, str]] = [{'kind': 'field', 'text': root.getText()}]
    index_operands: List[Any] = [None]
    for suffix in (ctx.referenceSuffix() or []):
        if suffix.mapKey() is not None:
            segments.append({'kind': 'field', 'text': suffix.mapKey().getText()})
            index_operands.append(None)
        elif suffix.NUMBER_LITERAL() is not None:
            index_text = suffix.NUMBER_LITERAL().getText()
            # Parse-time malformed-index gate (LANG-AP32, L5-AC05): fractional,
            # signed or empty index text fails here, before any AST/IR exists.
            _validate_literal_index_text(index_text)
            segments.append({'kind': 'index', 'text': index_text})
            index_operands.append(None)
        else:
            # WS-LE LE-M1: computed-index suffix. The segment carries the raw
            # operand source text; the typed operand dict is visited through
            # the single existing expression machinery.
            expr_ctx = suffix.expression()
            if expr_ctx is None:
                raise ChordParseError(
                    "reference suffix bracket neither carries an index literal "
                    "nor an expression; the generated parser and the AST "
                    "builder disagree on the reference grammar"
                )
            segments.append({'kind': 'computed_index', 'text': expr_ctx.getText()})
            index_operands.append(None if visitor is None else visitor.visit(expr_ctx))
    return segments, index_operands


def _flatten_expression(op: str, operands: List[Any]) -> Any:
    """Flatten a left-assoc chain of the same operator into one expression node.

    ``a or b or c`` parses as ``or(or(a, b), c)``; flattening the chain into a
    single multi-operand node keeps evaluation order deterministic (left to
    right) without losing associativity semantics.
    """
    if len(operands) == 1:
        return operands[0]
    flat: List[Any] = []
    for operand in operands:
        if isinstance(operand, dict) and operand.get('type') == 'expression' and operand.get('op') == op:
            flat.extend(operand['operands'])
        else:
            flat.append(operand)
    return {'type': 'expression', 'op': op, 'operands': flat}


# WS6-D D2-L1 bounded-expression constants (COMMISSION-02 §9 "Bounded
# evaluation complexity"; LANG-D06). Recorded per the design package's
# "proposed constants recorded at implementation" note. Depth counts nested
# expression nodes; operand count is total operand occurrences.
MAX_EXPRESSION_DEPTH = 8
MAX_EXPRESSION_OPERANDS = 32


def _check_expression_complexity(node: Any) -> None:
    """Fail-closed bound on authored expression complexity.

    Deterministic pre-evaluation guard: exceeding either ceiling is an explicit
    parse-time failure (``expression.complexity_exceeded`` class), never a
    silent acceptance or a runtime abort.
    """
    if not isinstance(node, dict):
        return
    max_depth = 0
    operand_count = 0
    stack: List[Tuple[Any, int]] = [(node, 0)]
    while stack:
        current, depth = stack.pop()
        if not isinstance(current, dict):
            continue
        if current.get('type') == 'expression':
            depth += 1
            max_depth = max(max_depth, depth)
            operands = current.get('operands')
            if isinstance(operands, list):
                operand_count += len(operands)
                for operand in operands:
                    stack.append((operand, depth))
        elif current.get('type') == 'reference':
            # WS-LE LE-M1: computed-index operands are themselves visited
            # expressions carried on the reference operand; aggregate them
            # into the same deterministic depth/operand ceilings so nesting
            # through index operands cannot exceed the bounds.
            index_operands = current.get('index_operands')
            if isinstance(index_operands, list):
                for index_operand in index_operands:
                    if index_operand is not None:
                        stack.append((index_operand, depth))
    if max_depth > MAX_EXPRESSION_DEPTH:
        raise ChordParseError(
            f"expression complexity exceeded: nesting depth {max_depth} "
            f"exceeds the maximum {MAX_EXPRESSION_DEPTH} "
            "(expression.complexity_exceeded)"
        )
    if operand_count > MAX_EXPRESSION_OPERANDS:
        raise ChordParseError(
            f"expression complexity exceeded: operand count {operand_count} "
            f"exceeds the maximum {MAX_EXPRESSION_OPERANDS} "
            "(expression.complexity_exceeded)"
        )


def _validate_literal_index_text(text: str) -> None:
    """Validate a literal bracket-index token (LANG-AP27/AP32, L5-AC05).

    A literal ordinal index must be a non-negative integer literal. Fractional
    (``[0.5]``), signed and empty forms are malformed and fail at parse time;
    canonical-zero check (leading zeros, ``[01]``) remains a validator-level
    code (``reference.index_leading_zero``) so the parse/validate split stays
    aligned with the accepted D2 design (parse accepts NUMBER_LITERAL text;
    validation rejects non-canonical integers).
    """
    if not re.fullmatch(r"[0-9]+", text or ""):
        raise ChordParseError(
            f"malformed literal index {text!r}: a bracket ordinal index must be "
            "a non-negative integer (zero-based); fractional, signed and "
            "non-integer indices are rejected explicitly"
        )


def _extract_interpolation_reference_nodes(content: str) -> List[Dict[str, Any]]:
    refs: List[Dict[str, Any]] = []
    pattern = r'\$\{([^}]*?)\}|\{\{([^}]*?)\}\}'
    for match in re.finditer(pattern, content):
        interp_content = match.group(1) if match.group(1) is not None else match.group(2)
        interp_content = interp_content.strip()
        if ':' in interp_content:
            ref_str = interp_content.split(':', 1)[0].strip()
        else:
            ref_str = interp_content
        if ref_str:
            refs.append(_reference_node_from_string(ref_str))
    return refs


def _parse_heredoc_token(text: str) -> Dict[str, Any]:
    # Current grammar token shape:
    # <<TERMINATOR\n
    #   ...content...
    # TERMINATOR
    m = re.match(
        r'^<<(?P<start>[A-Z_][A-Z0-9_]*)\r?\n(?P<body>.*)\r?\n[ \t]*(?P<end>[A-Z_][A-Z0-9_]*)$',
        text,
        re.DOTALL,
    )

    if not m:
        return {
            'type': 'heredoc',
            'tag': None,
            'raw': False,
            'terminator': 'EOF',
            'content': text,
            'interpolations': _extract_interpolation_reference_nodes(text),
        }

    start_term = m.group('start')
    content = m.group('body')

    return {
        'type': 'heredoc',
        'tag': None,
        'raw': False,
        'terminator': start_term,
        'content': content,
        'interpolations': _extract_interpolation_reference_nodes(content),
    }


def _ast_to_data(value: Any) -> Any:
    if isinstance(value, ASTNode):
        return value.to_dict()
    if isinstance(value, list):
        return [_ast_to_data(item) for item in value]
    if isinstance(value, dict):
        return {key: _ast_to_data(item) for key, item in value.items()}
    return value


@dataclass(slots=True)
class ASTNode:
    def to_dict(self) -> Dict[str, Any]:
        return {
            field_name: _ast_to_data(getattr(self, field_name))
            for field_name in self.__dataclass_fields__
        }


@dataclass(slots=True)
class NameVersionAST(ASTNode):
    name: str
    version: str


@dataclass(slots=True)
class AssemblyRef(ASTNode):
    alias: str
    name: str
    version: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            'as': self.alias,
            'name': {'name': self.name, 'version': self.version},
        }


@dataclass(slots=True)
class RoutingAST(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class ProviderConfigAST(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class MemoryConfigAST(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class SafetyConfigAST(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class ExecutionFlagsAST(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class DependencyAST(ASTNode):
    dependency_type: str
    name: str
    version: str
    alias: str
    # WS6-D D2 (IMP-02/IMP-03): predicate-filtered uses and versioned
    # selection-policy carriage. None for classic (unfiltered) entries so the
    # to_dict shape of pre-existing fixtures is unchanged; when present the IR
    # builder fail-closes until the D2-L2 runtime contract is accepted.
    predicate: Any | None = None
    select_policy: str | None = None

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {
            'type': self.dependency_type,
            'name': {'name': self.name, 'version': self.version},
            'as': self.alias,
        }
        if self.predicate is not None:
            result['predicate'] = _ast_to_data(self.predicate)
        if self.select_policy is not None:
            result['select_policy'] = self.select_policy
        return result


@dataclass(slots=True)
class MetadataAST(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class UseProfileFieldNode(ASTNode):
    profile: str

    def to_dict(self) -> Dict[str, Any]:
        return {'use_profile': self.profile}


@dataclass(slots=True)
class IdentityBlockNode(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class GovernanceBlockNode(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class CompatibilityBlockNode(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class OutputsBlockNode(ASTNode):
    values: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return _ast_to_data(self.values)


@dataclass(slots=True)
class ProfileDeclNode(ASTNode):
    name: str
    version: str
    body: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'profile_decl',
            'name': {'name': self.name, 'version': self.version},
            'body': _ast_to_data(self.body),
        }


@dataclass(slots=True)
class PostureDeclNode(ASTNode):
    name: str
    version: str
    body: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'posture_decl',
            'name': {'name': self.name, 'version': self.version},
            'body': _ast_to_data(self.body),
        }


@dataclass(slots=True)
class ScalarAST(ASTNode):
    value: Any

    def to_dict(self) -> Any:
        return _ast_to_data(self.value)


@dataclass(slots=True)
class ResourceCategoryAST(ASTNode):
    name: str
    entries: Dict[str, ScalarAST]

    def to_dict(self) -> Dict[str, Any]:
        return {key: value.to_dict() for key, value in self.entries.items()}


@dataclass(slots=True)
class ResourcesAST(ASTNode):
    categories: Dict[str, ResourceCategoryAST]

    def to_dict(self) -> Dict[str, Any]:
        return {key: value.to_dict() for key, value in self.categories.items()}


@dataclass(slots=True)
class IngressEntryAST(ASTNode):
    name: str
    fields: Dict[str, ScalarAST]

    def to_dict(self) -> Dict[str, Any]:
        return {key: value.to_dict() for key, value in self.fields.items()}


@dataclass(slots=True)
class IngressAST(ASTNode):
    entries: Dict[str, IngressEntryAST]

    def to_dict(self) -> Dict[str, Any]:
        return {key: value.to_dict() for key, value in self.entries.items()}


@dataclass(slots=True)
class ArtifactPatternAST(ASTNode):
    kind: str
    pattern: str

    def to_dict(self) -> str:
        return self.pattern


@dataclass(slots=True)
class AllowAST(ASTNode):
    patterns: Dict[str, Union[ArtifactPatternAST, List[ArtifactPatternAST]]]

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {}
        for kind, patterns in self.patterns.items():
            if isinstance(patterns, list):
                result[kind] = [pattern.to_dict() for pattern in patterns]
            else:
                result[kind] = patterns.to_dict()
        return result


@dataclass(slots=True)
class DenyAST(ASTNode):
    patterns: Dict[str, Union[ArtifactPatternAST, List[ArtifactPatternAST]]]

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {}
        for kind, patterns in self.patterns.items():
            if isinstance(patterns, list):
                result[kind] = [pattern.to_dict() for pattern in patterns]
            else:
                result[kind] = patterns.to_dict()
        return result


@dataclass(slots=True)
class RegistryOverlayAST(ASTNode):
    entries: Dict[str, ScalarAST]

    def to_dict(self) -> Dict[str, Any]:
        return {key: value.to_dict() for key, value in self.entries.items()}


@dataclass(slots=True)
class RunChorusAST(ASTNode):
    name: str
    version: str

    def to_dict(self) -> Dict[str, Any]:
        return {'chorus': f'{self.name}@{self.version}'}


@dataclass(slots=True)
class StageGovernanceAST(ASTNode):
    policy: str
    profile: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            'policy': self.policy,
            'profile': self.profile,
        }


@dataclass(slots=True)
class ParallelQualifierAST(ASTNode):
    invocations: List[InvocationAST] = field(default_factory=list)
    timeout_ms: int | None = None
    timeout_mode: str | None = None
    strategy: str | None = None  # J.3: > parallel strategy <name>

    def to_dict(self) -> Dict[str, Any]:
        result = {
            'type': 'parallel',
            'invocations': [inv.to_dict() for inv in self.invocations],
        }
        if self.timeout_ms is not None:
            result['timeout_ms'] = self.timeout_ms
        if self.timeout_mode is not None:
            result['timeout_mode'] = self.timeout_mode
        if self.strategy is not None:
            result['strategy'] = self.strategy
        return result


@dataclass(slots=True)
class StrategyQualifierAST(ASTNode):
    name: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'strategy',
            'name': self.name,
        }


@dataclass(slots=True)
class BarrierQualifierAST(ASTNode):
    stage: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'barrier',
            'stage': self.stage,
        }


@dataclass(slots=True)
class DeterministicQualifierAST(ASTNode):
    def to_dict(self) -> Dict[str, Any]:
        return {'type': 'deterministic'}


@dataclass(slots=True)
class WaitQualifierAST(ASTNode):
    stages: List[str] = field(default_factory=list)
    # RC-WS4-6: optional Level-S timeout authoring (> wait ... timeout <dur> <mode>)
    timeout_ms: int | None = None
    timeout_mode: str | None = None

    def to_dict(self) -> Dict[str, Any]:
        result = {
            'type': 'wait',
            'stages': self.stages,
        }
        if self.timeout_ms is not None:
            result['timeout_ms'] = self.timeout_ms
        if self.timeout_mode is not None:
            result['timeout_mode'] = self.timeout_mode
        return result


@dataclass(slots=True)
class AggregateQualifierAST(ASTNode):
    # RC-WS4-6: optional Level-S timeout authoring (> aggregate timeout <dur> <mode>)
    timeout_ms: int | None = None
    timeout_mode: str | None = None
    # RC-FCP-1: optional Level-S strategy authoring (> aggregate strategy <name>)
    strategy: str | None = None

    def to_dict(self) -> Dict[str, Any]:
        result = {'type': 'aggregate'}
        if self.timeout_ms is not None:
            result['timeout_ms'] = self.timeout_ms
        if self.timeout_mode is not None:
            result['timeout_mode'] = self.timeout_mode
        if self.strategy is not None:
            result['strategy'] = self.strategy
        return result


@dataclass(slots=True)
class InvocationAST(ASTNode):
    target: str
    kind: str | None = None  # Explicit invocation-level type prefix, or None (implicit CapitalCase)
    arguments: Dict[str, Any] = field(default_factory=dict)
    source_order: int = 0
    # WS6-C: authored stage-member alias (persona X@v as alias). None for unaliased rows.
    alias: str | None = None

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {
            'target': self.target,
            'arguments': _ast_to_data(self.arguments),
            'source_order': self.source_order,
        }
        if self.kind is not None:
            result['kind'] = self.kind
        if self.alias is not None:
            result['alias'] = self.alias
        return result


@dataclass(slots=True)
class TransitionAST(ASTNode):
    kind: str
    target_stage: str
    predicate: Any | None = None
    source_order: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            'kind': self.kind,
            'target_stage': self.target_stage,
            'predicate': _ast_to_data(self.predicate),
            'source_order': self.source_order,
        }


@dataclass(slots=True)
class WithBlockAST(ASTNode):
    target: str  # Persona name or "all"
    invocations: List[InvocationAST] = field(default_factory=list)
    source_order: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'with_block',
            'target': self.target,
            'invocations': [_ast_to_data(inv) for inv in self.invocations],
            'source_order': self.source_order,
        }


@dataclass(slots=True)
class ForEachAST(ASTNode):
    """WS-LE LE-M3: bounded ``for each <item> [, <ordinal>] in <expr> { ... }``.

    The collection is carried as a typed expression operand dict (the same
    carriage the D2 binding/conditional expressions use) so the IR builder
    resolves it through the single WS-3-rooted reference architecture. The
    body admits invocations, bindings and nested for-each statements only
    (grammar-fail-closed: transitions, with, as and conditionals are not
    loop-admissible). ``ordinal_name`` is present in the serialised dict only
    when the authored form carries the optional second identifier
    (add-only carriage, LE-M2 kind-key precedent).
    """

    item_name: str
    collection: Any
    body: List[Union[InvocationAST, BindingDeclAST, 'ForEachAST']] = field(default_factory=list)
    ordinal_name: str | None = None
    source_order: int = 0

    def to_dict(self) -> Dict[str, Any]:
        d = {
            'type': 'foreach_block',
            'item_name': self.item_name,
            'collection': _ast_to_data(self.collection),
            'body': [_ast_to_data(item) for item in self.body],
            'source_order': self.source_order,
        }
        if self.ordinal_name is not None:
            d['ordinal_name'] = self.ordinal_name
        return d


@dataclass(slots=True)
class AsBlockAST(ASTNode):
    """J.3 (4A/4B): block-level typing anchor `as tool { ... }`.

    Invocations inside the block inherit ``type`` unless they carry an explicit
    invocation-level prefix.
    """

    type: str  # tool | persona | cluster | memory | custom
    invocations: List[InvocationAST] = field(default_factory=list)
    source_order: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            'type': 'as_block',
            'block_type': self.type,
            'invocations': [_ast_to_data(inv) for inv in self.invocations],
            'source_order': self.source_order,
        }


@dataclass(slots=True)
class BindingDeclAST(ASTNode):
    """WS6-D D2 (IMP-04): immutable lexical binding ``let name = expression``.

    WS-LE LE-M2: the same grammar row also carries ``define name = expression``
    — immutable execution-scoped single-assignment publication. ``kind``
    distinguishes the two authored constructs ('let' | 'define'); the default
    preserves every pre-existing ``let`` shape byte-identically and the
    serialised dict carries the ``kind`` key only when it is ``'define'``
    (add-only carriage, else-branch precedent).

    The binding value is carried as a typed expression operand dict (literal /
    reference / expression) so the IR builder can detect and fail-close on
    bindings until the D2-L3 runtime contract is accepted.
    """

    name: str
    value: Any
    source_order: int = 0
    kind: str = 'let'

    def to_dict(self) -> Dict[str, Any]:
        d = {
            'type': 'binding_decl',
            'name': self.name,
            'value': _ast_to_data(self.value),
            'source_order': self.source_order,
        }
        # WS-LE LE-M2: add-only kind carriage — lets keep their historical
        # dict shape exactly; defines carry the explicit authored kind.
        if self.kind == 'define':
            d['kind'] = 'define'
        return d


@dataclass(slots=True)
class BranchBlockAST(ASTNode):
    """WS6-D D2 (IMP-07): one branch body of an if/else conditional."""

    statements: List[Union[InvocationAST, BindingDeclAST, 'ConditionalAST']] = field(default_factory=list)

    def to_dict(self) -> List[Dict[str, Any]]:
        return [_ast_to_data(statement) for statement in self.statements]


@dataclass(slots=True)
class ConditionalAST(ASTNode):
    """WS6-D D2 (IMP-07): stage-level ``if expression { ... } else { ... }``.

    Branch bodies admit only invocations, bindings and nested conditionals —
    goto/when/on_error/with/as are excluded at grammar level (LANG-D07).
    Carried fail-closed until the D2-L4 runtime contract is accepted.
    """

    condition: Any
    then_branch: BranchBlockAST
    else_branch: BranchBlockAST | None = None
    source_order: int = 0

    def to_dict(self) -> Dict[str, Any]:
        result: Dict[str, Any] = {
            'type': 'if_statement',
            'condition': _ast_to_data(self.condition),
            'then_branch': self.then_branch.to_dict(),
            'source_order': self.source_order,
        }
        if self.else_branch is not None:
            result['else_branch'] = self.else_branch.to_dict()
        return result


@dataclass(slots=True)
class StageAST(ASTNode):
    name: str
    governance: StageGovernanceAST | None = None
    qualifier: Union[ParallelQualifierAST, WaitQualifierAST, AggregateQualifierAST, BarrierQualifierAST, DeterministicQualifierAST, None] = None
    body: List[Union[InvocationAST, TransitionAST, WithBlockAST, AsBlockAST, BindingDeclAST, ConditionalAST, ForEachAST]] = field(default_factory=list)
    source_order: int = 0
    stage_type: str | None = None  # J.3 (4A/4B): explicit stage-level typing anchor `stage Name : tool`

    def to_dict(self) -> Dict[str, Any]:
        invocations: List[Dict[str, Any]] = []
        transitions: List[Dict[str, Any]] = []
        with_blocks: List[Dict[str, Any]] = []
        as_blocks: List[Dict[str, Any]] = []
        binding_decls: List[Dict[str, Any]] = []
        if_statements: List[Dict[str, Any]] = []
        foreach_blocks: List[Dict[str, Any]] = []
        for item in self.body:
            if isinstance(item, InvocationAST):
                invocations.append(item.to_dict())
            elif isinstance(item, TransitionAST):
                transitions.append(item.to_dict())
            elif isinstance(item, WithBlockAST):
                with_blocks.append(item.to_dict())
            elif isinstance(item, AsBlockAST):
                as_blocks.append(item.to_dict())
            elif isinstance(item, BindingDeclAST):
                binding_decls.append(item.to_dict())
            elif isinstance(item, ConditionalAST):
                if_statements.append(item.to_dict())
            elif isinstance(item, ForEachAST):
                foreach_blocks.append(item.to_dict())

        result = {
            'name': self.name,
            'source_order': self.source_order,
            'invocations': invocations,
            'transitions': transitions,
            'with_blocks': with_blocks,
            'as_blocks': as_blocks,
            'binding_decls': binding_decls,
            'if_statements': if_statements,
            'foreach_blocks': foreach_blocks,
            'governance': self.governance.to_dict() if self.governance is not None else None,
        }
        if self.stage_type is not None:
            result['stage_type'] = self.stage_type
        
        if self.qualifier is not None:
            result['qualifier'] = self.qualifier.to_dict()
        
        return result


@dataclass(slots=True)
class ChorusDecl(ASTNode):
    name: str
    version: str
    assemblies: List[AssemblyRef] = field(default_factory=list)
    routing: Optional[RoutingAST] = None
    providers: Optional[ProviderConfigAST] = None
    memory: Optional[MemoryConfigAST] = None
    safety: Optional[SafetyConfigAST] = None
    execution: Optional[ExecutionFlagsAST] = None
    uses: List[DependencyAST] = field(default_factory=list)
    metadata: Optional[MetadataAST] = None
    governance: Optional[GovernanceBlockNode] = None
    compatibility: Optional[CompatibilityBlockNode] = None
    use_profile: Optional[UseProfileFieldNode] = None

    def to_dict(self) -> Dict[str, Any]:
        body: List[Dict[str, Any]] = []
        if self.assemblies:
            body.append({'assemblies': _ast_to_data(self.assemblies)})
        if self.routing is not None:
            body.append({'routing': self.routing.to_dict()})
        if self.providers is not None:
            body.append({'providers': self.providers.to_dict()})
        if self.memory is not None:
            body.append({'memory': self.memory.to_dict()})
        if self.safety is not None:
            body.append({'safety': self.safety.to_dict()})
        if self.execution is not None:
            body.append({'execution': self.execution.to_dict()})
        if self.uses:
            body.append({'uses': _ast_to_data(self.uses)})
        if self.metadata is not None:
            body.append({'metadata': self.metadata.to_dict()})
        if self.governance is not None:
            body.append({'governance': self.governance.to_dict()})
        if self.compatibility is not None:
            body.append({'compatibility': self.compatibility.to_dict()})
        if self.use_profile is not None:
            body.append(self.use_profile.to_dict())
        return {
            'type': 'chorus',
            'name': {'name': self.name, 'version': self.version},
            'body': body,
        }


@dataclass(slots=True)
class ScenaDecl(ASTNode):
    name: str
    version: str
    extends: Optional[Dict[str, str]] = None
    resources: Optional[ResourcesAST] = None
    providers: Optional[ProviderConfigAST] = None
    memory: Optional[MemoryConfigAST] = None
    safety: Optional[SafetyConfigAST] = None
    ingress: Optional[IngressAST] = None
    allow: Optional[AllowAST] = None
    deny: Optional[DenyAST] = None
    registry: Optional[RegistryOverlayAST] = None
    run: Optional[RunChorusAST] = None
    stages: List[StageAST] = field(default_factory=list)
    uses: List[DependencyAST] = field(default_factory=list)
    metadata: Optional[MetadataAST] = None
    governance: Optional[GovernanceBlockNode] = None
    compatibility: Optional[CompatibilityBlockNode] = None
    outputs: Optional[OutputsBlockNode] = None

    def to_dict(self) -> Dict[str, Any]:
        body: List[Dict[str, Any]] = []
        if self.resources is not None:
            body.append({'resources': self.resources.to_dict()})
        if self.providers is not None:
            body.append({'providers': self.providers.to_dict()})
        if self.memory is not None:
            body.append({'memory': self.memory.to_dict()})
        if self.safety is not None:
            body.append({'safety': self.safety.to_dict()})
        if self.ingress is not None:
            body.append({'ingress': self.ingress.to_dict()})
        if self.allow is not None:
            body.append({'allow': self.allow.to_dict()})
        if self.deny is not None:
            body.append({'deny': self.deny.to_dict()})
        if self.registry is not None:
            body.append({'registry': self.registry.to_dict()})
        if self.run is not None:
            body.append({'run': self.run.to_dict()})
        if self.stages:
            body.append({'stages': [stage.to_dict() for stage in self.stages]})
        if self.uses:
            body.append({'uses': _ast_to_data(self.uses)})
        if self.metadata is not None:
            body.append({'metadata': self.metadata.to_dict()})
        if self.governance is not None:
            body.append({'governance': self.governance.to_dict()})
        if self.compatibility is not None:
            body.append({'compatibility': self.compatibility.to_dict()})
        if self.outputs is not None:
            body.append({'outputs': self.outputs.to_dict()})
        result = {
            'type': 'scena',
            'name': {'name': self.name, 'version': self.version},
            'body': body,
        }
        if self.extends is not None:
            result['extends'] = f"{self.extends['name']}@{self.extends['version']}"
        return result


_DURATION_MULTIPLIERS_MS = {"ms": 1, "s": 1000, "m": 60000, "h": 3600000}
_DURATION_RE = re.compile(r"^([0-9]+)(ms|s|m|h)$")


def _timeout_fields_from_clause(timeout_ctx: Any) -> tuple[int | None, str | None]:
    """Extract (timeout_ms, timeout_mode) from a grammar timeoutClause context.

    RC-WS4-6: shared by the wait and aggregate Level-S qualifier visitors,
    mirroring the parallel-qualifier extraction contract. Returns (None, None)
    when no timeout clause is present.
    """
    if timeout_ctx is None:
        return (None, None)

    # Duration is a fused integer+unit token ("500ms", "30s", "2m", "5h");
    # normalized to milliseconds for the IR.
    timeout_ms = _duration_literal_to_ms(timeout_ctx.DURATION_LITERAL().getText())

    timeout_mode: str | None = None
    mode_ctx = timeout_ctx.timeoutMode()
    if mode_ctx is not None:
        if mode_ctx.CONTINUE():
            timeout_mode = "continue"
        elif mode_ctx.PARTIAL():
            timeout_mode = "partial"
        elif mode_ctx.FREEZE():
            timeout_mode = "freeze"
    return (timeout_ms, timeout_mode)


def _duration_literal_to_ms(text: str) -> int:
    """Convert a Chord duration literal (e.g. "500ms", "30s", "2m", "5h") to milliseconds.

    Integer arithmetic only: every surface unit maps exactly into the
    millisecond IR representation, so no float rounding is involved.
    """
    match = _DURATION_RE.match(text)
    if match is None:
        raise ChordParseError(
            f"invalid timeout duration {text!r}: expected a positive integer "
            "followed by a unit of ms, s, m, or h (e.g. 500ms, 30s, 2m, 5h)"
        )
    value = int(match.group(1))
    if value == 0:
        raise ChordParseError(
            f"invalid timeout duration {text!r}: timeout must be greater than zero"
        )
    return value * _DURATION_MULTIPLIERS_MS[match.group(2)]


class ASTBuilder(ChordVisitor):
    """Visitor that builds a JSON-friendly AST from the Chord parse tree."""

    def visitChordFile(self, ctx: ChordParser.ChordFileContext) -> Dict[str, Any]:
        return {
            'type': 'chord_file',
            'declarations': [self.visit(x) for x in ctx.topLevelDecl() if x is not None],
        }

    def visitTopLevelDecl(self, ctx: ChordParser.TopLevelDeclContext) -> Any:
        for child in ctx.getChildren():
            # topLevelDecl has exactly one nonterminal child
            value = self.visit(child)
            if value is not None:
                return value
        return None

    def _body_node(self, kind: str, nameWithVersionCtx, bodyCtx) -> Dict[str, Any]:
        return {
            'type': kind,
            'name': self.visit(nameWithVersionCtx),
            'body': self.visit(bodyCtx),
        }

    def visitPersonaCognitionDecl(self, ctx: ChordParser.PersonaCognitionDeclContext):
        return self._body_node('persona_cognition', ctx.nameWithVersion(), ctx.personaCognitionBody())

    def visitPersonaConfigDecl(self, ctx: ChordParser.PersonaConfigDeclContext):
        return self._body_node('persona_config', ctx.nameWithVersion(), ctx.personaConfigBody())
    def visitPersonaDecl(self, ctx: ChordParser.PersonaDeclContext):
        name_ref = self.visit(ctx.nameWithVersion())
        body = self.visit(ctx.personaBody())
        return {
            'type': 'persona',
            'name': name_ref,
            'body': body,
        }

    def visitPersonaBody(self, ctx: ChordParser.PersonaBodyContext):
        body: Dict[str, Any] = {}
        for section in ctx.personaSection():
            value = self.visit(section)
            if value is None:
                continue
            key, section_value = value
            body[key] = section_value
        return body

    def visitPersonaSection(self, ctx: ChordParser.PersonaSectionContext):
        if ctx.COGNITION() is not None:
            return ('cognition', self.visit(ctx.personaCognitionBody()))
        if ctx.CONFIG() is not None:
            return ('config', self.visit(ctx.personaConfigBody()))
        if ctx.INHERITANCE() is not None:
            return ('inheritance', self.visit(ctx.personaInheritanceBody()))
        if ctx.VISIBILITY() is not None:
            return ('visibility', self.visit(ctx.personaVisibilityBody()))
        if ctx.IMPORTS() is not None:
            return ('imports', self.visit(ctx.personaImportsBody()))
        if ctx.USES() is not None:
            return ('uses', self.visit(ctx.personaUsesBody()))
        if ctx.OVERRIDES() is not None:
            return ('overrides', self.visit(ctx.personaOverridesBody()))
        if ctx.CAPABILITIES() is not None:
            return ('capabilities', self.visit(ctx.personaCapabilitiesBody()))
        return None

    def visitPersonaInheritanceBody(self, ctx: ChordParser.PersonaInheritanceBodyContext):
        return [self.visit(x) for x in ctx.nameWithVersion()]

    def visitPersonaVisibilityBody(self, ctx: ChordParser.PersonaVisibilityBodyContext):
        key = ctx.IDENTIFIER().getText()
        value = _unquote_string(ctx.STRING_LITERAL().getText())
        return {key: value}

    def visitPersonaImportsBody(self, ctx: ChordParser.PersonaImportsBodyContext):
        return [self.visit(x) for x in ctx.nameWithVersion()]

    def visitPersonaUsesBody(self, ctx: ChordParser.PersonaUsesBodyContext):
        cognition: List[str] = []
        config: List[str] = []
        current: Optional[str] = None
        for child in ctx.getChildren():
            if isinstance(child, TerminalNode):
                if child.getSymbol().type == ChordParser.COGNITION:
                    current = 'cognition'
                elif child.getSymbol().type == ChordParser.CONFIG:
                    current = 'config'
            else:
                nv = self.visit(child)
                ref = f"{nv['name']}@{nv['version']}"
                if current == 'cognition':
                    cognition.append(ref)
                elif current == 'config':
                    config.append(ref)
        return {'cognition': cognition, 'config': config}

    def visitPersonaOverridesBody(self, ctx: ChordParser.PersonaOverridesBodyContext):
        overrides: List[Dict[str, Any]] = []
        for i in range(len(ctx.OVERRIDE())):
            nv = self.visit(ctx.nameWithVersion(i))
            mv = self.visit(ctx.mapValue(i))
            overrides.append({f"{nv['name']}@{nv['version']}": mv})
        return overrides

    def visitPersonaCapabilitiesBody(self, ctx: ChordParser.PersonaCapabilitiesBodyContext):
        return [_unquote_string(s.getText()) for s in ctx.STRING_LITERAL()]


    def visitClusterCognitionDecl(self, ctx: ChordParser.ClusterCognitionDeclContext):
        return self._body_node('cluster_cognition', ctx.nameWithVersion(), ctx.clusterCognitionBody())

    def visitClusterConfigDecl(self, ctx: ChordParser.ClusterConfigDeclContext):
        return self._body_node('cluster_config', ctx.nameWithVersion(), ctx.clusterConfigBody())

    def visitChorusDecl(self, ctx: ChordParser.ChorusDeclContext):
        name_ref = self.visit(ctx.nameWithVersion())
        chorus_body = self.visit(ctx.chorusBody())
        chorus_decl = ChorusDecl(
            name=name_ref['name'],
            version=name_ref['version'],
            assemblies=chorus_body.get('assemblies', []),
            routing=chorus_body.get('routing'),
            providers=chorus_body.get('providers'),
            memory=chorus_body.get('memory'),
            safety=chorus_body.get('safety'),
            execution=chorus_body.get('execution'),
            uses=chorus_body.get('uses', []),
            metadata=chorus_body.get('metadata'),
            governance=chorus_body.get('governance'),
            compatibility=chorus_body.get('compatibility'),
            use_profile=chorus_body.get('use_profile'),
        )
        return chorus_decl.to_dict()

    def visitScenaDecl(self, ctx: ChordParser.ScenaDeclContext):
        name_ref = self.visit(ctx.nameWithVersion(0))
        extends_ref = self.visit(ctx.nameWithVersion(1)) if ctx.nameWithVersion(1) else None
        scena_body = self.visit(ctx.scenaBody())
        scena_decl = ScenaDecl(
            name=name_ref['name'],
            version=name_ref['version'],
            extends=extends_ref,
            resources=scena_body.get('resources'),
            providers=scena_body.get('providers'),
            memory=scena_body.get('memory'),
            safety=scena_body.get('safety'),
            ingress=scena_body.get('ingress'),
            allow=scena_body.get('allow'),
            deny=scena_body.get('deny'),
            registry=scena_body.get('registry'),
            run=scena_body.get('run'),
            stages=scena_body.get('stages', []),
            uses=scena_body.get('uses', []),
            metadata=scena_body.get('metadata'),
            governance=scena_body.get('governance'),
            compatibility=scena_body.get('compatibility'),
            outputs=scena_body.get('outputs'),
        )
        return scena_decl.to_dict()

    def visitExpansionDecl(self, ctx: ChordParser.ExpansionDeclContext):
        return {
            'type': 'expansion',
            'category': self.visit(ctx.expansionCategory()),
            'name': self.visit(ctx.nameWithVersion()),
            'body': self.visit(ctx.expansionBody()),
        }

    def visitProfileDecl(self, ctx: ChordParser.ProfileDeclContext):
        name_ref = self.visit(ctx.nameWithVersion())
        node = ProfileDeclNode(
            name=name_ref['name'],
            version=name_ref['version'],
            body=self.visit(ctx.profileBody()),
        )
        return node.to_dict()

    def visitPostureDecl(self, ctx: ChordParser.PostureDeclContext):
        name_ref = self.visit(ctx.nameWithVersion())
        node = PostureDeclNode(
            name=name_ref['name'],
            version=name_ref['version'],
            body=self.visit(ctx.postureBody()),
        )
        return node.to_dict()

    def visitProfileBody(self, ctx: ChordParser.ProfileBodyContext):
        return self.visit(ctx.profileFieldList())

    def visitProfileFieldList(self, ctx: ChordParser.ProfileFieldListContext):
        return [v for v in (self.visit(x) for x in ctx.profileFieldDecl()) if v is not None]

    def visitProfileFieldDecl(self, ctx: ChordParser.ProfileFieldDeclContext):
        for child in ctx.getChildren():
            value = self.visit(child)
            if value is not None:
                return value
        return None

    def visitProfilePostureField(self, ctx: ChordParser.ProfilePostureFieldContext):
        return {'posture': _unquote_string(ctx.STRING_LITERAL().getText())}

    def visitPostureBody(self, ctx: ChordParser.PostureBodyContext):
        return self.visit(ctx.postureFieldList())

    def visitPostureFieldList(self, ctx: ChordParser.PostureFieldListContext):
        return [v for v in (self.visit(x) for x in ctx.postureFieldDecl()) if v is not None]

    def visitPostureFieldDecl(self, ctx: ChordParser.PostureFieldDeclContext):
        for child in ctx.getChildren():
            value = self.visit(child)
            if value is not None:
                return value
        return None

    def visitPostureRequiresField(self, ctx: ChordParser.PostureRequiresFieldContext):
        return {'requires': self.visit(ctx.mapValue())}

    def visitPostureForbidsField(self, ctx: ChordParser.PostureForbidsFieldContext):
        return {'forbids': self.visit(ctx.mapValue())}

    def visitPostureDefaultsField(self, ctx: ChordParser.PostureDefaultsFieldContext):
        return {'defaults': self.visit(ctx.mapValue())}

    def visitPostureCompatibilityField(self, ctx: ChordParser.PostureCompatibilityFieldContext):
        return {'compatibility': CompatibilityBlockNode(self.visit(ctx.mapValue())).to_dict()}

    def visitAssemblyDecl(self, ctx: ChordParser.AssemblyDeclContext):
        name_ref = self.visit(ctx.nameWithVersion(0))
        extends_ref = self.visit(ctx.nameWithVersion(1)) if ctx.nameWithVersion(1) else None
        
        extends_str = f"{extends_ref['name']}@{extends_ref['version']}" if extends_ref else None
        
        return {
            'type': 'assembly',
            'name': name_ref,
            'extends': extends_str,
            'body': self.visit(ctx.assemblyBody()),
        }

    def visitPersonaCognitionBody(self, ctx: ChordParser.PersonaCognitionBodyContext):
        return self.visit(ctx.personaCognitionFieldList())

    def visitPersonaConfigBody(self, ctx: ChordParser.PersonaConfigBodyContext):
        return self.visit(ctx.personaConfigFieldList())

    def visitClusterCognitionBody(self, ctx: ChordParser.ClusterCognitionBodyContext):
        return self.visit(ctx.clusterFieldList())

    def visitClusterConfigBody(self, ctx: ChordParser.ClusterConfigBodyContext):
        return self.visit(ctx.clusterFieldList())

    def visitChorusBody(self, ctx: ChordParser.ChorusBodyContext):
        chorus_body: Dict[str, Any] = {}
        for section in ctx.chorusSection():
            section_value = self.visit(section)
            if section_value is None:
                continue
            key, value = section_value
            chorus_body[key] = value
        return chorus_body

    def visitAssemblyBody(self, ctx: ChordParser.AssemblyBodyContext):
        return self.visit(ctx.assemblyFieldList())

    def visitExpansionBody(self, ctx: ChordParser.ExpansionBodyContext):
        return self.visit(ctx.expansionFieldList())

    def visitPersonaCognitionFieldList(self, ctx: ChordParser.PersonaCognitionFieldListContext):
        return [self.visit(x) for x in ctx.personaCognitionField()]

    def visitPersonaConfigFieldList(self, ctx: ChordParser.PersonaConfigFieldListContext):
        return [self.visit(x) for x in ctx.personaConfigField()]

    def visitClusterFieldList(self, ctx: ChordParser.ClusterFieldListContext):
        return [self.visit(x) for x in ctx.clusterField()]

    def visitAssemblyFieldList(self, ctx: ChordParser.AssemblyFieldListContext):
        return [v for v in (self.visit(x) for x in ctx.assemblyField()) if v is not None]

    def visitExpansionFieldList(self, ctx: ChordParser.ExpansionFieldListContext):
        return [v for v in (self.visit(x) for x in ctx.expansionField()) if v is not None]

    def visitExpansionField(self, ctx: ChordParser.ExpansionFieldContext):
        if ctx.expansionUsesField() is not None:
            return self.visit(ctx.expansionUsesField())
        if ctx.expansionMapField() is not None:
            return self.visit(ctx.expansionMapField())
        return None

    def visitExpansionMapField(self, ctx: ChordParser.ExpansionMapFieldContext):
        return self.visit(ctx.mapEntry())

    def visitExpansionUsesField(self, ctx: ChordParser.ExpansionUsesFieldContext):
        return {'uses': self.visit(ctx.expansionUsesBlock())}

    def visitExpansionUsesBlock(self, ctx: ChordParser.ExpansionUsesBlockContext):
        return [self.visit(x) for x in ctx.expansionUseEntry()]

    def visitExpansionUseEntry(self, ctx: ChordParser.ExpansionUseEntryContext):
        alias = ctx.IDENTIFIER().getText() if ctx.IDENTIFIER() is not None else None
        name_ref = self.visit(ctx.nameWithVersion())
        return {
            'category': self.visit(ctx.expansionCategory()),
            'name': name_ref.get('name'),
            'version': name_ref.get('version'),
            'as': alias,
        }

    def visitExpansionCategory(self, ctx: ChordParser.ExpansionCategoryContext):
        return ctx.getText()

    def _dependency_ast_from_uses_entry(self, ctx: ChordParser.UsesEntryContext) -> DependencyAST:
        name_ref = self.visit(ctx.nameWithVersion())
        return DependencyAST(
            dependency_type=ctx.getChild(0).getText(),
            name=name_ref['name'],
            version=name_ref['version'],
            alias=ctx.IDENTIFIER().getText(),
            predicate=self.visitPredicateClause(ctx.predicateClause()) if ctx.predicateClause() is not None else None,
            select_policy=self.visitPolicyClause(ctx.policyClause()) if ctx.policyClause() is not None else None,
        )

    def visitChorusSection(self, ctx: ChordParser.ChorusSectionContext):
        for child in ctx.getChildren():
            value = self.visit(child)
            if value is not None:
                return value
        return None

    def visitScenaBody(self, ctx: ChordParser.ScenaBodyContext):
        scena_body: Dict[str, Any] = {}
        stages: List[StageAST] = []
        stage_order = 0
        for section in ctx.scenaSection():
            value = self.visit(section)
            if value is None:
                continue
            key, section_value = value
            if key == 'stage':
                if isinstance(section_value, StageAST):
                    section_value.source_order = stage_order
                    stages.append(section_value)
                    stage_order += 1
                continue
            scena_body[key] = section_value
        if stages:
            scena_body['stages'] = stages
        return scena_body

    def visitScenaSection(self, ctx: ChordParser.ScenaSectionContext):
        for child in ctx.getChildren():
            value = self.visit(child)
            if value is not None:
                return value
        return None

    def visitScenaResourcesBlock(self, ctx: ChordParser.ScenaResourcesBlockContext):
        # Parse resource categories (compute, memory, gpu, etc.)
        categories: Dict[str, ResourceCategoryAST] = {}
        for category_ctx in ctx.scenaResourceCategory():
            category_name = self.visit(category_ctx.scenaResourceCategoryName())
            category_entries: Dict[str, ScalarAST] = {}
            for entry_ctx in category_ctx.scenaResourceEntry():
                field_name = self.visit(entry_ctx.mapKey())
                field_value = self.visit(entry_ctx.primitiveValue())
                category_entries[field_name] = ScalarAST(field_value)
            categories[category_name] = ResourceCategoryAST(
                name=category_name,
                entries=category_entries,
            )
        return ('resources', ResourcesAST(categories=categories))

    def visitScenaProvidersBlock(self, ctx: ChordParser.ScenaProvidersBlockContext):
        # Parse provider entries
        providers_dict = {}
        for entry_ctx in ctx.scenaProviderEntry():
            provider_name = self.visit(entry_ctx.mapKey())
            provider_value = self.visit(entry_ctx.mapValue())
            providers_dict[provider_name] = provider_value
        return ('providers', ProviderConfigAST(providers_dict))

    def visitScenaMemoryBlock(self, ctx: ChordParser.ScenaMemoryBlockContext):
        # Parse memory entries
        memory_dict = {}
        for entry_ctx in ctx.scenaMemoryEntry():
            entry_name = self.visit(entry_ctx.mapKey())
            entry_value = self.visit(entry_ctx.mapValue())
            memory_dict[entry_name] = entry_value
        return ('memory', MemoryConfigAST(memory_dict))

    def visitScenaSafetyBlock(self, ctx: ChordParser.ScenaSafetyBlockContext):
        # Parse safety entries
        safety_dict = {}
        for entry_ctx in ctx.scenaSafetyEntry():
            entry_name = self.visit(entry_ctx.mapKey())
            entry_value = self.visit(entry_ctx.mapValue())
            safety_dict[entry_name] = entry_value
        return ('safety', SafetyConfigAST(safety_dict))

    def visitScenaIngressBlock(self, ctx: ChordParser.ScenaIngressBlockContext):
        # Parse ingress entries (each is a block with fields)
        entries: Dict[str, IngressEntryAST] = {}
        for entry_ctx in ctx.scenaIngressEntry():
            entry_name = self.visit(entry_ctx.mapKey())
            entry_fields: Dict[str, ScalarAST] = {}
            for field_ctx in entry_ctx.scenaIngressField():
                field_name = self.visit(field_ctx.mapKey())
                field_value = self.visit(field_ctx.primitiveValue())
                entry_fields[field_name] = ScalarAST(field_value)
            entries[entry_name] = IngressEntryAST(name=entry_name, fields=entry_fields)
        return ('ingress', IngressAST(entries=entries))

    def visitScenaAllowBlock(self, ctx: ChordParser.ScenaAllowBlockContext):
        # Parse artifact patterns
        allow_patterns: Dict[str, Union[ArtifactPatternAST, List[ArtifactPatternAST]]] = {}
        for pattern_ctx in ctx.scenaArtifactPattern():
            pattern_name = self.visit(pattern_ctx.mapKey())
            pattern_value = self.visit(pattern_ctx.scenaPatternValue())
            if isinstance(pattern_value, list):
                patterns: Union[ArtifactPatternAST, List[ArtifactPatternAST]] = [
                    ArtifactPatternAST(kind=pattern_name, pattern=str(value))
                    for value in pattern_value
                ]
            else:
                patterns = ArtifactPatternAST(kind=pattern_name, pattern=str(pattern_value))
            allow_patterns[pattern_name] = patterns
        return ('allow', AllowAST(patterns=allow_patterns))

    def visitScenaDenyBlock(self, ctx: ChordParser.ScenaDenyBlockContext):
        # Parse artifact patterns
        deny_patterns: Dict[str, Union[ArtifactPatternAST, List[ArtifactPatternAST]]] = {}
        for pattern_ctx in ctx.scenaArtifactPattern():
            pattern_name = self.visit(pattern_ctx.mapKey())
            pattern_value = self.visit(pattern_ctx.scenaPatternValue())
            if isinstance(pattern_value, list):
                patterns: Union[ArtifactPatternAST, List[ArtifactPatternAST]] = [
                    ArtifactPatternAST(kind=pattern_name, pattern=str(value))
                    for value in pattern_value
                ]
            else:
                patterns = ArtifactPatternAST(kind=pattern_name, pattern=str(pattern_value))
            deny_patterns[pattern_name] = patterns
        return ('deny', DenyAST(patterns=deny_patterns))

    def visitScenaRegistryBlock(self, ctx: ChordParser.ScenaRegistryBlockContext):
        # Parse registry entries
        registry_entries: Dict[str, ScalarAST] = {}
        for entry_ctx in ctx.scenaRegistryEntry():
            entry_name = self.visit(entry_ctx.mapKey())
            entry_value = self.visit(entry_ctx.primitiveValue())
            registry_entries[entry_name] = ScalarAST(entry_value)
        return ('registry', RegistryOverlayAST(entries=registry_entries))

    def visitScenaRunBlock(self, ctx: ChordParser.ScenaRunBlockContext):
        # Parse run block with chorus reference
        chorus_ref = self.visit(ctx.nameWithVersion())
        return (
            'run',
            RunChorusAST(
                name=chorus_ref['name'],
                version=chorus_ref['version'],
            ),
        )

    def visitScenaResourceCategoryName(self, ctx: ChordParser.ScenaResourceCategoryNameContext):
        return '.'.join(self.visit(part) for part in ctx.mapKey())

    def visitScenaPatternValue(self, ctx: ChordParser.ScenaPatternValueContext):
        if ctx.STRING_LITERAL():
            return _unquote_string(ctx.STRING_LITERAL().getText())
        if ctx.valueList():
            return self.visit(ctx.valueList())
        return ctx.getText()

    def visitScenaUsesField(self, ctx: ChordParser.ScenaUsesFieldContext):
        uses_block = ctx.usesBlock()
        return (
            'uses',
            [
                self._dependency_ast_from_uses_entry(entry)
                for entry in uses_block.usesEntry()
            ],
        )

    def visitScenaMetadataBlock(self, ctx: ChordParser.ScenaMetadataBlockContext):
        return ('metadata', MetadataAST(self.visit(ctx.mapValue())))

    def visitScenaGovernanceBlock(self, ctx: ChordParser.ScenaGovernanceBlockContext):
        return ('governance', GovernanceBlockNode(self.visit(ctx.mapValue())))

    def visitScenaCompatibilityBlock(self, ctx: ChordParser.ScenaCompatibilityBlockContext):
        return ('compatibility', CompatibilityBlockNode(self.visit(ctx.mapValue())))

    def visitScenaOutputsField(self, ctx: ChordParser.ScenaOutputsFieldContext):
        return ('outputs', OutputsBlockNode(self.visit(ctx.mapValue())))

    def visitScenaStageDecl(self, ctx: ChordParser.ScenaStageDeclContext):
        stage_name = ctx.IDENTIFIER().getText()
        # WS-LE LE-M4 (Model A'): the stage decl now anchors through the
        # narrow scenaStageTypeAnchor rule, which delegates to the shared
        # scenaTypeAnchor rule and additionally admits ERROR for authored
        # ERROR-stage reachability. The shared rule itself is unchanged, so
        # as-block and invocation anchors keep rejecting error at parse time.
        stage_type = self.visit(ctx.scenaStageTypeAnchor()) if ctx.scenaStageTypeAnchor() is not None else None
        governance = self.visit(ctx.scenaStageGovernance()) if ctx.scenaStageGovernance() is not None else None
        qualifier = self.visit(ctx.scenaStageQualifier()) if ctx.scenaStageQualifier() is not None else None
        body = self.visit(ctx.scenaStageBody())
        return (
            'stage',
            StageAST(
                name=stage_name,
                stage_type=stage_type,
                governance=governance,
                qualifier=qualifier,
                body=body,
            ),
        )

    def visitScenaTypeAnchor(self, ctx: ChordParser.ScenaTypeAnchorContext):
        if ctx.TOOL() is not None:
            return 'tool'
        if ctx.PERSONA() is not None:
            return 'persona'
        if ctx.CLUSTER() is not None:
            return 'cluster'
        if ctx.MEMORY() is not None:
            return 'memory'
        if ctx.CUSTOM() is not None:
            return 'custom'
        return None

    def visitScenaStageTypeAnchor(self, ctx: ChordParser.ScenaStageTypeAnchorContext):
        # WS-LE LE-M4 (Model A'): the stage-decl anchor rule admits the
        # ERROR token in addition to the shared ScenaTypeAnchor alternatives.
        # The returned 'error' string flows through the existing stage_type
        # carriage into the existing runtime ERROR-stage executor; no new
        # stage-type machinery is introduced.
        if ctx.ERROR() is not None:
            return 'error'
        return self.visit(ctx.scenaTypeAnchor())

    def visitScenaStageGovernance(self, ctx: ChordParser.ScenaStageGovernanceContext):
        # WS6-D D2: the rule now reads `AT governanceName LPAREN governanceName
        # RPAREN` so that the reserved POLICY token remains authorable in the
        # pre-existing `@policy(strict)` form (strategy-keyword reconciliation,
        # governingName lesson from the D1 map-key finding).
        names = [self.visit(name_ctx) for name_ctx in ctx.governanceName()]
        return StageGovernanceAST(
            policy=names[0],
            profile=names[1],
        )

    def visitGovernanceName(self, ctx: ChordParser.GovernanceNameContext):
        if ctx.POLICY() is not None:
            return 'policy'
        return ctx.IDENTIFIER().getText()

    def visitScenaStageQualifier(self, ctx: ChordParser.ScenaStageQualifierContext):
        if ctx.scenaParallelQualifier() is not None:
            return self.visit(ctx.scenaParallelQualifier())
        if ctx.scenaWaitQualifier() is not None:
            return self.visit(ctx.scenaWaitQualifier())
        if ctx.scenaAggregateQualifier() is not None:
            return self.visit(ctx.scenaAggregateQualifier())
        if ctx.scenaBarrierQualifier() is not None:
            return self.visit(ctx.scenaBarrierQualifier())
        if ctx.scenaDeterministicQualifier() is not None:
            return self.visit(ctx.scenaDeterministicQualifier())
        return None

    def visitScenaParallelQualifier(self, ctx: ChordParser.ScenaParallelQualifierContext):
        invocations: List[InvocationAST] = []
        timeout_ms: int | None = None
        timeout_mode: str | None = None
        strategy: str | None = None
        
        # G.5: Check for optional timeout clause
        if ctx.timeoutClause():
            timeout_ctx = ctx.timeoutClause()
            # Parse: TIMEOUT DURATION_LITERAL timeoutMode — duration is a fused
            # integer+unit token ("500ms", "30s", "2m", "5h"); normalized to
            # milliseconds for the IR.
            timeout_ms = _duration_literal_to_ms(timeout_ctx.DURATION_LITERAL().getText())
            
            # Extract timeout mode (continue, partial, freeze)
            if timeout_ctx.timeoutMode():
                mode_ctx = timeout_ctx.timeoutMode()
                if mode_ctx.CONTINUE():
                    timeout_mode = "continue"
                elif mode_ctx.PARTIAL():
                    timeout_mode = "partial"
                elif mode_ctx.FREEZE():
                    timeout_mode = "freeze"
        
        # J.3: Check for optional strategy qualifier
        if ctx.scenaStrategyQualifier() is not None:
            strategy_ctx = ctx.scenaStrategyQualifier()
            strategy = strategy_ctx.IDENTIFIER().getText()
        
        return ParallelQualifierAST(
            invocations=invocations,
            timeout_ms=timeout_ms,
            timeout_mode=timeout_mode,
            strategy=strategy,
        )

    def visitScenaStrategyQualifier(self, ctx: ChordParser.ScenaStrategyQualifierContext):
        return StrategyQualifierAST(name=ctx.IDENTIFIER().getText())

    def visitScenaBarrierQualifier(self, ctx: ChordParser.ScenaBarrierQualifierContext):
        return BarrierQualifierAST(stage=ctx.IDENTIFIER().getText())

    def visitScenaDeterministicQualifier(self, ctx: ChordParser.ScenaDeterministicQualifierContext):
        return DeterministicQualifierAST()

    def visitScenaWaitQualifier(self, ctx: ChordParser.ScenaWaitQualifierContext):
        stages: List[str] = []
        for id_ctx in ctx.IDENTIFIER():
            stages.append(id_ctx.getText())
        timeout_ms, timeout_mode = _timeout_fields_from_clause(ctx.timeoutClause())
        return WaitQualifierAST(
            stages=stages,
            timeout_ms=timeout_ms,
            timeout_mode=timeout_mode,
        )

    def visitScenaAggregateQualifier(self, ctx: ChordParser.ScenaAggregateQualifierContext):
        timeout_ms, timeout_mode = _timeout_fields_from_clause(ctx.timeoutClause())
        # RC-FCP-1: optional strategy qualifier, mirroring the parallel visitor
        strategy: str | None = None
        if ctx.scenaStrategyQualifier() is not None:
            strategy = ctx.scenaStrategyQualifier().IDENTIFIER().getText()
        return AggregateQualifierAST(
            timeout_ms=timeout_ms,
            timeout_mode=timeout_mode,
            strategy=strategy,
        )

    def visitScenaStageBody(self, ctx: ChordParser.ScenaStageBodyContext):
        items: List[Union[InvocationAST, TransitionAST, WithBlockAST, AsBlockAST, BindingDeclAST, ConditionalAST, ForEachAST]] = []
        for item_ctx in ctx.scenaStageItem():
            item = self.visit(item_ctx)
            if item is not None:
                items.append(item)

        invocation_order = 0
        transition_order = 0
        binding_order = 0
        conditional_order = 0
        foreach_order = 0
        for item in items:
            if isinstance(item, InvocationAST):
                item.source_order = invocation_order
                invocation_order += 1
            elif isinstance(item, TransitionAST):
                item.source_order = transition_order
                transition_order += 1
            elif isinstance(item, BindingDeclAST):
                item.source_order = binding_order
                binding_order += 1
            elif isinstance(item, ConditionalAST):
                item.source_order = conditional_order
                conditional_order += 1
            elif isinstance(item, ForEachAST):
                item.source_order = foreach_order
                foreach_order += 1
        return items

    def visitScenaStageItem(self, ctx: ChordParser.ScenaStageItemContext):
        if ctx.scenaInvocationStmt() is not None:
            return self.visit(ctx.scenaInvocationStmt())
        if ctx.scenaTransitionStmt() is not None:
            return self.visit(ctx.scenaTransitionStmt())
        if ctx.scenaWithBlock() is not None:
            return self.visit(ctx.scenaWithBlock())
        if ctx.scenaAsBlock() is not None:
            return self.visit(ctx.scenaAsBlock())
        if ctx.scenaBindingStmt() is not None:
            return self.visit(ctx.scenaBindingStmt())
        if ctx.scenaConditionalStmt() is not None:
            return self.visit(ctx.scenaConditionalStmt())
        if ctx.scenaForEachStmt() is not None:
            return self.visit(ctx.scenaForEachStmt())
        return None

    def visitScenaBindingStmt(self, ctx: ChordParser.ScenaBindingStmtContext):
        # Grammar row (WS-LE LE-M2): (LET | DEFINE) IDENTIFIER ASSIGN expression
        # — child 0 is the keyword token; its text distinguishes the authored
        # construct. 'let' remains the default (historical shape preserved).
        kind = 'define' if ctx.getChild(0).getText() == 'define' else 'let'
        return BindingDeclAST(
            name=ctx.IDENTIFIER().getText(),
            value=self.visit(ctx.expression()),
            kind=kind,
        )

    def visitScenaConditionalStmt(self, ctx: ChordParser.ScenaConditionalStmtContext):
        # IF expression scenaBranchBlock (ELSE scenaBranchBlock)? — the branch
        # list carries exactly one or two blocks; presence of a second block is
        # the else branch (no truthiness involved, pure structural count).
        branches = ctx.scenaBranchBlock()
        then_branch = self.visit(branches[0])
        else_branch = self.visit(branches[1]) if len(branches) > 1 else None
        return ConditionalAST(
            condition=self.visit(ctx.expression()),
            then_branch=then_branch,
            else_branch=else_branch,
        )

    def visitScenaForEachStmt(self, ctx: ChordParser.ScenaForEachStmtContext):
        # Grammar row (WS-LE LE-M3):
        #   FOR EACH IDENTIFIER (COMMA IDENTIFIER)? IN expression scenaForEachBody
        # — IDENTIFIER repeats (item, optional ordinal); ANTLR returns a list
        # when a token type repeats, so use indexed access (invocation-row
        # indexed-access precedent).
        identifiers = ctx.IDENTIFIER()
        item_name = identifiers[0].getText()
        ordinal_name = identifiers[1].getText() if len(identifiers) > 1 else None
        return ForEachAST(
            item_name=item_name,
            collection=self.visit(ctx.expression()),
            body=self.visit(ctx.scenaForEachBody()),
            ordinal_name=ordinal_name,
        )

    def visitScenaForEachBody(self, ctx: ChordParser.ScenaForEachBodyContext):
        # Per-kind source-order counters mirror visitScenaStageBody (each
        # loop-body statement kind is ordered within its own kind).
        items: List[Union[InvocationAST, BindingDeclAST, ForEachAST]] = []
        for item_ctx in ctx.scenaForEachItem():
            item = self.visit(item_ctx)
            if item is not None:
                items.append(item)

        invocation_order = 0
        binding_order = 0
        foreach_order = 0
        for item in items:
            if isinstance(item, InvocationAST):
                item.source_order = invocation_order
                invocation_order += 1
            elif isinstance(item, BindingDeclAST):
                item.source_order = binding_order
                binding_order += 1
            elif isinstance(item, ForEachAST):
                item.source_order = foreach_order
                foreach_order += 1
        return items

    def visitScenaForEachItem(self, ctx: ChordParser.ScenaForEachItemContext):
        if ctx.scenaInvocationStmt() is not None:
            return self.visit(ctx.scenaInvocationStmt())
        if ctx.scenaBindingStmt() is not None:
            return self.visit(ctx.scenaBindingStmt())
        if ctx.scenaForEachStmt() is not None:
            return self.visit(ctx.scenaForEachStmt())
        return None

    def visitScenaBranchBlock(self, ctx: ChordParser.ScenaBranchBlockContext):
        statements: List[Union[InvocationAST, BindingDeclAST, ConditionalAST]] = []
        for stmt_ctx in ctx.scenaBranchStmt():
            statement = self.visit(stmt_ctx)
            if statement is not None:
                statements.append(statement)
        return BranchBlockAST(statements=statements)

    def visitScenaBranchStmt(self, ctx: ChordParser.ScenaBranchStmtContext):
        if ctx.scenaInvocationStmt() is not None:
            return self.visit(ctx.scenaInvocationStmt())
        if ctx.scenaBindingStmt() is not None:
            return self.visit(ctx.scenaBindingStmt())
        if ctx.scenaConditionalStmt() is not None:
            return self.visit(ctx.scenaConditionalStmt())
        return None

    def visitScenaAsBlock(self, ctx: ChordParser.ScenaAsBlockContext):
        block_type = self.visit(ctx.scenaTypeAnchor())
        invocations: List[InvocationAST] = []
        for inv_ctx in ctx.scenaAsBody().scenaInvocationStmt():
            inv = self.visit(inv_ctx)
            if inv is not None:
                invocations.append(inv)
        for i, inv in enumerate(invocations):
            inv.source_order = i
        return AsBlockAST(type=block_type, invocations=invocations)

    def visitScenaInvocationStmt(self, ctx: ChordParser.ScenaInvocationStmtContext):
        kind = self.visit(ctx.scenaTypeAnchor()) if ctx.scenaTypeAnchor() is not None else None
        # WS6-C: the rule carries up to two IDENTIFIER tokens (target, optional alias suffix);
        # ANTLR returns a list when a token repeats, so use indexed access.
        target = ctx.IDENTIFIER(0).getText()
        alias = ctx.IDENTIFIER(1).getText() if ctx.IDENTIFIER(1) is not None else None
        raw_args = self.visit(ctx.scenaInvocationArgs()) if ctx.scenaInvocationArgs() is not None else []

        arguments: Dict[str, Any] = {}
        positional_index = 0
        for item in raw_args:
            if isinstance(item, tuple):
                key, value = item
                arguments[str(key)] = value
                continue
            arguments[f'arg{positional_index}'] = item
            positional_index += 1

        return InvocationAST(
            kind=kind,
            target=target,
            arguments=arguments,
            alias=alias,
        )

    def visitScenaInvocationArgs(self, ctx: ChordParser.ScenaInvocationArgsContext):
        return [self.visit(arg_ctx) for arg_ctx in ctx.scenaInvocationArg()]

    def visitScenaInvocationArg(self, ctx: ChordParser.ScenaInvocationArgContext):
        if ctx.mapKey() is not None:
            return (self.visit(ctx.mapKey()), self.visit(ctx.value()))
        return self.visit(ctx.value())

    def visitScenaTransitionStmt(self, ctx: ChordParser.ScenaTransitionStmtContext):
        target_stage = ctx.IDENTIFIER().getText()
        if ctx.GOTO() is not None:
            return TransitionAST(
                kind='goto',
                target_stage=target_stage,
            )
        if ctx.WHEN() is not None:
            predicate = self.visit(ctx.value())
            if (
                isinstance(predicate, dict)
                and predicate.get('type') == 'reference'
                and isinstance(predicate.get('path'), list)
                and len(predicate['path']) == 1
            ):
                predicate = predicate['path'][0]
            return TransitionAST(
                kind='when',
                predicate=predicate,
                target_stage=target_stage,
            )
        return TransitionAST(
            kind='on_error',
            target_stage=target_stage,
        )

    def visitScenaWithBlock(self, ctx: ChordParser.ScenaWithBlockContext):
        # Extract target: IDENTIFIER or "all"
        if ctx.ALL() is not None:
            target = "all"
        else:
            target = ctx.IDENTIFIER().getText()
        
        # Extract invocations from the with body
        invocations = self.visit(ctx.scenaWithBody())
        
        return WithBlockAST(
            target=target,
            invocations=invocations,
        )

    def visitScenaWithBody(self, ctx: ChordParser.ScenaWithBodyContext):
        # Extract invocation statements from the body
        invocations = []
        for inv_ctx in ctx.scenaInvocationStmt():
            inv = self.visit(inv_ctx)
            if inv is not None:
                invocations.append(inv)
        return invocations

    def visitResourcesBlock(self, ctx: ChordParser.ScenaResourcesBlockContext):
        return ('resources', ResourcesAST(self.visit(ctx.mapValue())))

    def visitIngressBlock(self, ctx: ChordParser.ScenaIngressBlockContext):
        return ('ingress', IngressAST(self.visit(ctx.mapValue())))

    def visitAllowBlock(self, ctx: ChordParser.ScenaAllowBlockContext):
        return ('allow', AllowAST(self.visit(ctx.mapValue())))

    def visitDenyBlock(self, ctx: ChordParser.ScenaDenyBlockContext):
        return ('deny', DenyAST(self.visit(ctx.mapValue())))

    def visitRegistryBlock(self, ctx: ChordParser.ScenaRegistryBlockContext):
        return ('registry', RegistryOverlayAST(self.visit(ctx.mapValue())))

    def visitRunBlock(self, ctx: ChordParser.ScenaRunBlockContext):
        return ('run', RunChorusAST(self.visit(ctx.mapValue())))

    def visitAssembliesBlock(self, ctx: ChordParser.ChorusAssembliesBlockContext):
        return ('assemblies', self.visit(ctx.chorusAssembliesList()))

    def visitChorusAssembliesBlock(self, ctx: ChordParser.ChorusAssembliesBlockContext):
        return self.visitAssembliesBlock(ctx)

    def visitChorusAssembliesList(self, ctx: ChordParser.ChorusAssembliesListContext):
        return [self.visit(x) for x in ctx.chorusAssemblyEntry()]

    def visitChorusAssemblyEntry(self, ctx: ChordParser.ChorusAssemblyEntryContext):
        name_ref = self.visit(ctx.nameWithVersion())
        return AssemblyRef(
            alias=ctx.IDENTIFIER().getText(),
            name=name_ref['name'],
            version=name_ref['version'],
        )

    def visitRoutingBlock(self, ctx: ChordParser.ChorusRoutingBlockContext):
        return ('routing', RoutingAST(self.visit(ctx.mapValue())))

    def visitChorusRoutingBlock(self, ctx: ChordParser.ChorusRoutingBlockContext):
        return self.visitRoutingBlock(ctx)

    def visitProvidersBlock(self, ctx: ChordParser.ChorusProvidersBlockContext):
        return ('providers', ProviderConfigAST(self.visit(ctx.mapValue())))

    def visitChorusProvidersBlock(self, ctx: ChordParser.ChorusProvidersBlockContext):
        return self.visitProvidersBlock(ctx)

    def visitMemoryBlock(self, ctx: ChordParser.ChorusMemoryBlockContext):
        return ('memory', MemoryConfigAST(self.visit(ctx.mapValue())))

    def visitChorusMemoryBlock(self, ctx: ChordParser.ChorusMemoryBlockContext):
        return self.visitMemoryBlock(ctx)

    def visitSafetyBlock(self, ctx: ChordParser.ChorusSafetyBlockContext):
        return ('safety', SafetyConfigAST(self.visit(ctx.mapValue())))

    def visitChorusSafetyBlock(self, ctx: ChordParser.ChorusSafetyBlockContext):
        return self.visitSafetyBlock(ctx)

    def visitExecutionBlock(self, ctx: ChordParser.ChorusExecutionBlockContext):
        return ('execution', ExecutionFlagsAST(self.visit(ctx.mapValue())))

    def visitChorusExecutionBlock(self, ctx: ChordParser.ChorusExecutionBlockContext):
        return self.visitExecutionBlock(ctx)

    def visitChorusUsesField(self, ctx: ChordParser.ChorusUsesFieldContext):
        return ('uses', [self._dependency_ast_from_uses_entry(entry) for entry in ctx.usesBlock().usesEntry()])

    def visitMetadataBlock(self, ctx: ChordParser.ChorusMetadataBlockContext):
        return ('metadata', MetadataAST(self.visit(ctx.mapValue())))

    def visitChorusMetadataBlock(self, ctx: ChordParser.ChorusMetadataBlockContext):
        return self.visitMetadataBlock(ctx)

    def visitChorusGovernanceBlock(self, ctx: ChordParser.ChorusGovernanceBlockContext):
        return ('governance', GovernanceBlockNode(self.visit(ctx.mapValue())))

    def visitChorusCompatibilityBlock(self, ctx: ChordParser.ChorusCompatibilityBlockContext):
        return ('compatibility', CompatibilityBlockNode(self.visit(ctx.mapValue())))

    def visitChorusUseProfileField(self, ctx: ChordParser.ChorusUseProfileFieldContext):
        profile_field = self.visit(ctx.useProfileField())
        return ('use_profile', UseProfileFieldNode(profile_field['use_profile']))

    def visitNodeFieldList(self, ctx: ChordParser.NodeFieldListContext):
        return [self.visit(x) for x in ctx.nodeField()]

    def visitNodesBlock(self, ctx: ChordParser.NodesBlockContext):
        return [self.visit(x) for x in ctx.nodeDecl()]

    def visitUsesBlock(self, ctx: ChordParser.UsesBlockContext):
        return [self.visit(x) for x in ctx.usesEntry()]

    def visitUsesEntry(self, ctx: ChordParser.UsesEntryContext):
        entry: Dict[str, Any] = {
            'type': ctx.getChild(0).getText(),  # persona or cluster
            'name': self.visit(ctx.nameWithVersion()),
            'as': ctx.IDENTIFIER().getText()
        }
        # WS6-D D2 (IMP-02/IMP-03): predicate-filtered uses and versioned
        # selection-policy carriage. Surfaced additively so the IR builder can
        # fail-close until the D2-L2 runtime contract is accepted.
        if ctx.predicateClause() is not None:
            entry['predicate'] = self.visit(ctx.predicateClause())
        if ctx.policyClause() is not None:
            entry['select_policy'] = self.visit(ctx.policyClause())
        return entry

    def visitPredicateClause(self, ctx: ChordParser.PredicateClauseContext):
        # WHERE expression — carried as a typed expression operand dict; the
        # actual filtering semantics belong to the D2-L2 milestone.
        return self.visit(ctx.expression())

    def visitPolicyClause(self, ctx: ChordParser.PolicyClauseContext):
        # SELECT POLICY STRING_LITERAL — versioned policy reference, carried
        # canonically unquoted; no inline ranking is authorised (LANG-AP03).
        return _unquote_string(ctx.STRING_LITERAL().getText())

    def visitGraphBlock(self, ctx: ChordParser.GraphBlockContext):
        return [self.visit(x) for x in ctx.graphEdge()]

    def visitAssemblyInputsField(self, ctx: ChordParser.AssemblyInputsFieldContext):
        return {'inputs': self.visit(ctx.mapValue())}

    def visitAssemblyOutputsField(self, ctx: ChordParser.AssemblyOutputsFieldContext):
        return {'outputs': self.visit(ctx.mapValue())}

    def visitAssemblyUsesField(self, ctx: ChordParser.AssemblyUsesFieldContext):
        return {'uses': self.visit(ctx.usesBlock())}

    def visitAssemblyGraphField(self, ctx: ChordParser.AssemblyGraphFieldContext):
        return {'graph': self.visit(ctx.graphBlock())}

    def visitAssemblyNodesField(self, ctx: ChordParser.AssemblyNodesFieldContext):
        return {'nodes': self.visit(ctx.nodesBlock())}

    def visitAssemblyOverridesField(self, ctx: ChordParser.AssemblyOverridesFieldContext):
        return {'overrides': self.visit(ctx.overridesBlock())}

    def visitOverridesBlock(self, ctx: ChordParser.OverridesBlockContext):
        return [self.visit(x) for x in ctx.overrideEntry()]

    def visitOverrideEntry(self, ctx: ChordParser.OverrideEntryContext):
        # Form 1: NameWithVersion : Map
        if ctx.nameWithVersion() is not None:
            nv = self.visit(ctx.nameWithVersion())
            return {
                'target_kind': None,
                'target_name': nv.get('name'),
                'target_version': nv.get('version'),
                'fields': self.visit(ctx.mapValue()),
            }

        # Form 2: (persona|cluster) Identifier Map
        target_kind = 'persona' if ctx.PERSONA() else 'cluster'
        return {
            'target_kind': target_kind,
            'target_name': ctx.IDENTIFIER().getText(),
            'target_version': None,
            'fields': self.visit(ctx.mapValue()),
        }

    def visitMetadataField(self, ctx: ChordParser.MetadataFieldContext):
        return {'metadata': self.visit(ctx.mapValue())}

    def visitNodeDecl(self, ctx: ChordParser.NodeDeclContext):
        uses = self.visit(ctx.nameWithVersion()) if ctx.nameWithVersion() else ctx.IDENTIFIER(1).getText()
        return {
            'type': 'node',
            'id': ctx.IDENTIFIER(0).getText(),
            'uses': uses,
            'body': self.visit(ctx.nodeBody()),
        }

    def visitNodeBody(self, ctx: ChordParser.NodeBodyContext):
        return self.visit(ctx.nodeFieldList())

    def visitNodeArgsField(self, ctx: ChordParser.NodeArgsFieldContext):
        return {'args': self.visit(ctx.mapValue())}

    def visitNodeRoutingField(self, ctx: ChordParser.NodeRoutingFieldContext):
        return {'routing': self.visit(ctx.mapValue())}

    def visitNodeProvidersField(self, ctx: ChordParser.NodeProvidersFieldContext):
        return {'providers': self.visit(ctx.mapValue())}

    def visitNodeModelsField(self, ctx: ChordParser.NodeModelsFieldContext):
        return {'models': self.visit(ctx.mapValue())}

    def visitNodeExecutionField(self, ctx: ChordParser.NodeExecutionFieldContext):
        return {'execution': self.visit(ctx.mapValue())}

    def visitNodeMemoryField(self, ctx: ChordParser.NodeMemoryFieldContext):
        return {'memory': self.visit(ctx.mapValue())}

    def visitGenericBlockField(self, ctx: ChordParser.GenericBlockFieldContext):
        return {ctx.mapKey().getText(): self.visit(ctx.mapValue())}

    def _named_map_field(self, ctx, name, ctx_key: str):
        child = getattr(ctx, ctx_key)()
        if child is None:
            return {name: None}
        return {name: self.visit(child)}

    def visitDescriptionField(self, ctx: ChordParser.DescriptionFieldContext):
        return {'description': self.visit(ctx.stringValue())}

    def visitProfileField(self, ctx: ChordParser.ProfileFieldContext):
        return {'profile': _unquote_string(ctx.STRING_LITERAL().getText())}

    def visitUseProfileField(self, ctx: ChordParser.UseProfileFieldContext):
        return UseProfileFieldNode(profile=_unquote_string(ctx.STRING_LITERAL().getText())).to_dict()

    def visitIdentityField(self, ctx: ChordParser.IdentityFieldContext):
        return {'identity': IdentityBlockNode(self.visit(ctx.mapValue())).to_dict()}

    def visitGovernanceField(self, ctx: ChordParser.GovernanceFieldContext):
        return {'governance': GovernanceBlockNode(self.visit(ctx.mapValue())).to_dict()}

    def visitCompatibilityField(self, ctx: ChordParser.CompatibilityFieldContext):
        return {'compatibility': CompatibilityBlockNode(self.visit(ctx.mapValue())).to_dict()}

    def visitReasoningModalityField(self, ctx: ChordParser.ReasoningModalityFieldContext):
        return {'reasoning_modality': _unquote_string(ctx.STRING_LITERAL().getText())}

    def visitCognitivePrioritiesField(self, ctx: ChordParser.CognitivePrioritiesFieldContext):
        return {'cognitive_priorities': self.visit(ctx.valueList())}

    def visitWeightingPreferencesField(self, ctx: ChordParser.WeightingPreferencesFieldContext):
        return self._named_map_field(ctx, 'weighting_preferences', 'mapValue')

    def visitTemperamentField(self, ctx: ChordParser.TemperamentFieldContext):
        return self._named_map_field(ctx, 'temperament', 'mapValue')

    def visitSignatureHierarchyField(self, ctx: ChordParser.SignatureHierarchyFieldContext):
        return {'signature_hierarchy': self.visit(ctx.valueList())}

    def visitComposabilityField(self, ctx: ChordParser.ComposabilityFieldContext):
        return self._named_map_field(ctx, 'composability', 'mapValue')

    def visitWeightsField(self, ctx: ChordParser.WeightsFieldContext):
        return self._named_map_field(ctx, 'weights', 'mapValue')

    def visitInheritanceRulesField(self, ctx: ChordParser.InheritanceRulesFieldContext):
        return self._named_map_field(ctx, 'inheritance_rules', 'mapValue')

    def visitGovernanceBoundariesField(self, ctx: ChordParser.GovernanceBoundariesFieldContext):
        return self._named_map_field(ctx, 'governance_boundaries', 'mapValue')

    def visitInteractionRightsField(self, ctx: ChordParser.InteractionRightsFieldContext):
        return self._named_map_field(ctx, 'interaction_rights', 'mapValue')

    def visitEpistemicOperationsField(self, ctx: ChordParser.EpistemicOperationsFieldContext):
        return self._named_map_field(ctx, 'epistemic_operations', 'mapValue')

    def visitConsensusBehaviourField(self, ctx: ChordParser.ConsensusBehaviourFieldContext):
        return self._named_map_field(ctx, 'consensus_behaviour', 'mapValue')

    def visitAggregationModesField(self, ctx: ChordParser.AggregationModesFieldContext):
        return self._named_map_field(ctx, 'aggregation_modes', 'mapValue')

    def visitQuantitativeCapabilitiesField(self, ctx: ChordParser.QuantitativeCapabilitiesFieldContext):
        return self._named_map_field(ctx, 'quantitative_capabilities', 'mapValue')

    def visitTransformationRulesField(self, ctx: ChordParser.TransformationRulesFieldContext):
        return self._named_map_field(ctx, 'transformation_rules', 'mapValue')

    def visitAuthorityModelField(self, ctx: ChordParser.AuthorityModelFieldContext):
        return self._named_map_field(ctx, 'authority_model', 'mapValue')

    def visitBehaviourModesField(self, ctx: ChordParser.BehaviourModesFieldContext):
        return self._named_map_field(ctx, 'behaviour_modes', 'mapValue')

    def visitSignalsField(self, ctx: ChordParser.SignalsFieldContext):
        return self._named_map_field(ctx, 'signals', 'mapValue')

    def visitHooksField(self, ctx: ChordParser.HooksFieldContext):
        return self._named_map_field(ctx, 'hooks', 'mapValue')

    def visitMemoryField(self, ctx: ChordParser.MemoryFieldContext):
        return self._named_map_field(ctx, 'memory', 'mapValue')

    def visitMetadataRequirementsField(self, ctx: ChordParser.MetadataRequirementsFieldContext):
        return self._named_map_field(ctx, 'metadata_requirements', 'mapValue')

    def visitMetadataPropagationField(self, ctx: ChordParser.MetadataPropagationFieldContext):
        return self._named_map_field(ctx, 'metadata_propagation', 'mapValue')

    def visitIoSchemaField(self, ctx: ChordParser.IoSchemaFieldContext):
        return self._named_map_field(ctx, 'io_schema', 'mapValue')

    def visitIoMultiplicityField(self, ctx: ChordParser.IoMultiplicityFieldContext):
        return self._named_map_field(ctx, 'io_multiplicity', 'mapValue')

    def visitAssemblyInputsField(self, ctx: ChordParser.AssemblyInputsFieldContext):
        return {'inputs': self.visit(ctx.mapValue())}

    def visitAssemblyOutputsField(self, ctx: ChordParser.AssemblyOutputsFieldContext):
        return {'outputs': self.visit(ctx.mapValue())}

    def visitUsesBlock(self, ctx: ChordParser.UsesBlockContext):
        return [self.visit(x) for x in ctx.usesEntry()]

    def visitGraphBlock(self, ctx: ChordParser.GraphBlockContext):
        items = []
        for edge in ctx.graphEdge():
            items.append(self.visit(edge))
        for node in ctx.nodeDecl():
            items.append(self.visit(node))
        if hasattr(ctx, 'graphDirective'):
            for directive in ctx.graphDirective():
                items.append(self.visit(directive))
        return items

    def visitGraphEdge(self, ctx: ChordParser.GraphEdgeContext):
        if len(ctx.mapKey()) >= 2:
            return {'from': ctx.mapKey(0).getText(), 'to': ctx.mapKey(1).getText()}
        return {'from': ctx.getText(), 'to': None}

    def visitGraphDirective(self, ctx: ChordParser.GraphDirectiveContext):
        name = ctx.mapKey().getText()
        if ctx.reference():
            name = f"{name} {self.visit(ctx.reference())}"
        return {name: self.visit(ctx.mapValue())}

    def visitNameWithVersion(self, ctx: ChordParser.NameWithVersionContext):
        return {'name': self.visit(ctx.name()), 'version': self.visit(ctx.version())}

    def visitName(self, ctx: ChordParser.NameContext) -> str:
        return ctx.IDENTIFIER().getText()

    def visitReference(self, ctx: ChordParser.ReferenceContext) -> str:
        # WS6-D D2 (LANG-AP25..AP31): the reference rule now admits literal
        # bracket-index suffixes. Every consumer of visitReference expects a
        # plain dotted string, so index segments normalise into the existing
        # numeric-segment form (`a.b[0].result` -> `a.b.0.result`); bracket and
        # numeric-segment authoring therefore resolve through the SAME existing
        # WS-3 resolver — no second resolver, no new runtime semantics.
        segments, _index_operands = _reference_segments(ctx)
        # WS-LE LE-M1: computed indices are authorised ONLY in evaluated
        # operand positions (binding values, conditional expressions, where
        # predicates). Dotted-string consumers have no operand channel, so a
        # computed segment here would be silently dropped or misresolved;
        # fail closed instead.
        if any(segment['kind'] == 'computed_index' for segment in segments):
            raise ChordParseError(
                "computed index suffixes are only authorised in evaluated "
                "reference operand positions (binding values, conditional "
                "expressions, where predicates); this reference position "
                "accepts literal ordinal indices only "
                "(wsle.computed_index.position)"
            )
        return '.'.join(segment['text'] for segment in segments)

    # ---------- WS6-D D2 bounded scalar expression family ----------
    # Operand contract (LANG-AP14/LANG-AP15, LANG-D06):
    #   literal    -> {'type': 'literal', 'value_type': ..., 'value': ...}
    #   reference  -> {'type': 'reference', 'path': [...], 'segment_kinds': [...]}
    #   expression -> {'type': 'expression', 'op': ..., 'operands': [...]}
    # No arithmetic operators, no assignment, no side effects, deterministic
    # left-assoc flattening of same-operator chains.

    def visitExpression(self, ctx: ChordParser.ExpressionContext):
        result = self.visit(ctx.orExpr())
        # Parse-time complexity bound (LANG-AP14, L1 fail-closed posture):
        # depth/operand ceilings are enforced before any AST node becomes an
        # IR carrier; exceeding them is an explicit ChordParseError, never
        # silent acceptance.
        _check_expression_complexity(result)
        return result

    def visitOrExpr(self, ctx: ChordParser.OrExprContext):
        return _flatten_expression('or', [self.visit(x) for x in ctx.andExpr()])

    def visitAndExpr(self, ctx: ChordParser.AndExprContext):
        return _flatten_expression('and', [self.visit(x) for x in ctx.notExpr()])

    def visitNotExpr(self, ctx: ChordParser.NotExprContext):
        if ctx.NOT() is not None:
            return {'type': 'expression', 'op': 'not', 'operands': [self.visit(ctx.notExpr())]}
        return self.visit(ctx.comparison())

    def visitComparison(self, ctx: ChordParser.ComparisonContext):
        operands = [self.visit(x) for x in ctx.additive()]
        if len(operands) == 1:
            return operands[0]
        op_token = (
            ctx.EQ()
            or ctx.NEQ()
            or ctx.LT()
            or ctx.LTE()
            or ctx.GT()
            or ctx.GTE()
        )
        return {'type': 'expression', 'op': op_token.getText(), 'operands': operands}

    def visitAdditive(self, ctx: ChordParser.AdditiveContext):
        # Structural pass-through rule; no arithmetic operators are authorised
        # in the D2 bounded expression language (LANG-AP06, COMMISSION-02 §8.2).
        return self.visit(ctx.primary())

    def visitPrimary(self, ctx: ChordParser.PrimaryContext):
        if ctx.BOOLEAN_LITERAL() is not None:
            return {
                'type': 'literal',
                'value_type': 'boolean',
                'value': ctx.BOOLEAN_LITERAL().getText() == 'true',
            }
        if ctx.NUMBER_LITERAL() is not None:
            value = _parse_number(ctx.NUMBER_LITERAL().getText())
            return {'type': 'literal', 'value_type': _scalar_value_type(value), 'value': value}
        if ctx.WIDE_NUMBER() is not None:
            value = _parse_number(ctx.WIDE_NUMBER().getText())
            return {'type': 'literal', 'value_type': _scalar_value_type(value), 'value': value}
        if ctx.STRING_LITERAL() is not None:
            return {
                'type': 'literal',
                'value_type': 'string',
                'value': _unquote_string(ctx.STRING_LITERAL().getText()),
            }
        if ctx.NULL_LITERAL() is not None:
            return {'type': 'literal', 'value_type': 'null', 'value': None}
        if ctx.reference() is not None:
            segments, index_operands = _reference_segments(ctx.reference(), visitor=self)
            operand = {
                'type': 'reference',
                'path': [segment['text'] for segment in segments],
                'segment_kinds': [segment['kind'] for segment in segments],
            }
            # WS-LE LE-M1: the operand channel is the ONLY authorisation for
            # computed indices; the typed operand dicts are carried additively
            # so operands without computed segments remain byte-identical to
            # the accepted D2 shape.
            if any(kind == 'computed_index' for kind in operand['segment_kinds']):
                operand['index_operands'] = index_operands
            return operand
        if ctx.LPAREN() is not None:
            return self.visit(ctx.expression())
        return None

    def visitVersion(self, ctx: ChordParser.VersionContext) -> str:
        return ctx.getText()

    def visitValue(self, ctx: ChordParser.ValueContext) -> Any:
        if ctx.primitiveValue():
            return self.visit(ctx.primitiveValue())
        if ctx.valueList():
            return self.visit(ctx.valueList())
        if ctx.mapValue():
            return self.visit(ctx.mapValue())
        if ctx.referenceValue():
            return self.visit(ctx.referenceValue())
        if ctx.stringValue():
            return self.visit(ctx.stringValue())
        return None

    def visitPrimitiveValue(self, ctx: ChordParser.PrimitiveValueContext) -> Any:
        if ctx.STRING_LITERAL():
            return _unquote_string(ctx.STRING_LITERAL().getText())
        if ctx.NUMBER_LITERAL():
            return _parse_number(ctx.NUMBER_LITERAL().getText())
        if ctx.WIDE_NUMBER():
            return _parse_number(ctx.WIDE_NUMBER().getText())
        if ctx.BOOLEAN_LITERAL():
            return ctx.BOOLEAN_LITERAL().getText() == 'true'
        if ctx.NULL_LITERAL():
            return None
        return ctx.getText()

    def visitReferenceValue(self, ctx: ChordParser.ReferenceValueContext) -> Any:
        return self.visit(ctx.reference())

    def visitStringValue(self, ctx: ChordParser.StringValueContext) -> Any:
        if ctx.STRING_LITERAL():
            return _unquote_string(ctx.STRING_LITERAL().getText())
        if ctx.heredoc():
            return self.visit(ctx.heredoc())
        return ''

    def visitHeredoc(self, ctx: ChordParser.HeredocContext) -> Dict[str, Any]:
        text = ctx.getText()
        return _parse_heredoc_token(text)

    def visitValueList(self, ctx: ChordParser.ValueListContext) -> List[Any]:
        return [self.visit(v) for v in ctx.value()]

    def visitMapValue(self, ctx: ChordParser.MapValueContext) -> Dict[str, Any]:
        return {entry['key']: entry['value'] for entry in (self.visit(e) for e in ctx.mapEntry())}

    def visitMapKey(self, ctx: ChordParser.MapKeyContext) -> str:
        return ctx.getText()

    def visitMapEntry(self, ctx: ChordParser.MapEntryContext) -> Dict[str, Any]:
        children = list(ctx.getChildren())

        # mapKey (COLON)? value
        if ctx.value() and len(children) <= 3:
            key = self.visit(ctx.mapKey(0))
            value = self.visit(ctx.value())
            return {'key': key, 'value': value}

        # mapKey reference (COLON)? value
        if ctx.value() and len(children) >= 4 and ctx.reference():
            key = f"{self.visit(ctx.mapKey(0))} {self.visit(ctx.reference())}"
            value = self.visit(ctx.value())
            return {'key': key, 'value': value}

        # mapKey ARROW mapKey
        if len(ctx.mapKey()) == 2 and any(c.getText() == '->' for c in children):
            return {'key': self.visit(ctx.mapKey(0)), 'value': f"-> {self.visit(ctx.mapKey(1))}"}

        # mapKey mapKey ARROW mapKey
        if len(ctx.mapKey()) >= 3:
            left = self.visit(ctx.mapKey(1))
            right = self.visit(ctx.mapKey(2))
            key = self.visit(ctx.mapKey(0))
            return {'key': key, 'value': f"{left} -> {right}"}

        # Fallback for recovery paths
        return {'key': ctx.getText(), 'value': None}


def parse_chord_text(text: str, *, filename: str | None = None) -> Dict[str, Any]:
    normalized_text = _normalize_source_text(text)
    listener = StructuredChordErrorListener(normalized_text)

    input_stream = InputStream(normalized_text)
    lexer = ChordLexer(input_stream)
    lexer.removeErrorListeners()
    lexer.addErrorListener(listener)

    stream = CommonTokenStream(lexer)
    parser = ChordParser(stream)
    parser.removeErrorListeners()
    parser.addErrorListener(listener)
    parser._errHandler = DeterministicRecoveryStrategy()

    tree = parser.chordFile()
    if listener.has_errors():
        raise listener.to_chord_parse_error(filename=filename)

    try:
        return ASTBuilder().visit(tree)
    except ChordParseError:
        raise
    except Exception as exc:
        raise ChordParseError(
            "failed to build AST",
            filename=filename,
            underlying=exc,
        ) from exc


def parse_chord_file(path: str) -> Dict[str, Any]:
    with open(path, 'r', encoding='utf-8') as f:
        return parse_chord_text(f.read(), filename=path)
