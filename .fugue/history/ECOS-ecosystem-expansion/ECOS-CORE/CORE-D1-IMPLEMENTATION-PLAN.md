# CORE-D1 — Plugin Foundation Implementation Plan

Tranche: ECOS-CORE · Deliverable: CORE-D1 (Foundation Design Consolidation)
Status: COMPLETE (this record) · Date: 2026-11-04
Inputs: the ratified ADR corpus (ADR-0101…ADR-0106, as written — CORE-R1) and `CORE-D1-ADR-IMPLEMENTATION-DIGEST.md` (this directory). Section locators below refer to the ADRs unless prefixed "Digest".
Rulings in force: CORE-R1…CORE-R7 (DECOR.md). This plan designs implementation details only; it redesigns no ratified architecture.

---

## 1. Foundation Design Consolidation — the decided shape

The foundation is implemented as **six strata in strict dependency order**, each stratum implemented by dedicated modules, with the existing substrate consumed rather than redefined:

```
Stratum 0  Estate inventory & dispositions          (consolidated guardrail artefact)
Stratum 1  Plugin substrate  — ADR-0101             identity, manifest, admission
Stratum 2  Capability & Resource — ADR-0102 + ADR-0103
                                              concepts, declarations, hydration,
                                              matching, trait/resource filtering,
                                              observation model
Stratum 3  Resolution pipeline — ADR-0104            candidate sets, selection,
                                              resolution, admission, outcomes
Stratum 4  Trust & provenance — ADR-0105             evaluation surfaces, findings,
                                              governance consequence, participation
Stratum 5  Query & collection — ADR-0106             query surfaces, collections,
                                              traversal (All/AllInOrder), aggregation
Stratum 6  Validation framework (CORE-D6) spans all strata; governance
           integration surfaces (CORE-D5) land with Strata 3–4 per ADR direction
```

Dependency basis (Digest §Cross-cutting 1; ADR headers):

- ADR-0101 is the substrate: ADR-0102 §7.3 records the manifest capability-declaration surface as an estate gap that depends on the ADR-0101 manifest existing; ADR-0105 §6B states Plugin Distribution/Version provenance chain links "cannot exist until ADR-0101 implementation work lands."
- ADR-0104 consumes ADR-0102 matching/trait-filtering and ADR-0103 resource-filtering outputs (§6.1, §15A); ADR-0105 participates into ADR-0104's resolution/admission surfaces (§11, §11A); ADR-0106 expresses over ADR-0104 candidate sets and ADR-0105 findings (§11, §12).
- ADR-0106 at ratification is **expression-only**: no grammar, no operators, no syntax (§6A, §7.4, §20). Its implementable content is the query-surface/collection/traversal/aggregation semantic layer plus the A/B/C classification discipline (§6A) — classified **Runtime Only (Class A)** throughout this tranche. No Chord syntax is adopted; any such adoption is a separate authority disposition (§6A).

Placement decisions (consolidating ADR constraints):

- **Admission machinery sits outside RegistryHub** (ADR-0101 §12.3; ADR-0097 role model). RegistryHub continues to operate on Registry Objects (ADR-0101 §5.5); no new RegistryHub categories are introduced by this tranche (ADR-0102 OQ-1/OQ-2 and ADR-0103 OQ-1 all deferred — PD-1 acknowledged, not adopted).
- **The pipeline stages (Selection/Resolution/Admission) are not hub-owned** (ADR-0104 §15A); the hub provides artefacts and evaluation surfaces.
- **Two distinct trust/governance participation surfaces** — resolution-time and admission-time — never collapsed (ADR-0104 §10.4/§21; ADR-0105 §11A).
- **Foundation-not-policy:** trust scoring schemes, governance taxonomy, admission policy representation, scheduling model, selection-layer precedence, ordering policies, and grammar/operators are either pluggable slots or deferred open questions — never hardcoded policy inside the foundation (ADR-0105 §4B; ADR-0104 §8.5/§15.2; ADR-0106 §8.4).
- **Determinism composition:** from Selection onward everything is in the ADR-0096 determinism chain (ADR-0104 §8.4); matching/filtering/candidate-production are explicitly pre-deterministic; all recorded inputs are frozen at consumption; no alternate replay logic anywhere (ADR-0104 §13; ADR-0105 §18B; ADR-0106 §19D).

