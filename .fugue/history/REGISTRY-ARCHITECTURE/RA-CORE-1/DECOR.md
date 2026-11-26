# Tranche DECOR — RA-CORE:1

> Authoritative promoted copy (working-state staging mirror:
> `.fugue/state/REGISTRY-ARCHITECTURE/tranche-decor.md`). Promoted by
> `fugue-tranche-open` Phase 6 on 2026-11-25. Mutable while RA-CORE:1 is
> open; protected on ratification/closure.

Status: ACTIVE
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1 (Registry Core Tranche
Activation) — activated 2026-11-25 by the Authority under RA-1-COMMISSION-01
(as confirmed by the RA-CORE:1 Phase 3A response)
Charter provenance: TIER-2 (RA-1-COMMISSION-01 + programme-charter.md §7/§9)
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R-1 | Architecture principles binding | RA-P1..RA-P5 bind all tranche work (RA-1-COMMISSION-01 §5; programme-charter.md §6). Foremost: RA-P1 — RegistryHub is the reference implementation; RegistryHub is not the specification. The objective is not to preserve implementation details but to discover the architecture behind them. |
| R-2 | Commission non-goals binding | RA-1-COMMISSION-01 §10 non-goals bind the tranche: no Go code, no RegistryHub modification, no Lattice implementation, no federation definition, no replication definition, no runtime work, no API design. These belong to later tranches or successor programmes. |
| R-3 | Corpus review is the single authoritative input set | The corpus review (`registry-architecture-corpus-review-v1.md`) establishes a single authoritative architecture input set for the remainder of the programme (AD-REGISTRY-ARCHITECTURE-OPEN-01 §9A Success Condition; commission §9). The programme shall not require a second historical deep-dive unless new evidence materially contradicts the recovered corpus. Each recovered source is classified Accepted / Modified / Rejected / Deferred with rationale — the purpose is architecture extraction, not historical inventory. |
| R-4 | FCQR concerns are not inherited debt | Verbatim (AD-REGISTRY-ARCHITECTURE-A1 §7): "FCQR concerns are not inherited debt. FCQR concerns remain FCQR concerns. Disposition authority remains with FCQR and successor authorities." (`programme-debt-register.md` §1) |
| R-5 | Recover Decisions not Documents | Added 2026-11-25 by AD-RA-CORE-1-OPEN-ACCEPTANCE-01 §6: governing principle for WS-1. For every reviewed source the tranche shall recover Architecture Conclusions, Architecture Assumptions, Architecture Constraints, and Architecture Decisions — rather than producing a document catalogue. |
| R-6 | Q-0 and the Q-1..Q-8 acceptance framework | Added 2026-11-25 by AD-RA-CORE-1-OPEN-ACCEPTANCE-01 §7–§8. Q-0: "What registry concepts have already been decided, even if they were never formally specified?" — identify Implicit, Emergent, and Recovered Decisions across the corpus. The Q-1..Q-8 acceptance criteria (per-question acceptance recorded under Design below) are binding tranche acceptance requirements. |
| R-7 | Recover Once, Reuse Many Times | Added 2026-11-25 by AD-WS1-CORPUS-REVIEW-01 §5 AD-2. The corpus review is adopted as **Authoritative Input Set v1** for the remainder of RA-CORE:1 and subsequent tranches (AD-1). Further deep historical recovery is not expected unless materially contradictory evidence emerges. RD-1..RD-11 are accepted as valid architecture input; acceptance does not convert them into architectural law — formal specification remains WS-2/WS-3 responsibility (AD-3). |
| R-8 | WF-6..WF-8 adopted; [F] presumption of acceptance | Added 2026-11-25 by AD-WS2-REGISTRY-CORE-01. WF-6 (adopted as governing architectural principle): the Registry is a **semantic surface** — defined through Identity, Authority, Evidence, Lineage, Meaning, and Governance Contract, not storage implementation. WF-7: **Identity before Persistence before Discovery** is the authoritative position. WF-8: Authority, Evidence, and Lineage are **CORE** architectural concepts. §5: all `[F]` formalisation clauses in the submitted artefacts are ACCEPTED under a presumption of acceptance for bounded architectural formalisations produced within scope, unless explicitly superseded by future authority acts. |

