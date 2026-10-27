# Tranche DECOR — ECOS-D (Plugin Formalisation & Architecture — 1st Pass)

> Authoritative programme record. Promoted from working-state staging
> `.fugue/state/tranche-decor.md` at opening and activation (2026-10-21).

Status: ACTIVE
DECOR anchor: DECOR-ECOS.4 (ECOS-D Tranche Activation) — activated 2026-10-21 by the ECOS-D Activation Grant (figurativelycthulhu, Tech Lead); anchor confirmed at interview (charter §14; opening grant; interview Q1/Q7)
Charter provenance: TIER-1 — `.fugue/history/ECOS-ecosystem-expansion/ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md`, APPROVED WITH AMENDMENTS under AD-ECOS-D-CHARTER-01 (2026-10-21; Amendments A-1…A-3 incorporated)

---

## Charter Evaluation Event (2026-10-21)

- **Charter consumed:** `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` (§1–§14 + Amendment Record) under the recorded approval act **AD-ECOS-D-CHARTER-01** — disposition `APPROVED WITH AMENDMENTS` (`.fugue/history/governance/AD-ECOS-D-CHARTER-01_ECOS-D_CHARTER_EVALUATION_DISPOSITION.md`). Generation-time `DRAFT / NOT APPROVED` posture is superseded by that act (charter §1; Amendment Record). **Provenance tier: TIER-1** (+15 confidence signal).
- **Status/Authority fields verified at consumption:** charter §1 Status block reads `APPROVED WITH AMENDMENTS — AD-ECOS-D-CHARTER-01 (2026-10-21)` with the Amendment Record present (A-1 FM-review refresh; A-2 obsolete FM routing removed; A-3 DESIGN-02/DESIGN-05 baseline references). Approval is backed by a recorded authority act — not self-authorisation (ECOS-C precedent: charter approved C-R1…C-R6 pre-opening, consumed at its TIER-1 opening).
- **Opening Readiness per the act (§8):** Architectural Alignment PASS · Export Consumption PASS · Baseline Compatibility PASS · Reserved Concern Compliance PASS · Governance Compatibility PASS.
- **Charter Evaluation Event posture:** this event records *consumption* of the approved charter at the opening. It creates no authority beyond the interview grants. The §A1 disposition, the C-2 adoption decision, and the P-S re-adoption were **not taken by AD-ECOS-D-CHARTER-01** (Executor Record §3) and were taken at this opening interview instead — never silently carried (D-R3, D-R4, D-R5).
- **Mandate confirmed by authority at interview (Q7):** seven candidate scope items (charter §6); non-goals binding (§7 + grant BOUNDARIES); work-unit commissioning occurs through DECOR-ECOS.4; no candidate item is automatically commissioned by tranche opening.

## Activation Record (2026-10-21)

ECOS-D was activated by the recorded **ECOS-D Activation Grant** (figurativelycthulhu, Tech Lead, 2026-10-21 — effective immediately). Full verbatim grant:

> **ACTIVATION GRANT — ECOS-D — Plugin Formalisation & Architecture — 1st Pass.**
> Authority: figurativelycthulhu. Date: 2026-10-21.
>
> **STATUS: ACTIVATED.**
>
> Authority accepts: the startup-state regeneration; the opening interview; the FM-M3 Authority Context Review; the Charter Evaluation Event; the staged DECOR-ECOS.4; the activation assessment; the opening recommendation.
>
> Authority accepts D-R1 through D-R6.
>
> Authority further adopts the D-R2 clarification regarding foundational plugin-substrate implementation.
>
> Authority determines that: predecessor tranches are closed; architectural baselines are ratified; methodology baselines are ratified; charter approval is complete; opening preconditions are satisfied; activation blockers are absent.
>
> Accordingly: **ECOS-D is ACTIVATED. ECOS-D becomes the active tranche.**
>
> **MANDATE:** ECOS-D shall formalise and validate plugin architecture for the ECOS ecosystem. ECOS-D is authorised to realise foundational plugin-substrate architecture in code where required to validate architectural conclusions. Provider delivery remains outside the tranche's primary mission.
>
> **BOUNDARIES:** ECOS-D shall consume ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100 as binding baseline architecture; FM-M1, FM-M2, FM-M3 as the ratified methodology baseline. ECOS-D shall not: redefine Blueprint; define NATOS architecture; define Identity Correlation architecture; define Identity Retirement architecture; define a generic Trait→Identity resolver; reopen ECOS-C findings — these remain governed by existing authority dispositions.
>
> **DISPOSITION: ECOS-D — ACTIVE. Effective immediately.**

