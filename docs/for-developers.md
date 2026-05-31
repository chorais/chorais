# For Developers

Status: Developer navigation guide
Audience: Developers using Chorais and Chord

## CLI Usage

Start with:

- [Chord CLI specification](spec/chord/chord-cli.md)
- [CLI extensions](spec/chord/chord-cli-extensions.md)
- [Language overview](chord/language_overview.md)
- [Chord VS Code extension](../editors/vscode/chord/README.md)
- [Chord Zed extension](../editors/zed/chord/README.md)

## Diagnostics Usage

Diagnostics entrypoints:

- `chord explain <file>`
- `chord inspect scena <file>`
- `chord inspect ir <file>`
- `chord inspect effective-ir <file>`

Read:

- [CLI diagnostics notes](contributing/cli-diagnostics.md)
- [CLI diagnostics tranche design](design/tranches/developer-experience.cli-diagnostics.md)

## Examples

- [Examples landing page](examples/README.md)
- [Basic scena example](examples/basic_scena.md)
- [Provider scena example](examples/provider_scena.md)
- [MCP scena example](examples/mcp_scena.md)
- [Replay inspection example](examples/replay_inspection.md)
- [Blueprint ecosystem tranche](design/tranches/ecosystem.blueprints.md)
- [Blueprint usage hub](examples/README.md)

## Blueprint Ecosystem

- [Blueprint index](../ecosystem/blueprints/README.md)
- [Blueprint taxonomy](../ecosystem/blueprints/taxonomy.md)
- [Blueprint usage guide](../ecosystem/blueprints/usage.md)
- [Blueprint examples](../ecosystem/blueprints/examples/README.md)
- [Blueprint ecosystem ADR](adr/0064-blueprints.md)
- [Blueprint ecosystem diagram](design/diagrams/blueprints/overview.mmd)

## Blueprint Audit

- [Blueprint audit prompt](../ecosystem/blueprints/audit/prompt-d-blueprints-audit.md)
- [Blueprint audit report template](../ecosystem/blueprints/audit/report-template.md)
- [Blueprint audit README](../ecosystem/blueprints/audit/README.md)
- [Blueprint audit CI guide](../ecosystem/blueprints/audit/ci.md)
- [Blueprint audit ADR](adr/0065-blueprints-audit.md)
- [Blueprint audit diagram](design/diagrams/blueprints-audit/overview.mmd)

## Patterns

Use these pattern-library entry points:

- [Scena pattern library index](../ecosystem/scena-pattern-library/README.md)
- [Scena pattern taxonomy](../ecosystem/scena-pattern-library/taxonomy.md)
- [Scena pattern usage guide](../ecosystem/scena-pattern-library/usage.md)
- [Scena pattern maintenance guide](../ecosystem/scena-pattern-library/maintenance.md)
- [Scena pattern library ADR](adr/0067-scena-pattern-library.md)
- [Scena pattern library diagram](design/diagrams/scena-pattern-library/overview.mmd)
- [Scena pattern audit expansion notes](../ecosystem/scena-pattern-library/audit-expansion-notes.md)

## How To Read Scena, IR, and EffectiveIR

- [Scena overview](scena/overview.md)
- [Scena IR](scena/ir.md)
- [Effective IR](scena/effective_ir.md)
- [Chord effective IR spec](spec/chord/chord-effective-ir.md)
- [Lowering contract](spec/chord/chord-lowering-contract-frozen-xm3.md)

## Architecture and Specs

- [Architecture landing page](design/architecture/README.md)
- [Specs landing page](spec/README.md)
- [Governance landing page](governance/README.md)
- [IDE VS Code ADR](adr/0062-ide-vscode.md)
- [IDE VS Code diagram](design/diagrams/ide-vscode/overview.mmd)
- [IDE Zed ADR](adr/0063-ide-zed.md)
- [IDE Zed diagram](design/diagrams/ide-zed/overview.mmd)
- [Blueprint ecosystem ADR](adr/0064-blueprints.md)
- [Blueprint ecosystem diagram](design/diagrams/blueprints/overview.mmd)
- [Blueprint contributor notes](contributing/blueprints.md)

