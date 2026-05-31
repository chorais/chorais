# Prompt D: Blueprint Multi-Pass Audit Prompt

Status: Canonical Mode-2 audit workflow for blueprint ecosystem integrity.
Audience: Maintainers, release stewards, and automation agents.
Scope: Audit/tooling/governance only.

## 1. Objective

Run a deterministic, machine-readable, three-pass audit over all artefacts under `ecosystem/blueprints/` and emit a single structured result payload with pass/fail status.

Required result sections:

- structural findings
- compiler findings
- behavioural findings
- determinism findings
- governance findings
- summary with pass/fail

## 2. Inputs

- Blueprint root: `ecosystem/blueprints/`
- Categories:
  - `scena/`
  - `persona/`
  - `capability/`
  - `provider/`
  - `tests/`
  - `project-templates/`
  - `examples/`
- Reference docs:
  - `ecosystem/blueprints/README.md`
  - `ecosystem/blueprints/taxonomy.md`
  - `ecosystem/blueprints/usage.md`
  - `ecosystem/blueprints/maintenance.md`
- Governance references:
  - `docs/adr/0065-blueprints-audit.md`
  - `docs/design/tranches/ecosystem.blueprints-audit-prompt.md`
- Agent-context bundle references:
  - `ecosystem/agent-context-bundles/README.md`
  - `ecosystem/agent-context-bundles/taxonomy.md`
  - `ecosystem/agent-context-bundles/maintenance.md`
- Scena-pattern-library references:
  - `ecosystem/scena-pattern-library/README.md`
  - `ecosystem/scena-pattern-library/taxonomy.md`
  - `ecosystem/scena-pattern-library/maintenance.md`
  - `ecosystem/scena-pattern-library/audit-expansion-notes.md`
- Provider-capability-catalogue references:
  - `ecosystem/provider-capability-catalogue/README.md`
  - `ecosystem/provider-capability-catalogue/taxonomy.md`
  - `ecosystem/provider-capability-catalogue/maintenance.md`
  - `ecosystem/provider-capability-catalogue/audit-expansion-notes.md`
- Blueprints-publishing references:
  - `ecosystem/blueprints/publishing/README.md`
  - `ecosystem/blueprints/publishing/taxonomy.md`
  - `ecosystem/blueprints/publishing/maintenance.md`
  - `ecosystem/blueprints/publishing/audit-expansion-notes.md`
- Docs-site-automation references:
  - `docs/site-automation/README.md`
  - `docs/site-automation/taxonomy.md`
  - `docs/site-automation/maintenance.md`
  - `docs/site-automation/audit-expansion-notes.md`
- Runtime-contract-suite references:
  - `ecosystem/runtime-contract-suite/README.md`
  - `ecosystem/runtime-contract-suite/taxonomy.md`
  - `ecosystem/runtime-contract-suite/maintenance.md`
  - `ecosystem/runtime-contract-suite/audit-expansion-notes.md`
- Agent-bundle-publishing references:
  - `ecosystem/agent-bundle-publishing/README.md`
  - `ecosystem/agent-bundle-publishing/taxonomy.md`
  - `ecosystem/agent-bundle-publishing/maintenance.md`
  - `ecosystem/agent-bundle-publishing/audit-expansion-notes.md`

## 3. Deterministic Execution Rules

1. Discover all files in lexical order.
2. Normalize paths to workspace-relative form.
3. Execute Pass 1 over all discovered artefacts.
4. Execute Pass 2 only for files that pass Pass 1 gating.
5. Execute Pass 3 only for project templates/examples that pass Pass 2 gating.
6. Emit stable ordering for all finding arrays.
7. Use deterministic severity levels: `error`, `warning`, `info`.
8. Return non-zero audit status when any blocking error exists.

## 4. Pass 1 - Structural Audit

For every artefact under `ecosystem/blueprints/`, validate:

- directory structure
- file presence
- naming conventions
- metadata correctness
- persona/capability/provider reference correctness
- determinism markers
- README presence
- cross-link presence
- template placeholders

Structural checks include:

