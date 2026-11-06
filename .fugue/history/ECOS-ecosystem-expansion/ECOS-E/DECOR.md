# DECOR — ECOS-E

> Authoritative tranche DECOR, promoted from working-state staging
> (`.fugue/state/ecos/tranche-decor.md`) at opening, 2026-11-05.

Status: ACTIVE
DECOR anchor: DECOR-ECOS.6 (ECOS-E Tranche Activation) — activated 2026-11-05 by
figurativelycthulhu (Authority / Tech Lead, Programme Authority)
Charter provenance: TIER-1 — `ECOS-D/SUCCESSOR_TRANCHE_CHARTER.md` APPROVED WITH
AMENDMENTS (E-A1…E-A7); ECOS-E Commission v2 adopted as the authoritative opening
refinement package (E-A1)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| E-R1 | Baseline non-redefinition | Accepted platform baseline (ADR-0093, ADR-0101…ADR-0106) shall not be redefined by ECOS-E. |
| E-R2 | DP-7 binding | DP-7 remains active and binding. Claim boundaries re-affirmed unchanged (A3-2); expansion outside DP-7 requires separate recorded authority. |
| E-R3 | Earned posture claims | Truth-scale posture claims are earned through evidence and are never inherited. Substrate enters at Implemented + Demonstrated, not Operational (A3-4). |
| E-R4 | Contract Evolution Delta Ledger | The Contract Evolution Delta Ledger is a mandatory tranche artefact and a required ECOS-I input (E-A4). |
| E-R5 | Negotiation findings + O9 hooks | Capability Negotiation findings and O9 hooks are mandatory (E-A5; Stream E). |
| E-R6 | EBA-P compliance | EBA-P (ADR-0093) compliance is preferred; deviations require recording and escalation. |
| E-R7 | Cognition boundary | Provider expansion shall not silently redefine Cognition Engine behaviour. |
| E-R8 | ECOS-I routing | Provider-family implementation findings shall be routed to ECOS-I where architectural escalation is required. |
| E-R9 | Certified-surface cadence | Certified-surface review events (AD-ECOS-D-5-CS-01 pattern) are expected tranche activity, not exceptional activity. |
| E-R10 | Shared Understanding binding | Shared Understanding records (six records in `ECOS-E/`) are binding tranche inputs and design baselines (E-A7). |

## Mandate and Scope

ECOS-E exists to create the first operational AI Provider Ecosystem and Memory
Provider Ecosystem on the accepted ECOS platform baseline (ADR-0093,
ADR-0101…ADR-0106). It is a discovery, implementation and validation tranche —
not an architecture tranche.

Six workstreams: Stream A (AI Provider Discovery & Delivery), Stream B (Memory
Provider Discovery & Delivery), Stream C (Engine Specialisation), Stream D
(Substrate Consumption & Provider Lifecycle), Stream E (Capability Negotiation),
Stream F (Versioning & Evolution Assessment).

## Programme Alignment

Supported Programme Outcomes

- **O5** — provider implementations, cognition & memory group (primary locus,
  `programme-map.md` §3; `programme-completion-model.md` §2)
- **O9** — capability negotiation hooks registered for HITL-4 validation
  (primary locus; mandatory closure criterion per E-A5)
- **O6** — contributory: contract-evolution deltas recorded for the ECOS-I
  re-pin (the delta ledger is the O6 vehicle)

Programme Acceptance Criteria Supported

- Recorded ECOS-E closure shape (`programme-map.md` §3): domain implemented
  against the contracts; contract-evolution deltas ratified; integration tests
  green; capability negotiation hooks registered for HITL-4 validation.

Inherited Programme Obligations

- P-6 versioning stubs (`chorais/execution/versioning.py`) — ADOPTED into
  Stream F (A3-5; ECOS-B routing carried unchanged through ECOS-C and ECOS-D)
- DE-2/DE-3 dependency-declaration concerns — ADOPTED as Contract Evolution
  Ledger items; no format decision authorised (A3-6)
- Routed successor inputs (`ECOS-CORE/SUCCESSOR_INPUTS.md`) — see Routed DECOR Items
- Contract Evolution Delta Ledger — mandatory (E-A4)

Relevant Programme Constraints

- See Inherited Constraints and Standing Pauses below.

### Non-Goals

