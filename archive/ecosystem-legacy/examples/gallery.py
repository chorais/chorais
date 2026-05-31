from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class GalleryExample:
    example_id: str
    domain: str
    order: int
    title: str
    description: str
    tags: tuple[str, ...]
    source: str
    docs_page: str
    metadata_path: str


@dataclass(frozen=True)
class GalleryDomain:
    domain: str
    title: str
    order: int
    examples: tuple[GalleryExample, ...]


@dataclass(frozen=True)
class GalleryIndex:
    schema_version: str
    gallery_id: str
    version: str
    title: str
    description: str
    domains: tuple[GalleryDomain, ...]

    def all_examples(self) -> tuple[GalleryExample, ...]:
        items: list[GalleryExample] = []
        for domain in self.domains:
            items.extend(domain.examples)
        return tuple(items)


def load_gallery_index(
    *,
    project_root: str | Path | None = None,
    index_path: str | Path | None = None,
) -> GalleryIndex:
    root = Path(project_root or Path(__file__).resolve().parents[2]).resolve()
    resolved_index = Path(index_path or (root / "ecosystem/examples/index.json")).resolve()
    payload = json.loads(resolved_index.read_text(encoding="utf-8"))

    schema_version = _expect_str(payload, "schema_version", resolved_index)
    gallery_id = _expect_str(payload, "gallery_id", resolved_index)
    version = _expect_str(payload, "version", resolved_index)
    title = _expect_str(payload, "title", resolved_index)
    description = _expect_str(payload, "description", resolved_index)

    domains_payload = payload.get("domains")
    if not isinstance(domains_payload, list) or not domains_payload:
        raise ValueError(f"gallery index {resolved_index} missing domains")

    seen_domain_ids: set[str] = set()
    seen_example_ids: set[str] = set()
    domains: list[GalleryDomain] = []

    for domain_entry in sorted(domains_payload, key=lambda item: (_coerce_int(item.get("order")), str(item.get("domain", "")))):
        if not isinstance(domain_entry, dict):
            raise ValueError(f"gallery index {resolved_index} has malformed domain")

        domain_id = _expect_str(domain_entry, "domain", resolved_index)
        if domain_id in seen_domain_ids:
            raise ValueError(f"duplicate domain in gallery index: {domain_id}")
        seen_domain_ids.add(domain_id)

        domain_title = _expect_str(domain_entry, "title", resolved_index)
        domain_order = _expect_int(domain_entry, "order", resolved_index)
        examples_payload = domain_entry.get("examples")
        if not isinstance(examples_payload, list) or not examples_payload:
            raise ValueError(f"domain '{domain_id}' has no examples")

        examples: list[GalleryExample] = []
        for example_entry in sorted(
            examples_payload,
            key=lambda item: (_coerce_int(item.get("order")), str(item.get("example_id", ""))),
        ):
            if not isinstance(example_entry, dict):
                raise ValueError(f"domain '{domain_id}' has malformed example reference")

            example_id = _expect_str(example_entry, "example_id", resolved_index)
            if example_id in seen_example_ids:
                raise ValueError(f"duplicate example_id in gallery index: {example_id}")
            seen_example_ids.add(example_id)

            metadata_path = _expect_str(example_entry, "path", resolved_index)
            metadata_order = _expect_int(example_entry, "order", resolved_index)
            metadata_resolved = (root / metadata_path).resolve()
            metadata_payload = json.loads(metadata_resolved.read_text(encoding="utf-8"))

            metadata_example = _expect_str(metadata_payload, "example_id", metadata_resolved)
            if metadata_example != example_id:
                raise ValueError(
                    f"example_id mismatch for {metadata_path}: {metadata_example} != {example_id}"
                )

            metadata_domain = _expect_str(metadata_payload, "domain", metadata_resolved)
            if metadata_domain != domain_id:
                raise ValueError(
                    f"domain mismatch for {metadata_path}: {metadata_domain} != {domain_id}"
                )

            example_order = _expect_int(metadata_payload, "order", metadata_resolved)
            if example_order != metadata_order:
                raise ValueError(
                    f"order mismatch for {metadata_path}: {example_order} != {metadata_order}"
                )

            source = _expect_str(metadata_payload, "source", metadata_resolved)
            docs_page = _expect_str(metadata_payload, "docs_page", metadata_resolved)
            if not (root / source).exists():
                raise ValueError(f"missing example source: {source}")
            if not (root / docs_page).exists():
                raise ValueError(f"missing example docs page: {docs_page}")

            tags_payload = metadata_payload.get("tags")
            if not isinstance(tags_payload, list) or not tags_payload:
                raise ValueError(f"example metadata {metadata_resolved} missing tags")
            tags: list[str] = []
            for item in tags_payload:
                if not isinstance(item, str) or not item.strip():
                    raise ValueError(f"example metadata {metadata_resolved} has invalid tag")
                tags.append(item)

            example = GalleryExample(
                example_id=example_id,
                domain=domain_id,
                order=example_order,
                title=_expect_str(metadata_payload, "title", metadata_resolved),
                description=_expect_str(metadata_payload, "description", metadata_resolved),
                tags=tuple(sorted(tags)),
                source=source,
                docs_page=docs_page,
                metadata_path=metadata_path,
            )
            examples.append(example)

        domains.append(
            GalleryDomain(
                domain=domain_id,
                title=domain_title,
                order=domain_order,
                examples=tuple(examples),
            )
        )

    return GalleryIndex(
        schema_version=schema_version,
        gallery_id=gallery_id,
        version=version,
        title=title,
        description=description,
        domains=tuple(domains),
    )


def _expect_str(payload: dict[str, Any], key: str, origin: Path) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{origin} missing string key '{key}'")
    return value


def _expect_int(payload: dict[str, Any], key: str, origin: Path) -> int:
    value = payload.get(key)
    if not isinstance(value, int):
        raise ValueError(f"{origin} missing int key '{key}'")
    return value


def _coerce_int(value: Any) -> int:
    if isinstance(value, int):
        return value
    return 0
