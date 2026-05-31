"""
Memory Write Pipeline — X.4.3.3

Implements the deterministic write pipeline for the Chorus memory subsystem.
The pipeline is the sole caller of :class:`MemoryBackend.write` from runtime
code.

Pipeline stages
---------------
1. **Policy** — check the :class:`MemoryWritePolicy` set in the
   :class:`MemoryWriteConfig`.  ``DENY_ALL`` always raises
   :exc:`MemoryWritePolicyError`.  ``CONDITIONAL`` checks that the entry
   source is listed in ``allowed_sources`` (if any are configured).
   ``ALLOW_ALL`` skips source checks.
2. **Capability** — call ``backend.capabilities()`` and verify that
   ``supports_write`` is truthy.  Raises :exc:`MemoryWriteCapabilityError`
   when the backend advertises write as unsupported.
3. **Size** — if ``max_entry_size`` is set in the config, check the byte
   length of ``entry.text`` against that limit.  Raises
   :exc:`MemoryWritePolicyError` when the entry is too large.
4. **Write** — call ``backend.write(entry)``.

Configuration
-------------
All scena-level write constraints flow through :class:`MemoryWriteConfig`.
The calling layer (execution engine or :class:`MemoryRuntime`) is responsible
for constructing the config from the active execution context.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Mapping

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.backend import MemoryBackend, assert_backend_conformance
from chorais.memory.models import MemoryEntry


# ── Write policy errors ──────────────────────────────────────────────────────


class MemoryWritePolicyError(MemoryRegistryError):
    """
    Raised when the configured :class:`MemoryWritePolicy` denies a write.

    Examples:
    * ``DENY_ALL`` policy — all writes are rejected.
    * ``CONDITIONAL`` policy — the entry source is not in ``allowed_sources``.
    * The entry text exceeds ``max_entry_size``.
    """


class MemoryWriteCapabilityError(MemoryRegistryError):
    """
    Raised when the target backend advertises that it does not support writes.

    The pipeline checks ``backend.capabilities()`` for a ``supports_write``
    key.  If the value is falsy, this error is raised before the write is
    attempted.
    """


# ── Write policy enum ────────────────────────────────────────────────────────


class MemoryWritePolicy(str, Enum):
    """
    Governs whether a :class:`MemoryWritePipeline` will accept a write.

    Members
    -------
    ALLOW_ALL
        All writes are accepted unconditionally (aside from backend capability
        and size checks).
    DENY_ALL
        All writes are rejected with :exc:`MemoryWritePolicyError`.
    CONDITIONAL
        Writes are accepted only when the entry source matches one of the
        backend names listed in ``MemoryWriteConfig.allowed_sources``.  If
        ``allowed_sources`` is empty, all writes pass through (same as
        ``ALLOW_ALL``).
    """

    ALLOW_ALL = "allow_all"
    DENY_ALL = "deny_all"
    CONDITIONAL = "conditional"


# ── Write configuration ──────────────────────────────────────────────────────


@dataclass(frozen=True)
class MemoryWriteConfig:
    """
    Immutable configuration for a :class:`MemoryWritePipeline`.

    Fields
    ------
    policy:
        The governance policy to apply before every write.  Defaults to
        :attr:`MemoryWritePolicy.ALLOW_ALL`.
    backend_name:
        Logical name of the backend this config is bound to.  Used by
        :class:`~chorais.memory.memory_runtime.MemoryRuntime` for backend
        resolution — not used by the pipeline itself.  Defaults to
        ``"default"``.
    allowed_sources:
        Ordered tuple of source identifiers permitted under a ``CONDITIONAL``
        policy.  An empty tuple means no source restriction is applied.
        Ignored for ``ALLOW_ALL`` and ``DENY_ALL`` policies.
    max_entry_size:
        Maximum number of *characters* allowed in ``entry.text``.  ``None``
        means no size limit is enforced.
    """

    policy: MemoryWritePolicy = MemoryWritePolicy.ALLOW_ALL
    backend_name: str = "default"
    allowed_sources: tuple[str, ...] = field(default_factory=tuple)
    max_entry_size: int | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.policy, MemoryWritePolicy):
            raise MemoryWritePolicyError(
                f"policy must be a MemoryWritePolicy, got {type(self.policy).__name__!r}"
            )
        if not isinstance(self.backend_name, str) or not self.backend_name:
            raise MemoryWritePolicyError("backend_name must be a non-empty string")
        if not isinstance(self.allowed_sources, tuple):
            # Coerce list to tuple for ergonomics
            object.__setattr__(self, "allowed_sources", tuple(self.allowed_sources))
        if self.max_entry_size is not None and self.max_entry_size <= 0:
            raise MemoryWritePolicyError("max_entry_size must be a positive integer")


# ── Write pipeline ───────────────────────────────────────────────────────────


class MemoryWritePipeline:
    """
    Deterministic write pipeline for a single memory backend.

    All writes to a backend must pass through this pipeline so that
    governance policies, capability checks, and size constraints are applied
    uniformly.

    Parameters
    ----------
    backend:
        The memory backend to write to.  Must conform to the
        :class:`~chorais.memory.backend.MemoryBackend` protocol — conformance
        is checked eagerly at construction time via
        :func:`~chorais.memory.backend.assert_backend_conformance`.
    config:
        Optional write configuration.  Defaults to
        ``MemoryWriteConfig()`` (i.e. ``ALLOW_ALL`` with no restrictions).
    """

    def __init__(
        self,
        backend: MemoryBackend,
        config: MemoryWriteConfig | None = None,
    ) -> None:
        assert_backend_conformance(backend)
        self._backend = backend
        self._config = config if config is not None else MemoryWriteConfig()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @property
    def config(self) -> MemoryWriteConfig:
        """The write config bound to this pipeline instance."""
        return self._config

    def write(self, entry: MemoryEntry) -> None:
        """
        Run the full write pipeline for *entry*.

        Stages
        ------
        1. Policy check (DENY_ALL / CONDITIONAL source guard)
        2. Backend capability check (``supports_write``)
        3. Entry size check (``max_entry_size``)
        4. ``backend.write(entry)``

        Raises
        ------
        MemoryWritePolicyError
            If the policy denies the write or the entry is too large.
        MemoryWriteCapabilityError
            If the backend reports it does not support writes.
        """
        self._check_policy(entry)
        self._check_capability()
        self._check_size(entry)
        self._backend.write(entry)

    # ------------------------------------------------------------------
    # Pipeline stages
    # ------------------------------------------------------------------

    def _check_policy(self, entry: MemoryEntry) -> None:
        cfg = self._config
        if cfg.policy is MemoryWritePolicy.DENY_ALL:
            raise MemoryWritePolicyError(
                "Write denied: policy is DENY_ALL"
            )
        if cfg.policy is MemoryWritePolicy.CONDITIONAL and cfg.allowed_sources:
            source = entry.source
            if source not in cfg.allowed_sources:
                raise MemoryWritePolicyError(
                    f"Write denied: source {source!r} is not in allowed_sources"
                )

    def _check_capability(self) -> None:
        caps: Mapping[str, Any] = self._backend.capabilities()
        supports_write = caps.get("supports_write", True)
        if not supports_write:
            raise MemoryWriteCapabilityError(
                "Backend does not support write operations "
                "(capabilities['supports_write'] is falsy)"
            )

    def _check_size(self, entry: MemoryEntry) -> None:
        max_size = self._config.max_entry_size
        if max_size is not None and len(entry.text) > max_size:
            raise MemoryWritePolicyError(
                f"Entry text length {len(entry.text)} exceeds max_entry_size {max_size}"
            )


__all__ = [
    "MemoryWriteCapabilityError",
    "MemoryWriteConfig",
    "MemoryWritePolicy",
    "MemoryWritePipeline",
    "MemoryWritePolicyError",
]
