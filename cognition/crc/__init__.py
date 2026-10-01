"""
CEIT Deterministic Core & CRC-1.0 Envelope Package (MP-5 packaging fix).

Contents:

    - ``crc_assembler``    — CEIT-1.8: deterministic CRC-logical core assembly
      (no timestamps, hashing, or runtime metadata).
    - ``execution_wrapper`` — CEIT-1.9: wraps the CEIT-1.8 logical core with
      runtime metadata to form the full CRC-1.0 envelope.
    - ``replay_envelope``  — EE-1.0 wrapping skeleton
      (docs/design/cognition/execution-envelope-contract.md). **M-S8
      protected surface** — no modification or rename without ownership
      proof.

This package previously lacked an ``__init__.py`` (MP-5 finding: cognition
packages omitted from packaging discovery). Added by M.4.4 S1 as a minimal,
purely documentary init — no re-exports, no behavioural surface
(S1 is foundational only; approved tech lead, 2026-09-29).
"""