The activation accepted the staged DECOR-ECOS.4 **including the commissioned work-unit frame ECOS-D:1…:7, accepted unamended** (see *Mandate and Scope*). Activation occurred by recorded authority act, not by score (Governance Core decoupling rule); the activation assessment transition confidence was **75 (HIGH)**.

## Governance Rulings (recorded at this opening, binding at activation)

Ruling-ID scheme D-R1, D-R2, … confirmed by authority (interview Q8), following programme convention (ECOS-A A-R…, ECOS-B B-R…, ECOS-C C-R…).

| # | Ruling | Content (recorded from the interview, 2026-10-21) |
|---|---|---|
| D-R1 | **Mandate & charter consumption confirmed** | TIER-1 provenance confirmed (`ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md`, APPROVED WITH AMENDMENTS, AD-ECOS-D-CHARTER-01). Mandate: the seven candidate scope items (charter §6); non-goals remain binding (§7 + grant boundaries); work-unit commissioning occurs through DECOR-ECOS.4; no candidate item is automatically commissioned by tranche opening. |
| D-R2 | **Architecture-led posture** | ECOS-D is not limited to documentation-only formalisation. Authority expects ECOS-D to determine whether foundational plugin-substrate implementation is required to validate the resulting architecture. Implementation may occur where: plugin discovery, plugin registration, capability declaration, dependency declaration, plugin lifecycle, plugin loading, and ecosystem substrate concerns apply. ECOS-D shall remain architecture-led. Provider delivery remains outside the primary tranche mission. **Authority Clarification adopted at activation (2026-10-21) — see the D-R2 clarification block below the rulings table.** |
| D-R3 | **§A1 disposition — ADOPT** | CLI Mode B transport wiring + operator-facing installed-CLI provider invocation adopted as an ECOS-D work stream. Rationale (verbatim): "Recorded ECOS-D ownership, evidenced capability gap, and direct relevance to the ecosystem plugin substrate. ECOS-D is authorised to realise foundational architectural elements in code where necessary to validate and support the plugin architecture." Implementation authority remains subject to normal ECOS governance. Execution carries the certified-surface authority event and the deterministic-path byte-identity precedent (D2). |
| D-R4 | **C-2 adoption decision — RE-SCOPE** | The K.5-Q3 envelope-exit provenance remainder enters ECOS-D as a substrate concern, not feature delivery. In scope: architecture, formalisation, ownership determination, dependency modelling, plugin substrate integration, provenance-boundary definition, foundational implementation where required to validate the architecture. **Not authorised:** feature implementation, provider delivery, service integrations, cloud-specific execution behaviour. Rationale (verbatim): "ECOS-D is authorised to implement minimum viable foundational substrate where architectural validation requires executable proof… The objective is to establish the architectural framework through which future plugin, provider, and ecosystem capabilities will operate. The objective is not to deliver those capabilities themselves." |
| D-R5 | **P-S4–P-S8 re-adopted unchanged** | All five Batch-P disciplines re-adopted as ECOS-D standing tranche rules (P-S4, P-S5, P-S6, P-S7, P-S8). Rationale (verbatim): "The controls remain effective. No ECOS-C evidence demonstrated a need to weaken, remove, or replace them. The ratified methodology stack operated successfully with these controls in force." No new IDs minted (programme convention). |
| D-R6 | **DP-7 re-affirmed unchanged** | The DP-7 arbitrary-provider validation boundary (debt-register §A row A2) re-affirmed without amendment. Claim-boundary discipline, real-wired validation discipline, and authority escalation requirements remain unchanged. Precedent: ECOS-A ruling A-R3. |