- Platform Architecture / Provider Governance Architecture / Trust Architecture /
  Identity Architecture redefinition
- The Plugin Architecture ADR (protected-area authority track)
- Blueprint Domain resolution (U-C5-1 Authority Reserved)
- P-4 Provenance Exit Unification (ECOS-I or successor ADR)
- Identity Correlation; Identity Retirement; NATOS concerns
- Governance redefinition; Trust Architecture redefinition
- XM8 Re-Freeze (programme-close owned)
- Replacing Cognition Engine behaviour; redefining Persona Cognition; replacing
  Materialisation; re-architecting Cognition (without explicit authority)
- Cognition-engine redesign/refactoring/migration; distributed substrate/mesh;
  HITL-4 multi-node validation execution (O9 prepares hooks; HITL-4 is out of scope)
- Hidden compatibility architecture (assimilation, not adaptation)
- `chord/lowering/inheritance_sanity.py` retirement; P-5/P-8 (DX Programme)
- Declaration-format decisions for plugin dependencies (ADR matters)

Findings may be recorded; decisions remain reserved.

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `ECOS-CORE/SUCCESSOR_INPUTS.md` S-5 (CORE-D6 G-2/G-3/G-4) | Evidence-producer, §11A carrier convenience constructor, match-input adapter gaps | ECOS-E discovery | **Adopted** — Stream A/D discovery work |
| `ECOS-CORE/SUCCESSOR_INPUTS.md` S-6 (CORE-D6 G-5) | hub.py docstring-only linkage | Low-priority architecture review | **Deferred** — review only if ECOS-E contradicts |
| `ECOS-CORE/SUCCESSOR_INPUTS.md` S-7 (GAP-01/02/06/07/08) | DX gaps | DX workstream | **Deferred** — not ECOS-E work |
| `ECOS-CORE/SUCCESSOR_INPUTS.md` S-8 (GAP-03/04/05) | Scena↔plugin linkage validation; candidate-production orchestration; trust-evidence composition helper | ECOS-E / Platform follow-up | **Adopted** — Stream E natural resolution point |
| `ECOS-CORE/SUCCESSOR_INPUTS.md` S-9 (CORE-D6 referral) | Lexical verb guard strengthening | Authority referral | **Deferred** — recorded referral; no gate impact |
| `ECOS-CORE/SUCCESSOR_INPUTS.md` S-10 | ECOS-E topology position | ECOS tranche topology | **Adopted** — this opening |
| ECOS-B reconciliation §8 row 4, carried via ECOS-C/ECOS-D | P-6 versioning stubs (`chorais/execution/versioning.py`) | ECOS-E | **Adopted** — Stream F (A3-5) |
| `ECOS-D/SUCCESSOR_TRANCHE_CHARTER.md` §6 item 6 | DE-2/DE-3 dependency-declaration question | First-consumer input | **Adopted** — Contract Evolution Ledger items (A3-6) |
| `ECOS-D/SUCCESSOR_TRANCHE_CHARTER.md` §12 rows 2–4 | Substrate posture (A-1/A-2, CR-08/X.9); negotiation hooks (O9); contract-delta ledger | Streams D / E / ledger | **Adopted** — per amendments E-A4/E-A5 |

## Inherited Constraints and Standing Pauses

All carried forward unlifted (A1: "No standing pause lift is required."):

- ADR-RX-01 ("no ADR-RX-01 implementation") — IN FORCE
- Post-closure cluster execution/activation/unfencing authority ungranted
- XM8 freeze discipline (frozen digest `72586f2b…28c6`, census 78F;
  programme-close owned; no tranche-level refreeze)
- Certified-surface authority requirement for provider-path/transport work
  (AD-ECOS-D-5-CS-01) — expected tranche activity (E-R9)
- Deterministic-path byte-identity expectation for transport work
- DP-7 claim boundary — RE-AFFIRMED unchanged (A3-2; E-R2)
- O-R10 consensus-before-arbitration
- HITL-3 five-fixture reference corpus as parse/IR regression sentinel
- Federated six-peer-root shape and frozen API surface
- Protected-area approval gates — no direct ratification writes authorised
- Reserved concerns bound posture claims: Blueprint (U-C5-1), NATOS, Identity
  Correlation, Identity Retirement, Trait Request → Identity Outcome

P-S4–P-S8 RE-ADOPTED for ECOS-E as standing tranche rules (A3-3).

