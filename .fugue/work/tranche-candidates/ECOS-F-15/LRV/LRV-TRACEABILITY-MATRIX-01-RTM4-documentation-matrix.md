# LRV-TRACEABILITY-MATRIX-01 — RTM-4 Documentation Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Path shorthand:** `[ECOS-F]` = `chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` · `[TC]` = `chorais/.fugue/work/tranche-candidates/ECOS-F-15/` · `[T15]` = `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/`

## 1. Purpose

RTM-4 maps where the documented explanations of the realised system live, by audience and purpose, so a reviewer, maintainer, auditor or new joiner can find the right document without programme-history review.

## 2. Documentation surfaces

| Surface | Location | Contents | Primary Audience |
|---|---|---|---|
| **Architecture orientation extract** | `[TC]/LRV/LRV-S11-L8-architecture-explanation-extract.md` | Implementation-free explanation of what Lattice is and how understanding works (AC-L-19) | New joiners, reviewers |
| **Governance orientation extract** | `[TC]/LRV/LRV-S11-L9-governance-explanation-extract.md` | Governance-boundary explanation quoting the boundary of record (AC-L-20) | Auditors, governance reviewers |
| **Canonical example assessment** | `[TC]/LRV/LRV-S11-L7-canonical-example-assessment.md` | EX-L1..L6 evaluated against AC-CAN-1..5; roles: identity · mechanism · epistemics · conflict · robustness · boundary | Programme reviewers |
| **Self-description corpus packs** | `[TC]/LRV/LRV-S11-L1..L6` | Corpus descriptor set, capability explanation (L-M1 trace matrix), governance boundary analysis (L-C3), failure-handling analysis, comparative review, verification report | Reviewers, auditors |
| **Live self-description packs** | `[TC]/LRV/LRV-S11-LIVE-D1..D4` | Focused self-description analysis, capability accuracy matrix (15/15), boundary accuracy matrix (10/10), acceptance recommendation | Authority, reviewers |
| **Runtime stage realisation matrix** | `[TC]/LRV/LRV-RV-01-runtime-stage-realisation-matrix.md` | RS-1..RS-16 → stage model, owning workstream + disposition, implementation reference, evidence reference | Maintainers |
| **Workstream realisation matrix** | `[TC]/LRV/LRV-RV-02-workstream-realisation-matrix.md` | WS-A..WS-E classifications, closure chains, preservation receipts, findings | Maintainers, auditors |
| **Intent-vs-realisation / negative-capability / emergent-architecture matrices** | `[TC]/LRV/LRV-RV-03/04/05` | What was intended vs realised; what the runtime deliberately cannot do; emergent architecture review | Reviewers, architects |
| **Control corpus inventory** | `[TC]/LRV/LRV-CC-01-control-corpus-index.md` | RS-1..RS-16 definitions, DG-01..DG-10 gate table, IA-01..IA-09, CCR rev 18, ADR estate (159 ADRs), estate-size accounting | Auditors |
| **Registers** | `[TC]/LRV/LRV-RISK-01-remaining-risks-open-items-register.md`; `LRV-BLOCKERS-01-remaining-blockers-assessment.md` | Open risks and blockers with classifications | Authority, S12/S13 |
| **Closure readiness reviews** | `[TC]/LRV/LRV-CLOSURE-READINESS-01/02` | Completion posture; post-posture-review reassessment | Authority |
| **Runtime architecture note** | `[TC]/LRV/LRV-RA-01-runtime-architecture-note.md` | Clean-room boundary determination (`AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01.md` §6) | Maintainers |
| **Descriptor specification estate** | `[TC]/LRV/LRV-H1-A1-D1..D6` (schema, validation rules, evolution policy, journal mapping, coverage model, verification) | The descriptor contract of record | Maintainers, corpus authors |
| **Corpus execution packs** | `[TC]/LRV/LRV-S4-…`, `LRV-S5-…`, `LRV-S6-…`, `LRV-S6A-PH-…`, `LRV-S7-BC-…`, `LRV-S9-FAL-…`, `LRV-S10-DEC-…` | Execution evidence, verification reports, comparative/live analyses per corpus stage | Reviewers, auditors |
| **Posture-review packs** | `[TC]/LRV/LRV-POSTURE-REVIEW-PR-D1..D6` | O1–O3 classification, robustness design, execution-salt evaluation, failure-recovery posture, acceptance recommendation | Maintainers, operators |
| **Authority acts of record** | `[ECOS-F]/AUTHORITY-ECOS-F-15-LRV-*.md` | Commissions, addenda, authorisations, dispositions (S4..S11, POSTURE-REVIEW-01, RB-PC-1, PRE-S10-REMEDIATION-01, CLOSURE-READINESS-01/02, TRACEABILITY-MATRIX-01) | Authority, audit |
| **Workstream gate determinations** | `[ECOS-F]/AUTHORITY-ECOS-F-15-DG-0N-DISPOSITION-01.md` (N=1..10) | The ten semantic gates of record | Architects |
| **Workstream packs & review chains** | `[TC]/WS-A-…`, `WS-B`, `WS-C`, `WS-E-1..8(+reviews)`, `WS-E-{AC,BR,RT,SR,CLOSURE-REVIEW}` | Determination packs, implementation packs, review/recommendation packs, closure reviews | Maintainers |
| **Foundation/validation verification packs** | `[T15]/FV-D1..D10`, `LLM-V1..V7`, `LLM-DARK-D1..D5`, `LLM-A-D1..D5`, `QF-D1..D6`, `WS-B-2..5-*`, `WS-C-*`, `WS-D-*` | Contract alignment, golden/dark/adversarial phase reports, quantitative findings, per-stage verification receipts | Reviewers, auditors |
| **ADR estate** | `chorais/docs/adr/` (ADRs 0001–0159 + convergence doctrine ADR-0145..0150) | Ratified architectural decisions of record | Architects |
| **Programme state of record** | `chorais/.fugue/state/ecos/active-tranche.md` (session-log §§1..241), `tranche-map.md`, `chorais/.fugue/programmes/INDEX.md` (refreshes 1..400) | Chronological programme record and stage map | Authority, auditors |

## 3. Documentation-generation discipline of record

- Packs are **CANDIDATE** until promoted by Authority disposition (pack-first discipline, ECOS-F:15).
- Authority acts are filed verbatim at `[ECOS-F]` root; no executor-invented act IDs anywhere (no-ID-is-invented rule, per RV-01 header precedent).
- Write-once evidence: estates under `[T15]` are never modified after capture; documentation references estates, never rewrites them.

## 4. Acceptance-criteria position (RTM-4 contribution)

Supports **AC-RTM-5**: each audience (user, reviewer, auditor, maintainer, future workstream) has a named starting surface in §2; combined with RTM-6 journeys, proof is locatable without programme-history review.
