from __future__ import annotations

from dataclasses import dataclass
import hashlib
import html
import json
from pathlib import Path
import re
from typing import Any

from ecosystem.examples import load_gallery_index

_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_WORD_RE = re.compile(r"[A-Za-z0-9_]{3,}")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
_LIST_RE = re.compile(r"^\s*-\s+(.*)$")


@dataclass(frozen=True)
class DocEntry:
    slug: str
    title: str
    source_path: str


@dataclass(frozen=True)
class Bundle:
    version: str
    label: str
    docs: tuple[DocEntry, ...]


def build_site(
    *,
    project_root: str | Path | None = None,
    output_dir: str | Path | None = None,
    bundles_dir: str | Path | None = None,
    templates_dir: str | Path | None = None,
) -> dict[str, Any]:
    root = Path(project_root or Path(__file__).resolve().parents[2]).resolve()
    bundle_root = Path(bundles_dir or (root / "ecosystem/docs/bundles")).resolve()
    template_root = Path(templates_dir or (root / "ecosystem/docs/templates")).resolve()
    out_root = Path(output_dir or (root / "ecosystem/docs/site")).resolve()

    bundles = _load_bundles(bundle_root)
    templates = _load_templates(template_root)
    _validate_source_paths(root, bundles)

    out_root.mkdir(parents=True, exist_ok=True)
    _clean_output_dir(out_root)

    link_targets = _build_link_targets(bundles)
    nav_html = _build_navigation_html(bundles)

    search_entries: list[dict[str, str]] = []
    for bundle in bundles:
        for doc in bundle.docs:
            source = (root / doc.source_path).read_text(encoding="utf-8")
            normalized_markdown = _normalize_markdown_links(
                source,
                link_targets,
                project_root=root,
                source_path=doc.source_path,
            )
            body_html = _markdown_to_html(normalized_markdown)

            page_html = templates["page"].replace("{{page_title}}", html.escape(doc.title)).replace(
                "{{page_body}}", body_html
            )
            wrapped = _wrap_page(templates["base"], title=doc.title, nav=nav_html, content=page_html)

            doc_dir = out_root / bundle.version / doc.slug
            doc_dir.mkdir(parents=True, exist_ok=True)
            (doc_dir / "index.html").write_text(wrapped, encoding="utf-8")

            url = f"/{bundle.version}/{doc.slug}/"
            search_entries.append({"url": url, "title": doc.title, "content": source})

    index_body = _build_index_body(bundles)
    index_page = templates["index"].replace("{{index_body}}", index_body)
    (out_root / "index.html").write_text(
        _wrap_page(templates["base"], title="Chorais Docs", nav=nav_html, content=index_page),
        encoding="utf-8",
    )

    search_payload = _build_search_index(search_entries)
    (out_root / "search-index.json").write_text(
        json.dumps(search_payload, sort_keys=True, indent=2),
        encoding="utf-8",
    )

    search_body = (
        "<ul>"
        + "".join(
            f"<li><a href=\"{html.escape(entry['url'])}\">{html.escape(entry['title'])}</a></li>"
            for entry in search_entries
        )
        + "</ul>"
    )
    search_page = templates["search"].replace("{{search_body}}", search_body)
    (out_root / "search.html").write_text(
        _wrap_page(templates["base"], title="Search", nav=nav_html, content=search_page),
        encoding="utf-8",
    )

    gallery_content = _build_example_gallery_content(root)
    gallery_dir = out_root / "x10" / "example-gallery"
    gallery_dir.mkdir(parents=True, exist_ok=True)
    (gallery_dir / "index.html").write_text(
        _wrap_page(
            templates["base"],
            title="Example Gallery",
            nav=nav_html,
            content=gallery_content,
        ),
        encoding="utf-8",
    )

    digest = _directory_digest(out_root)
    return {
        "output_dir": str(out_root),
        "versions": [bundle.version for bundle in bundles],
        "page_count": sum(len(bundle.docs) for bundle in bundles),
        "digest": digest,
    }


