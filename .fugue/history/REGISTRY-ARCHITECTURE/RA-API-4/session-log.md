# RA-API:4 — Registry API Architecture — Session Log

```text
Tranche:      RA-API:4 — Registry API Architecture
Programme:    REGISTRY-ARCHITECTURE
Session ID:   RA-API-4-EXEC-01
Date opened:  2026-11-25
Mode:         REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + API Architecture Specification
Status:       CLOSED (AD-RA-API-4-CLOSURE-01, 2026-11-25)
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-API-4
Executor:     ZED
Tech Lead:    Authority
```

---

## 1. Tranche Identity & DECOR Anchor

| Attribute | Value |
|---|---|
| Tranche | RA-API:4 |
| Formal name | Registry API Architecture |
| Parent programme | REGISTRY-ARCHITECTURE (OPEN · ACTIVE-TRANCHE) |
| Tech lead | Authority |
| Executor | ZED |
| Mode | REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + API Architecture Specification |
| Location (programme records) | `.fugue/history/REGISTRY-ARCHITECTURE/RA-API-4/` |
| Purpose | Determine how participation is exercised — capability, compatibility, invocation, validation, failure semantics, discovery boundary — implementation- and transport-neutral (commission §1–§4) |
| DECOR anchor | DECOR-REGISTRY-ARCHITECTURE.RA-API-4 |
| Opening basis | TRANCHE COMMISSION RA-API:4 — APPROVED TO COMMENCE; §14 declares the tranche COMMENCED and commissions D-11/D-12/D-13 directly. No separate opening-interview cycle was issued; the act opens and commissions in one motion (same shape as RA-REL:3) |
| Working hypothesis | Shape C — Declaration and Validation Contract (commission §2); hypothesis under validation, not adopted conclusion |
| Foundation inputs | TM-1 / FM-7 / TY-8 / RL-M (ADOPTED); plus RF-2 and AD-1 named in the commission's Authority Basis |
| Lineage | Programme opened AD-REGISTRY-ARCHITECTURE-OPEN-01 (amended AD-REGISTRY-ARCHITECTURE-A1); predecessors RA-CORE:1 (closed AD-RA-CORE-1-CLOSURE-01 lineage, AD-RA-CORE-1-REVIEW-01 §7), RA-TAX:2 (closed AD-RA-TAX-2-CLOSURE-01), RA-REL:3 (closed AD-RA-REL-3-CLOSURE-01) |
| Predecessor | RA-REL:3 — Registry Relationships — CLOSED 2026-11-25; closure authority: `programme-history/AUTHORITY-AD-RA-REL-3-CLOSURE-01.md`; inter-tranche reference regenerated: `.fugue/state/REGISTRY-ARCHITECTURE/prior-tranche.md` |
| Successor | RA-FED:5 — Registry Federation — NOT COMMISSIONED (expected last foundational tranche; commission §13 positions API as fourth layer) |

## 2. Commission Acknowledgement & Standing Deferrals

| # | Item | Content | Source |
|---|---|---|---|
| R-API-1 | Foundation inputs bind | TM-1, FM-7, TY-8, RL-M (and RF-2, AD-1) are normative inputs; tranche shall not reopen them (commission §5) | TRANCHE COMMISSION RA-API:4 §5 |
| R-API-2 | Non-scope binds | No federation, advertisement protocols, cross-estate propagation, mesh convergence (→ RA-FED:5); no transport assumption (HTTP/gRPC/bus/fabric/RegistryHub) | TRANCHE COMMISSION RA-API:4 §5 |
| R-API-3 | Routed concerns land here | G-9 (discovery-expression grammar), G-11 (Capability/Plugin/ADR-0006/sutarti interaction), CP-3 rule-content routing, T-8 rule selection — owned by this tranche | corpus review §6/§8; CP-3; commission §4 AQ-4 |
| R-API-4 | CRI-1 / CRI-2 recorded-deferred | Remain RECORDED, DEFERRED; findings must remain compatible with future evaluation; neither forms part of the acceptance framework (commission §11) | TRANCHE COMMISSION RA-API:4 §11 |
| R-API-5 | Hypothesis discipline | AH-1..AH-6 authorised to test, not assume (commission §7) | TRANCHE COMMISSION RA-API:4 §7 |
| R-API-6 | Candidate-model discipline | AM-A..AM-D each evaluated against evidence; Shape C validated, not assumed (commission §2, §9) | TRANCHE COMMISSION RA-API:4 §2/§9 |