### D-R2 Authority Clarification (verbatim — adopted by the Activation Grant, 2026-10-21)

> "ECOS-D is architecture-led. However ECOS-D is authorised to implement
> foundational plugin-substrate capabilities where those capabilities are
> required to validate or realise the architecture. Examples include: plugin
> discovery, plugin registration, plugin manifests, plugin dependency
> declarations, plugin capability declarations, plugin categorisation, plugin
> loading, plugin lifecycle infrastructure. This authority does not extend to
> provider-feature delivery. Provider-specific implementations remain outside
> ECOS-D's primary mission."

## Opening Authority Record

### A1 — Standing-pause lifts

Verbatim (figurativelycthulhu, Tech Lead, interview Q2, 2026-10-21):

> "Decision: No additional pause lifts granted. ADR-RX-01 remains IN FORCE. XM8 discipline remains IN FORCE. Certified-surface authority requirements remain IN FORCE. All inherited programme controls remain unchanged. No standing pause is lifted by this opening event."

No pause is lifted; the carried-forward list is unchanged (see *Inherited Constraints and Standing Pauses*).

### A2 — Opening authorisation

Verbatim (figurativelycthulhu, Tech Lead, 2026-10-21 — Authority Opening Grant, confirmed at interview Q2):

> "Authority grants permission to proceed with fugue-tranche-open for: ECOS-D — Plugin Formalisation & Architecture. Opening is approved. Activation remains pending the outcome of fugue-tranche-open."

### A3 — Per-precondition decisions

- **Precondition 6** (opening authority granted verbatim): RESOLVED by the A2 grant above.
- **Precondition 7** (debt-register §A1 disposition): RESOLVED — **ADOPT** (D-R3), justification recorded verbatim (interview Q3).
- **Precondition 9** (P-S re-adoption): RESOLVED — **RE-ADOPTED UNCHANGED** (D-R5), rationale recorded verbatim (interview Q5).
- **C-2 adoption decision** (routed remainder — not a charter §9 precondition): RESOLVED — **RE-SCOPE** (D-R4), justification recorded verbatim (interview Q4).
- **DP-7 (§A2 register row, optional decision): RE-AFFIRMED UNCHANGED** (D-R6).

### Activation (2026-10-21)

ACTIVATED by the ECOS-D Activation Grant (figurativelycthulhu, Tech Lead, 2026-10-21 — effective immediately). Operative determinations (verbatim): "Authority accepts: the startup-state regeneration; the opening interview; the FM-M3 Authority Context Review; the Charter Evaluation Event; the staged DECOR-ECOS.4; the activation assessment; the opening recommendation. Authority accepts D-R1 through D-R6. Authority further adopts the D-R2 clarification regarding foundational plugin-substrate implementation. … Accordingly: ECOS-D is ACTIVATED. ECOS-D becomes the active tranche. … DISPOSITION: ECOS-D ACTIVE. Effective immediately." Full verbatim grant: **§Activation Record above**; also `session-log.md` §5.

## Entry Preconditions Disposition (post-interview, five-state)

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| 1 | ECOS programme OPEN | MET | `programme-charter.md` §1 Status, §13 |
| 2 | Dependency ECOS-A closed | MET | `ECOS-A/closure-record.md`; `tranche-map.md` `[✓]` |
| 3 | Dependency ECOS-B closed | MET | `ECOS-B/closure-record.md` §15; `tranche-map.md` `[✓]` |
| 4 | Dependency ECOS-C closed | MET | `ECOS-C/closure-record.md` §15; `tranche-map.md` `[✓]` |
| 5 | ECOS-D charter evaluation performed by authority | MET | AD-ECOS-D-CHARTER-01; charter §9 row 5; Amendment Record |
| 6 | ECOS-D opening authority granted verbatim | RESOLVED BY A2 | A2 verbatim grant (2026-10-21) |
| 7 | Debt-register §A1 disposition at charter evaluation | RESOLVED BY A3 | D-R3 — ADOPT (interview Q3) |
| 8 | Combined FM-M1/M2/M3 review disposition | MET | AD-FM-M3-R1; AD-FM-M12-R1; charter §9 row 8; register §B17/§B18 RESOLVED |
| 9 | P-S re-adoption decision | RESOLVED BY A3 | D-R5 — RE-ADOPTED UNCHANGED (interview Q5) |