## Design

**Mandate.** RA-CORE:1 shall recover, extract, formalise, and specify the
irreducible registry model currently embodied within Chorais and related
architecture records, establishing the architectural foundation for the
remainder of REGISTRY-ARCHITECTURE (commission §1). The tranche answers
the commission's mission questions (§2):

```text
What is a Registry?
What is a RegistryHub?
What is a Registry Object?
What is Identity?
What is Authority?
What is Evidence?
What is Lineage?
What is the minimum Registry Architecture?
```

and the architecture questions Q-1..Q-8 (§6): what constitutes a Registry
(Q-1); a Registry Object (Q-2); the minimum object contract for registry
participation (Q-3); identity (Q-4); authority (Q-5); evidence (Q-6);
lineage (Q-7); and what must be present for separate implementations to
participate in a common logical registry surface (Q-8).

**Scope boundaries.** The tranche analyses the current RegistryHub estate
(RegistryHub · Registry<Type> · RegistryObject), identity, authority,
evidence, and lineage models, and registry boundaries (§3), determining
what is Architectural, what is Implementation, and what is Accidental.
The resulting architecture shall be implementation-neutral (§7). The
tranche executes SAC-1..SAC-5 (§4; determination §9A) as its supporting
architecture corpus, with `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/`
as a primary source.

**Exit expectations.** Closure/ratification will require:

- Deliverables D-1..D-4 produced and ratified: `registry-core-v1.md`,
  `registry-object-v1.md`, `registry-identity-v1.md`,
  `registry-architecture-corpus-review-v1.md` (§8).
- Acceptance criteria AC-1..AC-7 satisfied (§11): all corpus sources
  reviewed (AC-1); registry definition established (AC-2); Registry Object
  definition established (AC-3); identity model established (AC-4); corpus
  reconciled (AC-5); architectural concepts clearly separated from
  implementation details (AC-6); outputs sufficient to enable RA-TAX:2
  chartering without additional historical deep dives (AC-7).
- Success condition (§12): the Authority can answer "What is the
  Registry?" without reference to Python, Go, Lattice, or RegistryHub
  implementation details, demonstrated on a stable conceptual architecture.

**Programme outcomes supported.** CC-1 (Corpus Review Complete — this
tranche produces and stages the corpus review for acceptance); CC-2
(partially — the four RA-CORE:1 artefacts of the twelve required);
groundwork for CC-3 (the tranche's identity/authority/lineage/concept
model is the foundation on which RA-FED:5 completes the Logical Registry
Surface definition); CC-5 (self-contained authority record — supported by
R-3). The tranche supports the programme guiding statement (charter §2):
it specifies The Registry, not A Registry.

### Authority Acceptance Framework (added 2026-11-25 —
AD-RA-CORE-1-OPEN-ACCEPTANCE-01 §8; binding, R-6)

- **Q-1 (Registry):** defined independent of RegistryHub, language, and
  runtime; expressed as a conceptual architecture.
- **Q-2 (Registry Object):** Required / Optional / Implementation
  properties identified and explicitly separated.
- **Q-3 (Minimum object contract):** a minimum participation model
  implementable by multiple systems; contract is Implementation Neutral,
  Versionable, Extensible.
- **Q-4 (Identity):** defined independently of implementation, storage
  mechanism, and programming language; stable across implementations.
- **Q-5 (Authority):** explicitly classified Core Architectural Concept or
  Derived Concept, with rationale; no implicit treatment permitted.
- **Q-6 (Evidence):** explicitly classified Core Architectural Concept or
  Derived Concept, with rationale; no implicit treatment permitted.
- **Q-7 (Lineage):** explicitly classified Core Architectural Concept or
  Derived Concept, with rationale; the lineage model shall support future
  cross-implementation participation.