- category directory presence
- required category README and examples folder presence
- template file naming consistency
- reference target existence for local relative links
- placeholder markers tracked and declared (for templates)
- bundle category presence for `ecosystem/agent-context-bundles/`
- bundle required files (`bundle.md`, `README.md`, `curated-artifacts.md`, examples)
- bundle audit expansion note presence and cross-link integrity
- scena-pattern-library category presence for `ecosystem/scena-pattern-library/`
- scena-pattern-library required files (`pattern.md`, `README.md`, templates, examples)
- scena-pattern-library cross-link integrity across docs/blueprints/bundles
- scena-pattern-library template placeholder declarations and tracking
- catalogue section presence for `ecosystem/provider-capability-catalogue/`
- catalogue required files (`catalogue.md`, `README.md`, `entries/`, usage examples)
- catalogue cross-link integrity across blueprints/pattern-library/agent bundles
- catalogue metadata and lifecycle surface presence

### Pass 1 Output Block

Emit JSON as:

```json
{
  "pass": "structural",
  "status": "pass|fail",
  "findings": [
    {
      "path": "ecosystem/blueprints/...",
      "check": "directory-structure|file-presence|naming|metadata|references|determinism|readme|cross-links|placeholders",
      "severity": "error|warning|info",
      "message": "...",
      "rule_id": "BP-STR-XXX"
    }
  ],
  "totals": {
    "errors": 0,
    "warnings": 0,
    "infos": 0
  }
}
```

## 5. Pass 2 - Compiler Pipeline Audit

For every `*.chord` file under scena/persona/capability/provider/tests:

- run `chord explain <file>`
- run `chord inspect scena <file>`
- run `chord inspect ir <file>`
- run `chord inspect effective-ir <file>`
- validate scena -> IR -> EffectiveIR pipeline progression
- capture errors/warnings
- validate governance rules

Pipeline checks:

- command exit statuses
- missing pipeline stage outputs
- stage consistency expectations across inspect commands
- governance compliance flags for audit boundaries
- non-invasive guarantee (no runtime/compiler execution beyond documented CLI checks)

### Pass 2 Output Block

Emit JSON as:

```json
{
  "pass": "compiler",
  "status": "pass|fail",
  "findings": [
    {
      "path": "ecosystem/blueprints/...",
      "command": "chord explain|chord inspect scena|chord inspect ir|chord inspect effective-ir",
      "severity": "error|warning|info",
      "message": "...",
      "rule_id": "BP-CMP-XXX"
    }
  ],
  "pipeline": {
    "scena_to_ir": "pass|fail",
    "ir_to_effective_ir": "pass|fail"
  },
  "totals": {
    "errors": 0,
    "warnings": 0,
    "infos": 0
  }
}
```

## 6. Pass 3 - Behavioural Audit

For every project template and example project:

- run `chord test <target>`
- validate persona routing correctness
- validate capability/provider binding correctness
- validate provider lane correctness
- validate replay/debug correctness
- validate metadata compliance
- validate determinism

Behavioural checks:

- expected test execution outcomes
- routing and binding consistency across referenced artefacts
- replay/debug field alignment with template intent
- repeated-run stability signal (deterministic pass/fail)

### Pass 3 Output Block

Emit JSON as:

```json
{
  "pass": "behavioural",
  "status": "pass|fail",
  "findings": [
    {
      "path": "ecosystem/blueprints/...",
      "check": "chord-test|persona-routing|capability-provider-binding|provider-lane|replay-debug|metadata|determinism",
      "severity": "error|warning|info",
      "message": "...",
      "rule_id": "BP-BHV-XXX"
    }
  ],
  "totals": {
    "errors": 0,
    "warnings": 0,
    "infos": 0
  }
}
```

## 7. Final Output Contract

Emit one deterministic machine-readable JSON document with this top-level layout:

```json
{
  "audit": "blueprints-multi-pass",
  "version": "1.0",
  "timestamp_utc": "ISO-8601",
  "root": "ecosystem/blueprints",
  "structural_findings": {},
  "compiler_findings": {},
  "behavioural_findings": {},
  "determinism_findings": {
    "status": "pass|fail",
    "findings": []
  },
  "governance_findings": {
    "status": "pass|fail",
    "findings": []
  },
  "summary": {
    "status": "pass|fail",
    "errors": 0,
    "warnings": 0,
    "artefacts_scanned": 0,
    "passes_completed": ["structural", "compiler", "behavioural"]
  }
}
```

## 8. Governance Guardrails

The audit must enforce:

- no modifications under `chord/` or `chorais/`
- no semantic changes to scena/IR/EffectiveIR/runtime/CLI
- no runtime dependency additions
- deterministic behaviour preservation
- docs-only and governance-link integrity for audit documentation
- bundle governance alignment for agent-context bundles

## 9. Agent-Context Bundle Expansion Checks

Prompt D must include bundle-level validation, executed deterministically and docs-only:

