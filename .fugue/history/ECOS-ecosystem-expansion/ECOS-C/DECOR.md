# Tranche DECOR — ECOS-C

> Authoritative programme record. Promoted from working-state staging
> `.fugue/state/tranche-decor.md` at opening (2026-10-20).

Status: ACTIVE
DECOR anchor: DECOR-ECOS.3 (ECOS-C Tranche Activation) — activated 2026-10-20 by figurativelycthulhu
Charter provenance: TIER-1

## Governance Rulings (recorded at activation, binding)

Ruling IDs confirmed by authority at charter evaluation and the Phase-3 opening interview (2026-10-20): Ask 1 → C-R1…C-R6 (APPROVED WITH AMENDMENTS); Ask 2 → C-R7; Ask 3 → C-R8; ruling-ID confirmation + A1/A3 → C-R9. These are the binding activation rulings for ECOS-C.

| # | Ruling | Content |
|---|---|---|
| C-R1 | Classification-first mandate | Registry investigation shall remain classification-first. No consolidation assumption is authorised. No registry unification assumption is authorised. No semantic-resolution implementation assumption is authorised. |
| C-R2 | Primary opening question | The primary opening question is: "What authoritative resolution surfaces exist?" — before "How should they be unified?" |
| C-R3 | Single Resolution lens | The Single Resolution observation shall be treated as interpretive context only. It provides a lens for investigation. It does not constitute an architectural mandate. |
| C-R4 | Classification before implementation | Registry families, registries, resolution paths and canonical entry surfaces shall be classified before any implementation stream is considered. |
| C-R5 | Duplication lessons (ECOS-A/ECOS-B) | Any apparent duplication discovered during ECOS-C shall be tested against the ECOS-A and ECOS-B lessons: Apparent duplication ≠ authority conflict; Multiple paths ≠ multiple pipelines; Multiple compositions ≠ multiple resolutions. |
| C-R6 | Separate classifications | Ownership, authority, execution and resolution shall remain separate classifications throughout the opening investigation. |
| C-R7 | C-2 adoption with re-scoped successor status | The K.5-Q3 envelope-exit provenance remainder is adopted as a successor input. It enters ECOS-C as an eligible follow-on item. It is not commissioned. It may be adopted, deferred, re-scoped, or rejected during ECOS-C. C-2 is the sole implementation-capable item evidenced by ECOS-B — this status grants no implementation authority, creates no work unit, and creates no obligation to implement (authorisation-in-waiting, not present commissioning). |
| C-R8 | FM review deferral | The combined FM-M1/FM-M2/FM-M3 review is deferred to post-ECOS-C review. FM-M1, FM-M2 and FM-M3 all remain in trial status. No ratification occurs now. No withdrawal occurs now. No version alignment occurs now. The register §B17/B18 review mechanism remains unchanged. |
| C-R9 | P-S re-adoption | P-S4–P-S8 are RE-ADOPTED for ECOS-C. The ECOS-B re-adoption expired with ECOS-B closure and is renewed independently for ECOS-C. |

## Mandate and Scope

**Mandate (A2 verbatim):**

> "Authority authorises: fugue-tranche-open, ECOS-C, Registry Unification & Semantic Resolution, under the APPROVED WITH AMENDMENTS charter (C-R1…C-R6), and an evidence-first posture."

**Charter basis:** TIER-1 — `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` (generated at ECOS-B closure 2026-10-19; document on disk remains DRAFT / NOT APPROVED and is unamended) consumed under the recorded charter-evaluation ruling APPROVED WITH AMENDMENTS (Ask 1, C-R1…C-R6, 2026-10-20). The ruling is the separate recorded authority act; a charter never authorises its own use.

**Mandate interpretation under the amendments:** classification-first investigation of the registry estate. The primary opening question is what authoritative resolution surfaces exist (C-R2) — registry families, registries, resolution paths, canonical entry surfaces — classified by ownership, authority, execution and resolution separately (C-R4, C-R6), before any unification or consolidation question is considered (C-R1). Apparent duplication is tested against the ECOS-A/ECOS-B lessons (C-R5). Single Resolution is an interpretive lens, not a mandate (C-R3).

