# Initial Decor — chorais

> **State Promotion Notice (fugue-startup Phase 5):** Initial Decor generated at
> `.fugue/state/initial-decor.md` is a **working-state artefact**. It is not
> automatically the authoritative programme record. When repository conventions
> require it, tranche-specific copies must be promoted into the appropriate
> programme-record locations (prospective ECOS-D destination:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`). The repository lifecycle
> model (`.fugue/fugue-config.yaml` §protected, §conventions) determines the
> authoritative destination.

## Repository

- **Repository:** chorais (`.fugue/fugue-config.yaml` §repository)
- **Model:** federated-platform — six peer implementation roots (`chorais/`, `chord/`, `cognition/`, `sutarti/`, `ensemble/`, `presence/`), no single authoritative implementation directory (config §locations.implementation)
- **Language:** Python ≥3.10; `presence/` is a SvelteKit/TypeScript toolchain within the monorepo
- **History root:** `.fugue/history/` (tier: canonical; config §locations.history)

# Current Initiative

**ECOS-ecosystem-expansion (Ecosystem Expansion)** — OPEN, opened 2026-10-15
(`.fugue/history/ECOS-ecosystem-expansion/programme-charter.md` §1 Status, §13
approval record). Capability Expansion Programme; predecessor HITL-3 (closed
2026-10-14). Programme records at `.fugue/history/ECOS-ecosystem-expansion/`
are authoritative (charter header: "programme records are authoritative;
amendable only through recorded authority acts").

## Programme Context

- **Purpose (verbatim, charter §2):** "Transform Chorais from a validated governed capability foundation into a coherent operational ecosystem by unifying ecosystem architecture, formalising extension surfaces, consolidating registry and discovery models, expanding provider capabilities, and consuming inherited entry debt so that governed cluster capabilities become consumable, distributable, and operationally usable."
- **Outcomes O1–O9** (charter §3; loci `programme-completion-model.md` §2 per tranche-map L151). ECOS-D principally supports **O4** (one ratified plugin architecture — first pass, charter §3 item 4) and **O7** (entry debt consumed — §A1 disposition, charter §3 item 7).
- **Completion model:** `programme-completion-model.md` §2–§4.
- **Inherited constraints** (charter §8; debt-register §C): ADR-RX-01 standing pause IN FORCE; post-closure cluster execution/activation/unfencing require separate recorded authority; O-R10 consensus-before-arbitration binding; P-R2 expired unexercised; xm8 freeze discipline (frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`); HITL-3 five-fixture reference corpus as parse/IR regression sentinel; DP-7 provider-validation boundary; deterministic-path byte-identity expectation for transport work; certified-surface authority requirement; six-peer federated shape; protected-area rules.
- **Inherited obligations** (debt-register §A; `prior-tranche.md` §Deferred Items): §A1 CLI Mode B transport wiring + operator-facing installed-CLI provider invocation → ECOS-D (RE-ROUTED by ECOS-A ruling A-R2; never silently carried); XM8 S7 stale pin → ECOS-D (handling only; XM8 discipline unchanged, programme-close owned); C-2 adoption decision → ECOS-D opening (ADOPTED AS SUCCESSOR INPUT, reconciliation grant Q2); P-S4–P-S8 re-adoption → fresh A3 decision at opening (charter §9 precondition 9).

# Current Tranche

**None active — INTER-TRANCHE state.**

