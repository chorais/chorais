# 00 — COMMISSION RECORD & INDEX — Plugin Architecture Evidence Preparation Review

| Field | Value |
|---|---|
| Record type | Programme-level commissioned work unit — commission record and deliverable index |
| Work unit | Plugin Architecture Evidence Preparation Review |
| Status | COMPLETE (2026-10-22) — evidence-only; no design, no ADR |
| Commissioned by | figurativelycthulhu (Tech Lead) — 2026-10-22 |
| Commission receipt | `.fugue/history/governance/AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW.md` (verbatim commission text) |
| Identifier | None assigned by authority (no AD- ID; no FM-M2 ID) — identified by descriptive title. Gap surfaced in receipt §3. |
| Programme | ECOS-ecosystem-expansion (branch ECOS) |
| Tranche context | No active tranche. ECOS-D CLOSED 2026-10-22 (protected). This work unit is programme-level, executed post-ECOS-D-closure. |
| Successor posture | AD-ECOS-D-CLOSE-REVIEW-01 §Successor Posture designates the **Plugin-Architecture ADR** as the vehicle for the PG/DE/CA/FB gap registers and the U-C×4 recommendation set. This commission prepares the evidential foundation for that ADR. **The ADR itself is NOT commissioned by this work.** |

---

## §1 — Commission Summary (verbatim text at receipt)

**Core question:** *"What must a first-class Chorais plugin declare, advertise, prove, consume, and expose in order to participate within the ecosystem substrate?"*

**Scope:** discover, classify, and formalise the plugin architecture already present or implied within: ECOS-D outputs; the current Chorais codebase; the delegated-provider substrate; the registry architecture; the dependency architecture; the capability architecture.

**Ten evidence areas** (→ D1–D10): Plugin Identity · Plugin Contract Surface · Capability Advertisement · Dependency Advertisement · Provenance · Security & Trust · Integrity/Non-Tamper · Governance Profiles · Configuration & Resources · Exposure Model.

**Consolidations:** D11 Evidence Matrix · D12 ADR Readiness Assessment.

**Binding instruction (verbatim):** *"Do not design the architecture. Do not write the ADR. Do not optimise. Do not invent. Observe the codebase. Observe ECOS-D. Observe existing substrate behaviour. Describe what actually exists, what is implied, and what remains unknown."*

## §2 — Method & Classification Discipline

Every evidential claim carries a locator (`path` + line/section locator). Per-item classification:

| Class | Meaning |
|---|---|
| **Present** | Observed in code or in a recorded governance/tranche artefact; locator given |
| **Implied** | Follows from recorded evidence by stated inference; the inference is labelled and its basis cited |
| **Missing** | Absence established by recorded search (search terms + scope recorded) |
| **Unknown** | Not determinable this session (not searched to resolution / requires authority input / requires runtime evidence) |

Claim-boundary discipline (DP-7 posture) applies: evidence ≠ acceptance; no capability is promoted by this review; no gap is closed by describing it.

## §3 — Evidence-Source Map

Primary recorded evidence (read in full this session):

