"""ECOS-CORE Stratum 1 — ADR-0101 Plugin Identity contract.

Implements the Plugin Identity model ratified by ADR-0101 §6 and its freeze/replay
surfaces (§8). This substrate is consumed by the plugin admission pipeline
(``plugin_admission``) and must remain outside the RegistryHub (ADR-0097: the
RegistryHub does not host registration; it operates on Registry Objects).

Normative sources (ADR-0101, ratified 2026-10-27):

- §6.1  A Plugin possesses a Plugin Identity. Plugin Identity originates at the
        Distribution level. Registry Objects shall not define Plugin Identity;
        Registry Objects inherit Plugin Identity. "plugin identity" enters the
        resolution vocabulary consistent with ADR-0099.
- §6.2  Plugin identity is represented as ``name@version``. In fully qualified
        addressing a namespace prefix appears. The exact syntax may evolve; the
        architectural requirement is: version forms part of identity.
- §6.3  Version is not metadata; version is part of identity. ``p@1.0.0`` and
        ``p@2.0.0`` are architecturally distinct. Identity and compatibility are
        separate concerns (ADR-0006 owns compatibility; not redefined here).
- §6.4  A realised Plugin Identity is immutable; it is never modified after admission.
- §6.5  Plugin Identity survives changes to registrations: removing a registration
        does not remove the Plugin.
- §6.6  ``name`` and ``name@latest`` are shorthand references only — never
        identities. Shorthands resolve to a concrete Plugin Identity before execution.
- §7.1  A Plugin-originated Registry Object is addressable as the composed form
        within its namespace family (e.g. ``example.chorais.qdrant.qdrant-db@2.0``).
        Composed addressing does not affect stdlib/workspace versioning.
- §8.1  Once selection and resolution occur, Plugin Identity, Plugin Version and
        Registry Object Identity become frozen execution facts.
- §8.2  Replay operates against frozen identities; replay records preserve the
        three identity facts; re-derivation validates against the frozen Plugin
        Identity (composes with ADR-0096 replay posture and ADR-0100 replay identity).

No compatibility behaviour is created or redefined (ADR-0006 remains authoritative,
§6.3). No alias mechanism is introduced (§14 — future concern).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Mapping, Optional

__all__ = [
    "PLUGIN_IDENTITY_VOCABULARY_TERM",
    "PLUGIN_IDENTITY_FREEZE_FIELDS",
    "PluginIdentity",
    "PluginIdentityError",
    "ShorthandResolutionError",
    "FrozenPluginIdentityFacts",
    "ReplayIdentityMismatchError",
    "parse_plugin_identity",
    "composed_registry_object_address",
    "is_shorthand_reference",
    "resolve_shorthand",
    "freeze_plugin_identity_facts",
    "frozen_facts_to_replay_record",
    "frozen_facts_from_replay_record",
    "validate_replay_identity_facts",
]


# ADR-0099 vocabulary admission (§6.1): "plugin identity" enters the resolution
# vocabulary through this ADR, consistent with ADR-0099.
PLUGIN_IDENTITY_VOCABULARY_TERM = "plugin identity"

# The three facts that become frozen execution facts at selection+resolution (§8.1)
# and that replay records must preserve (§8.2).
PLUGIN_IDENTITY_FREEZE_FIELDS = (
    "plugin_identity",
    "plugin_version",
    "registry_object_identity",
)


class PluginIdentityError(ValueError):
    """Raised when a Plugin Identity string or component is malformed."""


class ShorthandResolutionError(RuntimeError):
    """Raised when a shorthand reference cannot resolve to a concrete Plugin Identity.

    Loud failure per ADR-0101 §6.6: shorthands never reach execution unresolved.
    No silent default is produced.
    """


class ReplayIdentityMismatchError(RuntimeError):
    """Raised when replay re-derivation does not match the frozen Plugin Identity facts (§8.2)."""


@dataclass(frozen=True)
class PluginIdentity:
    """A Plugin Identity: ``name@version`` (ADR-0101 §6.1–6.3).

    Version is part of identity, not metadata (§6.3): two instances differing
    only in version are never equal. The dataclass is frozen: a realised identity
    cannot be mutated after admission (§6.4). ``admitted`` records that the
    identity has been realised by admission; identity semantics do not depend on
    it, and identity persists beyond registrations (§6.5).
    """

    name: str
    version: str
    admitted: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise PluginIdentityError("Plugin identity name must be a non-empty string")
        if "@" in self.name:
            raise PluginIdentityError(
                f"Plugin identity name must not contain '@' (got {self.name!r}); "
                "use parse_plugin_identity for qualified references"
            )
        if not isinstance(self.version, str) or not self.version.strip():
            raise PluginIdentityError("Plugin identity version must be a non-empty string")

    def qualified(self) -> str:
        """Serialise as ``name@version`` (§6.2)."""
        return f"{self.name}@{self.version}"

    def with_admitted(self) -> "PluginIdentity":
        """Return the realised (admitted) form of this identity (§6.4 marker)."""
        if self.admitted:
            return self
        return PluginIdentity(name=self.name, version=self.version, admitted=True)


def parse_plugin_identity(reference: str, *, admitted: bool = False) -> PluginIdentity:
    """Parse a concrete ``name@version`` Plugin Identity reference (§6.2).

    Raises PluginIdentityError for malformed input — including a bare
    ``name`` with no ``@`` at all — and ShorthandResolutionError for
    ``name@latest`` shorthand references, because shorthands are not
    identities (§6.6) and must never be parsed as one.
    """
    if not isinstance(reference, str) or not reference.strip():
        raise PluginIdentityError("Plugin identity reference must be a non-empty string")
    if reference.count("@") != 1:
        raise PluginIdentityError(
            f"Plugin identity must be exactly one 'name@version' (got {reference!r})"
        )
    name, version = reference.split("@")
    if is_shorthand_reference(reference):
        raise ShorthandResolutionError(
            f"{reference!r} is a shorthand reference, not a Plugin Identity (§6.6); "
            "resolve it to a concrete name@version before use"
        )
    return PluginIdentity(name=name, version=version, admitted=admitted)


def composed_registry_object_address(
    namespace: str,
    plugin_name: str,
    registration_name: str,
    version: str,
) -> str:
    """Composed address of a Plugin-originated Registry Object (§7.1).

    Renders as ``namespace.plugin-name.registration-name@version`` — the composed
    form of Plugin Identity + Registration Identity within the namespace family.
    This addressing does not affect versioning of other namespace families such
    as stdlib and workspace (§7.1).
    """
    if not namespace or not plugin_name or not registration_name or not version:
        raise PluginIdentityError(
            "composed registry-object address requires namespace, plugin name, "
            "registration name and version"
        )
    return f"{namespace}.{plugin_name}.{registration_name}@{version}"


def is_shorthand_reference(reference: str) -> bool:
    """True when *reference* is a shorthand (``name`` or ``name@latest``), not an identity (§6.6)."""
    if not isinstance(reference, str):
        return False
    return reference.count("@") == 0 or reference.endswith("@latest")


def resolve_shorthand(
    reference: str,
    lookup: Callable[[str], Optional[PluginIdentity]],
) -> PluginIdentity:
    """Resolve a shorthand reference to a concrete Plugin Identity (§6.6).

    ``lookup`` maps a plugin name to its concrete current Plugin Identity (the
    admission/registry substrate owns that mapping). Unresolvable shorthands fail
    loudly — no silent default, no fabricated identity (§6.6; §13.4 posture).
    """
    if not is_shorthand_reference(reference):
        # Already concrete — parse and return.
        return parse_plugin_identity(reference)
    plugin_name = reference.split("@", 1)[0] if "@" in reference else reference
    resolved = lookup(plugin_name)
    if resolved is None:
        raise ShorthandResolutionError(
            f"Shorthand reference {reference!r} does not resolve to a concrete "
            "Plugin Identity; shorthands must never reach execution unresolved (§6.6)"
        )
    concrete = parse_plugin_identity(resolved.qualified())
    if concrete.name != plugin_name:
        raise ShorthandResolutionError(
            f"Shorthand {reference!r} resolved to {concrete.qualified()!r}, which does "
            "not match the requested plugin name"
        )
    return concrete


@dataclass(frozen=True)
class FrozenPluginIdentityFacts:
    """The three identity facts frozen at selection+resolution (§8.1).

    Immutable by construction. Replay records must preserve exactly these facts
    (§8.2); ``plugin_identity`` is the authoritative constraint against which
    replay re-derivation is validated.
    """

    plugin_identity: str  # name@version
    plugin_version: str
    registry_object_identity: str

    def __post_init__(self) -> None:
        for field_name in PLUGIN_IDENTITY_FREEZE_FIELDS:
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise PluginIdentityError(
                    f"frozen identity fact {field_name!r} must be a non-empty string"
                )
        if not self.plugin_identity.endswith(f"@{self.plugin_version}"):
            raise PluginIdentityError(
                "frozen plugin_identity must carry the frozen plugin_version "
                f"(got identity={self.plugin_identity!r}, version={self.plugin_version!r})"
            )


def freeze_plugin_identity_facts(
    identity: PluginIdentity,
    registry_object_identity: str,
) -> FrozenPluginIdentityFacts:
    """Freeze the §8.1 identity facts for a realised resolution."""
    return FrozenPluginIdentityFacts(
        plugin_identity=identity.qualified(),
        plugin_version=identity.version,
        registry_object_identity=registry_object_identity,
    )


def frozen_facts_to_replay_record(facts: FrozenPluginIdentityFacts) -> dict[str, str]:
    """Serialise the frozen facts for a replay record (§8.2). Deterministic key order."""
    return {
        key: getattr(facts, key)
        for key in sorted(PLUGIN_IDENTITY_FREEZE_FIELDS)
    }


def frozen_facts_from_replay_record(record: Mapping[str, Any]) -> FrozenPluginIdentityFacts:
    """Reconstruct frozen facts from a replay record; raises on missing fields (§8.2)."""
    missing = [key for key in PLUGIN_IDENTITY_FREEZE_FIELDS if key not in record]
    if missing:
        raise ReplayIdentityMismatchError(
            f"replay record is missing frozen identity facts: {sorted(missing)} (§8.2)"
        )
    return FrozenPluginIdentityFacts(
        plugin_identity=str(record["plugin_identity"]),
        plugin_version=str(record["plugin_version"]),
        registry_object_identity=str(record["registry_object_identity"]),
    )


def validate_replay_identity_facts(
    original: FrozenPluginIdentityFacts,
    replay: FrozenPluginIdentityFacts,
) -> None:
    """Validate replay re-derivation against the frozen Plugin Identity (§8.2).

    The frozen Plugin Identity is a constraint: a mismatch invalidates the
    replay. Raises ReplayIdentityMismatchError on any fact mismatch.
    """
    if original.plugin_identity != replay.plugin_identity:
        raise ReplayIdentityMismatchError(
            "replay re-derivation violates the frozen Plugin Identity: "
            f"original={original.plugin_identity!r} replay={replay.plugin_identity!r} (§8.2)"
        )
    if original.plugin_version != replay.plugin_version:
        raise ReplayIdentityMismatchError(
            "replay re-derivation violates the frozen Plugin Version: "
            f"original={original.plugin_version!r} replay={replay.plugin_version!r} (§8.2)"
        )
    if original.registry_object_identity != replay.registry_object_identity:
        raise ReplayIdentityMismatchError(
            "replay re-derivation violates the frozen Registry Object Identity: "
            f"original={original.registry_object_identity!r} "
            f"replay={replay.registry_object_identity!r} (§8.2)"
        )