**Posture: 6 MET / 3 resolved-by-decision / 0 accepted-unknown.** No non-MET state was silently converted to MET: preconditions 6, 7, and 9 moved from UNMET/PENDING-DECISION to resolved exclusively through the recorded verbatim A2/A3 grants above.

## Mandate and Scope

ECOS-D — Plugin Formalisation & Architecture — 1st Pass closes the capability gap between **classified** plugin-ecosystem knowledge and **formalised** plugin architecture, consuming the ratified ECOS-C baseline (ADR-0095–0100 + DESIGN-01–05; primary dependencies ADR-0095, ADR-0097, ADR-0100, DESIGN-02, DESIGN-05 per AD-ECOS-D-CHARTER-01 §6 and Amendment A-3). Per D-R1/D-R2 the tranche is architecture-led: it formalises the contract/registration/dependency architecture on evidence, and is authorised to realise foundational architectural elements in code — minimum viable foundational plugin substrate — where necessary to validate and support the plugin architecture. It is not a provider-delivery or feature-delivery tranche; ECOS-I holds the 2nd Pass.

### Commissioned work-unit frame (commissioning occurs through DECOR-ECOS.4, per D-R1)

Unit identifiers follow FM-M2 (`<Tranche>:<WorkUnit>`; ECOS-C pattern). Numbering/shape derived by the executor from charter §6 items, §10 streams, and rulings D-R3/D-R4; the Activation Grant (2026-10-21) accepted the staged DECOR-ECOS.4 including this frame — the derivation note is retained for traceability.

| Unit | Content | Charter/ruling basis |
|---|---|---|
| ECOS-D:1 | Plugin contract & registration-surface formalisation — a ratified-or-assessed model of what a plugin is, what it may inject, and what boundaries it crosses; how plugins register (registry families, `extra_registries` intake, category entry points `{prefix}.registry_providers` — U-C1-2 census) | §6 items 1–2; R-1 |
| ECOS-D:2 | Dependency-expression semantics (1st Pass) — consume TR-9's identity/trait/hybrid classification toward plugin dependency semantics; U-C3-2 grammar census; aligned to DESIGN-02/DESIGN-05; **no query language or resolver creation** | §6 item 3; R-2 |
| ECOS-D:3 | Capability advertisement & consumer census — `required_tool_capabilities` producer/consumer set (U-C2-3) as contract input | §6 item 4; R-3 |
| ECOS-D:4 | Plugin-injected registry intake & fallback census — `extra_registries` + `get_entry` fallback population (U-C4-2) and H1 intake path | §6 item 5; R-4 |
| ECOS-D:5 | §A1 execution — CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (D-R3 ADOPT). Internal authority gates: certified-surface authority event before provider-path/transport implementation; deterministic-path byte-identity in transport's absence (D2 precedent); real-wired tests — no mock-only provider-path validation (P-S5) | §6 item 6; R-5; D-R3 |
| ECOS-D:6 | XM8 S7 stale-pin handling — handling only; XM8 freeze discipline unchanged; no tranche-level refreeze; XM8 ledger/manifest programme-close owned (§E3) | §6 item 7; R-6 |
| ECOS-D:7 | C-2 substrate integration & provenance-boundary architecture (re-scoped remainder, D-R4) — architecture, formalisation, ownership determination, dependency modelling, plugin substrate integration, provenance-boundary definition; foundational implementation where required to validate the architecture; **not** feature implementation, provider delivery, service integrations, or cloud-specific execution behaviour | D-R4; charter §12 row 1 |