No standing pause names RA-API:4; B1–B9 carried forward unchanged.

## 3. Work Stream & Deliverable Record

| # | Work | Deliverable | Status | Key determinations |
|---|---|---|---|---|
| 1 | Whole-tranche execution | D-11 `registry-capability-model-v1.md` | SUBMITTED | CAP-1: capability = declared property of a Registry Object (OP-5), two-layer — capability declaration (object-carried, not an entity) vs capability record (Registry Object in the Capabilities Family). CAP-2: Provider = Registry Object (AH-2 supported; authoritative_rank is Implementation-class projection); Plugin = implementation-class vocabulary, no plugin doctrine; capability ≠ Contract (meaning-facing vs exercise-facing; capability never widens the Contract). CAP-3: declaration model — object-carried SUPPORTED; provider-carried = special case; contract-carried and advertisement-carried REJECTED. AM-A..AM-D evaluated; **AP-M Declaration Contract Model** recommended — Shape C VALIDATED. AH-1..AH-6 all SUPPORTED (consolidated table) |
| 2 | Whole-tranche execution | D-12 `registry-compatibility-model-v1.md` | SUBMITTED | CMP-1: evaluation act = use-time, reference-context (RL-6 developed); four normative input classes; transport never evaluates (RD-9). CMP-2: **Declared-Policy Model** — rule content declared per record-class via OP-6 interpreted against the Contract; architecture fixes evaluation framework, not authorship; inputs I-1..I-5; policy precedence P-1..P-3 (absence → UNKNOWN, fails closed); typed outcomes COMPATIBLE / INCOMPATIBLE / UNKNOWN; sequential gates after type-match (RL-5-2). CMP-3: **T-8 RESOLVED** (declaration divergence, not architecture divergence — sutarti rule = implementation projection of a declared policy); ADR-0006 semver reaffirmed as evidenced policy vocabulary; **G-11 RESOLVED** (allocation: capability compatibility via the one framework; plugin compatibility implementation-class, ADR-0102 deprecation semantics stand). CMP-4 routing table: CP-3 routed rows now RESOLVED |
| 3 | Whole-tranche execution | D-13 `registry-invocation-model-v1.md` | SUBMITTED | INV-1: invocation = exercised use of resolved, validated declared state through a declared capability; Registry's role declarative/evaluative; execution is implementation. INV-2: **seven-gate precondition chain** (Participation → Resolution → Type-match → Capability declaration → Compatibility → Trust at use → Access); invocation permitted exactly when all gates pass at that moment of use; trust/access re-evaluated per use. INV-3: six typed failure classes (Resolution, Contract, Capability, Compatibility, Access, Governance); never fabricates; degradation availability-only (G-3); failures are conditions, not records. INV-4: **discovery boundary determined** — discovery selects candidates (fail-closed, filter-set model per OP-2/AI-23), invocation begins after validation; boundary = the validated reference; **G-9 RESOLVED at architecture level** (concrete syntax implementation-class); consumer never "discovers authoritative state" — discovers → binds → resolves → validates → invokes. INV-5: transport neutrality (AH-6) |

**Session evidence basis:** ratified RA-CORE:1 / RA-TAX:2 / RA-REL:3 outputs cited by locator, not re-derived (R-API-1/R-TAX-3 pattern). Key ratified readings relied upon: OP-5 (capability advertisement), OP-6 (compatibility policy), OP-4 (privacy gates), OP-2 (discovery filter set), C-1 clause 2 (meaning by Contract), C-7 (G-1..G-6), CP-1..CP-3 (compatibility placement + routing), TY-D3/TY-D9 (Contract as Type expression; load-bearing refinement), RL-5-2 (ContractType-match validation), RL-6 (use-time evaluation), RF-2 (version-pinned RecordId), AD-1 (advertisement as declaration), RD-8/RD-9 (family meaning local; fabric routes/does not decide), T-8/G-9/G-11 (routed concerns), WS-2 accepted set (Providers, Capabilities Families; Plugins rejected).

