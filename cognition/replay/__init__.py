"""
RDBC 1.0 — Replay Determinism Boundaries Contract Package (MP-5 packaging fix).

Contents:

    - ``replay_classifier``         — provider classification for replay
      determinism (deterministic vs non-deterministic providers by
      configuration).
    - ``replay_envelope``           — RDBC 1.0 replay envelope.
    - ``replay_validator``          — replay validation.
    - ``replay_drift``              — drift detection across latency, token
      usage, safety level, memory extraction and tool results.
    - ``replay_runtime_integration`` — runtime integration for replay.

This package previously lacked an ``__init__.py`` (MP-5 finding: cognition
packages omitted from packaging discovery). Added by M.4.4 S1 as a minimal,
purely documentary init — no re-exports, no behavioural surface
(S1 is foundational only; approved tech lead, 2026-09-29).
"""