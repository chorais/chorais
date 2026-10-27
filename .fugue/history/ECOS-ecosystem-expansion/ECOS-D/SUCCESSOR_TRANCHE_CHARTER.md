# SUCCESSOR TRANCHE CHARTER — ECOS-E (candidate) — Provider Expansion: Cognition & Memory

## 1. Charter Status

```text
Status:      DRAFT
Origin:      Generated from ECOS-D closure evidence (fugue-tranche-closure v1.1,
             Phase 9 successor derivation + successor-charter-formation procedure v1.0)
Authority:   NOT APPROVED
```

Originating tranche: ECOS-D — Plugin Formalisation & Architecture — 1st Pass (CLOSED 2026-10-22 by AD-ECOS-D-CLOSE-REVIEW-01; ratified by AD-ECOS-D-R1). Creation date: 2026-10-22. This charter is successor-planning evidence only: it creates no tranche, opens nothing, approves nothing, and grants no authority. Approval is a separate human authority decision (possible outcomes: APPROVED / APPROVED WITH AMENDMENTS / REJECTED / SUPERSEDED). Opening requires `fugue-tranche-open` with recorded verbatim grants.

## 2. Proposed Successor Identity

- **Proposed tranche identifier:** ECOS-E
- **Proposed tranche name:** Provider Expansion: Cognition & Memory

Recorded topology basis: `.fugue/state/tranche-map.md` row "ECOS-E — Provider Expansion: Cognition & Memory — NOT OPENED — deps: ECOS-D" (the ECOS-D dependency completed by ECOS-D closure, 2026-10-22) and `programme-map.md` §3 row ECOS-E (scope one-line: "LLM providers; memory stores (ephemeral, persistent, tabular, vector)"; outcome locus **O5, O9**; closure shape: "Domain implemented against the contracts; contract-evolution deltas ratified; integration tests green; capability negotiation hooks registered for HITL-4 validation"). The identity is recorded, not invented; it is NOT OPENED.

## 3. Strategic Objective

The ECOS programme's purpose is to transform the validated governed capability foundation into a coherent operational ecosystem; with the registry/semantic-resolution architecture ratified (ECOS-C, ADR-0095–0100) and the plugin substrate formalised with a demonstrated delegated-provider execution surface (ECOS-D), the recorded next programme step is provider capability expansion — the first of the four recorded provider-expansion tranches (programme-map §3; outcome O5: provider implementations across the four recorded domain groups). The programme problem for ECOS-E: the cognition (LLM) and memory (ephemeral, persistent, tabular, vector) provider estates have recorded topology, ratified baseline architecture, and a demonstrated plugin substrate, but no implemented provider capability against that surface — leaving programme outcomes O5/O9 unstarted and the provider-expansion line (O5) dependent on this tranche before ECOS-F/G/H and the ECOS-I re-pin can proceed.

## 4. Capability Objective

Close the capability gap between **formalised substrate + ratified baseline** and **implemented cognition/memory provider capability** on the ECOS plugin surface. Traceable to:

- `SUCCESSOR_INPUTS.md` §3 (the inherited estate: ratified ADR-0095–0100 baseline; the ASSESSED plugin formalisation models — contract, registration, dependency, advertisement, intake, provenance; the demonstrated delegated-provider substrate `delegated_provider.py` + `provider_transport.py` with CR-08 parameterisation and the X.9 single execution authority);
- `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` §2 A-1/A-2 (the substrate posture questions a provider consumer must answer: does the realised handler→bridge→backend path hold the operator-facing production posture beyond the tested gate set? do the routing-drift/replay-echo gates hold under non-CLI hosts? is the parameterised CR-08 posture the intended operational semantic for provider-expansion consumers?);
- §6.6 items 5–6 (no plugin dependency-declaration format exists — DE-2/DE-3; plugin lifecycle/loading/categorisation/trust infrastructure unexercised beyond discovery/registration/intake validation);
- The recorded P-6 routing (versioning stubs `chorais/execution/versioning.py` → ECOS-E; ECOS-B reconciliation §8 row 4, carried via ECOS-C unchanged — reconciliation §6.3 DEFERRED);
- Completion-model §2 O5 (provider implementations, cognition & memory group) and O9 (capability negotiation hooks available for HITL-4 validation).