All units execute under D-R2 (architecture-led; provider delivery outside primary mission), D-R5 (P-S4–P-S8), the inherited constraints below, and normal approval gates for any `docs/adr/` / `docs/design/` / `docs/architecture/` writes (interview Q11: opening grants analysis, formalisation, architecture formation — not ADR/design/architecture/implementation approval; those remain governed by existing authority processes).

### Programme Alignment

**Supported Programme Outcomes** (`programme-completion-model.md` §2):

- **O4** — One ratified plugin architecture (first pass): manifest, lifecycle, discovery, capability advertisement, permissioning, versioning, provider interface taxonomy. ECOS-D is the recorded tranche locus (row O4).
- **O7** — Entry debt consumed: every §A row explicitly dispositioned; CLI Mode B wiring + operator-facing installed-CLI provider invocation as first candidate. Served by D-R3 (the §A1 adoption) and the §A1 execution unit ECOS-D:5.

**Programme Acceptance Criteria supported** (§3):

- **AC2** (debt dispositioned) — D-R3 records the §A row A1 disposition; no row silently carried.
- **AC4** (registry posture verified) — ECOS-D consumes the ECOS-C consolidation; plugin registration formalisation must not create new first-class registry systems where consolidation suffices (aligns with ADR-0097: registration is not a hub responsibility).
- **AC3** (governance integrated) — maintained by the tranche frame: A1 confirms pauses in force; certified-surface work carries its own recorded authority event (ECOS-D:5 gate); xm8 pin breaks stay loud; xm8 re-freeze programme-close owned.
- **AC7** (honest boundaries maintained) — closure claims triaged on the truth scale; 1st-Pass scope boundary respected (ECOS-I holds the 2nd Pass).

**Inherited programme obligations** (dispositions): §A1 → adopted (D-R3); §A2 DP-7 → re-affirmed (D-R6); §A3 P-S re-adoption → re-adopted (D-R5); §A4 → already satisfied (RESOLVED at creation, register §A); §A5 suite-green concern → carried as concern, ownership remains B1/B2 (register §A row A5); XM8 S7 → in scope as ECOS-D:6 (handling only); C-2 remainder → re-scoped into ECOS-D:7 (D-R4); P-5/P-8 → out of scope (DX); P-6 → out of scope (ECOS-E); `inheritance_sanity.py` → out of scope (standing successor input; RET-1 doctrine); `_diag_golden.py` → out of scope (programme-level discretion).

### Non-Goals

- Registry unification or semantic-resolution rework — the ratified ADR-0095–0100 baseline is consumed, never re-litigated (charter §7; grant BOUNDARIES).
- ECOS-E…H estates (memory/persistence, knowledge/content, data/flow, identity/trust) and their routed items (P-6, P-5/P-8 → DX).
- `chord/lowering/inheritance_sanity.py` retirement; XM8 reconciliation and programme-close work (S7 handling is the only ECOS-D touchpoint).
- "No ADR-RX-01 implementation" — standing pause IN FORCE (A1).
- Blueprint domain — Authority Reserved (U-C5-1); no plugin artefact assumes a blueprint referent.
- **ECOS-D shall not define or implicitly resolve (grant BOUNDARIES; AD-ECOS-D-CHARTER-01 §7):** ECOS-C findings reopened; Blueprint; NATOS; Identity Correlation; Identity Retirement; a generic Trait→Identity resolver.
- Cognition-engine redesign/refactoring/migration; distributed substrate/mesh/Sutarti; provider-path formalisation beyond the §A1 scope; HITL-4 multi-node validation; hidden compatibility architecture.
- Provider delivery and feature delivery (D-R2/D-R4 — substrate realisation, not capability delivery: no AWS, RabbitMQ, Qdrant, RAG, PDF, memory, or cloud-provider functionality).