## Exit Expectations

ECOS-E shall not close until all conditions are satisfied:

**AI** — AI Provider Model validated; AI Provider Engine implemented; at least
one standard-library AI Provider operational (truth-scale claim earned per
E-R3); provider discovery, admission, selection and invocation validated.

**Memory** — Memory Provider Model validated; Memory Provider Engine
implemented; at least one standard-library Memory Provider operational; provider
discovery, admission, selection and execution validated.

**Negotiation** — capability negotiation findings recorded; O9 hooks produced;
HITL-4 inputs recorded (E-R5).

**Governance** — identity, provenance, admission, resolution preserved;
governance findings recorded.

**Continuity** — ECOS-HELLO PASS; ADR-0101…0106 intact; no unapproved
architecture replacement.

**Contract Evolution** — Contract Evolution Delta Ledger complete (E-R4);
ECOS-I escalations identified; routed items dispositioned (never silently
carried).

Closure questions: can Chorais discover, admit, select, govern, and execute real
AI Providers and real Memory Providers through the accepted ECOS platform; and
have all findings, contract pressures, capability pressures and governance
observations been recorded sufficiently to inform ECOS-F, ECOS-G, ECOS-H and
ECOS-I?

## Authority Context (FM-M3 — informational, non-authoritative)

Recorded verbatim at opening by the authority (figurativelycthulhu); creates no
scope, no work units, alters no authority or charter obligations unless later
converted through normal governance processes:

1. **ECOS-E Is The First Real Consumer Tranche.** The first substantial consumer
   of the accepted ECOS platform — not the next architecture tranche. Burden of
   proof: "Why can this not be achieved using the accepted platform?" — not "How
   should the platform change?" Platform change is the exception; consumption
   the default.
2. **Provider Implementations Are Evidence Sources.** Ollama, llama.cpp, vLLM,
   OpenAI-Compatible endpoints, Exo, Unsloth are evidence sources for
   understanding provider behaviour — not a catalogue-building objective. The
   objective is understanding what providers are, expose, and require:
   capabilities, traits, metadata, resources, selection requirements useful
   beyond any individual implementation.
3. **The Provider Is More Important Than The Engine.** Likely trap: design
   engine first. Authority intent: provider object models drive engine
   specialisation, not the reverse. Engines remain largely aligned with
   ADR-0093 / EBA-P; provider families reveal where specialisation is actually
   required.
4. **Capability And Trait Discovery Remain Primary.** No large speculative
   taxonomies up front. Preferred order: Observation → Classification →
   Validation → Standardisation, not Speculation → Standardisation →
   Implementation. Capabilities and traits emerge from real providers, real
   consumers, real execution where practical.
5. **Core Providers Are Architecturally Ordinary.** Core providers are not a
   second provider architecture. Standard-library providers participate in
   identity, manifest, capabilities, traits, admission, resolution, provenance
   using the same fundamental model as any other provider. The distinction is
   primarily origin, distribution, governance posture, trust expectations — not
   architectural structure.
6. **Memory Is A Behaviour, Not A Storage Technology.** Begin from memory
   behaviour, not storage-product selection. Redis, SQLite, S3, Azure Blob,
   Filesystem Storage are implementation candidates, not definitions of memory.
   Avoid coupling memory to database/filesystem/object store/cache too early;
   understand behaviour, scope, persistence, visibility, replay first.
7. **ECOS-I Exists Intentionally.** ECOS-E records architectural pressure,
   gaps, questions and evidence without being obligated to resolve them. Where
   an issue appears architectural: capture it, validate it, route it.
8. **Success Is Not Provider Count.** Success is whether the accepted platform
   can host real AI Providers and real Memory Providers — discovered, admitted,
   selected, governed, executed. A smaller number of deeply understood
   providers is preferred over a larger number of superficially integrated
   providers.
9. **Long-Term Programme Direction.** Progression remains ECOS-E (Cognition &
   Memory) → ECOS-F (Knowledge & Content) → ECOS-G (Data & Flow) → ECOS-H
   (Identity & Trust) → ECOS-I (Architecture Pass 2). ECOS-E produces findings
   useful to successor tranches, not optimised solely for local objectives.

Recorded interpretation: **Provider Expansion First. Architectural Change Last.
Evidence Before Escalation. Consumption Before Modification.**