# ECOS-D — Plugin Formalisation & Architecture (1st Pass)

> Informational and non-authoritative (FM-M1). The authoritative records of this tranche remain the Session Log, DECOR, ADRs, Closure Records, and Ratification Records (`.fugue/history/ECOS-ecosystem-expansion/ECOS-D/session-log.md`, `DECOR.md`, `closure-record.md`, `closure-authority-record.md`, `ratification-record.md`); where this summary differs from an authoritative record, the record governs.

## What Was Intended

ECOS-D existed to close the capability gap between **classified** plugin-ecosystem knowledge and **formalised** plugin architecture: to formalise and validate the plugin architecture for the ECOS ecosystem against the ratified ECOS-C baseline (ADR-0095–0100 + DESIGN-01–05), and to determine on evidence whether foundational plugin-substrate implementation was required to validate the resulting architecture. It anchored programme outcomes O4 (one ratified plugin architecture, first pass) and O7 (entry debt consumed — the §A1 CLI Mode B wiring item). The tranche was architecture-led (D-R2): architecture primary, implementation subordinate, provider delivery outside the primary mission; ECOS-I holds the 2nd Pass. Commissioned frame: ECOS-D:1…:7 — four formalisation/census units, the §A1 execution unit, the XM8 S7 handling unit, and the re-scoped C-2 substrate/provenance-boundary unit.

## What Was Delivered

- **The ASSESSED plugin formalisation estate** — five recorded models covering the plugin surface: contract & registration surfaces (ECOS-D:1, gap register PG-1…PG-10); dependency-expression semantics (ECOS-D:2, DE-1…DE-5 — channels recorded distinctly, no collapse, no query language or resolver created); capability advertisement census & model (ECOS-D:3, CA-1…CA-6 — two production consumers, zero production producers, four `capabilities()` shapes, two disjoint catalogues); registry intake & fallback census (ECOS-D:4, FB-1…FB-5 — fallback-only population characterised real-wired); provenance-boundary architecture (ECOS-D:7, PB-1…PB-3 — injected values survive assembly/cluster/scena envelope exits, stripped at persona exits).
- **One new executable capability class — the delegated-provider substrate (ECOS-D:5, the §A1 execution):** `chorais/runtime/delegated_provider.py` (shared delegated-provider execution mechanism), `chorais/cli/provider_transport.py` (handler-layer CLI Mode B transport boundary), and operator-facing installed-CLI provider invocation through `run_cognition_delegation`; CR-08 parameterised via `require_governance_carriage` (host True-pinned; CLI False under explicit operator `--provider` authorisation); X.9 gate the single provider execution authority. Validated real-wired (10-test provider-path suite, zero provider-path mocks) with deterministic-path byte-identity verified (unset-`--provider` branch passes exactly the prior core kwargs) and full regression chain (118P/2S; unitsuite 9585P/1S/0F). **Accepted by authority; truth-scale ceiling Demonstrated — not Operational, not Production-Proven.**
- **First genuinely-installed-distribution execution** of the plugin discovery/registration surface (ECOS-D:1/:4, real-wired 4P; workspace installed population ZERO; ecosystem population UNKNOWN U-C1-2).
- **XM8 S7 stale-pin handling** (ECOS-D:6 — S7 1F/24P → 25P/0F; handling only, freeze discipline unchanged) and the **RECORDED XM8 +1 drift** (the authorised `persona_executor.py` P7 consequence of :5; census 78F; programme-close owned).
- **13 evidence pairs** under `tests/results/ECOS/ECOS-D/`; all seven units terminal COMPLETE; reconciliation COMPLETE (0 UNRECORDED / 0 UNDECLARED / 0 UNKNOWN destinations; confidence 100 HIGH).

## Key Decisions

- **D-R1…D-R6 (opening, 2026-10-21)** — mandate & charter consumption confirmed; architecture-led posture with foundational substrate implementation authorised (D-R2 + adopted clarification); §A1 **ADOPT** (D-R3); C-2 **RE-SCOPE** into substrate work (D-R4); P-S4–P-S8 **re-adopted** (D-R5); DP-7 **re-affirmed** (D-R6). ECOS-D **ACTIVATED** same day.
- **AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01** — execution authority consolidated; twelve authorised substrate implementation classes; advance authority for :5/:7 subject to gates.
- **AD-ECOS-D-5-CS-01** — the dedicated certified-surface authority event for ECOS-D:5 (gate SATISFIED; implementation authorised; real-wired + byte-identity validation mandatory). The executor's reading that the pack alone did not satisfy the gate was accepted by authority.
- **ECOS-D:5 acceptance + synthesis directive (2026-10-22)** — :5 accepted; reconciliation commissioned; P-4 recorded as an authority timing decision.
- **AD-ECOS-D-CLOSURE-REVIEW-01 (2026-10-22)** — open items dispositioned (U-C×4 → closure-review inputs; P-4 DEFERRED; XM8 +1 RECORDED; capability assessment authorised; ADR a required closure input, not auto-commissioned); closure sequence approved.
- **AD-ECOS-D-R1 (RATIFIED, 2026-10-22)** — all seven units **Accepted**; capability determination recorded (Delegated Provider Substrate Implemented + Demonstrated; no further promotion); U-C×4 → **ROUTE TO PLUGIN-ARCHITECTURE ADR**; P-4 → **DEFER**; XM8 +1 → **RECORDED**; finding — ECOS-D "fulfilled its commissioned purpose" and "transitioned the programme from architecture formation into architecture realisation."
- **AD-ECOS-D-CLOSE-REVIEW-01 (CLOSURE APPROVED, 2026-10-22)** — Strategic/Capability/Governance Success all SATISFIED; "fugue-tranche-closure — AUTHORISED. ECOS-D — READY FOR CLOSURE"; **ECOS-D CLOSED** (plain — no reservations).