- **Q-8 (Common logical surface):** defines minimum requirements for
  Shared Identity, Shared Meaning, Shared Authority, Shared Discovery —
  supporting One Logical Registry Surface across many implementations and
  many nodes without implementation-specific behaviour.
- **Q-0 (corpus review guide, R-5/R-6):** identify Implicit, Emergent, and
  Recovered registry decisions — concepts already decided even if never
  formally specified.

WS-1 was APPROVED by the same act (§5) with immediate commencement; the
next authority event is the WS-1 Corpus Review Submission (§11).

### Non-Goals

- Develop Go code (R-2; commission §10)
- Modify RegistryHub (R-2)
- Implement Lattice (R-2; programme-charter.md §8)
- Define federation (R-2 — belongs to RA-FED:5)
- Define replication (R-2)
- Open runtime work (R-2)
- Design APIs (R-2 — belongs to RA-API:4)
- Implement a Multi-Lattice; replace RegistryHub; perform runtime
  migration (programme-charter.md §8)

## Extensions

**Work streams authorised for this tranche** (no inherited scope exists —
first tranche of the programme):

| Work stream | Source | Description |
|---|---|---|
| WS-1 Corpus review (SAC-1..SAC-5) | Authorised — commission §4, §9; determination §9A | Review historical Fugue records, the ADR corpus, ECOS-F platform decisions, Lattice foundation analysis, and the registry design corpus; classify each recovered source Accepted / Modified / Rejected / Deferred with rationale |
| WS-2 Architecture extraction (Q-1..Q-8) | Authorised — commission §2, §6, §7 | Answer the mission and architecture questions against the current model, separating Essential, Optional, and Implementation concepts |
| WS-3 Specification authoring (D-1..D-4) | Authorised — commission §8 | Produce the four authoritative versioned specification artefacts |

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| None — RA-CORE:1 is the first tranche; no predecessor DECOR exists | — | — | None |
| AD-WS1-CORPUS-REVIEW-01 §6 (2026-11-25) | T-12 Distributed Tier Activation Ownership | FCQR and successor authorities (incl. SI-1 Distributed Runtime) | RESOLVED — ownership separation: REGISTRY-ARCHITECTURE owns definition/participation/federation/surface/architectural requirements; FCQR owns distributed runtime activation, commissioning, successor opening, operational disposition. The programme may define what a distributed registry IS; it may not determine whether a distributed runtime SHOULD BE ACTIVATED. |
| AD-WS1-CORPUS-REVIEW-01 §7 (2026-11-25) | T-1 ADR Status Drift | FCQR and GOV-DEBT-1 | ROUTED — governance-related, not architectural. Programme may Observe/Reference/Classify; shall not Repair/Reconcile/Dispose. ADR status reconciliation explicitly excluded from programme scope (preserves A6/R-4). |
| AD-WS1-CORPUS-REVIEW-01 §8 (2026-11-25) | G-13 ADR Reconciliation Gap | FCQR and GOV-DEBT-1 | ROUTED — programme may consume the architectural content; shall not own the remediation. |

### WS-1 Completion Record (added 2026-11-25 — AD-WS1-CORPUS-REVIEW-01)

- **WS-1 COMPLETE; D-4 (`registry-architecture-corpus-review-v1.md`) ACCEPTED;
  CC-1 SATISFIED** (§§3–4, §9–§10). A single authoritative architecture input
  set exists; the programme transitions from **Recovery** to **Specification**.