**Next authority event:** RA-API:4 Submission Review.

---

## 4. Submission Review Determination — AD-RA-API-4-SUBMISSION-01

**Date:** 2026-11-25
**Authority determination:** AD-RA-API-4-SUBMISSION-01 — EFFECTUAL UPON
ISSUE. Review conducted against the submitted artefacts themselves
(confirmed by the Authority), not solely against execution summaries.
Filed at `programme-history/AUTHORITY-AD-RA-API-4-SUBMISSION-01.md`.

**General finding:** RA-API:4 successfully answers the governing
question — "What declarations must every Registry implementation be
able to understand, validate, honour and exercise?" — with no
contradiction of RA-CORE:1, RA-TAX:2, RA-REL:3 or adopted doctrine.

**Shape-C evaluation (WF-API1):** Shape C **VALIDATED**;
**AP-M Declaration Contract Model ADOPTED** as the governing Registry
API architecture model. AM-A Transport Contract and the Operation
Catalogue are rejected as governing architectures; transport remains
implementation-class.

**Deliverable dispositions:**

- `registry-capability-model-v1.md` (D-11) — **ACCEPTED**
- `registry-compatibility-model-v1.md` (D-12) — **ACCEPTED**
- `registry-invocation-model-v1.md` (D-13) — **ACCEPTED**

**Findings confirmed:**

- CAP-1 Capability = Declared Property — **CONFIRMED** (WF-CAP1);
  dual-layer position accepted (capability declaration: object-carried,
  non-participating, non-entity; capability record: Registry Object,
  participating, family-held)
- CAP-2 Provider = Registry Object — **CONFIRMED** (WF-CAP2); any
  separate provider layer / channel / authority surface rejected
- CAP-3 declaration model — **CONFIRMED** (WF-CAP3): object-carried
  SUPPORTED; provider-carried SUPPORTED as special case;
  contract-carried REJECTED; advertisement-carried REJECTED
- CMP-2 Declared-Policy Model — **ADOPTED** (WF-CMP1); the architecture
  determines the evaluation framework, not rule authorship; compatibility
  remains Declared / Interpreted / Evaluated per adopted doctrine
- **T-8 RESOLVED** (WF-CMP2) — declaration divergence, not architecture
  divergence
- **G-11 RESOLVED** (WF-CMP3) — capability compatibility, plugin
  compatibility and compatibility policy share a single framework; no
  secondary compatibility doctrine exists
- INV-1 invocation = exercised use of resolved, validated declared state
  through a declared capability — **CONFIRMED** (WF-INV1); execution
  remains implementation-class
- INV-2 seven-gate validation chain (Participation → Resolution →
  Type Match → Capability Declaration → Compatibility → Trust At Use →
  Access) — **ADOPTED** (WF-INV2)
- INV-3 six-class failure taxonomy (Resolution, Contract, Capability,
  Compatibility, Access, Governance) — **CONFIRMED** (WF-INV3)
- **G-9 RESOLVED** (WF-INV4); Discover → Bind → Resolve → Validate →
  Invoke accepted as the governing boundary model; discovery produces
  candidates and never references, authoritative state or execution
  rights
- AH-1..AH-6 — all **SUPPORTED** (§8)

**Authority's architectural assessment (§9):** the object-carried
pattern continues — Identity, Authority, Evidence, Lineage, Type,
Relationship, Capability, Compatibility all remain object-carried
declarations; validation occurs at use and interpretation remains
context-bound. No additional doctrine introduced by the observation.

**Adopted as standing doctrine (§12):** AP-M (Declaration Contract
Model); CAP-1 (Capability Definition); CMP-2 (Declared-Policy
Compatibility Model); INV-2 (Seven-Gate Validation Chain); INV-4
(Discovery Boundary Model).

**Acceptance criteria:** AC-API-1..AC-API-8 — all **SATISFIED**.

**Routed matters unchanged (§13):** advertisement propagation,
cross-estate resolution, convergence, federation discovery,
inter-domain exercise → RA-FED:5; CRI-1/CRI-2 recorded-deferred.

**Final determination:** RA-API:4 **COMPLETE** — Registry API
Architecture ESTABLISHED. Submitted deliverables retain their SUBMITTED
status lines; acceptance lives here and in the authority record.