## Routed DECOR Items

| Source (ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `programme-debt-register.md` §A row A1 (ECOS-A ruling A-R2 re-route) | CLI Mode B transport wiring + operator-facing installed-CLI provider invocation | ECOS-D:5 | **Adopted** (D-R3) |
| AD-ECOS-C-CLOSE criterion (e); reconciliation grant Q2; charter §12 row 1 | C-2 provenance remainder (K.5-Q3 envelope-exit provenance) | ECOS-D:7 (substrate concern) | **Re-scoped** (D-R4) |
| Charter §9 row 9; `prior-tranche.md` §Standing Pauses | P-S4–P-S8 re-adoption | ECOS-D standing tranche rules | **Re-adopted** (D-R5) |
| `programme-debt-register.md` §A row A2 | DP-7 claim boundary | ECOS-D standing boundary | **Re-affirmed unchanged** (D-R6) |
| ECOS-C charter out-of-scope note; charter §6 item 7 | XM8 S7 stale pin | ECOS-D:6 | In charter mandate (handling only; commissioning via DECOR-ECOS.4) |
| Reconciliation §12 FS-5 classes; §14 export row | U-C1-2, U-C2-3, U-C3-2, U-C4-2 | ECOS-D:1/:3/:2/:4 respectively (recommendation mapping per charter §12) | Carried as charter candidates, commissioned via DECOR-ECOS.4 |
| ECOS-C ratification acts (AD-ECOS-C-6-B; AD-ECOS-C-R1…R5) | Ratified baseline ADR-0095–0100 + DESIGN-01–05 + registers + posture matrix | ECOS-D consumed as binding baseline | Consumed (never re-litigated) |

## Inherited Constraints and Standing Pauses

Carried forward unchanged (A1: no pause lifted):

- **ADR-RX-01** — "no ADR-RX-01 implementation" IN FORCE (debt-register §C C1; source `HITL-3/Batch-M/session-log.md` §39; carried by every ECOS opening).
- **Post-closure cluster execution/activation/unfencing** — authority ungranted; exercise requires separate recorded authority (§C C2).
- **P-R2** docstring first-contact grant — expired with Batch P, unexercised (§C C3).
- **O-R10** consensus-before-arbitration — binding on any arbitration work (§C C4).
- **xm8 freeze discipline** — frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; pinned-file changes break loudly; authority-owned re-freeze; membership never expanded; programme-close owned (§C C5; A1: XM8 discipline IN FORCE).
- **HITL-3 five-fixture reference corpus** — standing parse/IR regression sentinel (§C C6).
- **Certified-surface authority requirement** for provider-path/transport work (A1: IN FORCE; gates ECOS-D:5).
- **Deterministic-path byte-identity** expectation for transport work (D2 precedent; register §A row A1).
- **DP-7** claim boundary — re-affirmed unchanged (D-R6).
- **Six-peer federated shape and frozen API surface; protected-area rules** (`docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated; `archive/` always protected; ECOS-A/B/C records protected post-closure).
- **P-S4–P-S8** — re-adopted for ECOS-D (D-R5): full-suite discipline residual-aware per entry baseline; real-wired tests (no mock-only provider-path validation); no unsolicited commits; no speculative implementation beyond approved streams; impasse → pause for authority.
- **Recorded reservations bound posture claims** (AD-ECOS-C-CLOSE §RECORDED RESERVATIONS): RegistryHub definitiveness residuals; usage-share/production-population; identity-retirement; identity-correlation; Trait Request → Identity Outcome classified-not-formalised. **U-C5-1 blueprint domain — Authority Reserved.** **AN-ECOS-C-01** scope-interpretation precedent available to the ECOS-D evaluator.

## Charter vs Opening Authority — differences surfaced

Per the skill: differences between successor charter, opening authority, and documentary evidence are surfaced explicitly; opening authority remains authoritative.

1. **Implementation posture.** Charter §4: the capability objective "is not a mandate to implement plugin features"; §6 items are "recommendations, not approved work". Opening authority (D-R2, D-R3, D-R4) authorises foundational plugin-substrate implementation where required to validate the architecture, adopts §A1 as a work stream, and re-scopes C-2 into substrate work. **The opening authority governs**; the charter's formalisation-first objective remains the shape (architecture-led, provider delivery excluded), with implementation subordinate to architecture.
2. **Precondition states.** Charter §1/§9 record preconditions 6, 7, 9 as UNMET at approval time ("opening requires `fugue-tranche-open` with recorded verbatim grants"). The opening grants resolved them (A2; D-R3; D-R5) — recorded above; never silently converted.
3. **§A1 disposition timing.** Charter §6 item 6 says "dispositioned at this tranche's charter evaluation"; AD-ECOS-D-CHARTER-01 explicitly did not take it (Executor Record §3), and the disposition was recorded at this opening event instead (D-R3) — consistent with the never-silently-carried rule; timing difference recorded, not inherited.
4. **Charter candidate-stream shape.** Charter §10 streams R-1…R-6 map to commissioned units ECOS-D:1…:6; the C-2 remainder (no designated stream in the charter — "by whatever stream the charter designates") is commissioned as ECOS-D:7 under D-R4. Unit numbering/shape is executor-derived from recorded inputs and was accepted unamended by the Activation Grant (2026-10-21).

## Authority Context (FM-M3 — informational, non-authoritative)

Phase 3A review performed following the opening interview; the authority supplied the following context in the interview response (recorded verbatim):

> "ECOS-C established the architectural baseline. Authority expects ECOS-D to begin realising that baseline within the plugin ecosystem substrate. The intent is not to deliver AWS, RabbitMQ, Qdrant, RAG, PDF, memory, or cloud-provider functionality. The intent is to establish the discovery, registration, dependency, capability, categorisation, trust, and loading mechanisms that make those future capabilities operable. ECOS-D is therefore authorised to implement foundational plugin infrastructure where necessary to validate architectural conclusions. Architecture remains primary. Implementation remains subordinate to architecture. Provider delivery is not the goal. Plugin substrate realisation is the goal."

Governance position (FM-M3 — ratified): this context creates no scope, creates no work units, alters no authority, evidence, DECOR, or charter obligations unless later converted through normal governance processes. Note: its substance is independently captured in the authoritative interview record (D-R2, D-R3, D-R4 justifications); this section records it informationally and consistently with those rulings.

## Exit Expectations

What closure/ratification of ECOS-D will require (charter §11 + programme AC discipline):

- **Strategic Success:** the plugin ecosystem holds a recorded formalisation posture aligned against the ratified ECOS-C baseline such that downstream tranches (ECOS-E…I) and plugin authors consume recorded artefacts rather than reconstructing plugin intent from code and history; the §A1 debt item explicitly dispositioned (achieved at opening via D-R3; the execution outcome of ECOS-D:5 is recorded at closure); every declared unit terminal and reconciled at tranche end.
- **Capability Success:** each commissioned unit (ECOS-D:1…:7) closes with a recorded, accepted artefact (classification record, ADR, or validated formalisation/substrate as commissioned); no capability claim promoted between Planned/Implemented/Demonstrated/Operational/Production-Proven; `tests/results/ECOS/ECOS-D/` posture truthful for the chartered mode (AN-ECOS-C-01 interpretation precedent available to the evaluator).
- **Governance:** AC3 posture maintained end-to-end (pauses in force or lifted only by separate recorded authority acts; certified-surface work carries its own authority event; xm8 breaks loud); honest boundaries on the truth scale (AC7); reconciliation with 0 UNKNOWN destinations.

---

*Promoted 2026-10-21 from the working-state staging mirror `.fugue/state/tranche-decor.md` following the completed opening interview and the ECOS-D Activation Grant (figurativelycthulhu, Tech Lead). Status: ACTIVE — ECOS-D is the active tranche of programme ECOS-ecosystem-expansion.*