def _load_bundles(bundle_root: Path) -> tuple[Bundle, ...]:
    bundle_paths = sorted(bundle_root.glob("*/bundle.json"), key=lambda item: item.as_posix())
    if not bundle_paths:
        raise ValueError("no documentation bundles found")

    bundles: list[Bundle] = []
    seen_versions: set[str] = set()
    for path in bundle_paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        version = payload.get("version")
        label = payload.get("label")
        docs = payload.get("docs")

        if not isinstance(version, str) or not version.strip():
            raise ValueError(f"bundle {path} missing version")
        if version in seen_versions:
            raise ValueError(f"duplicate bundle version: {version}")
        seen_versions.add(version)

        if not isinstance(label, str) or not label.strip():
            raise ValueError(f"bundle {path} missing label")
        if not isinstance(docs, list) or not docs:
            raise ValueError(f"bundle {path} missing docs")

        entries: list[DocEntry] = []
        seen_slugs: set[str] = set()
        for item in docs:
            if not isinstance(item, dict):
                raise ValueError(f"bundle {path} has malformed doc entry")
            slug = item.get("slug")
            title = item.get("title")
            source_path = item.get("source_path")
            if not isinstance(slug, str) or not slug.strip():
                raise ValueError(f"bundle {path} has doc without slug")
            if slug in seen_slugs:
                raise ValueError(f"bundle {path} has duplicate slug: {slug}")
            seen_slugs.add(slug)
            if not isinstance(title, str) or not title.strip():
                raise ValueError(f"bundle {path} has doc without title")
            if not isinstance(source_path, str) or not source_path.strip():
                raise ValueError(f"bundle {path} has doc without source_path")
            entries.append(DocEntry(slug=slug, title=title, source_path=source_path))

        bundles.append(Bundle(version=version, label=label, docs=tuple(sorted(entries, key=lambda e: e.slug))))

    return tuple(sorted(bundles, key=_bundle_order_key))


def _bundle_order_key(bundle: Bundle) -> tuple[int, str]:
    version = bundle.version.lower()
    if version.startswith("xm"):
        return (0, version)
    if version.startswith("x"):
        return (1, version)
    return (2, version)


def _load_templates(template_root: Path) -> dict[str, str]:
    names = ("base", "page", "index", "search")
    templates: dict[str, str] = {}
    for name in names:
        path = template_root / f"{name}.html"
        if not path.exists():
            raise ValueError(f"missing template: {path}")
        templates[name] = path.read_text(encoding="utf-8")
    return templates


def _validate_source_paths(root: Path, bundles: tuple[Bundle, ...]) -> None:
    for bundle in bundles:
        for doc in bundle.docs:
            if not (root / doc.source_path).exists():
                raise ValueError(f"missing source document: {doc.source_path}")


def _build_link_targets(bundles: tuple[Bundle, ...]) -> dict[str, str]:
    targets: dict[str, str] = {}
    for bundle in bundles:
        for doc in bundle.docs:
            basename = Path(doc.source_path).name
            targets[basename] = f"/{bundle.version}/{doc.slug}/"
    return targets


def _normalize_markdown_links(
    markdown: str,
    targets: dict[str, str],
    *,
    project_root: Path,
    source_path: str,
) -> str:
    def _replace(match: re.Match[str]) -> str:
        label = match.group(1)
        raw_target = match.group(2).strip()
        if raw_target.startswith("http://") or raw_target.startswith("https://"):
            return match.group(0)
        if raw_target.startswith("#"):
            return match.group(0)

        basename = Path(raw_target).name
        if basename.endswith(".md"):
            resolved = targets.get(basename)
            if resolved is None and (raw_target.startswith("./") or raw_target.startswith("../")):
                source_dir = (project_root / source_path).resolve().parent
                candidate = (source_dir / raw_target).resolve()
                if not candidate.exists():
                    raise ValueError(f"invalid markdown link target: {raw_target}")
            if resolved is not None:
                return f"[{label}]({resolved})"
            return match.group(0)

        return match.group(0)

    return _LINK_RE.sub(_replace, markdown)


def _markdown_to_html(markdown: str) -> str:
    lines = markdown.splitlines()
    blocks: list[str] = []
    in_code = False
    code_lines: list[str] = []
    in_list = False

    def _flush_list() -> None:
        nonlocal in_list
        if in_list:
            blocks.append("</ul>")
            in_list = False

    for line in lines:
        stripped = line.rstrip("\n")
        if stripped.startswith("```"):
            if in_code:
                blocks.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
                in_code = False
                code_lines = []
            else:
                _flush_list()
                in_code = True
            continue

        if in_code:
            code_lines.append(stripped)
            continue

        if not stripped.strip():
            _flush_list()
            continue

        heading = _HEADING_RE.match(stripped)
        if heading:
            _flush_list()
            level = len(heading.group(1))
            text = _render_inline(heading.group(2).strip())
            blocks.append(f"<h{level}>{text}</h{level}>")
            continue

        list_item = _LIST_RE.match(stripped)
        if list_item:
            if not in_list:
                blocks.append("<ul>")
                in_list = True
            blocks.append(f"<li>{_render_inline(list_item.group(1).strip())}</li>")
            continue

        _flush_list()
        blocks.append(f"<p>{_render_inline(stripped.strip())}</p>")

    if in_code:
        raise ValueError("malformed markdown: unterminated code fence")
    _flush_list()
    return "\n".join(blocks)