The capability objective honours the recorded boundary: ECOS-D created transport + invocation infrastructure, not provider features (D-R2/D-R4; AD-ECOS-D-5-CS-01 §Boundaries) — provider capability delivery is exactly the successor's recorded mission.

## 5. Evidence Basis

Required categories, each with source:

- **Capability findings:** `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` §6.2–§6.3 (one capability class — delegated-provider substrate — Implemented + Demonstrated, NOT Operational/Production-Proven; estate ASSESSED); §2 A-1…A-7 areas; §6.6 unresolved questions.
- **Deferred work:** reconciliation §6.3 (P-6 → ECOS-E; P-5/P-8 → DX — not ECOS-E work; §A5 suite-green concern → owners B1/B2; `inheritance_sanity.py` standing input — not ECOS-E work); reconciliation §7 row 5 (P-4 unification — authority timing decision, ECOS-I or successor ADR; not ECOS-E scope).
- **Routed work:** P-6 versioning stubs → ECOS-E (ECOS-B routing, carried unchanged through ECOS-C and ECOS-D — `SUCCESSOR_INPUTS.md` §1 row 11); ECOS-E…I consumption of the plugin surface (`reconciliation-report.md` §7 row 11; `ECOS-D/TRANCHE_OPEN_SUMMARY.md` §Follow-On).
- **Authority decisions:** AD-ECOS-D-CLOSE-REVIEW-01 (closure approved; successor posture — plugin-architecture ADR designated vehicle, no ADR commissioned; "No further tranche execution is required"); AD-ECOS-D-R1 (ratification; provider boundary unchanged); AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 §Provider Boundary ("Those remain future consumers of the substrate established by ECOS-D"); ECOS-C closure act §PROGRAMME EXPORT (baseline export to ECOS-E approved — ADR-0096 freeze-chain persistence; ADR-0100 execution/invocation/provenance identity; DESIGN-03 — "No new scope is commissioned by this approval").
- **Closure findings:** the ECOS-D substrate posture bounds (truth-scale Demonstrated; external real-provider execution DP-7-bounded and unexercised); reconciliation §11 risks 1–8 (XM8 drift accumulation; ecosystem-scope UNKNOWN; CA-2 unknowns; fallback observability; P-4 asymmetry; baseline drift; 1st-Pass boundary; advertisement divergence); the inherited reserved concerns and AD-ECOS-C-CLOSE reservations.

## 6. Proposed Scope (candidate items only — recommendations, not approved work)

Candidate scope items, each evidence-backed:

1. **Cognition & memory provider capability delivery** — LLM providers; memory stores (ephemeral, persistent, tabular, vector) implemented against the formalised plugin contracts and the ratified baseline (programme-map §3 ECOS-E scope; outcome O5).
2. **Substrate-consumption posture determination** — adopt/confirm the delegated-provider substrate's operational semantics for provider execution paths: the parameterised CR-08 `require_governance_carriage` posture, the X.9 single provider execution authority, and the A-1/A-2 assessment questions (loud resolution gates beyond the tested set; routing-drift/replay-echo gates under non-CLI hosts) (assessment §2, §6.3; `ECOS-D-5-…WIRING.md` §12.1).
3. **Contract-evolution delta recording** — every protocol/interface evolution that occurs during implementation is recorded as a delta feeding the ECOS-I 2nd Pass re-pin (closure shape: "contract-evolution deltas ratified"; outcome O6 locus).
4. **Capability negotiation hooks** — registered for HITL-4 validation per the recorded closure shape (outcome O9; completion-model §2).
5. **P-6 versioning stubs consumption** — `chorais/execution/versioning.py`, routed to ECOS-E (RETAIN PENDING; boundary observed if version-negotiation behaviour surfaces — `SUCCESSOR_INPUTS.md` §1 row 11; ECOS-C SUCCESSOR_INPUTS §1 row 4).
6. **Plugin dependency-declaration input** — the provider manifests ECOS-E produces are the first real consumers of the dependency-declaration question (DE-2/DE-3); any format decision is an ADR act, not a unilateral tranche invention (`ECOS-D-2-…SEMANTICS.md` §6; `SUCCESSOR_INPUTS.md` §1 row 3).

## 7. Proposed Non-Goals

```text
OUT OF SCOPE
```