## 2. Stratum 0 — Consolidated Estate-Surface Inventory (guardrail artefact)

Five ADRs carry inventory-before-extension guardrails (ADR-0102 §13.3; ADR-0103 §12.5; ADR-0104 §21; ADR-0105 §18C; ADR-0106 §19C). One consolidated inventory with per-surface dispositions satisfies all five. The surfaces below are **as named by the ADRs** (estate facts recorded at ratification); each disposition below is proposed by this plan and confirmed during implementation of the owning stratum, with the verified inventory recorded as `CORE-D2`/`CORE-D4` evidence.

| # | Surface (source) | Disposition | Owner stratum |
|---|---|---|---|
| 1 | Provider-capability admissibility envelope path (ADR-0102 §13.3; test fixtures only today) | **Consume** as the first capability-admissibility consumer of the new capability model | 2 |
| 2 | Evaluator required/provided capability compatibility contract (ADR-0102 §13.3) | **Consume** — extend to capability-declaration semantics without redefinition | 2 |
| 3 | Governance principal & authority capability-class checks (ADR-0102 §13.3) | **Consume** — map onto capability vocabulary; no parallel governance path | 2/4 |
| 4 | Persona routing capability gates (ADR-0102 §13.3) | **Consume** | 2 |
| 5 | Tool & provider invocation capability gates (ADR-0102 §13.3) | **Consume** | 2 |
| 6 | ADR-0068 Provider Capability Catalogue (ADR-0102 §13.3) | **Supersede** — its catalogue role is absorbed by the capability model; recorded disposition required before any new register | 2 |
| 7 | `chorais/execution/evaluators/compatibility.py` X7CP25/X7CP26 (ADR-0103 §12.5) | **Consume** — attributes feeding these gates become either attributed observed Resources (NR-2/NR-3) or explicitly typed non-Resource compatibility inputs | 2 |
| 8 | Registry-object sync engine `verify_signatures=False` posture (ADR-0103 §11.6; ADR-0105 §10.1) | **Govern** — recorded boundary hazard; observation federation transport must not inherit it without explicit ADR-0105 governance; integrity gate hook added | 4 |
| 9 | Selection precedence implementation (ADR-0104 §21) | **Consume/migrate** — becomes the ADR-0104 selection stage; precedence open question OQ-7 handled per §4 below | 3 |
| 10 | Evaluator package & pipeline stop behaviour (ADR-0104 §21) | **Consume** | 3 |
| 11 | Hub evaluator gating during resolution (ADR-0104 §21) | **Consume** — hub provides evaluation surfaces; stages remain non-hub-owned | 3 |
| 12 | Compatibility gate shadow mode (ADR-0104 §21) | **Consume** (ADR-0006 compatibility untouched) | 3 |
| 13 | Distributed scheduler modules (ADR-0104 §21) | **Consume** — scheduling ownership received and held post-Admission (§15.4); no scheduler semantics implemented | 3 |
| 14 | Replay verify-equality validation (ADR-0104 §21) | **Consume** — extended with ADR-0101 §8.2 identity facts and frozen candidate ordering | 3 |
| 15 | Raise-based failure recording (ADR-0104 §21) | **Migrate** — raise-based failure recording becomes explicit first-class Outcome production (loud failure, §11.3) | 3 |
| 16 | `runtime_hub_fallback` fallback synthesis (ADR-0104 §11.5 FB-3) | **Remove/supersede** — loud failure replaces silent synthesis; fabricated identities remain explicitly marked during any migration window (ADR-0101 §13.4) | 3 |
| 17 | RegistrySignature, trust_rank, TrustScale, SecurityLevel (ADR-0105 §18C) | **Consume unchanged** — vocabulary and behaviour not redefined | 4 |
| 18 | Provenance chain machinery (ADR-0005/0010/0011/0012/0013; ADR-0105 §18C) | **Consume unchanged** — invariants binding; no new serialization format (ADR-0105 OQ-3) | 4 |
| 19 | Governance-fatal machinery (ADR-0105 §18C) | **Consume** — rewired to the §9A chain (Integrity State → Governance Decision → Operational Consequence); no automatic execution failure on integrity findings (RA-9) | 4 |
| 20 | Attestation surfaces (ADR-0105 §18C) | **Consume unchanged** | 4 |
| 21 | Registry query CLI surfaces — `cli/main.py`, `cli/registry_loader.py` `RegistryLoader.query()` (ADR-0106 §19C) | **Consume unchanged** — future language model is ADR-0106's; current behaviour untouched | 5 |
| 22 | Distributed registry listing — `distributed/endpoints/registry.py` (ADR-0106 §19C) | **Consume unchanged** | 5 |
| 23 | Registry inspection surfaces — `cli/registry_inspector.py` (ADR-0106 §19C) | **Consume unchanged** | 5 |
| 24 | Identity-keyed runtime surfaces — `execution/runtime_registry.py`, `execution/hub.py` (ADR-0106 §19C) | **Consume unchanged** — RegistryHub enumeration retained | 5 |
| 25 | Query-vs-mutate RBAC — `distributed/endpoints/rbac.py` (ADR-0106 §19C) | **Consume unchanged** — query surfaces respect viewer-query/operator-mutate distinction | 5 |
| 26 | Declared `resources` grammar block, Chord/Scena (ADR-0103 §8.4) | **Consume unchanged** — remains decorative at runtime this tranche; grammar ownership ADR-0106; declared-vs-observed distinction preserved | 2 |

