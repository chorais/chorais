from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any, Mapping

from ensemble.scena_library.schema import (
    MacroMetadata,
    ScenaLibraryMetadata,
    ScenaLibraryValidationError,
    TemplateMetadata,
    ensure_deterministic_parameters,
)


@dataclass(frozen=True)
class ScenaLibraryRecord:
    """Loaded scena library bundle metadata."""

    metadata_path: Path
    metadata: ScenaLibraryMetadata


class ScenaLibraryLoader:
    """Deterministic scena library discovery/loading/selection."""

    def __init__(self, bundle_roots: list[Path] | None = None) -> None:
        default_root = Path(__file__).resolve().parent / "bundles"
        roots = bundle_roots or [default_root]
        self._bundle_roots: tuple[Path, ...] = tuple(Path(item) for item in roots)
        self._libraries_by_id: dict[str, ScenaLibraryRecord] = {}
        self._templates_by_id: dict[str, TemplateMetadata] = {}
        self._macros_by_id: dict[str, MacroMetadata] = {}
        self._library_ids: tuple[str, ...] = ()
        # A3-C RECLASSIFIED (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5):
        # templates/macros carry no version of their own; identity versioning
        # (ADR-0151) propagates the enclosing library's declared version.
        # This propagation is implementation metadata — templates/macros are
        # bundle-selection/rendering content, not canonical registry entries —
        # until a future per-member version-carrying mechanism exists.
        self._template_identity_versions: dict[str, str] = {}
        self._macro_identity_versions: dict[str, str] = {}

    def discover_metadata_files(self) -> list[Path]:
        discovered: list[Path] = []
        for root in self._bundle_roots:
            if not root.exists():
                continue
            for candidate in root.glob("*/library.json"):
                if candidate.is_file():
                    discovered.append(candidate)
        return sorted(discovered, key=lambda item: item.as_posix())

    def load(self) -> None:
        libraries: dict[str, ScenaLibraryRecord] = {}
        templates: dict[str, TemplateMetadata] = {}
        macros: dict[str, MacroMetadata] = {}
        template_versions: dict[str, str] = {}
        macro_versions: dict[str, str] = {}

        for path in self.discover_metadata_files():
            payload = json.loads(path.read_text(encoding="utf-8"))
            metadata = ScenaLibraryMetadata.from_dict(payload)

            if metadata.library_id in libraries:
                raise ScenaLibraryValidationError(
                    f"duplicate library_id discovered: {metadata.library_id}"
                )

            libraries[metadata.library_id] = ScenaLibraryRecord(metadata_path=path, metadata=metadata)

            for template in metadata.templates:
                if template.template_id in templates:
                    raise ScenaLibraryValidationError(
                        f"duplicate template_id discovered: {template.template_id}"
                    )
                templates[template.template_id] = template
                template_versions[template.template_id] = metadata.version

            for macro in metadata.macros:
                if macro.macro_id in macros:
                    raise ScenaLibraryValidationError(
                        f"duplicate macro_id discovered: {macro.macro_id}"
                    )
                macros[macro.macro_id] = macro
                macro_versions[macro.macro_id] = metadata.version

        self._libraries_by_id = dict(sorted(libraries.items(), key=lambda item: item[0]))
        self._templates_by_id = dict(sorted(templates.items(), key=lambda item: item[0]))
        self._macros_by_id = dict(sorted(macros.items(), key=lambda item: item[0]))
        self._template_identity_versions = dict(sorted(template_versions.items(), key=lambda item: item[0]))
        self._macro_identity_versions = dict(sorted(macro_versions.items(), key=lambda item: item[0]))
        self._library_ids = tuple(self._libraries_by_id.keys())

    def list_library_ids(self) -> tuple[str, ...]:
        return self._library_ids

    def list_template_ids(self) -> tuple[str, ...]:
        return tuple(self._templates_by_id.keys())

    def list_macro_ids(self) -> tuple[str, ...]:
        return tuple(self._macros_by_id.keys())

    def get_template(self, template_id: str) -> TemplateMetadata:
        template = self._templates_by_id.get(template_id)
        if template is None:
            raise ScenaLibraryValidationError(f"unknown template_id: {template_id}")
        return template

    def get_macro(self, macro_id: str) -> MacroMetadata:
        macro = self._macros_by_id.get(macro_id)
        if macro is None:
            raise ScenaLibraryValidationError(f"unknown macro_id: {macro_id}")
        return macro

    def template_identity_version(self, template_id: str) -> str:
        version = self._template_identity_versions.get(template_id)
        if version is None:
            raise ScenaLibraryValidationError(f"unknown template_id: {template_id}")
        return version

    def macro_identity_version(self, macro_id: str) -> str:
        version = self._macro_identity_versions.get(macro_id)
        if version is None:
            raise ScenaLibraryValidationError(f"unknown macro_id: {macro_id}")
        return version

    def select_template(self, *, compatibility_target: str | None = None) -> str:
        if not self._templates_by_id:
            raise ScenaLibraryValidationError("registry is empty; call load() first")

        candidates = []
        for template_id, template in self._templates_by_id.items():
            if compatibility_target:
                target = template.scena_compatibility.get("pipeline")
                if target != compatibility_target:
                    continue
            candidates.append(template_id)

        if not candidates:
            raise ScenaLibraryValidationError("no template satisfies requested constraints")
        return sorted(candidates)[0]

    def select_macro(self, *, template_id: str | None = None) -> str:
        if not self._macros_by_id:
            raise ScenaLibraryValidationError("registry is empty; call load() first")

        candidates = []
        for macro_id, macro in self._macros_by_id.items():
            if template_id and macro.template_id != template_id:
                continue
            candidates.append(macro_id)

        if not candidates:
            raise ScenaLibraryValidationError("no macro satisfies requested constraints")
        return sorted(candidates)[0]

    def render_template(self, template_id: str, parameters: Mapping[str, Any]) -> str:
        template = self.get_template(template_id)
        values = self._resolved_template_parameters(template, parameters)
        ensure_deterministic_parameters(values)
        return _render_source(template.scena_source, values)

    def render_macro(self, macro_id: str, parameters: Mapping[str, Any]) -> str:
        macro = self.get_macro(macro_id)
        ensure_deterministic_parameters(parameters)

        resolved = dict(macro.expansion_mapping)
        for param in macro.parameter_schema:
            if param.required and param.name not in parameters:
                raise ScenaLibraryValidationError(
                    f"missing required macro parameter: {param.name}"
                )
            if param.name in parameters:
                resolved[param.name] = parameters[param.name]

        ensure_deterministic_parameters(resolved)
        return self.render_template(macro.template_id, resolved)

    @staticmethod
    def _resolved_template_parameters(
        template: TemplateMetadata,
        provided: Mapping[str, Any],
    ) -> dict[str, Any]:
        if not isinstance(provided, Mapping):
            raise ScenaLibraryValidationError("template parameters must be a mapping")

        resolved: dict[str, Any] = {}
        schema_by_name = {entry.name: entry for entry in template.parameter_schema}

        for name, entry in schema_by_name.items():
            if name in provided:
                resolved[name] = provided[name]
                continue
            if entry.required:
                raise ScenaLibraryValidationError(
                    f"missing required template parameter: {name}"
                )
            resolved[name] = entry.default

        unknown = sorted(set(provided.keys()) - set(schema_by_name.keys()))
        if unknown:
            raise ScenaLibraryValidationError(
                "unknown template parameters: " + ", ".join(unknown)
            )

        return dict(sorted(resolved.items(), key=lambda item: item[0]))


def _render_source(template: str, values: Mapping[str, Any]) -> str:
    rendered = str(template)
    for key in sorted(values.keys()):
        rendered = rendered.replace("${" + key + "}", str(values[key]))

    if "${" in rendered:
        raise ScenaLibraryValidationError("template rendering left unresolved placeholders")

    return rendered


__all__ = ["ScenaLibraryRecord", "ScenaLibraryLoader"]