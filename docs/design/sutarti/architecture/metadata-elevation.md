# Sutarti Metadata Elevation

## Objective

Elevate local execution metadata to include Chorais identity/replay/provenance surfaces and append Sutarti distributed metadata additively.

## Canonical Metadata Inputs

Preferred local metadata source fields:
- chorais_identity
- chorais_identity_hash
- chorais_replay
- chorais_provenance

## Sutarti Additive Metadata

Sutarti may append:
- distributed lineage metadata
- distributed privacy mode and redaction markers
- deterministic conflict-resolution records
- cross-instance references and projection diagnostics

## Envelope Rules

- envelope_id and claim_hash should prefer chorais_identity_hash when present
- if Chorais identity hash is unavailable, fallback hashing is allowed for compatibility
- verification compares against Chorais identity hash when present
- Sutarti signatures must not overwrite Chorais identity fields

## Strict Delegation Requirements

- strict mode requires chorais_identity_hash for delegated execution envelopes
- strict mode requires chorais_replay metadata for delegated execution envelopes
- missing strict metadata raises structured delegation errors and emits identity/replay delegation failure telemetry
- permissive mode emits warnings and preserves existing fallback semantics