- WF-3 confirmed: the dominant challenge is **Architecture Consolidation**, not
  Architecture Discovery. WF-4: identity-precedes-persistence-and-discovery is
  an accepted recovered position requiring formalisation in WS-2/WS-3. WF-5:
  Authority, Evidence, and Lineage are elevated into RA-CORE:1 architectural
  consideration; formal classification is reserved for the Registry Core
  specification (not foreclosed by WS-1's CORE recommendations).
- WS-2 (Registry Core) directed to commence, toward `registry-core-v1.md`,
  then `registry-object-v1.md` and `registry-identity-v1.md`. Next authority
  event: **WS-2 Registry Core Submission**.

### Inherited Programme Obligations

- None recorded — `programme-debt-register.md` §2 states inherited debt is
  "None recorded"; FCQR concerns are excluded per A6/R-4.

## Constraints

- **B1–B9 standing-constraint family in force**, none lifted (A1 none
  required). Most directly binding: B7 — `docs/adr/`, `docs/design/`,
  `docs/architecture/` approval-gated and `archive/` always protected
  (binds where specification records may land); B9 — additive baseline
  discipline, historical records never edited; B1 — ADR-RX-01
  no-implementation pause (consistent with tranche non-goals; remains in
  force unlifted). Also carried: B3, B5, B6; B8 (thirteen ECOS-F standing
  pauses unlifted; Lattice DF-B/DF-C uncommissioned — ADR-0142 AD-05)
  relevant to the SAC-4 review; B2, B4 adjacent. Source:
  `programme-debt-register.md` §4; underlying register
  `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §B.
- **Programme non-goals** bind all tranche work (programme-charter.md §8):
  no Go registry, no Lattice, no Multi-Lattice, no RegistryHub
  replacement, no runtime migration; implementation authority reserved to
  successor programmes.
- **Architecture principles** RA-P1..RA-P5 bind all tranche work
  (programme-charter.md §6; R-1).
- **Architecture Reuse Principle** (determination §9A; charter §9): prior
  analysis reused wherever valid; prior conclusions re-evaluated where
  necessary; prior work not ignored without reason.
- **Activation boundaries:** this is a governance/architecture operation —
  no source code, tests, or implementation artefacts are modified; tranche
  deliverables live as tranche records in
  `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/` pending approval-gated
  promotion to protected areas in later governance steps.
- **FCQR boundary** (R-4): FCQR concerns are not inherited debt;
  disposition authority remains with FCQR and successor authorities.

## Opportunities

- Candidate promotions: once ratified, the four deliverables are natural
  promotion candidates for `docs/architecture/`/`docs/design/` (B7
  approval-gated; a later governance step, not tranche work at activation).
  Source: initial-decor §Architectural Priorities.
- SAC-2 ADR catalogue (Still Valid / Superseded / Open / Requires
  Reassessment) may feed later ADR lifecycle or governance work beyond the
  tranche mandate. Source: determination §9A SAC-2.
- Recovered conclusions may seed candidate work streams for the RA-TAX:2
  successor charter (e.g. family-first classification per ACX-2).
  Source: commission §13.

None of the above is a closure obligation.

## Risks

- **AP-1 — Reconstructing RegistryHub instead of discovering Registry
  Architecture.** Mitigation: R-1 (RA-P1); mission questions Q-1..Q-8 are
  framed architecture-first. Source: Phase 3A §4.
- **AP-2 — Confusing implementation behaviour with architecture.**
  Mitigation: commission §7 requires Essential / Optional / Implementation
  separation; AC-6 tests it. Source: Phase 3A §4.
- **AP-3 — Treating the current Python structure as normative.**
  Mitigation: RA-P5 (implementation language is not architecture); ACX-4
  (objects outlive implementations). Source: Phase 3A §4.
- **AP-4 — Prematurely designing federation, replication, or
  implementation concerns.** Mitigation: R-2 non-goals; federation belongs
  to RA-FED:5, APIs to RA-API:4. Source: Phase 3A §4.
- **Corpus scale risk.** SAC-1..SAC-5 is large; the tranche must extract
  architecture, not inventory history (R-3 disposition classes + rationale
  keep the review extraction-focused). Source: initial-decor §Active Risks;
  commission §9.
- **Specification-boundary risk.** Specification work must not drift into
  implementation or API design. Mitigation: R-2 non-goals; B1 pause
  remains in force. Source: initial-decor §Active Risks; commission §10.
- **Classification assumption risk.** The current RegistryHub organisation
  may not correspond to the future architecture; Type must not be assumed
  to be the highest-level classification without analysis (ACX-2) — a
  known risk to the taxonomy tranche that RA-CORE:1's concept model must
  not foreclose. Source: Phase 3A §3 ACX-2.
