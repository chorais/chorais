"""CS-P2 — minimal canonical YAML plugin-manifest loader.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §6 (A2)
and the ratified CS-B certified-surface grant (CS-P2): a *minimal*
YAML-to-:class:`PluginManifest` loader in an unpinned implementation area that
feeds the existing canonical admission pipeline (``admit_plugin``,
``chorais/execution/plugin_admission.py``) **unchanged**.

Authority boundary (binding):

- The loader grants **no execution authority**. It only produces the
  :class:`PluginManifest` admission artefact; admission authority, governance
  and registry-commit semantics remain wholly inside ``admit_plugin`` and the
  canonical admission mechanisms (D10/D11; consolidated ratification §9-§10).
- No plugin is registered, activated or invoked by loading a manifest.
- No version normalisation, aliasing or defaulting is performed anywhere in
  this module (D9; A-1 three-source version carrier, commission §3).

D9 manifest-agreement leg (source 3 of the A-1 three-source carrier):

``enforce_manifest_version_agreement`` enforces that the manifest's declared
identity agrees exactly with the validated entry-point identity produced by
the A-1 admission gate: manifest ``name`` equals the entry-point base name,
manifest ``version`` equals the name-carried version, and both equal the
supplying distribution's version. Any missing, empty or inconsistent value
fails closed. Load-time parsing is equally fail-closed: a manifest that is
not a mapping, lacks a required key, declares an unknown top-level key, or
carries a non-string version is rejected loudly — nothing is silently
dropped, coerced or normalised (EBC-1A no-silent-disappearance).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping, Sequence

import yaml

from chorais.core_identity import split_name_and_version
from chorais.execution.plugin_manifest_contract import PluginManifest

__all__ = [
    "MANIFEST_REQUIRED_KEYS",
    "MANIFEST_OPTIONAL_KEYS",
    "PluginManifestLoadError",
    "PluginManifestVersionAgreementError",
    "load_plugin_manifest",
    "enforce_manifest_version_agreement",
]


MANIFEST_REQUIRED_KEYS = ("name", "version", "namespace")
MANIFEST_OPTIONAL_KEYS = ("metadata", "declarations", "registrations", "distribution")


class PluginManifestLoadError(RuntimeError):
    """Raised when a plugin manifest cannot be loaded or is not well-formed."""


class PluginManifestVersionAgreementError(RuntimeError):
    """Raised when the manifest identity disagrees with the validated entry-point identity (D9 §3.3)."""


def load_plugin_manifest(path: str | Path) -> PluginManifest:
    """Load a canonical YAML plugin manifest into a :class:`PluginManifest`.

    Fail-closed parsing: missing required keys, unknown top-level keys,
    non-mapping documents and non-string scalar identity fields are loud
    errors. No defaults, no coercion, no normalisation (D9).
    """
    manifest_path = Path(path)
    try:
        raw_text = manifest_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise PluginManifestLoadError(f"plugin manifest is unreadable: {manifest_path}: {exc}") from exc
    try:
        document = yaml.safe_load(raw_text)
    except yaml.YAMLError as exc:
        raise PluginManifestLoadError(f"plugin manifest is not valid YAML: {manifest_path}: {exc}") from exc

    if not isinstance(document, Mapping):
        raise PluginManifestLoadError(
            f"plugin manifest {manifest_path} must be a YAML mapping; got "
            f"{type(document).__name__}"
        )

    unknown = sorted(key for key in document if key not in MANIFEST_REQUIRED_KEYS and key not in MANIFEST_OPTIONAL_KEYS)
    if unknown:
        raise PluginManifestLoadError(
            f"plugin manifest {manifest_path} declares unknown top-level keys "
            f"{unknown}; canonical manifest keys are "
            f"{sorted(MANIFEST_REQUIRED_KEYS)} + {sorted(MANIFEST_OPTIONAL_KEYS)} "
            "(no silent key drop — EBC-1A)"
        )
    missing = [key for key in MANIFEST_REQUIRED_KEYS if key not in document]
    if missing:
        raise PluginManifestLoadError(
            f"plugin manifest {manifest_path} lacks required keys {missing} "
            "(fail-closed; no defaults — D9)"
        )

    identity: dict[str, str] = {}
    for key in MANIFEST_REQUIRED_KEYS:
        value = document[key]
        if not isinstance(value, str) or not value.strip():
            # A YAML float such as `version: 1.0` parses as a float, not a
            # string; normalising it would violate exact-match versioning.
            raise PluginManifestLoadError(
                f"plugin manifest {manifest_path} field {key!r} must be a "
                f"non-empty string; got {type(value).__name__} {value!r} "
                "(no coercion or normalisation — D9)"
            )
        identity[key] = value

    optional: dict[str, Any] = {}
    for key in MANIFEST_OPTIONAL_KEYS:
        if key not in document:
            continue
        value = document[key]
        if key == "registrations":
            # A registration set is a sequence of registration mappings.
            if not isinstance(value, Sequence) or isinstance(value, (str, bytes)):
                raise PluginManifestLoadError(
                    f"plugin manifest {manifest_path} field 'registrations' must "
                    f"be a list of registration mappings; got {type(value).__name__}"
                )
            items = []
            for index, item in enumerate(value):
                if not isinstance(item, Mapping):
                    raise PluginManifestLoadError(
                        f"plugin manifest {manifest_path} registration #{index} "
                        f"must be a mapping; got {type(item).__name__}"
                    )
                items.append(dict(item))
            optional[key] = tuple(items)
        elif not isinstance(value, Mapping):
            raise PluginManifestLoadError(
                f"plugin manifest {manifest_path} field {key!r} must be a mapping; "
                f"got {type(value).__name__}"
            )
        else:
            optional[key] = dict(value)

    return PluginManifest(
        name=identity["name"],
        version=identity["version"],
        namespace=identity["namespace"],
        metadata=optional.get("metadata", {}),
        declarations=optional.get("declarations", {}),
        registrations=optional.get("registrations", ()),
        distribution=optional.get("distribution", {}),
    )


def enforce_manifest_version_agreement(
    manifest: PluginManifest,
    *,
    entry_point_name: str,
    distribution_version: str,
) -> None:
    """Enforce the D9 manifest-agreement leg against a validated entry point.

    The *validated* entry-point identity is the ``Name@Version`` declaration
    that already passed the A-1 gate (name-carried version exactly equal to
    ``EntryPoint.dist.version``). The manifest must agree exactly:

    - ``manifest.name`` equals the entry-point base name,
    - ``manifest.version`` equals the name-carried version,
    - ``manifest.version`` equals ``distribution_version``.

    Any absence or inconsistency fails closed with
    :class:`PluginManifestVersionAgreementError`.
    """
    try:
        base_name, name_version = split_name_and_version(entry_point_name)
    except Exception as exc:  # noqa: BLE001 — re-raised as the agreement failure below
        raise PluginManifestVersionAgreementError(
            f"entry-point name {entry_point_name!r} does not declare a usable "
            f"Name@Version identity for manifest agreement: {exc} (D9 §3.3)"
        ) from exc

    dist_version = str(distribution_version or "").strip()
    if not dist_version:
        raise PluginManifestVersionAgreementError(
            f"entry point {entry_point_name!r} carries no supplying distribution "
            "version; manifest agreement requires the distribution leg "
            "(fail-closed versioning, D9 §3.3)"
        )

    conflicts: list[str] = []
    if manifest.name != base_name:
        conflicts.append(f"manifest name {manifest.name!r} != entry-point base name {base_name!r}")
    if manifest.version != name_version:
        conflicts.append(f"manifest version {manifest.version!r} != entry-point declared version {name_version!r}")
    if manifest.version != dist_version:
        conflicts.append(f"manifest version {manifest.version!r} != distribution version {dist_version!r}")
    if conflicts:
        raise PluginManifestVersionAgreementError(
            "plugin manifest disagrees with the validated entry-point identity "
            f"({entry_point_name!r}): " + "; ".join(conflicts) +
            " (fail-closed exact-match versioning, D9 §3.3)"
        )