- Provider estates outside cognition & memory — knowledge/content (ECOS-F: file, RAG, Confluence, Git, Abyss), data/flow (ECOS-G: database connectivity, interpolators, pipes), identity/trust (ECOS-H: authentication, service accounts) — routed-away estates stay routed (recorded consumption rule; programme-map §3).
- The plugin-architecture ADR — designated successor vehicle for the PG/DE/CA/FB gap registers and U-C set; drafting + ratification remain the authority-owned protected-area process; no tranche commissions it (`SUCCESSOR_INPUTS.md` §1 rows 1–4, 7, 9).
- P-4 provenance-exit unification — authority timing decision (ECOS-I or successor ADR); not ECOS-E work (`SUCCESSOR_INPUTS.md` §1 row 5).
- XM8 reconciliation and re-freeze — programme-close owned (register §E3); census 78F carried; no tranche-level refreeze.
- "No ADR-RX-01 implementation" — standing pause IN FORCE; any lift is its own authority act.
- Blueprint domain — Authority Reserved (U-C5-1, Undefined Domain Concept); no artefact assumes a blueprint referent.
- ECOS-D reserved concerns, unchanged: Blueprint; NATOS; Identity Correlation; Identity Retirement; generic Trait→Identity resolver — governed by existing authority dispositions.
- Registry unification or semantic-resolution rework — the ratified ADR-0095–0100 baseline is consumed, never re-litigated.
- Cognition-engine redesign/refactoring/migration; distributed substrate/mesh/Sutarti; HITL-4 multi-node validation execution (O9 prepares hooks for it; HITL-4 itself is out of scope).
- Hidden compatibility architecture (assimilation, not adaptation — inherited programme doctrine).
- `chord/lowering/inheritance_sanity.py` retirement — standing successor input; RET-1 doctrine; no retirement authority exists.
- P-5 upgrade chain / P-8 minor-chord expander — DX Programme.

## 8. Authority Requirements

- **Authority Required (all currently absent — unknown until a recorded evaluation):** ECOS-E charter evaluation by authority (the APPROVED-WITH-AMENDMENTS pattern precedent: ECOS-C and ECOS-D both consumed TIER-1 charters under recorded acts); ECOS-E opening authority granted verbatim via `fugue-tranche-open`; commissioning authority for implementation streams; certified-surface authority events for any provider-path/transport work beyond the already-gated ECOS-D:5 scope; P-S4–P-S8 re-adoption decision; any ADR-RX-01 lift; any blueprint-domain interpretation; protected-area (`docs/adr/`/`docs/design/`/`docs/architecture/`) approvals; any plugin dependency-declaration format decision (ADR act).
- **Authority Already Present:** none carried into ECOS-E — ECOS-D's authority expired with its closure; the closure act authorises successor planning, not successor work ("No further tranche execution is required"; the DRAFT charter grants nothing).
- **Authority Missing (recorded as missing, never assumed):** all of the above. The P-6 routing and the substrate posture are eligibility carried to evaluation, not authority.

## 9. Entry Preconditions

| # | Precondition | State | Evidence |
|---|---|---|---|
| 1 | ECOS programme OPEN | MET | `programme-charter.md` §1 Status, §13 (opened 2026-10-15) |
| 2 | Dependencies ECOS-A/B/C closed | MET | `ECOS-A/closure-record.md`; `ECOS-B/closure-record.md` §15; `ECOS-C/closure-record.md` §15; tranche map `[✓]` ×3 |
| 3 | Dependency ECOS-D closed | MET (on tranche-map update) | `ECOS-D/closure-record.md` §15 (CLOSED 2026-10-22, AD-ECOS-D-CLOSE-REVIEW-01); tranche map `[✓]` on update |
| 4 | ECOS-E charter evaluation performed by authority | UNMET | Requires a recorded charter-evaluation act (none exists) |
| 5 | ECOS-E opening authority granted verbatim | UNMET | Requires `fugue-tranche-open` with recorded grants |
| 6 | P-S re-adoption decision (standing matter) | UNMET (future A3 decision) | P-S4–P-S8 expired with ECOS-D closure; re-adoption is a fresh opening decision (D-R5 pattern) |
| 7 | Substrate posture decision (candidate — CR-08/X.9 adoption for provider paths) | UNMET | Recorded open question (assessment A-1/A-2); adoption is an evaluation decision, never assumed |

No precondition converts automatically; UNMET items remain UNMET until recorded authority resolves them.