**Next authority event:** RA-API:4 Closure Determination. No further
work-stream action until that determination issues.

---

## 5. Closure Determination — AD-RA-API-4-CLOSURE-01

**Date:** 2026-11-25
**Authority determination:** AD-RA-API-4-CLOSURE-01 — EFFECTUAL UPON
ISSUE. Filed at
`programme-history/AUTHORITY-AD-RA-API-4-CLOSURE-01.md`.

**Tranche review:** the Authority reviewed D-11/D-12/D-13 together with
the commission, AD-RA-API-4-SUBMISSION-01 and session records; finds
the tranche complete, coherent, internally consistent, aligned with
prior doctrine, and fully within scope.

**Tranche outcomes confirmed (TO-A1..TO-A7):**

- TO-A1 AP-M ADOPTED — Registry API = Declaration Contract; the set of
  declarations every conformant implementation must understand,
  validate, honour and exercise; Transport and Operation Catalogue
  explicitly rejected as governing architectures; transport remains
  implementation-class throughout
- TO-A2 CAP-1 ADOPTED — Capability = Declared Property advertised by a
  Registry Object; dual-layer model confirmed (capability declaration
  object-carried/non-entity vs capability record as participating
  Registry Object)
- TO-A3 Provider = Registry Object — semantics remain Object-based and
  Contract-defined; no Provider layer created
- TO-A4 CMP-2 ADOPTED — Compatibility = Declared Policy evaluated at
  use; the architecture determines the evaluation framework, not
  policy content
- TO-A5 Invocation = exercised use of resolved, validated declared
  state through declared capabilities; execution remains
  implementation-class
- TO-A6 INV-2 ADOPTED — seven-gate validation chain (Participation →
  Resolution → Type Match → Capability Declaration → Compatibility →
  Trust At Use → Access)
- TO-A7 INV-4 ADOPTED — Discover → Bind → Resolve → Validate → Invoke;
  discovery yields candidates only, never authoritative state,
  execution rights or validated references

**Routed matter resolutions (§4):** G-9 RESOLVED (discovery-expression
architecture determined); G-11 RESOLVED (Capability / Plugin /
Compatibility interaction allocated and reconciled); T-8 RESOLVED
(compatibility divergence = declaration divergence, not architecture
divergence); CP-3 routed rows RESOLVED through CMP-2 and associated
findings.

**Architectural characteristic (§5):** across RA-CORE:1, RA-TAX:2,
RA-REL:3 and RA-API:4 — Identity, Authority, Evidence, Lineage, Type,
Relationship, Capability, Compatibility all reside as declarations
carried by Registry Objects. Accepted as an observed architectural
characteristic of the Registry Architecture programme; no additional
doctrine created.

**Programme architecture position (§6):** four established layers —
Registry Core (what participates; RA-CORE:1), Registry Taxonomy (how
participation is organised; RA-TAX:2), Registry Relationships (how
participation connects; RA-REL:3), Registry API Architecture (how
participation is exercised; RA-API:4).

**Adopted standing doctrine (§8):** AP-M, CAP-1, CMP-2, INV-2, INV-4 —
standing Registry Architecture doctrine unless displaced by future
explicit Authority action.

**Closure reconciliation (§9):** CRI-1 (Registry Locality & Resolution)
and CRI-2 (Lattice Validation) remain RECORDED, DEFERRED; neither
dispositioned by the determination; neither affects closure.

**Routed matters unchanged (§10):** advertisement propagation,
federation discovery, cross-estate resolution, convergence,
inter-domain exercise, mesh participation → RA-FED:5.

**Final position (§12–§13):** Foundational API Discovery COMPLETE;
Foundational API Specification COMPLETE; RA-API:4 COMPLETE; Registry
API Architecture tranche CLOSED.

**Inter-tranche transition:** the authoritative inter-tranche
reference `.fugue/state/REGISTRY-ARCHITECTURE/prior-tranche.md` has
been regenerated for RA-API:4 (its prior version recorded RA-REL:3 and
noted both earlier predecessors; the RA-TAX:2 regeneration gap remains
a recorded observation, never silently corrected).

**Next authority event:** Successor Tranche Commission (expected
successor: RA-FED:5 — Registry Federation, per the programme's four-
layer position and standing routes; not commissioned).

---