- **Most recent tranche:** ECOS-C — Registry Unification & Semantic Resolution — CLOSED WITH RECORDED RESERVATIONS 2026-10-21 by authority act AD-ECOS-C-CLOSE (DECOR-ECOS.3). Records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-C/` (protected post-closure). Source: `tranche-map.md` ECOS-C row; `prior-tranche.md` §Final Disposition.
- **Candidate successor:** **ECOS-D — Plugin Formalisation & Architecture — 1st Pass** — NOT OPENED (tranche-map ECOS-D row; charter §2 identity). The TIER-1 successor charter (`ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md`) was APPROVED WITH AMENDMENTS by **AD-ECOS-D-CHARTER-01** (2026-10-21; Amendments A-1…A-3 incorporated). Charter approval is **not** an opening act: opening proceeds under `fugue-tranche-open` with recorded verbatim grants (A1/A2/A3); **activation is a separate authority decision**.
- No `.fugue/state/active-tranche.md` exists (state directory listing, 2026-10-21).

# Architectural Priorities

From `.fugue/fugue-config.yaml` §locations.architecture:

1. `docs/architecture/` — priority 1, structural-intent (approval-gated)
2. `docs/design/` — priority 1, structural-intent (approval-gated)
3. `docs/adr/` — priority 1, architecture-decision-records (approval-gated)
4. `governance/` — priority 2, operating-constraints
5. `spec/` — priority 3, language-and-behavioural-requirements

**ECOS-D binding baseline** (charter preamble; AD-ECOS-D-CHARTER-01 §6; opening grant BOUNDARIES):

- Ratified ADR set — consumed, never re-litigated: ADR-0095 Semantic Resolution Domains · ADR-0096 Deterministic Selection & Identity Freeze · ADR-0097 RegistryHub Architectural Role · ADR-0098 Semantic Resolution Participation Model · ADR-0099 Common Resolution Vocabulary · ADR-0100 Architectural Identity Model.
- Primary ECOS-D architectural dependencies: **ADR-0095, ADR-0097, ADR-0100** + **DESIGN-02** (`trait-capability-domain-model.md`) and **DESIGN-05** (`ecos-resolution-alignment-guide.md`) (AD-ECOS-D-CHARTER-01 §6 and Amendment A-3).
- Future expression of new identity categories remains governed by ADR-0100 amendment A1 and requires its own ratifying ADR (AD-ECOS-D-CHARTER-01 §6).
- FM methodology baseline ratified: FM-M1, FM-M2, FM-M3 (AD-FM-M3-R1; AD-FM-M12-R1).

# Governance Priorities

- **Verbatim authority capture** — A1 standing-pause lift(s), A2 opening authorisation, A3 per-precondition decisions, each captured verbatim; grants are never split, merged, or silently inherited (tranche-open Fundamental Rule 4; anti-hallucination additions 7–8).
- **Evidence discipline** — every conclusion cites `path + locator`; determinations classified Known / Inferred / Unknown (Governance Core).
- **Never silently carry** — §A debt rows and routed decisions are dispositioned explicitly (debt-register Disposition Rule; tranche-map Opening rules).
- **Standing-pause discipline** — pauses remain in force until explicitly lifted by separate recorded authority.
- **Record-class model** — working state (`.fugue/state/`) vs programme records (history root) vs ratified (protected post-closure) vs archive (always protected); `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated.
- **FM-M1 Communication Continuity** — executive summaries informational and non-authoritative; authoritative records govern where they differ.
- **FM-M2 Identity & Traceability** — canonical work-item identifiers `<Programme>-<Tranche>:<WorkUnit>[:<Variant>]`.
- **FM-M3 Authority Context Capture** — Authority Context Review after the opening interview and before DECOR generation; informational, non-authoritative, non-scope-creating.
- **Routing with 0 UNKNOWN destinations** at reconciliation.

# Open Decisions

Queued to the ECOS-D opening interview (authority decisions — not executor decisions):

1. **§A1 disposition** — CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (debt-register §A row A1; RE-ROUTED → ECOS-D by ECOS-A ruling A-R2). Grant requires Adopt/Defer/Re-scope/Reject with recorded justification (register framing: execute/re-route/retire). Execution carries the certified-surface authority event and the deterministic-path byte-identity precedent (D2).
2. **C-2 adoption decision** — K.5-Q3 envelope-exit provenance remainder (ADOPTED AS SUCCESSOR INPUT by reconciliation grant Q2; sole implementation-capable stream per ECOS-B; authorisation-in-waiting, NOT commissioning). Adopt/Defer/Re-scope/Reject with recorded justification; not silently inherited from ECOS-C.
3. **P-S4–P-S8 re-adoption** — the five Batch-P disciplines; expired with ECOS-C closure (C-R9); re-adoption is a fresh A3 decision (charter §9 precondition 9; precedents ECOS-A A-R4, ECOS-C C-R9).
4. **DP-7 (§A2) re-affirmation** — optional; re-affirmed unchanged at ECOS-A (A-R3); any narrowing requires a recorded claim-boundary decision with the real-wired-tests discipline.
5. **A2 opening-authorisation capture** — verbatim recording of the received Authority Opening Grant; A1 = none required unless authority directs otherwise.
6. **Charter provenance confirmation** — TIER-1 (`ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md`, APPROVED WITH AMENDMENTS under AD-ECOS-D-CHARTER-01).
7. **DECOR anchor confirmation** — proposed DECOR-ECOS.4 (ECOS-D Tranche Activation) (charter §14; opening grant).
8. **Ruling-ID convention, personnel, mode label, record locations** — propose D-R1… following ECOS convention; session-log naming default `session-log.md`; records at `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/` (verified non-existent 2026-10-21).

