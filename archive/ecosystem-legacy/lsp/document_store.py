from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TextDocument:
    uri: str
    text: str
    version: int = 1


class DocumentStore:
    """In-memory deterministic document store for LSP operations."""

    def __init__(self) -> None:
        self._docs: dict[str, TextDocument] = {}

    def open(self, uri: str, text: str, *, version: int = 1) -> None:
        self._docs[uri] = TextDocument(uri=uri, text=text, version=version)

    def update(self, uri: str, text: str, *, version: int | None = None) -> None:
        current = self._docs.get(uri)
        if current is None:
            self._docs[uri] = TextDocument(uri=uri, text=text, version=version or 1)
            return
        current.text = text
        current.version = version if version is not None else current.version + 1

    def get(self, uri: str) -> TextDocument:
        doc = self._docs.get(uri)
        if doc is None:
            raise KeyError(f"unknown document uri: {uri}")
        return doc

    def list_uris(self) -> tuple[str, ...]:
        return tuple(sorted(self._docs.keys()))
