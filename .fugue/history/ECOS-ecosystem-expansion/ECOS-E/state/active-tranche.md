# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/session-log.md`

Status: ACTIVE
Tranche: ECOS-E
Megatranche/Branch: ECOS
Programme: ECOS-ecosystem-expansion
Formal name: Provider Expansion: Cognition & Memory
Opened: 2026-11-05
Authority grants:
  A1 pause lifts: "No standing pause lift is required. All standing pauses and
    constraints remain in force and are carried forward unlifted. ADR-RX-01
    remains IN FORCE. XM8 discipline remains IN FORCE. All protected-area
    controls remain IN FORCE."
  A2 opening authorisation: "Proceed with ECOS-E: Provider Expansion: Cognition
    & Memory. Authority determines that: ECOS-CORE is complete. ECOS-HELLO is
    complete. ADR-0101 .. ADR-0106 are accepted for operational use. Shared
    Understanding sufficient for tranche opening is now recorded. ECOS-E is
    authorised to begin discovery, implementation and validation of AI Provider
    and Memory Provider ecosystems upon the accepted platform baseline."
  A3 precondition decisions (6):
    A3-1 ECOS-D successor charter APPROVED WITH AMENDMENTS per amendment set
      E-A1 through E-A7.
    A3-2 "DP-7 is RE-AFFIRMED. Existing claim boundaries remain unchanged.
      Expansion outside DP-7 requires separate recorded authority."
    A3-3 "P-S4 through P-S8 are RE-ADOPTED for ECOS-E. All opening review
      obligations, evidence obligations and authority controls remain active."
    A3-4 "Delegated Provider Substrate posture is inherited as
      Implemented + Demonstrated and not Operational. Operational claims must
      be earned through tranche evidence. Stream D owns posture assessment and
      posture promotion evidence."
    A3-5 "P-6 is ADOPTED into Stream F. Stream F shall disposition: Adopt,
      Defer, Re-Scope, Reject — with recorded rationale."
    A3-6 "Dependency-declaration concerns (DE-2 / DE-3) are ADOPTED as Contract
      Evolution Ledger items. No declaration-format decision is authorised by
      this opening. Architecture-impacting decisions remain ADR matters."
DECOR anchor: DECOR-ECOS.6 (ECOS-E Tranche Activation)
Charter provenance: TIER-1 (`ECOS-D/SUCCESSOR_TRANCHE_CHARTER.md`, APPROVED WITH
  AMENDMENTS E-A1…E-A7; charter status at consumption: DRAFT / NOT APPROVED)
Predecessor: ECOS-CORE — CLOSED 2026-11-05 (disposition SUCCESSFUL);
  evidence: `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/closure-record.md`
  L6–8; closure authority AD-ECOS-CORE-CLOSE-01 (`closure-authority-record.md`)
Location (programme records): .fugue/history/ECOS-ecosystem-expansion/ECOS-E/
Results location: tests/results/ECOS/ECOS-E/

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| 1 | ECOS programme OPEN | MET | `programme-charter.md` §1 (opened 2026-10-15) |
| 2 | ECOS-CORE / ECOS-HELLO CLOSED | MET | `ECOS-CORE/closure-record.md` L6–8; `prior-tranche.md` |
| 3 | ADR-0101…0106 ACCEPTED FOR OPERATIONAL USE | MET | `prior-tranche.md` §Capability Summary (Compliance Register, AD-ECOS-CORE-CLOSE-01) |
| 4 | Shared Understanding Inputs RECORDED | MET | six records in `ECOS-E/` (ai-provider-model, memory-provider-model, provider-family-model, provider-origin-governance-model, core-provider-philosophy, shared-library-registry-object-topology) |
| 5 | Startup state refreshed | MET | `.fugue/state/ecos/startup-report.md` (2026-11-05, fugue-startup v1.3) |
| 6 | Charter evaluation by authority | MET | A3-1 — APPROVED WITH AMENDMENTS (E-A1…E-A7) |
| 7 | Opening authority verbatim | MET | A2 (recorded above) |
| 8 | DP-7 boundary decision | MET | A3-2 — RE-AFFIRMED unchanged |
| 9 | P-S4–P-S8 re-adoption | MET | A3-3 — RE-ADOPTED for ECOS-E |
| 10 | Substrate posture ownership | MET | A3-4 — inherited Demonstrated; Stream D owns posture assessment/promotion |
| 11 | P-6 routed-item disposition | MET | A3-5 — ADOPTED into Stream F |
| 12 | DE-2/DE-3 dependency-declaration interface | MET | A3-6 — ADOPTED as Contract Evolution Ledger items; no format decision authorised |

## Standing Pauses Carried Forward

- ADR-RX-01 ("no ADR-RX-01 implementation") — IN FORCE; any lift is its own
  recorded authority act (debt-register §C1; ECOS-CORE closure-record §Standing Pauses)
- Post-closure cluster execution/activation/unfencing authority ungranted
- XM8 freeze discipline — frozen digest `72586f2b…28c6`, census 78F;
  re-freeze is programme-close owned; no tranche-level refreeze
- Certified-surface authority requirement for provider-path/transport work
  (AD-ECOS-D-5-CS-01) — expected tranche activity (ruling E-R9)
- Deterministic-path byte-identity expectation for transport work
- DP-7 provider-validation claim boundary (remote Ollama `gemma4:12b`) —
  RE-AFFIRMED (A3-2)
- O-R10 consensus-before-arbitration
- HITL-3 five-fixture reference corpus as parse/IR regression sentinel
- Federated six-peer-root shape and frozen API surface
- Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`
  approval-gated) — no direct ratification writes authorised by this opening
- Reserved concerns bound posture claims: Blueprint (U-C5-1 Authority Reserved),
  NATOS, Identity Correlation, Identity Retirement, Trait Request → Identity
  Outcome (classified-not-formalised)

## Authority Context (FM-M3 — informational)

Recorded verbatim at opening by the authority (figurativelycthulhu):

1. **ECOS-E Is The First Real Consumer Tranche.** The first substantial consumer
   of the accepted ECOS platform — not the next architecture tranche. The burden
   of proof within ECOS-E is "Why can this not be achieved using the accepted
   platform?" rather than "How should the platform change?" Platform change is
   the exception; platform consumption the default.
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

## Transition Confidence

Score: 75 (MEDIUM — top of band)
Reason: Tier-1 charter consumed (+15); explicit predecessor closure evidence
(+15); verbatim authority grants complete A1/A2/A3 (+10); all entry
preconditions MET with evidence (+15); consistent lineage charter ↔ predecessor
rulings ↔ map (+10); startup state agrees with repository signals (+10) = 75.
Not rated HIGH (80+): the Tier-1 charter stood at DRAFT/NOT APPROVED at
consumption and its operative content (E-A1…E-A7, DECOR-ECOS.6) was established
by in-session authority acts rather than pre-existing documents; no
contradictions were detected, but the evidence base is single-session.

## Reconciliation

Reconciliation: 2026-11-06 — COMPLETE, confidence 45/45 HIGH
(report: `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/reconciliation-report.md`,
§15 Reconciliation Verdict; authority grants:
`ECOS-E-RECONCILIATION-AUTHORITY-DISPOSITIONS.md`; session log §79).
All 26 work units RECORDED; six DECOR exit expectations evidenced
(O9 reconciled by mapping; ECOS-HELLO continuity run 7 passed);
routing table complete with no UNKNOWN destinations. ECOS-E remains
ACTIVE pending ratification (authority act), capability assessment
(agent-owned deliverable) and closure consumption.