**Scope (charter §6 as amended — classification-first):**

1. Registry-family census and classification (evidence-first) — inventory the registry family (canonical, runtime, federation, provider, capability registries), their resolution paths, executed/dormant status, ownership, and authority competition — the ECOS-B-ratified census-and-BQ pattern applied to the registry estate before any consolidation commissioning.
2. Single-resolution-model consolidation — unify the registry family under one deterministic resolution model **only where evidence shows consolidation is required** (O3; AC4: "no new first-class registry systems created where consolidation of existing concepts suffices").
3. Semantic (capability-aware) resolution definition — establish what capability-aware resolution means for the unified hub (O3 clause).
4. RegistryHub definitive-entrypoint determination — RegistryHub (Registry of Registries) evidenced as the definitive local registry entrypoint for a singular chorais instance (O3; AC4). Evidence decides; not assumed (Authority Context 3).
5. Canonical registry layer scoping — the layer serving blueprints, providers, capabilities, extensions (O3 clause).
6. O8 discovery-model anchoring — the unified ecosystem discovery model across local, registry, provider, capability, blueprint, extension discovery (O8; authority Q3).
7. The C-2 disposition (C-R7) — the adopted successor input remains an eligible follow-on item; its adoption/deferral/re-scope/rejection during ECOS-C is a recorded decision, never a default.

**Mode:** ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment.

## Programme Alignment

**Supported Programme Outcomes**

- **O3** — "One deterministic registry hub — registry family unified; semantic (capability-aware) resolution; RegistryHub as the definitive local registry entrypoint for a singular chorais instance; canonical registry layer serving blueprints, providers, capabilities, extensions" (`programme-completion-model.md` §2; UNSATISFIED at programme level).
- **O8** — "Unified ecosystem discovery model — one model across local, registry, provider, capability, blueprint, extension discovery" (§2, O8; authority addition Q3; "Cross-tranche; anchored in ECOS-C consolidation").

**Programme Acceptance Criteria Supported**

- **AC1 pattern** — capability demonstrated via the tranche's own ratified closure criteria.
- **AC4** — "no new first-class registry systems created where consolidation of existing concepts suffices."

**Inherited Programme Obligations**

- ECOS-A converged baseline AO-1..AO-5 (single semantic authority `chord/ir/types.py`; single lowering authority `chord/lowering/`; single execution spine; no hidden compatibility architecture — assimilation, not adaptation).
- ADR-0094 and ADR-0078 ratified posture (conditioned, option-(b) digest posture).
- ECOS-B ratified classification baseline: O2 interpretation (one chain / one authority directory / one distribution / one ownership model); BQ-1 = E (D-dominant); C-1/C-3 Already Satisfied, C-2 Partially Required; two-surface ingestion model recorded (P-1/P-2) with the P-2 registry-lifecycle surface classified non-Chord-lowering and registry-level unification deferred to ECOS-C territory (U6).
- Unify-first-extend-second consolidation posture (authority Q4).