## 10. Candidate Work Streams (recommendations only — not approved work units)

- **S-1 — Cognition & memory provider delivery.** Purpose: implement the recorded domain against the formalised contracts (LLM providers; memory stores ephemeral/persistent/tabular/vector). Evidence basis: programme-map §3 ECOS-E row; outcome O5; `SUCCESSOR_INPUTS.md` §3 substrate + estate.
- **S-2 — Substrate consumption posture.** Purpose: take the CR-08/X.9 adoption decision and answer the A-1/A-2 questions on provider paths. Evidence basis: assessment §2/§6.3; `ECOS-D-5-…WIRING.md` §12.
- **S-3 — Contract-evolution delta ledger.** Purpose: record every interface/protocol delta for the ECOS-I re-pin. Evidence basis: closure shape "contract-evolution deltas ratified"; outcome O6.
- **S-4 — Capability negotiation hooks.** Purpose: register hooks for HITL-4 validation. Evidence basis: closure shape; outcome O9; completion-model §2.
- **S-5 — P-6 versioning stubs consumption.** Purpose: the recorded routed item. Evidence basis: `SUCCESSOR_INPUTS.md` §1 row 11; reconciliation §6.3.

## 11. Success Criteria

Measurable, no implementation detail assumed (final wording belongs to the ECOS-E charter evaluation):

- **Strategic Success:** the cognition & memory provider domain is implemented against the formalised plugin contracts on the ratified baseline, with contract-evolution deltas recorded and ratified, integration tests green, and capability negotiation hooks registered for HITL-4 validation (the recorded closure shape, programme-map §3); every declared unit terminal and reconciled at tranche end; 0 UNKNOWN routing destinations.
- **Capability Success:** each commissioned unit closes with a recorded, accepted artefact; capability claims triaged honestly on the truth scale (no promotion between Planned/Implemented/Demonstrated/Operational/Production-Proven without recorded evidence — the ECOS-D substrate enters at Demonstrated and any claim beyond it must be earned and recorded); `tests/results/ECOS/ECOS-E/` posture truthful for the chartered mode; DP-7 claim boundary held (real-wired validation; no mock-only provider-path claims).

## 12. Deferred Work Consumed

| Item | Source | Rationale | Expected destination |
|---|---|---|---|
| P-6 versioning stubs (`chorais/execution/versioning.py`) | ECOS-B reconciliation §8 row 4; carried unchanged through ECOS-C (`ECOS-C/SUCCESSOR_INPUTS.md` §1 row 4) and ECOS-D (`ECOS-D/SUCCESSOR_INPUTS.md` §1 row 11) | Recorded destination ECOS-E; RETAIN PENDING; memory/persistence/storage/lifecycle concerns align with the ECOS-E estate | S-5 (consumption decision at charter evaluation — adopt/defer/re-scope/reject with recorded justification; never silently carried) |
| Substrate posture questions (A-1/A-2; CR-08 operational semantic) | `BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` §2, §6.3, §6.6 | The first provider-expansion consumer is the natural owner of the substrate's operational-posture determination | S-2 (evaluation decision) |
| Capability negotiation hooks (O9) | Completion-model §2; programme-map closure shape | Recorded ECOS-E…H closure criterion | S-4 |
| Contract-evolution deltas | Programme-map §3 closure shape; outcome O6 (ECOS-I) | Every provider tranche records deltas for the 2nd Pass re-pin | S-3 (ledger; ratification at ECOS-I) |

Not consumed by ECOS-E (recorded destinations elsewhere): P-4 unification (ECOS-I / successor ADR); the plugin-architecture ADR (protected-area process); P-5/P-8 (DX Programme); `inheritance_sanity.py` (standing input); `_diag_golden.py`, §E1 note, XM8 re-freeze (programme-level streams).

## 13. Risks (evidence-backed only)

