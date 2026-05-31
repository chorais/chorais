from __future__ import annotations

from antlr4 import InputStream

from chord.parser.generated.ChordLexer import ChordLexer


def tokenize_source(source: str) -> list[dict[str, object]]:
    """Tokenize source via frozen grammar lexer in deterministic order."""

    lexer = ChordLexer(InputStream(source))
    tokens: list[dict[str, object]] = []

    while True:
        token = lexer.nextToken()
        if token.type == -1:
            break
        if token.channel != 0:
            continue

        symbolic_name = ""
        if 0 <= token.type < len(lexer.symbolicNames):
            symbolic_name = lexer.symbolicNames[token.type] or ""

        tokens.append(
            {
                "type": symbolic_name,
                "text": token.text or "",
                "line": max(0, int(token.line) - 1),
                "start_character": max(0, int(token.column)),
                "length": len(token.text or ""),
            }
        )

    tokens.sort(
        key=lambda item: (
            int(item["line"]),
            int(item["start_character"]),
            str(item["type"]),
            str(item["text"]),
        )
    )
    return tokens