# Active Risks

Observable, evidence-backed:

- **Standing pause ADR-RX-01** ("no ADR-RX-01 implementation") IN FORCE — any lift is its own authority act (debt-register §C C1).
- **Cluster authority ungranted** — post-closure cluster execution/activation/unfencing require separate recorded authority (§C C2; P-S1/P-S2 expired with Batch P).
- **xm8 freeze** — digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; any pinned-file change breaks pins loudly and requires authority-owned re-freeze (§C C5); XM8 reconciliation is programme-close owned (§E3) — no tranche-level refreeze.
- **Certified-surface authority requirement** for provider-path/transport work — directly relevant if §A1 is executed within ECOS-D (§A row A1 disposition requirement).
- **Suite not green at HITL-3 exit** — R2/R3 ratified drift with recorded owners (B1/B2); ECOS carries the concern, not the ownership (§A row A5).
- **Scope risk** — "1st Pass" is a recorded boundary; ECOS-I holds the 2nd Pass; full plugin formalisation would exceed the recorded shape (charter §13 Scope risk).
- **Dependency risk** — drift between plugin formalisation and the ratified ADR-0095–0100 baseline; baseline changes require dedicated ADR authority acts (charter §13 Dependency risk).
- **Reserved concerns** — Blueprint Definition (U-C5-1, Authority Reserved), NATOS Architecture, Identity Correlation Architecture, Identity Retirement Architecture, generic Trait→Identity resolver: ECOS-D shall not define, infer, or implicitly resolve them (AD-ECOS-D-CHARTER-01 §7; opening grant BOUNDARIES).
- **Discipline lapse** — P-S4–P-S8 expired with ECOS-C closure; no tranche operating disciplines bind until re-adopted at the opening (charter §9 precondition 9).

# Execution Rules

At minimum (fugue-startup Phase 5):

- Read architecture before implementation.
- Respect protected areas: `archive/` always protected; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated; `.fugue/history/` programme records mutable only per lifecycle rules; ECOS-A/B/C records are protected post-closure (cite by `path + locator`, never modify).
- Preserve tranche boundaries: one tranche, one directory; never modify other tranches' records; session logs cite other tranches by `path + locator`, never duplicate content.
- Do not invent requirements.
- Do not modify archives.
- Session outputs belong to the active tranche — until ECOS-D is activated, opening outputs stage in working state and promote only through the recorded opening procedure.

ECOS-D-specific additions (evidence-derived):

- No code changes, retirement, archive, or implementation work without recorded commissioning authority (ECOS-C closure act: "No new scope is commissioned by this approval"; every ECOS tranche opened under explicit acts — charter §13 Authority risk).
- Transport/provider-path work, if commissioned via §A1: certified-surface authority event required before implementation; deterministic-path byte-identity expected in transport's absence (D2 precedent); real-wired tests (no mock-only provider-path validation) if P-S5 is re-adopted.
- XM8 S7: handling only, under unchanged XM8 discipline — no tranche-level refreeze (charter §6 item 7).
- Grammar/parser work that breaks the HITL-3 five-fixture sentinel is a loud, intended signal requiring authority disposition (debt-register §C C6).

# Working Recommendations

Guidance only — never implementation plans:

1. Complete the `fugue-tranche-open` opening interview: tranche identity confirmation, A1/A2/A3 verbatim capture, and the required opening decisions (§A1 disposition; C-2 adoption; P-S4–P-S8 re-adoption; optional DP-7 re-affirmation).
2. Perform the FM-M3 Authority Context Review immediately after the interview and before DECOR generation.
3. Record the Charter Evaluation Event (consumption of the TIER-1 charter under AD-ECOS-D-CHARTER-01) and generate DECOR-ECOS.4 as staged working-state content — not promoted, not authoritative-active.
4. Produce the Activation Assessment and Opening Recommendation, then stop: activation is a separate recorded authority decision — do not create active-tranche state, promote records, update the tranche map, or create the results directory in this run.