### Bundle Structural Checks

- verify all required bundle categories under `ecosystem/agent-context-bundles/`
- verify each bundle has `bundle.md`, `README.md`, `curated-artifacts.md`, and usage example
- verify top-level bundle docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)

### Bundle Determinism Checks

- verify deterministic markers and stable ordering declarations in bundle docs
- verify link-only references and absence of non-deterministic payload guidance
- verify repeated-run output stability for bundle audit sections

### Bundle Governance Checks

- verify bundle boundaries exclude `chord/` and `chorais/` code surfaces
- verify runtime/compiler semantic non-invasion statements are present
- verify audit expansion notes are linked and consistent with Prompt D

## 10. Failure Handling

When failures occur:

1. mark affected pass as `fail`
2. include actionable remediation hints per finding
3. preserve remaining pass outputs for diagnostics
4. set final summary status to `fail`

## 11. Scena-Pattern-Library Expansion Checks

Prompt D must include scena-pattern-library validation, executed deterministically and docs-only.

### Scena-Pattern-Library Structural Checks

- verify required category directories and top-level docs under `ecosystem/scena-pattern-library/`
- verify each category has `pattern.md`, `README.md`, `templates/`, and `examples/`
- verify template and usage-example presence per category

### Scena-Pattern-Library Determinism Checks

- verify deterministic markers and stable ordering declarations in pattern docs
- verify explicit template stage naming and transition declarations
- verify no non-deterministic content guidance in pattern-library surfaces

### Scena-Pattern-Library Governance Checks

- verify boundary statements exclude `chord/` and `chorais/` code surfaces
- verify no runtime/compiler semantic modification statements are preserved
- verify governance and determinism rule sections are present in pattern docs

### Scena-Pattern-Library Cross-link Checks

- verify links to blueprints, agent-context-bundles, ADR, and diagram surfaces
- verify link targets exist and are consistent with taxonomy and usage docs

### Scena-Pattern-Library Template Placeholder Checks

- verify placeholders are deterministic and declared where used
- verify placeholder conventions remain stable across templates

## 12. Provider-Capability-Catalogue Expansion Checks

Prompt D must include provider-capability-catalogue validation, executed deterministically and docs-only.

### Catalogue Structural Checks

- verify required sections under `ecosystem/provider-capability-catalogue/`
- verify each section has `catalogue.md`, `README.md`, `entries/`, and usage examples
- verify top-level docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)

### Catalogue Determinism Checks

- verify stable identifier conventions for provider and capability IDs
- verify deterministic ordering and versioned constraints in mapping entries
- verify no non-deterministic content guidance in catalogue surfaces

### Catalogue Governance Checks

- verify governance, versioning, compatibility, and deprecation rule presence
- verify boundary statements exclude `chord/` and `chorais/` code surfaces
- verify no runtime/compiler semantic modification statements are preserved

### Catalogue Metadata Schema Checks

- verify provider/capability/mapping schemas are present and consistent
- verify determinism and governance markers are present
- verify entry fields align with schema-required keys

### Catalogue Cross-link Checks

- verify links to blueprints, scena-pattern-library, agent-context-bundles, ADR, and diagram surfaces
- verify link targets exist and remain consistent with taxonomy and usage docs

### Catalogue Lifecycle Checks

- verify provider/capability/mapping lifecycle definitions are present
- verify deprecation and removal workflow docs are present and linked

## 13. Blueprints-Publishing Expansion Checks

Prompt D must include blueprints-publishing validation, executed deterministically and docs-only.

### Publishing Structural Checks

- verify required sections under `ecosystem/blueprints/publishing/`
- verify each section has `publishing.md`, `README.md`, `entries/`, and usage examples
- verify top-level docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)

### Publishing Metadata Checks

- verify publishing metadata schema is present and consistent
- verify determinism, governance, and compatibility markers are present
- verify publishing entries align with schema-required keys

### Publishing Governance Checks

- verify publishing governance, review, approval, and release gate rule presence
- verify boundary statements exclude `chord/` and `chorais/` code surfaces
- verify no runtime/compiler semantic modification statements are preserved

### Publishing Versioning Checks

- verify semantic versioning, compatibility, breaking-change, and deprecation rule presence
- verify version negotiation rules are documented and deterministic

### Publishing Lifecycle Checks

- verify blueprint lifecycle, publishing workflow, deprecation workflow, and removal workflow docs exist
- verify long-term support rules are present and linked

### Publishing Cross-link Checks