No parallel mechanisms are created anywhere (all five guardrails).

## 3. Implementation dependencies (ordering within and across strata)

Hard ordering constraints:

1. **Stratum 1 (ADR-0101) precedes Stratum 2's capability-declaration surface** (ADR-0102 §7.3 estate gap) and **Stratum 4's Plugin Distribution/Version provenance chain links** (ADR-0105 §6B).
2. **Matching (ADR-0102 §11) and filtering (ADR-0102 §11.4; ADR-0103 §12) precede Candidate Sets** (ADR-0104 §6.1): candidate production ownership stays external; candidate-set ownership is ADR-0104's (§7.2).
3. **Resolution/Admission surfaces precede trust participation** (ADR-0105 §11: participation attaches to ADR-0104's surfaces).
4. **Trust/integrity evaluation outputs precede query surfaces over them** (ADR-0106 §12).
5. Within Stratum 1: identity types and Manifest carrier precede the admission pipeline; the admission pipeline precedes provenance/origin fields on Registry Objects (ADR-0101 §9).
6. **ADR-0105 §6B chain links** (Plugin Distribution, Plugin Version) are implemented in Stratum 4 only after Stratum 1 lands; the remaining §6B links (User/Account/Role, Assembly, Scena, Registry Object, Namespace) consume existing ADR-0010…0013 provenance machinery unchanged.

Consumed-not-redefined substrate (must compose, never fork): ADR-0095 domains; ADR-0096 determinism chain (Selection → Freeze → Audit → Replay → Recovery), deterministic-winner-with-recorded-tie-break; ADR-0097 RegistryHub role model; ADR-0098 participation/evaluator layering; ADR-0099 vocabulary (new vocabulary entries: plugin identity — ADR-0101 §6.1; Capability/Trait — ADR-0102 §14A; Resource — ADR-0103 §13A; Candidate/Candidate Set/Admission/Outcome — ADR-0104 §15A; Collection/Traversal/Aggregation/Operator/Grammar/Query Surface — ADR-0106 §14.4); ADR-0100 identity architecture (no generic identity-resolution, A5); ADR-0006 compatibility (untouched everywhere).

Existing substrate that carries into the foundation (consumed, posture never upgraded): `runtime/delegated_provider.py`, `cli/provider_transport.py` (Implemented + Demonstrated, NOT Operational); RegistryHub per ADR-0097; the HITL-3 five-fixture reference corpus as regression sentinel.

## 4. Open implementation questions

Per-ADR open questions remain deferred as recorded by the ADRs; this plan takes **no ADR-level decision**. The questions that gate implementation work, and their handling:

| Q | Source | Gates | Handling in ECOS-CORE |
|---|---|---|---|
| OQ-7 (ADR-0104 §23) | Selection policy-layer precedence (Scena Intent / Governance Constraints / Node Defaults / Runtime Fallback) — "Precedence must be resolved and frozen before registry-candidate progression is deterministic" (§11.4 via Digest) | Stratum 3 deterministic selection | **RESOLVED FOR IMPLEMENTATION** by authority (AD-ECOS-CORE-OQ7-01, Decision B, 2026-11-04). Adopted policy: Governance → Intent → Node Defaults → Fallback. Governance defines the Admissible Candidate Set (filters/constrains/eliminates, does not select); Intent selects within it; Node Defaults activate only when Intent is absent/silent/indeterminate and never override explicit Intent; Fallback is recovery-only, may relax preferred constraints but **SHALL NOT** breach governance; mandatory-vs-preferred constraint distinction required; terminal outcomes include NO VALID CANDIDATE / EXECUTION STOPPED / SCENA FROZEN when no governance-compliant candidate exists. Requires a Resolution Policy Contract artefact in Stratum 3 plus dark tests DT-0104-01…03. Freeze point: ADR-0104 VALIDATED must demonstrate conformance to this policy |
| OQ-6 (ADR-0104 §23) | Tie representation | Stratum 3 | Compose with ADR-0096: deterministic winner with recorded tie-break; ties recorded with the frozen selection (consistent with §23 note). No new tie policy |
| OQ-2 (ADR-0104 §23) | Outcome taxonomy | Stratum 3 | Implement the four illustrative classes (No Candidate, Prerequisites Unsatisfied, Resolution Failure, Not Admitted) + Candidate Set Exhaustion as the explicit outcome enum; taxonomy governance stays open — enum is extensible |
| OQ-1/OQ-2 (ADR-0102 §22), OQ-1 (ADR-0103 §19), OQ-1 (ADR-0104 §23) | Dedicated registry categories | All strata | **Not adopted** — no new RegistryHub categories this tranche; capabilities/traits/resources attach to Registry Objects via metadata/hydration |
| OQ-7 (ADR-0102 §22) | Capability dependency declaration location | Stratum 2 | Supporting the Shared-Understanding leaning without adopting it: dependency declarations accepted at **both** carriers, recorded distinctly; matching consumes either. No ADR-level choice made |
| OQ-8 (ADR-0102 §22) | Capability versions | Stratum 2 | No capability version model created (ADR-0102 §14); capability identity version-free |
| OQ-3/OQ-4 (ADR-0105 §21) | Provenance representation; integrity event format | Stratum 4 | Consume ADR-0012 serialization unchanged; integrity events as internal records with the illustrative field set; no canonical format claimed |
| OQ-1…OQ-7 (ADR-0106 §22) | Grammar, operators, traversal representation, aggregation, projection, distribution, optimisation | Stratum 5 | Deferred by the ADR — implement semantic layer only; Class A (Runtime Only) classification per §6A; no syntax |
| ADR-0105 §21A forward concerns; DQ-1…DQ-7 | Trust policy, admission policy, federated trust sync, etc. | Stratum 4 | Recorded, not implemented — foundation-not-policy (CORE-R6 consistent) |

**Authority-decision queue (from this plan):** OQ-7 precedence was the single item requiring an explicit authority decision before ADR-0104 can reach VALIDATED. **Cleared** — resolved for implementation by AD-ECOS-CORE-OQ7-01 (Decision B) on 2026-11-04; the adopted policy model is binding on Stratum 3 and recorded above. No other open question blocks validation; the ADRs explicitly permit implementation without them.

## 5. Host assumptions

- Single-process Python runtime (the existing `chorais/` package); deterministic behaviour required on the local host; distributed surfaces (federated registries, distributed scheduler modules) are consumed as-is — no new distributed transport is built this tranche (observation-federation exchange is a Stratum 2/4 surface with the transport-integrity gate, but cross-host federation execution is not exercised beyond existing estate machinery).
- The delegated-provider substrate exists and is used as-is (Implemented + Demonstrated posture inherited; provider execution remains governed by the X.9 gate; DP-7 boundary unchanged).
- Test execution on the workspace's installed plugin population — the ECOS-D census recorded workspace installed population ZERO; validation therefore uses test-installed fixtures and the real-wired 4P execution pattern from ECOS-D:1/:4 (genuinely installed distribution), with ecosystem-scope population remaining UNKNOWN (U-C1-2 carry) — never claimed otherwise.
- No network-dependent tests in the mandatory suites; DP-7-bounded remote Ollama remains out of scope for foundation validation.

## 6. Platform constraints (binding on all implementation work)

1. **Standing pauses** (CORE-R7): ADR-RX-01; certified-surface authority requirement for provider-path/transport work (any work touching provider-path/transport surfaces requires its own certified-surface authority event, ECOS-D:5 precedent); deterministic-path byte-identity expectation; XM8 discipline — census 78F, frozen digest `72586f2b…328c6`, no tranche-level refreeze, breaks stay loud; O-R10; protected-area rules (`docs/adr/` untouched — this tranche implements from the ADRs; `archive/` protected; ECOS-D records protected).
2. **Determinism & replay:** no alternate replay logic; recorded inputs frozen at consumption; ADR-0096 replay identity authoritative (all ADRs).
3. **Anti-collapse invariants:** Capability/Trait/Resource distinct (ADR-0102 §6; ADR-0103 §4A NR-1); resolution-time vs admission-time participation surfaces distinct (ADR-0104 §10.4/§21; ADR-0105 §11A); Observed/Unknown/Unavailable distinct (ADR-0103 §7.3); declared-vs-observed distinct (ADR-0103 §8.4); Collection ≠ Candidate Set (ADR-0106 §7.3); traversal ≠ selection; query ≠ resolution.
4. **Identity:** no generic identity-resolution mechanism (ADR-0100 A5); version-is-identity (ADR-0101 §6.3); fabricated identities always explicitly distinguishable (ADR-0101 §13.4).
5. **Loud failure:** explicit first-class outcomes; no silent fallback synthesis (ADR-0104 §11.3, §11.5).
6. **Immutability:** historical provenance immutable; trust/integrity/governance never rewrite history (ADR-0105 §6A, NR-10); frozen candidate ordering never mutated mid-stage (ADR-0104 §7.4).
7. **No authority transfer:** no skill/module accepts, rejects, promotes or disposes architectural decisions; authority remains external (tranche-inherited rule, consistent with ADR-SKILLS suite boundaries where they overlap operationally).
8. **Truth-scale discipline:** per-ADR status progression is evidence-gated (CORE-R2); capability claims never exceed Demonstrated/Validated evidence; ecosystem-scope population claims remain prohibited (U-C1-2).

## 7. Work-unit breakdown (FM-M2 canonical IDs)

| ID | Unit | Stratum | Core output |
|---|---|---|---|
| ECOS-CORE:1:estate-inventory | Consolidated estate-surface inventory + per-surface dispositions (recorded) | 0 | `CORE-D2`-stage evidence record confirming §2 table against live code |
| ECOS-CORE:2:plugin-substrate | Plugin Identity types; Manifest carrier + admissibility (namespace mandatory); atomic registration pipeline (outside hub); Registry Object origin fields; version inheritance; shorthand resolution | 1 | ADR-0101 implementation |
| ECOS-CORE:3:capability-model | Capability/Trait types; controlled vocabulary mechanism; manifest capability-declaration surface; hydration (NR-7); dependency declarations; matching engine; trait filtering | 2 | ADR-0102 implementation |
| ECOS-CORE:4:resource-model | Resource/Observation record model; Observed/Unknown/Unavailable states; measurement vs availability surfaces; freshness; local-JIT vs federated-latest evaluation paths; resource filtering; transport-integrity gate hook | 2 | ADR-0103 implementation |
| ECOS-CORE:5:resolution-pipeline | Candidate Set lifecycle (Unrealised/Realised Empty/Realised) + realised-snapshot persistence; frozen ordering at Selection; selection stage + policy-layer participation model; resolution stage; admission stage (five concerns, short-circuit); explicit Outcome model + loud failure; FB-3 remediation; replay-evidence extension | 3 | ADR-0104 implementation (incl. OQ-7 authority queue) |
| ECOS-CORE:6:trust-provenance | Provenance evaluation (§6B chain, unknown-representable, Plugin-of-Origin); immutability enforcement; trust evaluation surface (five evidence classes); integrity evaluation + event records; governance consequence surface (§9A chain); two participation surfaces; trust-revocation/replay posture | 4 | ADR-0105 implementation |
| ECOS-CORE:7:query-collection | Query surface entry points; collection model (membership/projection semantics); All()/AllInOrder() traversal + ordering-policy slot; aggregation semantics; operator semantics (stable, minimal); A/B/C classification discipline; vocabulary registration | 5 | ADR-0106 implementation (expression-only) |
| ECOS-CORE:8:governance-integration | Governance hooks; audit surfaces; traceability records; resolution logging; capability provenance (CORE-D5) — per ADR direction, wiring Strata 3–4 surfaces to audit/logging; **no governance redesign** | 3–4 | CORE-D5 |
| ECOS-CORE:9:validation-framework | Unit/integration/golden/dark test frameworks + automated execution harness under `tests/results/ECOS/ECOS-CORE/` | 6 | CORE-D6 |
| ECOS-CORE:10:operational-validation | Execute all suites; ADR Compliance Register; ADR Validation Matrix; per-ADR acceptance records; platform readiness assessment | 6 | CORE-D7 |

## 8. Validation mapping (per CORE-R2…CORE-R5)

Per ADR, all four categories Required (CORE-R3). Acceptance criteria per ADR will be authored (Addendum C/CORE-R5) from the digest §5 testable-behaviour lists before the owning unit's implementation begins — "what success looks like, how measured, how demonstrated." Summary mapping:

| ADR | Unit | Integration | Golden | Dark | Key acceptance source |
|---|---|---|---|---|---|
| ADR-0101 | identity/manifest/admission types | atomic admission + registry coherence; hub placement | identity format/inheritance/freeze/replay golden | partial-admission rollback; namespace-less manifest rejection; provenance-loss rejection | Digest §ADR-0101.5 (14 behaviours) |
| ADR-0102 | capability/trait types, vocabulary, hydration | declaration chain Plugin→Manifest→Registry Object; matching→candidate production | multi-implementation satisfaction; trait filtering | NR-1 implementation-reference rejection; matching-boundary leakage; implicit-capability creation | Digest §ADR-0102.5 (14 behaviours) |
| ADR-0103 | observation model, freshness, surfaces | filtering→reduced candidates; federation exchange | topology freshness labels (JIT vs latest-advertised) | assumed-state rejection; state collapse; integrity-weakening transport posture | Digest §ADR-0103.5 (15 behaviours) |
| ADR-0104 | candidate sets, selection, resolution, admission, outcomes | full stage model; replay from recorded inputs | determinism (equivalent inputs → equivalent outcomes); frozen ordering; exhaustion | runtime_hub_fallback absence; mid-stage refresh rejection; admission short-circuit; replay divergence | Digest §ADR-0104.5 |
| ADR-0105 | evaluation surfaces, findings, events | participation into pipeline (both surfaces); §9A chain | provenance chain answers; revocation leaves history byte-identical; determinism composition | integrity-failure auto-execution-failure prohibition (RA-9); evidence fabrication; history rewrite attempts | Digest §ADR-0105.5 |
| ADR-0106 | query surfaces, collections, traversal | query over candidate sets + findings; vocabulary registration | ordered-traversal determinism; aggregation membership invariance | object-creation-through-query prohibition; ownership redefinition; unclassified language capability | Digest §ADR-0106.5 |

Dark tests additionally enforce every anti-collapse invariant (§6.3) as a negative test. The estate-preservation tests (surfaces 17–26 of §2 consumed unchanged) are golden/integration assertions in their owning strata. The SC-style inventory audit (no parallel mechanisms) is an automated guard in the validation framework (ECOS-CORE:9).

## 9. Success definition recap (binding exit)

ECOS-CORE closes only when ADR-0101…ADR-0106 are each VALIDATED through recorded evidence (CORE-R2/CORE-R3; Addendum E): implementation exists, all four test categories pass, per-ADR acceptance criteria are demonstrated, the Compliance Register records the progression with locators, AC-1…AC-7 are demonstrated, and no standing pause or protected area was violated. A plugin framework merely existing is not closure.