**Relevant Programme Constraints (debt-register consumption — resolves entry precondition #8)**

- **§A1** (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation) → ECOS-D per A-R2 — never silently carried; not ECOS-C scope.
- **§B17/B18** (combined FM-M1/FM-M2/FM-M3 review) → deferred to post-ECOS-C by C-R8; mechanism unchanged; all three amendments remain trial status during ECOS-C.
- **§C constraints carried:** AO-1..AO-5 posture; XM8 freeze discipline (frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`); DP-7 boundary; HITL-3 five-fixture corpus; certified-surface authority requirement; deterministic-path byte-identity; federated six-peer shape; protected-area rules.
- **§E3** (XM8 re-freeze) → ECOS programme closure (programme-close owned); **S7** stale pin → ECOS-D.

### Non-Goals

(charter §7, binding)

- **P-5 upgrade chain and P-8 minor-chord expander** — DX Programme owned; authoring/ergonomics concerns, not registry resolution.
- **P-6 versioning stubs** — ECOS-E owned; memory/persistence/storage/lifecycle concerns. If ECOS-C registry work surfaces version-negotiation behaviour, it observes the boundary — it does not absorb the surface.
- **`chord/lowering/inheritance_sanity.py` retirement** — standing successor input; **no retirement, archive, or code-modification authority exists**; if a future tranche ever elects retirement, the RET-1 preservation doctrine applies verbatim (Copy → Verify → Archive → Then Retire; preserved path `archive/retired/chord/lowering/inheritance_sanity.py`, not a flattened location). Retirement is not an ECOS-C act by default.
- **XM8 reconciliation and programme-close work** — programme-close owned (register §E3/FC-E3); no tranche-level refreeze.
- **Distributed substrate / mesh / Sutarti / provider-path formalisation work** — outside the registry-resolution frame; certified-surface authority requirement stands for any provider-path/transport-adjacent surface.
- **`_diag_golden.py`** — programme-level discretion; no successor routing.
- **ECOS-D routed items** — §A1 CLI Mode B transport wiring + operator-facing provider invocation; E1 S7 stale pin (register §A1; A-R2).
- **HITL-4 concerns** — multi-node/networked validation remains out of scope.
- **Plugin architecture formalisation** — ECOS-D territory (O4): ECOS-C consolidates registries; it does not draft the plugin architecture.
- **Standing pauses** — "No ADR-RX-01 implementation" (in force); cluster authority ungranted; P-R2 expired; O-R10 binding. No pause is lifted as a side-effect of any work.
- **No hidden compatibility architecture** — AO-5 posture carried: consolidation proceeds by the recorded convergence pattern (assimilation, not adaptation); no compatibility shims, no secondary authoritative resolution paths (Single Resolution).

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `ECOS-B/SUCCESSOR_INPUTS.md` §1 row 1; `reconciliation-report.md` §8 row 1; closure ruling Item 1 | C-2 provenance remainder (K.5-Q3 envelope-exit provenance) | ECOS-C | **ADOPTED AS SUCCESSOR INPUT with re-scoped status (C-R7)** — eligible follow-on item; NOT commissioned; ECOS-C owns its adoption/deferral/re-scope/rejection as a recorded decision; sole implementation-capable stream per ECOS-B (authorisation-in-waiting only) |
| `ECOS-B/SUCCESSOR_INPUTS.md` §1 row 2 | `chord/lowering/inheritance_sanity.py` — standing RETIRE CANDIDATE | ECOS-C standing input (successor consumption only) | Carried; no retirement/archive/code-modification authority granted; RET-1 doctrine if ever elected |
| `ECOS-B/SUCCESSOR_INPUTS.md` §1 rows 3–4 | P-5 upgrade chain (`chord/upgrade/minor_to_major.py`); P-8 minor-chord expander (`chord/expander.py`) — RETAIN PENDING | DX Programme | Not absorbed by ECOS-C |
| `ECOS-B/SUCCESSOR_INPUTS.md` §1 row 5 | P-6 versioning stubs (`chorais/execution/versioning.py`) — RETAIN PENDING | ECOS-E Provider Expansion: Cognition & Memory | Not absorbed; boundary observed if version-negotiation behaviour surfaces |
| `ECOS-B/SUCCESSOR_INPUTS.md` §1 row 6 | `_diag_golden.py` — UNKNOWN | Programme-level discretion | No successor routing |
| `ECOS-B/SUCCESSOR_INPUTS.md` §1 + ECOS-A rows 1–14; register §A1, §E3 | Carried obligations | Recorded destinations | Destinations unchanged (ECOS-D; DX Programme; ECOS-E; programme closure) |
| `programme-completion-model.md` §2 (O3, O8); programme-map §3 ECOS-C row | O3 registry-hub gap; O8 discovery-model anchor | ECOS-C scope | Absorbed as mandate per approved charter |
| `ECOS-B/ECOS-B-5-O2-INTERPRETATION-ASSESSMENT.md` §5 (U6 resolution) | P-2 registry-lifecycle boundary | ECOS-C census scope | Absorbed into the registry-family census |

## Inherited Constraints and Standing Pauses

(nothing lifted — A1 verbatim, 2026-10-20)

- "No ADR-RX-01 implementation" — IN FORCE (`HITL-3/Batch-M/session-log.md` §39; carried by AD-4; ECOS-A A-R5; ECOS-B A1; ECOS-C A1)
- Post-closure cluster execution/activation and unfencing authority — ungranted (P-S1/P-S2 expired with Batch P; exercise requires separate recorded authority)
- P-R2 docstring first-contact grant — expired with Batch P, unexercised
- O-R10 consensus-before-arbitration — binding on any arbitration work
- XM8 freeze discipline — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; XM8 ledger 77 + manifest drops are Expected Freeze Events; **programme-close owned**; no tranche-level refreeze
- DP-7 provider-validation boundary — unchanged
- HITL-3 five-fixture corpus — parse/IR regression sentinel — unchanged
- Federated six-peer-root shape and frozen API surface; certified-surface authority requirement; deterministic-path byte-identity; protected-area rules (opening authorises no `docs/architecture/`, `docs/design/`, or `docs/adr/` writes; those writes are evidence-driven and approval-gated; authority Q9 clarification: documentation organised by architectural category, ADRs record decisions already reached — they never create evidence)
- P-S4–P-S8 — RE-ADOPTED for ECOS-C (C-R9)

## Exit Expectations

**Strategic success:** O3 evidence posture present at ECOS-C closure such that ECOS-D and ECOS-E…I can consume the unified registry hub without reconstructing its intent from history (AC1 pattern: capability demonstrated via the tranche's own ratified closure criteria); the O8 discovery model anchored (AC4 posture verified at tranche level).

**Capability success (measurable, no implementation detail assumed):**

1. (a) The registry family's authority/ownership/competition classification recorded on evidence before consolidation commissioning (ECOS-B B-R3/B-R5 pattern).
2. (b) One deterministic resolution model demonstrated across the unified registry surfaces — no competing authoritative resolution paths (Single Resolution).
3. (c) RegistryHub evidenced as the definitive local registry entrypoint.
4. (d) Semantic (capability-aware) resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/`.
5. (e) The C-2 remainder explicitly dispositioned (adopted / deferred / re-scoped / rejected) with recorded justification.
6. (f) Suite baseline stable with every failure raised, surfaced, and attributed.
7. (g) No hidden compatibility architecture (zero prohibited patterns on fresh sweep).
8. FM-M1 close summary (`TRANCHE_CLOSE_SUMMARY.md`) authored at closure per Governance Core §8; all commissioned work uses canonical `ECOS-C:<id>[:<variant>]` identifiers (FM-M2, trial status per C-R8).

**Assessment baseline (authority disposition AD-ECOS-C-5, 2026-10-20):** the ECOS-C:5 O3/O8 posture matrix (`ECOS-C-5-O3-POSTURE-ASSESSMENT-FUTURE-SCOPE-CLASSIFICATION.md` §4.6/§4.7) is **ratified as the authoritative ECOS-C assessment baseline** for criterion evaluation — O3-R1/O3-R3/O3-R4/O3-R5/O8-R1 **Partially Satisfied**, O3-R2 **Satisfied (evidence-bounded)** — and ECOS-C:5 is **ACCEPTED AS COMPLETE**. No criterion (a)–(g) is ruled satisfied by the disposition; separate criterion determination remains required. Criterion-relevant until separately ruled: RegistryHub definitiveness; usage-share unknowns (U-C1-1); discovery-model residuals; validation-artefact population (U-C2-4); blueprint-domain ambiguity (**U-C5-1 ruled: Blueprint Status = Undefined Domain Concept**, pending future authority interpretation — no follow-on implementation authorised). No remediation commissioned; no additional ECOS-C work unit authorised; criterion determinations reserved to authority; tranche-closure decision deferred pending Charter §11 evaluation. Full record: session-log §7 and the ECOS-C:5 record §Authority Disposition.