- verify links to blueprints, scena-pattern-library, provider-capability-catalogue, and agent-context-bundles
- verify links to publishing ADR and publishing diagram surfaces
- verify publishing audit expansion notes remain consistent with Prompt D

## 14. Docs-Site-Automation Expansion Checks

Prompt D must include docs-site-automation validation, executed deterministically and docs-only.

### Docs-Site-Automation Structural Checks

- verify required sections under `docs/site-automation/`
- verify each section has `automation.md`, `README.md`, `entries/`, and usage examples
- verify top-level docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)

### Docs-Site-Automation Metadata Checks

- verify docs-site metadata schema is present and consistent
- verify determinism and governance markers are present
- verify automation entries align with schema-required keys

### Docs-Site-Automation Governance Checks

- verify docs-site governance, review, approval, and release gate rule presence
- verify boundary statements exclude `chord/` and `chorais/` code surfaces
- verify no runtime/compiler semantic modification statements are preserved

### Docs-Site-Automation Versioning Checks

- verify docs-site versioning, negotiation, and compatibility rule presence
- verify version metadata schema is documented and deterministic

### Docs-Site-Automation Cross-link Checks

- verify links to blueprints, scena-pattern-library, provider-capability-catalogue, agent-context-bundles, and blueprints-publishing
- verify links to docs-site automation ADR and diagram surfaces
- verify docs-site automation audit expansion notes remain consistent with Prompt D

### Docs-Site-Automation Index Checks

- verify index generation and metadata schema rules are present
- verify deterministic index ordering and governance declarations are present

## 15. Runtime-Contract-Suite Expansion Checks

Prompt D must include runtime-contract-suite validation, executed deterministically and docs-only.

### Runtime-Contract-Suite Structural Checks

- verify required sections under `ecosystem/runtime-contract-suite/`
- verify each section has `contract.md`, `invariants.md`, `metadata-schema.md`, `README.md`, and usage examples
- verify top-level docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)

### Runtime-Contract-Suite Metadata Checks

- verify runtime-contract-suite metadata schema and markers are present and consistent
- verify entry fields align with schema-required keys where applicable

### Runtime-Contract-Suite Governance Checks

- verify contract governance, review, approval, release gate, and audit integration rule presence
- verify boundary statements exclude `chord/` and `chorais/` code surfaces
- verify no runtime/evaluator semantic modification statements are preserved

### Runtime-Contract-Suite Determinism Checks

- verify determinism invariants and stable ordering rules are documented
- verify stable persona and provider/capability invocation rules are documented

### Runtime-Contract-Suite Cross-link Checks

- verify links to blueprints, scena-pattern-library, provider-capability-catalogue, agent-context-bundles, blueprints-publishing, and docs-site automation
- verify links to runtime-contract-suite ADR and diagram surfaces
- verify runtime-contract-suite audit expansion notes remain consistent with Prompt D

## 16. Agent-Bundle-Publishing Expansion Checks

Prompt D must include agent-bundle-publishing validation, executed deterministically and docs-only.

### Agent-Bundle-Publishing Structural Checks

- verify required sections under `ecosystem/agent-bundle-publishing/`
- verify each section has `publishing.md`, `README.md`, `entries/`, and usage examples
- verify top-level docs (`README.md`, `taxonomy.md`, `usage.md`, `maintenance.md`)

### Agent-Bundle-Publishing Metadata Checks

- verify publishing metadata schema is present and consistent
- verify determinism, governance, and compatibility markers are present
- verify publishing entries align with schema-required keys

### Agent-Bundle-Publishing Governance Checks

- verify publishing governance, review, approval, and release gate rule presence
- verify boundary statements exclude `chord/` and `chorais/` code surfaces
- verify no runtime/compiler semantic modification statements are preserved

### Agent-Bundle-Publishing Versioning Checks

- verify semantic versioning, compatibility, breaking-change, and deprecation rule presence
- verify version negotiation rules are documented and deterministic

### Agent-Bundle-Publishing Lifecycle Checks

- verify agent-bundle lifecycle, publishing workflow, deprecation workflow, and removal workflow docs exist
- verify long-term support rules are present and linked

### Agent-Bundle-Publishing Cross-link Checks

- verify links to blueprints, scena-pattern-library, provider-capability-catalogue, agent-context-bundles, blueprints-publishing, docs-site automation, and runtime-contract-suite
- verify links to agent-bundle-publishing ADR and diagram surfaces
- verify agent-bundle-publishing audit expansion notes remain consistent with Prompt D
