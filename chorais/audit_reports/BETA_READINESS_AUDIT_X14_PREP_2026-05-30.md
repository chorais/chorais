# Chorais Beta Readiness Audit (Pre-X.14.1)

Date: 2026-05-30
Scope: Runtime core, governance, stability, API surface, tests, docs, packaging/CI
Method: Code/test/doc review + representative regression run

Representative regression run executed during this audit:
- Command scope: runtime core + tools + MCP + scena entrypoint
- Result: 102 passed, 0 failed

---

## 1. Executive Summary

Chorais has strong deterministic runtime fundamentals and broad test depth across scena, runtime loop, tool invocation, provider binding, and replay semantics. However, it is not yet ready for API freeze or Beta as-is due to concrete release blockers:

- Packaging metadata points to a non-existent README file.
- Public runtime API surface is over-exposed and uses silent ImportError-to-None fallback in exported symbols.
- CI gating is incomplete for Beta-level quality control (no broad default lint/build/test workflow for mainline runtime changes).

MCP v1 implementation exists and passes targeted tests, but docs/examples and integration test depth are not yet Beta-complete.

---

## 2. Beta Readiness Verdict

Verdict: NOT READY

Blocking rationale:
- Packaging metadata blocker prevents reliable distribution metadata generation.
- CI coverage is insufficient for Beta reliability guarantees across runtime/API surfaces.
- MCP v1 is implemented but not documented at parity with existing tools-pack docs/examples.

---

## 3. API Freeze Readiness Verdict

Verdict: NOT READY

Blocking rationale:
- Current runtime public API is too broad and includes accidental/internal surface area.
- Export fallback behavior can silently expose None values when import cycles occur, which is incompatible with strict freeze contracts.

---

## 4. Critical Issues (MUST fix before freeze)

### C1. Broken project readme path in packaging metadata
- File(s): pyproject.toml
- Line(s)/Module(s): line 9
- Description: project.readme points to docs/PROJECT-OVERVIEW.md, but this file does not exist. This is a concrete release metadata defect.
- Severity: Critical
- Recommended fix: Update project.readme to an existing file (for example docs/tools/overview.md or a new top-level README.md committed in-repo) and validate build metadata generation.
- Blocks freeze: Yes
- Blocks Beta: Yes

### C2. Runtime API freeze risk from silent ImportError fallback to None
- File(s): chorais/runtime/__init__.py
- Line(s)/Module(s): lines 37-40, 73, 78 (and adjacent fallback assignments)
- Description: core exports are conditionally replaced with None on ImportError. This can produce unstable import contracts and masked failures in frozen API surfaces.
- Severity: Critical
- Recommended fix: remove silent None export behavior for freeze surface. Prefer explicit import-time failure for frozen APIs, or isolate optional/lazy modules behind non-exported helper accessors.
- Blocks freeze: Yes
- Blocks Beta: Yes

### C3. Excessive public API exposure in runtime package export surface
- File(s): chorais/runtime/__init__.py
- Line(s)/Module(s): line 350 (mass orchestration imports), line 761 (__all__ starts), line 909+ (MCP additions)
- Description: runtime package currently exports a very large mixed surface (runtime core + orchestration + diagnostics + internal helpers), increasing accidental drift risk and making freeze boundaries unclear.
- Severity: Critical
- Recommended fix: define an explicit frozen public subset for X.14.1, move non-frozen/internal symbols to module-local imports, and lock import path contract with tests.
- Blocks freeze: Yes
- Blocks Beta: Yes

---

## 5. High-Priority Issues (MUST fix before Beta)

### H1. CI gates are not Beta-complete for runtime/API changes
- File(s): .github/workflows/canonicalisation-regression-x537.yml, .github/workflows/evaluator-tranche-closure-x82n.yml
- Line(s)/Module(s): workflow scope (line 1 in both files)
- Description: only two tranche-specific workflows exist. No general default workflow is present for lint, packaging build checks, and broad runtime test enforcement on mainline changes.
- Severity: High
- Recommended fix: add a default CI workflow covering: ruff/lint, packaging build validation, and representative unit/integration matrix for runtime + tools + MCP + scena entrypoint.
- Blocks freeze: No
- Blocks Beta: Yes

### H2. MCP v1 documentation parity gap
- File(s): docs/tools/overview.md
- Line(s)/Module(s): lines 157-163 (reading guide)
- Description: tools docs cover invoker/binding/replay but there is no MCP v1 conceptual/API documentation set under docs/tools, despite MCP runtime modules being exported.
- Severity: High
- Recommended fix: add docs/tools/mcp-overview.md, mcp-provider.md, mcp-client.md, and mcp-error-mapping.md with canonical envelope and error examples.
- Blocks freeze: No
- Blocks Beta: Yes

### H3. Missing end-to-end MCP integration tests through default provider adapter and tool invoker
- File(s): tests/unit/test_mcp_*.py, chorais/runtime/provider_adapter.py, chorais/runtime/tool_invoker.py
- Line(s)/Module(s): provider_adapter.bind_target MCP path (line 145), tool_invoker integration path (module-level)
- Description: MCP tests cover client/provider/wrappers/envelope mapping, but there is no direct end-to-end test validating DefaultToolInvoker -> DefaultProviderAdapter (mcp.* provider_id path) -> MCP adapter behavior under governance + replay enforcement.
- Severity: High
- Recommended fix: add integration tests covering golden/dark paths for MCP provider IDs through the canonical invoker path.
- Blocks freeze: No
- Blocks Beta: Yes

---

## 6. Medium-Priority Issues (SHOULD fix before Beta)