| Source | Locators used |
|---|---|
| ECOS-D:1 — Plugin Contract & Registration Surface Formalisation | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-1-PLUGIN-CONTRACT-AND-REGISTRATION-SURFACE-FORMALISATION.md` |
| ECOS-D:2 — Dependency Expression Semantics | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-2-DEPENDENCY-EXPRESSION-SEMANTICS.md` |
| ECOS-D:3 — Capability Advertisement & Consumer Census | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-3-CAPABILITY-ADVERTISEMENT-AND-CONSUMER-CENSUS.md` |
| ECOS-D:4 — Plugin-Injected Registry Intake & Fallback Census | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-4-PLUGIN-INJECTED-REGISTRY-INTAKE-AND-FALLBACK-CENSUS.md` |
| ECOS-D:5 — §A1 Execution / Mode-B Transport Wiring | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-5-A1-EXECUTION-MODE-B-TRANSPORT-WIRING.md` |
| ECOS-D:6 — XM8 S7 Stale-Pin Handling | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-6-XM8-S7-STALE-PIN-HANDLING.md` |
| ECOS-D:7 — C-2 Substrate Integration & Provenance Boundary Architecture | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-7-C2-SUBSTRATE-INTEGRATION-AND-PROVENANCE-BOUNDARY-ARCHITECTURE.md` |

Supporting governance/programme records (cited by locator, not modified):

- `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` (§6 capability determination; §6.5 evidence-pair map)
- ECOS-D gap registers designated as ADR inputs by AD-ECOS-D-CLOSE-REVIEW-01: PG-1…PG-10 (ECOS-D:1 §6), DE-1…DE-5 (ECOS-D:2 §6), CA-1…CA-6 (ECOS-D:3 §6), FB-1…FB-5 (ECOS-D:4 §6), PB-1…PB-3 (ECOS-D:7), intake decision (a)/(b) (ECOS-D:4 §5)
- `AD-ECOS-D-CLOSE-REVIEW-01_ECOS-D_CLOSURE_REVIEW_DISPOSITION.md` (successor posture)
- `ECOS-D-CLOSURE-REVIEW-PACKAGE.md` (U-C×4 set)
- Binding architecture baseline: ADR-0095…ADR-0100 (`docs/adr/`) — consumed, not re-litigated
- **EBA-P**: `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` (+ `docs/adr/ADR-0093-amendment-review-registry-ownership.md`) — the **definitive referent** of the commission's "EPA-B" reference (authority confirmed the typo interpretation 2026-10-22; receipt §3)
- Runtime admissibility spec: `docs/spec/runtime/runtime-admissibility.md` (current tree; the XM8-manifest path `fugue_docs/specs/...` does not exist in the current tree)
- Reserved concerns never defined here: Blueprint, NATOS, Identity Correlation, Identity Retirement, generic Trait→Identity resolver

Code census: targeted greps with recorded search terms, listed per deliverable in each D-file's evidence register.

## §4 — Deliverable Index

| File | Deliverable | Status |
|---|---|---|
| `D1-PLUGIN-IDENTITY-REVIEW.md` | D1 Plugin Identity Review | COMPLETE |
| `D2-PLUGIN-CONTRACT-SURFACE-REVIEW.md` | D2 Plugin Contract Surface Review | COMPLETE |
| `D3-CAPABILITY-ADVERTISEMENT-REVIEW.md` | D3 Capability Advertisement Review | COMPLETE |
| `D4-DEPENDENCY-ADVERTISEMENT-REVIEW.md` | D4 Dependency Advertisement Review | COMPLETE |
| `D5-PROVENANCE-REVIEW.md` | D5 Provenance Review | COMPLETE |
| `D6-SECURITY-AND-TRUST-REVIEW.md` | D6 Security & Trust Review | COMPLETE |
| `D7-INTEGRITY-REVIEW.md` | D7 Integrity / Non-Tamper Review | COMPLETE |
| `D8-GOVERNANCE-PROFILE-REVIEW.md` | D8 Governance Profile Review | COMPLETE (EBA-P referent recorded §0) |
| `D9-CONFIGURATION-AND-RESOURCE-REVIEW.md` | D9 Configuration & Resource Review | COMPLETE |
| `D10-EXPOSURE-MODEL-REVIEW.md` | D10 Exposure Model Review | COMPLETE |
| `D11-PLUGIN-ARCHITECTURE-EVIDENCE-MATRIX.md` | D11 Evidence Matrix | COMPLETE (55 matrix rows; register destinations §2) |
| `D12-ADR-READINESS-ASSESSMENT.md` | D12 ADR Readiness Assessment | COMPLETE (evidence foundation READY subject to §3 authority dispositions) |

## §5 — Standing Constraints Honoured

- ADR-RX-01 IN FORCE; XM8 discipline (frozen digest, census 78F, programme-close owned); DP-7 claim boundary; HITL-3 sentinel; certified-surface authority requirement for provider-path work (no provider-path work occurs here — read-only + artefact-creating review, zero code changes).
- Protected areas untouched: `docs/adr/`, `docs/design/`, `docs/architecture/` (approval-gated), `archive/`, ECOS-A/B/C/D record directories (closed + protected), XM8 manifest/ledger.
- P-S4–P-S8 expired; not relied upon.

## §6 — Successor authority acts (post-completion cross-reference)

### §6.1 — AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01

| Field | Value |
|---|---|
| Act | AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 — Plugin Architecture Pre-ADR Decision Pack (2026-10-22) |
| Record | `.fugue/history/governance/AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01_PLUGIN-ARCHITECTURE_PRE-ADR_DECISION_PACK_DISPOSITION.md` |
| Effect on this review | None — D1–D12 stand as filed. The decision pack consumes this review (D1, D3, D4, D5, D8, D11, D12) and records provisional authority positions for eight decision groups (A–H), each with its own non-adoption/open clause. |
| Posture after the act | Evidence Gathering COMPLETE · Architecture Questions IDENTIFIED · ADR Drafting PERMISSIBLE · ADR Ratification PREMATURE. Commissioning remains with authority; further authority discussion is expected prior to ADR commissioning. |

### §6.2 — Authority Discussion Support Round (post-pack commissioned work unit)

| Field | Value |
|---|---|
| Work unit | Plugin Architecture ADR — Authority Discussion Support Round (2026-10-22) |
| Record | `.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/AUTHORITY-DISCUSSION-SUPPORT.md` (COMPLETE; commission receipt at `00-COMMISSION-RECORD.md`, that directory — no AD- ID minted, gap noted in that receipt §4) |
| Consumes | D1–D12 (this review) + AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 |
| Effect on this review | None — D1–D12 stand as filed. The round consumes this review across six discussion areas (plugin identity; capability-based dependencies; resource declaration; plugin provenance; exposure model; trust & integrity), identifies remaining architectural choices, consequences, sequencing constraints, and authority questions. No choice adopted; no ADR drafted; no new gap-register entries. |
| Posture after the round | Unchanged from §6.1 — ADR drafting remains PERMISSIBLE-not-commissioned; ratification PREMATURE. Round outputs are executor, evidence-based, non-binding discussion inputs awaiting the authority's next act. |