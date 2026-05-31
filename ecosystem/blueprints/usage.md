# Blueprint Usage Guide

## Usage Flow

1. Select blueprint category.
2. Copy template file(s) into your project workspace.
3. Replace placeholders (name, version, lane, capability IDs, etc.).
4. Validate with CLI:
   - `chord explain <file>`
   - `chord inspect scena <file>`
   - `chord inspect ir <file>`
   - `chord inspect effective-ir <file>`
5. Run or test with:
   - `chord run <file>`
   - `chord test <file>`

## Best Practices

- Start from minimal templates and compose incrementally.
- Keep persona/capability/provider naming stable across files.
- Include deterministic test templates for every composed project.
- Keep metadata clear and governance-aligned.

## Integration Links

- Docs site: https://docs.chorais.dev/blueprints/usage
- VS Code extension: ../../editors/vscode/chord/README.md
- Zed extension: ../../editors/zed/chord/README.md
