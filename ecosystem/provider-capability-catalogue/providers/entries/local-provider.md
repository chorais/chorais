# Provider Entry: LocalProvider

- provider_id: provider.local.default
- version: 1.0.0
- lane: provider.local
- endpoint_rules: local endpoint only; no remote auth flow
- timeout_retry_rules: timeout_ms=3000, retries=2, backoff=deterministic-fixed
- determinism_rules: stable endpoint and timeout defaults
- governance_rules: no runtime execution semantics implied
