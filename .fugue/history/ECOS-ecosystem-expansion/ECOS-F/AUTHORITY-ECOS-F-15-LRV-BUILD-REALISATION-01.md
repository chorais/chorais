# AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
## Runtime Build & Operational Packaging Review

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
Programme: ECOS-F:15 Lattice Realisation Validation
Status: COMMISSIONED
Classification: Buildability, Operational Packaging & Third-Party Reproducibility

---

## 1. Purpose

Treat LRV itself as a buildable product.

A self-hosted clean-room runtime should have one final proof:

> **A competent third-party developer can build it, configure it, run it, and understand what happened.**

That is a realisation claim, and therefore belongs inside LRV before final assessment (S13).

## 2. Scope

The review shall cover:

- `cmd/lrv`
- `cmd/...`
- Build Process
- Developer Setup
- Provider Configuration
- Operational Parameters
- Runtime Packaging
- Third-Party Reproducibility

## 3. Required Outcomes

**BR-1 — LRV As Product.** Confirm `lrv` is a first-class build output, not merely a test harness.

**BR-2 — Runtime Configuration.** Remove hard-coded operational assumptions where practical. Promote Model, Endpoint, Port, Context Size, Generation Limits, Retry Limits, Execution Salt Controls to explicit runtime configuration surfaces. The requirement is not "No defaults" — the requirement is **"No hidden operational dependency."**

**BR-3 — Standard Build.** Create a `Makefile` as the canonical build entry point. Minimum targets: `make build`, `make test`, `make verify`, `make lrv`, `make clean`, plus any obvious equivalents.

**BR-4 — Reproducible Developer Workflow.** A third-party developer should be able to Clone → Build → Test → Run → Verify without programme-historic knowledge.

## 4. Deliverables

- **BR-D1** Build Inventory
- **BR-D2** Configuration Surface Inventory
- **BR-D3** Makefile & Build Process
- **BR-D4** Developer Reproduction Guide
- **BR-D5** Operational Packaging Review
- **BR-D6** Third-Party Build Validation

## 5. Acceptance Criteria

- **AC-BR-1** LRV buildable from repository root.
- **AC-BR-2** Runtime endpoint configurable.
- **AC-BR-3** Model configurable.
- **AC-BR-4** Context limits configurable.
- **AC-BR-5** Provider assumptions documented.
- **AC-BR-6** Independent developer can follow documented steps.
- **AC-BR-7** No accepted LRV evidence invalidated.
- **AC-BR-8** Existing estates remain replayable.

## 6. Relationship To Traceability Matrix

The matrix already answers *where is capability X proven?* — this build review answers *how does somebody actually run capability X?* Those are complementary.

## 7. Programme Sequence

TRACEABILITY-MATRIX-01 (accepted) → BUILD-REALISATION-01 → S12 (already accepted) → S13 Final Realisation Assessment.
