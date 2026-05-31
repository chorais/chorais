# Provider Entry: RemoteProvider

- provider_id: provider.remote.standard
- version: 1.0.0
- lane: provider.remote
- endpoint_rules: https endpoint required
- timeout_retry_rules: timeout_ms=5000, retries=2, backoff=deterministic-fixed
- determinism_rules: explicit retry policy and endpoint format
- governance_rules: policy checks required before usage