def _render_inline(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"`([^`]+)`", lambda m: "<code>" + html.escape(m.group(1)) + "</code>", escaped)

    def _replace_link(match: re.Match[str]) -> str:
        label = html.escape(match.group(1))
        href = html.escape(match.group(2), quote=True)
        return f"<a href=\"{href}\">{label}</a>"

    return _LINK_RE.sub(_replace_link, escaped)


def _wrap_page(base: str, *, title: str, nav: str, content: str) -> str:
    return (
        base.replace("{{title}}", html.escape(title))
        .replace("{{nav}}", nav)
        .replace("{{content}}", content)
    )


def _build_navigation_html(bundles: tuple[Bundle, ...]) -> str:
    parts = ["<h2>Versions</h2>"]
    for bundle in bundles:
        parts.append(f"<h3>{html.escape(bundle.label)}</h3>")
        parts.append("<ul>")
        for doc in bundle.docs:
            url = f"/{bundle.version}/{doc.slug}/"
            parts.append(f"<li><a href=\"{html.escape(url, quote=True)}\">{html.escape(doc.title)}</a></li>")
        parts.append("</ul>")
    parts.append("<h3>Utilities</h3>")
    parts.append(
        "<ul><li><a href=\"/search.html\">Search</a></li>"
        "<li><a href=\"/x10/example-gallery/\">Example Gallery</a></li></ul>"
    )
    return "\n".join(parts)


def _build_index_body(bundles: tuple[Bundle, ...]) -> str:
    parts = ["<ul>"]
    for bundle in bundles:
        parts.append(f"<li>{html.escape(bundle.label)} ({html.escape(bundle.version)})<ul>")
        for doc in bundle.docs:
            url = f"/{bundle.version}/{doc.slug}/"
            parts.append(f"<li><a href=\"{html.escape(url, quote=True)}\">{html.escape(doc.title)}</a></li>")
        parts.append("</ul></li>")
    parts.append("<li><a href=\"/x10/example-gallery/\">Example Gallery</a></li>")
    parts.append("</ul>")
    return "\n".join(parts)


def _build_example_gallery_content(project_root: Path) -> str:
    try:
        gallery = load_gallery_index(project_root=project_root)
    except FileNotFoundError:
        return (
            "<article><h1>Example Gallery</h1>"
            "<p>No gallery index found for this build root.</p></article>"
        )
    parts = [
        "<article>",
        f"<h1>{html.escape(gallery.title)}</h1>",
        f"<p>{html.escape(gallery.description)}</p>",
        "<ul>",
    ]

    for domain in gallery.domains:
        parts.append(f"<li>{html.escape(domain.title)}<ul>")
        for example in domain.examples:
            docs_target = _docs_page_to_site_url(example.docs_page)
            parts.append(
                "<li>"
                f"<strong>{html.escape(example.title)}</strong>: {html.escape(example.description)} "
                f"<a href=\"{html.escape(docs_target, quote=True)}\">Docs</a>"
                "</li>"
            )
        parts.append("</ul></li>")

    parts.extend(["</ul>", "</article>"])
    return "\n".join(parts)


def _docs_page_to_site_url(docs_page: str) -> str:
    source_name = Path(docs_page).name
    if source_name.endswith(".md"):
        source_name = source_name[:-3]
    return f"/x10/{source_name}/"


def _build_search_index(entries: list[dict[str, str]]) -> dict[str, Any]:
    index: dict[str, list[str]] = {}
    pages: list[dict[str, str]] = []

    sorted_entries = sorted(entries, key=lambda item: (item["url"], item["title"]))
    for entry in sorted_entries:
        url = entry["url"]
        title = entry["title"]
        content = entry["content"]
        pages.append({"url": url, "title": title})

        words = sorted(set(word.lower() for word in _WORD_RE.findall(content)))
        for word in words:
            urls = index.setdefault(word, [])
            if url not in urls:
                urls.append(url)

    for word in sorted(index.keys()):
        index[word] = sorted(index[word])

    return {
        "pages": pages,
        "terms": {word: index[word] for word in sorted(index.keys())},
    }


def _clean_output_dir(out_root: Path) -> None:
    for path in sorted(out_root.glob("**/*"), key=lambda item: item.as_posix(), reverse=True):
        if path.is_file():
            path.unlink()
        elif path.is_dir() and path != out_root:
            try:
                path.rmdir()
            except OSError:
                pass


def _directory_digest(path: Path) -> str:
    digest = hashlib.sha256()
    files = sorted((item for item in path.rglob("*") if item.is_file()), key=lambda item: item.as_posix())
    for file_path in files:
        digest.update(file_path.relative_to(path).as_posix().encode("utf-8"))
        digest.update(file_path.read_bytes())
    return digest.hexdigest()