- **Authority risk:** opening ECOS-E without a recorded charter evaluation or verbatim opening grant would repeat no recorded precedent — every ECOS tranche opened under explicit acts; the DRAFT charter grants nothing.
- **Capability risk (substrate maturity):** the delegated-provider substrate is Implemented + Demonstrated, **not Operational or Production-Proven** — no production operator usage is evidenced and external real-provider execution (DP-7-bounded to remote Ollama `gemma4:12b`) is **unexercised**; provider delivery on top of it must not inherit or imply a stronger posture than recorded (assessment §6.3; `SUCCESSOR_INPUTS.md` §6).
- **Capability risk (advertisement model bounds):** CA-2's two recorded UNKNOWNs (`ProviderCapabilityEnvelope` population; admissibility wiring site) bound the capability-advertisement model's evidenced coverage — provider capability negotiation inherits those bounds until the ADR resolves them (assessment §6.6 item 2; reconciliation §11 risk 3).
- **Dependency risk (baseline drift):** any change to ADR-0095–0100 is an authority act in a dedicated ADR — drift between provider implementation and the ratified baseline is the recorded failure mode to watch (charter §13 pattern; reconciliation §11 risk 6).
- **Dependency risk (contract drift without a dependency-declaration format):** DE-2/DE-3 — no plugin dependency-declaration format exists; provider manifests built before the ADR decision may need recorded migration (assessment §6.6 item 5; reconciliation §11 risk 7 adjacent).
- **Governance risk:** ADR-RX-01 in force; XM8 discipline unchanged with census 78F and further pinned-file work accumulating drift until the programme-close re-freeze lands (reconciliation §11 risk 1); certified-surface authority events remain mandatory for provider-path/transport work; DP-7 claim boundary binding (real-wired validation; mock-only insufficient); P-S4–P-S8 lapsed pending re-adoption.
- **Posture risk (inherited reservations):** the AD-ECOS-C-CLOSE reservations and U-C5-1 Authority-Reserved blueprint status bound posture claims — provider posture statements inherit these bounds rather than resting on them.

## 14. Recommended DECOR Seed (advisory only — the opening DECOR remains a separate artefact)

- **Proposed DECOR anchor:** DECOR-ECOS.5 (ECOS-E Tranche Activation), following the recorded anchor sequence (DECOR-ECOS.1…4).
- **Proposed mandate summary (advisory):** provider expansion 1st tranche — implement the cognition & memory provider domain against the ECOS-D formalised contracts and the ratified baseline; take the substrate-consumption posture decision (CR-08/X.9) on evidence; register capability negotiation hooks for HITL-4 validation; record every contract-evolution delta for the ECOS-I re-pin; consume the routed P-6 versioning stubs.
- **Proposed routing themes (advisory):** P-6 disposition; substrate posture determination; certified-surface authority events for provider-path work; P-S4–P-S8 re-adoption; contract-delta ledger establishment; dependency-declaration format interface with the plugin-architecture ADR.

## Confidence Assessment

- **Tier 1 — explicit approved successor-charter inputs:** none exist. No approved ECOS-E charter is recorded; the tranche-map row and programme-map §3 row are recorded references, not approvals. (Weight: none available.)
- **Tier 2 — closure evidence:** `SUCCESSOR_INPUTS.md` (routed rows 0 UNKNOWN; standing constraints; inherited baselines; capability boundaries), the conducted + accepted capability assessment (`BATCH_ECOS-D_CAPABILITY_ASSESSMENT.md` §6), the ratified record (`ratification-record.md`), the closure acts (`closure-authority-record.md`), and the ECOS-C export approval to ECOS-E — recorded and authority-accepted. (Weight: HIGH for identity, dependency, and scope-shape items; MEDIUM for candidate-stream shape and the substrate-posture decision.)
- **Tier 3 — indirect documentary substitutes:** tranche-map topology row; programme-map §3 scope/closure-shape row; completion-model §2 O5/O9 loci; debt-register references; the recorded ECOS-D substrate evidence. (Weight: MEDIUM individually; consistent in direction.)

**Overall confidence: MEDIUM-HIGH** — the successor identity, dependency structure, recorded scope, and closure shape are recorded and multi-sourced; the candidate stream shape is evidence-derived but unapproved; the substrate's Demonstrated-not-Operational maturity is a recorded bound, not an obstacle; Tier-1 absence is recorded, not assumed away. Per existing Fugue confidence discipline this is a proceed-with-verification posture: the charter evaluation consumes the evidence and decides.

---

*Generated at ECOS-D closure, 2026-10-22, under the successor-charter-formation procedure v1.0. This charter approves nothing, opens nothing, and authorises nothing — ECOS-E remains NOT OPENED; opening requires its own recorded authority act via `fugue-tranche-open`.*