## What Changed

- The plugin ecosystem now holds a **recorded formalisation posture** aligned against the ratified ECOS-C baseline: what a plugin is and may inject, how plugins register, how dependencies are expressed, how capabilities are advertised, how plugin-injected registries integrate, and where provenance is enforced — replacing reconstruction-from-code for downstream consumers.
- The programme gained its **first executable plugin-substrate behaviour**: a real-wired delegated-provider execution path with operator-facing installed-provider invocation, byte-identical deterministic path, and a single provider execution authority (X.9) — the transport/invocation infrastructure on which ECOS-E…H provider capabilities will ride.
- Programme posture: ECOS-D is the tranche that **transitioned the programme from architecture formation into architecture realisation** (AD-ECOS-D-R1, verbatim). O7 (entry debt consumed) achieved; O4 advanced with the ratified-ADR component explicitly remaining.
- Governance: XM8 census stands at 78F (77 Expected-Freeze-Event + RECORDED +1); P-S4–P-S8 expired with closure; ECOS-D records protected post-closure.

## Residual Work

- **Plugin-architecture ADR** — the designated successor vehicle for the PG/DE/CA/FB (+PB) gap registers, CA-2's two recorded UNKNOWNs, the :4 intake decision (a)/(b), and the U-C×4 items; **not commissioned** by any act — drafting + ratification remain the authority-owned protected-area process. Until it ratifies, the formalisation estate is ASSESSED, not ratified (consuming the models as ratified architecture would exceed the recorded posture).
- **P-4 — `strip_injected_values` unification** (assembly/cluster/scena envelope exits) — specified with a recorded regression bar; **DEFERRED** by authority (options: ECOS-I or successor ADR); the asymmetry remains live and bounded until it executes.
- **XM8 +1 drift** — RECORDED; handled at the **Programme-Close Freeze Event** (no local action).
- **§E1 debt-register disposition note** — programme-record governance (carried, not enacted).
- **Carried obligations unchanged** — P-5/P-8 → DX Programme; P-6 → ECOS-E; `inheritance_sanity.py` standing RETIRE CANDIDATE; `_diag_golden.py` programme discretion; §A5 suite-green concern (owners B1/B2).
- **Ecosystem-scope UNKNOWN (U-C1-2)** — installed plugin-category population outside this workspace unobserved.

## Ownership Transfers

- **Plugin-architecture ADR** → authority-owned protected-area process (`docs/adr/` approval-gated) — receives the gap registers, CA-2 bounds, intake decision, and U-C×4 recommendations.
- **P-6 versioning stubs** (`chorais/execution/versioning.py`) → **ECOS-E** (routed at ECOS-B, carried unchanged through ECOS-C/ECOS-D; adoption decision at the ECOS-E charter evaluation).
- **ECOS-E…I** → consume the plugin surface and substrate ECOS-D formalised/realised (provider delivery is their recorded mission — the substrate's Demonstrated ceiling and CR-08/X.9 semantics are their recorded entry posture).
- **ECOS-I (2nd Pass)** → receives the contract-evolution deltas and the P-4 unification option; re-pins the plugin surface.
- **Programme-close** → owns the XM8 re-freeze and `_diag_golden.py` discretion.

## Successor Inputs

`SUCCESSOR_INPUTS.md` (11 routed rows, 0 UNKNOWN destinations) and `SUCCESSOR_TRANCHE_CHARTER.md` — the draft **ECOS-E — Provider Expansion: Cognition & Memory** charter (**Status: DRAFT, Authority: NOT APPROVED**; identity from the recorded topology — deps ECOS-D, outcome loci O5/O9, recorded scope "LLM providers; memory stores (ephemeral, persistent, tabular, vector)"). Key inherited bounds for any successor: the substrate is Implemented + Demonstrated (never upgraded without recorded authority); external real-provider execution is DP-7-bounded (remote Ollama `gemma4:12b`) and unexercised; no plugin dependency-declaration format exists (DE-2/DE-3); certified-surface authority events remain mandatory for provider-path work; P-S4–P-S8 require fresh re-adoption; ADR-RX-01 in force; blueprint domain Authority Reserved. ECOS-E remains **NOT OPENED** — opening is a separate `fugue-tranche-open` authority event.

## Executive Summary

ECOS-D turned the architecture ECOS-C ratified into the recorded plugin substrate: five ASSESSED formalisation models covering contracts, registration, dependencies, capability advertisement, registry intake, and the provenance boundary — plus, where architectural validation demanded executable proof, one demonstrated capability class, the delegated-provider substrate (`delegated_provider.py` + `provider_transport.py` + operator-facing installed-provider invocation), validated real-wired with byte-identity on the deterministic path and accepted by authority. All seven commissioned units completed and were Accepted (AD-ECOS-D-R1); reconciliation and closure recorded zero unrecorded, undeclared, or unknown-destination items (AD-ECOS-D-CLOSE-REVIEW-01). The tranche closed plainly — CLOSED, no reservations — with every deferred item (P-4 unification, the plugin-architecture ADR, XM8 +1, §E1, P-6) carrying a recorded destination. What ECOS-D did not do is as recorded as what it did: it delivered no provider features, ratified no ADR (the estate stays ASSESSED until the plugin-architecture ADR, which no act has commissioned), and left the truth-scale ceiling at Demonstrated. Next: ECOS-E — Provider Expansion: Cognition & Memory is the recorded next tranche and remains NOT OPENED; the plugin-architecture ADR, the P-4 timing decision, and the XM8 programme-close re-freeze are authority-owned programme streams.