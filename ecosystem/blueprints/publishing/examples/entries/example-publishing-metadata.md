# Example Publishing Metadata

```yaml
blueprint_id: scena-retrieval-core
version: 1.4.0
compatibility_range: '>=1.3.0,<2.0.0'
release_note: ecosystem/blueprints/publishing/release-notes/entries/release-note-example.md
changelog: ecosystem/blueprints/publishing/changelogs/entries/changelog-example.md
determinism:
  deterministic_ordering: true
  stable_identifiers: true
  stable_cross_links: true
governance:
  review_state: approved
  approval_gate: required
  audit_prompt: prompt-d-blueprints-audit
lifecycle:
  state: published
  support_tier: lts-12m
```