### M1. Naming consistency risk in PersonaRuntimeContext governance fields
- File(s): chorais/runtime/runtime_classes.py
- Line(s)/Module(s): PersonaRuntimeContext (governanceMetadata + governance_metadata alias)
- Description: mixed camelCase/snake_case governance naming exists by design for compatibility, but increases API ambiguity at freeze boundary.
- Severity: Medium
- Recommended fix: formally document canonical field for frozen APIs and keep alias as compatibility-only path with explicit deprecation guidance.
- Blocks freeze: No
- Blocks Beta: No

### M2. Makefile is minimal and does not encode Beta quality gates
- File(s): Makefile
- Line(s)/Module(s): lines 1-7
- Description: only canon-status/canon-check targets exist; no standard target for lint/test/build checks.
- Severity: Medium
- Recommended fix: add non-destructive targets for audit parity (for example audit-test, audit-build, audit-lint).
- Blocks freeze: No
- Blocks Beta: No

---

## 7. Low-Priority Issues (CAN defer to X.15+)

### L1. Incomplete packaging metadata for ecosystem discoverability
- File(s): pyproject.toml
- Line(s)/Module(s): [project] block
- Description: classifiers, license metadata, and project URLs are absent.
- Severity: Low
- Recommended fix: add standard PyPI classifiers, license field/file, and homepage/repository/issue URLs.
- Blocks freeze: No
- Blocks Beta: No

### L2. Versioning strategy not explicitly documented
- File(s): pyproject.toml, docs/design/post-beta-roadmap.md
- Line(s)/Module(s): version = 0.1.0 in pyproject; no release policy document in docs set
- Description: static version exists, but no documented SemVer policy or freeze-versioning governance doc is present.
- Severity: Low
- Recommended fix: add a release/versioning policy doc and link it from contributing/release docs.
- Blocks freeze: No
- Blocks Beta: No

---

## 8. Missing Tests

1. MCP invoker/adaptor e2e tests
- Gap: no explicit test proving mcp.* provider_id through DefaultToolInvoker and DefaultProviderAdapter MCP bind path with strict replay enforcement.
- Candidate files: add tests under tests/unit/test_mcp_invoker_integration_x1360.py.

2. API surface freeze contract tests
- Gap: no test asserting a frozen, intentional runtime import surface.
- Candidate files: tests/unit/test_runtime_api_surface_freeze_x141.py.

3. Packaging metadata validation test
- Gap: no automated check that project.readme path exists and build metadata is valid.
- Candidate files: tests/unit/test_packaging_metadata_x14.py or CI build step.

---

## 9. Missing Documentation

1. MCP v1 conceptual and API docs under docs/tools
- Missing: architecture, envelope mapping, error mapping, strict replay interaction, provider/client integration model.

2. Public runtime API freeze document
- Missing: explicit frozen import paths and symbols for X.14.

3. Beta quality gate docs
- Missing: authoritative CI/test/lint/build requirements for Beta acceptance.

---

## 10. Missing Examples

1. MCP examples
- Missing runnable examples for:
  - MCP client invoking a tool
  - MCP provider exposing invoker-backed tools
  - MCP error and replay-metadata handling

2. Scena execution examples in examples/
- Current examples directory only contains tools/ examples.
- Missing runnable scena examples tied to runtime entrypoint usage for Beta docs parity.

3. Provider binding with MCP provider IDs
- Missing dedicated example demonstrating mcp.* provider binding and deterministic envelope output.

---

## 11. Packaging/CI Gaps

1. Packaging
- project.readme path invalid (critical).
- missing classifiers/license/urls metadata (low).

2. CI
- only tranche-specific workflows present.
- no default broad gate for runtime/API changes.
- no explicit packaging build validation in CI.

3. Quality gates
- no unified CI policy enforcing API-surface stability and MCP integration regression in one place.

---

## 12. Recommended X.14 Task Ordering

1. X.14.0A - Packaging metadata hard fix
- Fix readme path and add packaging validation gate.

2. X.14.0B - Runtime API freeze boundary definition
- Define frozen runtime public surface and remove/contain unstable exports and silent None fallbacks.

3. X.14.0C - API freeze tests
- Add import-surface contract tests and path stability tests.

4. X.14.0D - CI gate expansion
- Add default lint/build/test matrix for runtime/tools/MCP/scena entrypoints.

5. X.14.0E - MCP integration hardening
- Add missing end-to-end invoker+adapter MCP tests.

6. X.14.0F - MCP docs/examples parity
- Add docs and runnable examples matching existing tools-pack style.

7. X.14.1 - Runtime Entrypoint Consolidation & API Freeze
- Proceed only after steps 1-6 are green and enforced in CI.

---

## Evidence Snapshot

- Packaging readme reference:
  - pyproject.toml:9
- Runtime import fallback-to-None:
  - chorais/runtime/__init__.py:37-40, chorais/runtime/__init__.py:73, chorais/runtime/__init__.py:78
- Large runtime export surface:
  - chorais/runtime/__init__.py:350, chorais/runtime/__init__.py:761
- MCP bind path present:
  - chorais/runtime/provider_adapter.py:145
- Tool invoker runtime.* error typing expansion:
  - chorais/runtime/tool_invoker.py:642-646
- Strict replay tests present:
  - tests/unit/test_tool_invoker_x1355.py:268
  - tests/unit/test_mcp_client_x1360.py:67
- MCP docs gap signal (tools guide lacks MCP section):
  - docs/tools/overview.md:157-163
- CI workflow inventory (only two workflows):
  - .github/workflows/canonicalisation-regression-x537.yml
  - .github/workflows/evaluator-tranche-closure-x82n.yml