## Agent Context Bundles

- [Bundle index](../ecosystem/agent-context-bundles/README.md)
- [Bundle taxonomy](../ecosystem/agent-context-bundles/taxonomy.md)
- [Bundle usage guide](../ecosystem/agent-context-bundles/usage.md)
- [Bundle maintenance guide](../ecosystem/agent-context-bundles/maintenance.md)
- [Bundle ADR](adr/0066-agent-context-bundles.md)
- [Bundle diagram](design/diagrams/agent-context-bundles/overview.mmd)
- [Audit expansion notes](../ecosystem/agent-context-bundles/audit/expansion-notes.md)

## Provider Capability Catalogue

- [Catalogue index](../ecosystem/provider-capability-catalogue/README.md)
- [Catalogue taxonomy](../ecosystem/provider-capability-catalogue/taxonomy.md)
- [Catalogue usage guide](../ecosystem/provider-capability-catalogue/usage.md)
- [Catalogue maintenance guide](../ecosystem/provider-capability-catalogue/maintenance.md)
- [Catalogue ADR](adr/0068-provider-capability-catalogue.md)
- [Catalogue diagram](design/diagrams/provider-capability-catalogue/overview.mmd)
- [Audit expansion notes](../ecosystem/provider-capability-catalogue/audit-expansion-notes.md)

## Blueprint Publishing

- [Publishing index](../ecosystem/blueprints/publishing/README.md)
- [Publishing taxonomy](../ecosystem/blueprints/publishing/taxonomy.md)
- [Publishing usage guide](../ecosystem/blueprints/publishing/usage.md)
- [Publishing maintenance guide](../ecosystem/blueprints/publishing/maintenance.md)
- [Publishing ADR](adr/0069-blueprints-publishing.md)
- [Publishing diagram](design/diagrams/blueprints-publishing/overview.mmd)
- [Publishing audit expansion notes](../ecosystem/blueprints/publishing/audit-expansion-notes.md)

## Docs-Site Automation

- [Automation index](site-automation/README.md)
- [Automation taxonomy](site-automation/taxonomy.md)
- [Automation usage guide](site-automation/usage.md)
- [Automation maintenance guide](site-automation/maintenance.md)
- [Automation ADR](adr/0070-docs-site-automation.md)
- [Automation diagram](design/diagrams/docs-site-automation/overview.mmd)
- [Automation audit expansion notes](site-automation/audit-expansion-notes.md)

## Runtime Contract Suite

- [Contract suite index](../ecosystem/runtime-contract-suite/README.md)
- [Contract suite taxonomy](../ecosystem/runtime-contract-suite/taxonomy.md)
- [Contract suite usage guide](../ecosystem/runtime-contract-suite/usage.md)
- [Contract suite maintenance guide](../ecosystem/runtime-contract-suite/maintenance.md)
- [Contract suite ADR](adr/0071-runtime-contract-suite.md)
- [Contract suite diagram](design/diagrams/runtime-contract-suite/overview.mmd)
- [Contract suite audit expansion notes](../ecosystem/runtime-contract-suite/audit-expansion-notes.md)

## Agent Bundle Publishing

- [Publishing index](../ecosystem/agent-bundle-publishing/README.md)
- [Publishing taxonomy](../ecosystem/agent-bundle-publishing/taxonomy.md)
- [Publishing usage guide](../ecosystem/agent-bundle-publishing/usage.md)
- [Publishing maintenance guide](../ecosystem/agent-bundle-publishing/maintenance.md)
- [Publishing ADR](adr/0072-agent-bundle-publishing.md)
- [Publishing diagram](design/diagrams/agent-bundle-publishing/overview.mmd)
- [Publishing audit expansion notes](../ecosystem/agent-bundle-publishing/audit-expansion-notes.md)
