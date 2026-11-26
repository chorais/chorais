# Registry Architecture Corpus Review — v1

```text
Artefact:   registry-architecture-corpus-review-v1.md (RA-CORE:1 deliverable D-4)
Programme:  REGISTRY-ARCHITECTURE
Tranche:    RA-CORE:1 — Registry Core
Status:     SUBMITTED — pending WS-1 Corpus Review Submission review determination
Date:       2026-11-25
Method:     Five read-only extraction passes (SAC-1..SAC-5), synthesized under R-3 / R-5 / R-6
Note:       This artefact is a submission, not an acceptance. CC-1
            satisfaction and the "single authoritative input set"
            designation require an Authority determination. Until that
            determination, the classifications below are the Executor's
            recommendations, graded per source.
```

**Determination §9A required-sections map:**

| Determination §9A section | Provided by |
|---|---|
| Historical Sources Reviewed | §2 |
| Key Conclusions Recovered | §3 (Q-0 recovered decisions) + §4 (Q-1..Q-8 findings) |
| Applicable Decisions | §5.1 (Accepted) + §5.2 (Modified) |
| Outdated Decisions | §5.3 (Rejected) + §5.4 (Deferred) + §6 (contradictions) |
| Architecture Inputs Accepted | §7 |

---

## 1. Purpose and Method

### 1.1 Purpose

Per R-3 (DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1), this review establishes a
single authoritative architecture input set for the remainder of
REGISTRY-ARCHITECTURE. The programme shall not require a second historical
deep-dive unless new evidence materially contradicts the corpus recovered
here. Per R-5, the review recovers **decisions, not documents**: for each
source it seeks Architecture Conclusions, Assumptions, Constraints, and
Decisions. Per R-6, the review is organised around Q-0 (recovered decisions:
Implicit / Emergent / Recovered) and the binding acceptance framework Q-1..Q-8.

### 1.2 Method

Five parallel read-only extraction passes were executed against the SAC-1..SAC-5
corpora established by AD-REGISTRY-ARCHITECTURE-OPEN-01 §9A:

| Pass | Corpus | Scope |
|---|---|---|
| E-1 | SAC-3 | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/` (12 files) + ECOS-F ACA-10 act records |
| E-2 | SAC-1/SAC-3 | ECOS-F registry reconciliation records (registry-reconciliation-01..06, part1-final-02/03, IA-02/03/04/09, Tranche-3/6, shared-understanding) |
| E-3 | SAC-2 | ADR corpus — registry cluster ADR-0001..0052 plus later ratified registry ADRs (0093, 0097, 0100, 0105, 0142) |
| E-4 | SAC-1/SAC-5 | Historical Fugue records (FCQR, DEMO-ALIGNMENT, ALPHA-DEMO, ADR-GOV, plugin architecture) + RegistryHub implementation estate (Chorais `chorais/execution/`, Sutarti `sutarti/engine/registry/`, `sutarti/registry/`) |
| E-5 | SAC-4 | Lattice Foundations (F-series feasibility, S-series fabric, N-series topology, C-series convergence, M-series Multi-Lattice, P-series pauses) |

### 1.3 Grading discipline

Every recovered item is cited with its source and the source's grade at issue:

| Grade | Meaning |
|---|---|
| **Executed authority** | ACA-10 addenda; ratified ADRs (0093, 0097, 0100, 0105, 0142). Binding. |
| **Advisory working position** | PSU-001..008 ("Agreed Working Position"). Strong signal, not doctrine. |
| **Pre-concern analysis** | The four 2026-11 pre-concern/analysis files. NOT authority acts. |
| **Reconciliation record** | ECOS-F registry-reconciliation and IA records. Analysis output, not authority. |
| **Shared understanding** | F:10 `distributed-fabric-model.md`, Multi-Lattice topology models, F-series. UNRATIFIED — consumed by citation only at the grade each determination states. |
| **Proposed-but-authoritative (de facto)** | ADR-0002..0040: status "Proposed", but implemented in code and consumed by ratified ADRs. See §6 tension T-1. |
| **Implementation observation** | Directly read code evidence (Chorais/Sutarti). Describes the reference implementation, never normative (RA-P1). |

Per R-4 (A6): FCQR concerns are not inherited debt; FCQR concerns remain FCQR
concerns; disposition authority remains with FCQR and successor authorities.
This review therefore records FCQR-related findings as disposition evidence
only, not as programme obligations.

---

## 2. Historical Sources Reviewed

### 2.1 SAC-3 — ECOS-F platform decisions (primary corpus)

Directory `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/`
— **12 files, verified by direct listing this session**:

| File | Grade |
|---|---|
| `PSU‑001-lattice-core-platform-contract.md` | Advisory working position |
| `PSU-002-concurrency-versioning-record-mutation.md` | Advisory working position (spot-checked: "Record Identity"/"RecordId" at L273, L278) |
| `PSU-004-identity-authentication-attribution.md` | Advisory working position |
| `PSU-005-governance-and-core-boundary.md` | Advisory working position |
| `PSU-006-persistence-runtime-registries-storage.md` | Advisory working position; §§.16–.18 **affirmed by ACA-10** (see §2.2) |
| `PSU-007-reference-resolution-knowledge-lifecycle.md` | Advisory working position; §.15 **affirmed by ACA-10** |
| `PSU-008-understanding-lifecycle-divergence-maturity.md` | Advisory working position |
| `external-concepts-competing-aligned-analysis-2026-11.md` | Pre-concern analysis |
| `nested-lattice-registry-hierarchy-analysis-2026-11.md` | Pre-concern analysis |
| `registry-families-pre-concern-analysis-2026-11.md` | Pre-concern analysis (spot-checked: "Pre-Registration Analysis / NOT an ADR / NOT an Authority Act", L7–16) |
| `registry-identity-addressability-pre-concern-analysis-2026-11.md` | Pre-concern analysis |
| `registryhub-topology-node-vs-implementation-analysis-2026-11.md` | Pre-concern analysis |

**Verification note (inventory discrepancy):** the E-1 extraction pass
reported "PSU-001..008"; no `PSU-003*` file exists anywhere under
`.fugue/` (verified by path search this session). The PSU series is
therefore numbered PSU-001, 002, 004–008. This does not affect any
recovered decision — no cited conclusion derives from a PSU-003 — but the
gap is recorded here so the input set is complete and honest.

### 2.2 SAC-3 — executed authority acts in the ECOS-F estate

Two ACA-10 files at the ECOS-F records root (verified this session):

- `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-ACA-10-resolution-failure-doctrine-ar-02-authority-determination.md` — the authority act.
- `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-ACA-10-resolution-failure-doctrine-ar-02-execution-record.md` — **executed 2026-11-18** (L8–9); write scope: 3 ADR files (`ADR-0126`, `ADR-0129`, `ADR-0133`) + 2 PSU files (`PSU-006`, `PSU-007`), addendum-only, zero body-text changes.

Effect relevant to this review: ACA-10 D-1..D-7 establish the **resolution
failure doctrine** — resolution is an *availability* discipline and MAY
degrade per policy (D-4); discovery, visibility, governance, and access are
*protection* disciplines and fail closed (D-1, D-2, D-3); degraded outcomes
remain explicitly identifiable (D-5, metadata classes Partial / Fallback /
Incomplete / Unresolved / Stale); the two planes are complementary, not
contradictory (D-6). PSU-006.16–.18 and PSU-007.15 are affirmed as the
expression of the availability-plane posture. These clauses are accepted
below at the grade of the act.

### 2.3 SAC-2 — ADR corpus

148 ADRs reviewed at cluster level; the registry cluster is ADR-0001..0052,
with later ratified registry-bearing ADRs 0093, 0097, 0100, 0105, 0142.

**Verified status spot-checks:** ADR-0002 "Status: Proposed" (`docs/adr/ADR-0002-*.md:7` per E-3, re-verified pattern this session); ADR-0097 "Ratified — AD-ECOS-C-R3, 2026-10-21" (`docs/adr/ADR-0097-registryhub-architectural-role.md:3`); ADR-0142 DF-B/DF-C "neither is commissioned herein" (`docs/adr/ADR-0142-distributed-fabric-foundations.md:8`); ADR-0100 Registry Identity row (`docs/adr/ADR-0100-architectural-identity-model.md:70–72`); ADR-0093 amendment ACCEPTED / RATIFIED 2026-10-01 (`docs/adr/ADR-0093-amendment-review-registry-ownership.md:5–9`).

**Structural findings:** no supersession map exists for the registry cluster
(ACA-08 covered only ADR-0116–0144); only ADR-0014 and ADR-0046 are
stub-superseded; ADR-0002..0040 remain "Proposed" while being de facto
authoritative. This is dispositioned in §5 and §6.

### 2.4 SAC-1 — historical Fugue records

FCQR records; DEMO-ALIGNMENT programme records (including `/api/registry/local`
truthfulness correction, EXECUTED, re-validated AL:5; convergence-matches-evidence
B-3 SATISFIED); ALPHA-DEMO programme records (registry convergence as certified
live-demo surface; stub estate truthfully scoped); ADR-GOV clarifications
(ADR-GOV-CLARIFICATION-01 CL-02 historical-records freeze); plugin architecture
positions (registry access = recognised exposure mechanism, all positions OPEN).

### 2.5 SAC-4 — Lattice foundations

F-series feasibility (F1–F8), S-series fabric (S1–S6), N-series topology
(N1–N8), C-series convergence (C1–C5), M-series Multi-Lattice (M1–M5),
P-series standing pauses (P1–P4). Predominantly **shared understanding,
unratified** — consumed per §1.3.

### 2.6 SAC-5 — registry design corpus (implementation estate)

Directly read code, as observation of the reference implementation (RA-P1):
`chorais/execution/hub.py` (`RuntimeRegistryHub` facade, L7–11, 143–156,
304–321); `chorais/execution/canonical_registry_contract.py` (`RegistryEntry`,
L345–409: 7-pillar metadata + 6 provenance chains + security); precedence
`stdlib→plugins→workspace→scena`; `sutarti/engine/registry/hub.py`
(`RegistryHubRuntime`, L17–49, 63–115, 139–191; closed 11-family
`FAMILY_ORDER` L10–22); `sutarti/engine/registry/contracts.py` (claim envelope
with claim_hash + signature, L210–240); `sutarti/registry/distributed.py`
(`DistributedRegistryTier` — "EXTENSION LAYER … does NOT replace",
L100–106; convergence = peer hashes equal, None with no evidence, L126–130,
253–281; conflict policies LAST_WRITE_WINS / MERGE / REJECT).

---

## 3. Q-0 — Recovered Decisions

R-6 Q-0: *What registry concepts have already been decided, even if they were
never formally specified?* The corpus answers with a substantial body of
decided-but-unformalised architecture. Classification: **Implicit** (operable
in records without ever being named as a decision), **Emergent** (converged
across multiple independent sources), **Recovered** (explicitly concluded
somewhere but never carried into a specification).

### RD-1 — Identity shape is already decided (Emergent → Recovered)

Registry identity is `namespace/name@version` with version as **part of
identity**, not state. Verified at `docs/adr/ADR-0100-architectural-identity-model.md:70–72`
(Registry Identity row: F1 `namespace/name@version`, "identity-then-validate
substrate", authority at "Registration and contract layer (not the hub — RH-7)").
Independently converged: PSU-004's `RecordId` + `ContractType` identity pair
(`platform-decisions/PSU-002-concurrency-versioning-record-mutation.md:273,278`
for the Record Identity framing); reconciliation records' `name@version`
identity; IA-03's Address → Reference → Record layering.

**Properties converged across sources (advisory grade unless ratified):**
globally unique, immutable, opaque, locally generatable; central allocation
prohibited; identity precedes persistence (identity-before-persistence, PSU
series); runtime boundaries must not appear in identifiers; locator is a
search optimisation and **never** identity; identity is location-independent
and resolution context is separate from identity.

### RD-2 — Identity ≠ Locator ≠ Discovery (Emergent — the reconciliation answer)

The ECOS-F registry reconciliation records converge on a layered model:
Identity, Locator, and Discovery Expression are distinct concerns; the locator
never defines ownership, authority, or meaning (consistent with ADR-0142 D-4
at reconciliation level). IA-03 additionally fixes a three-stage chain:
human-readable **Address** → deterministic persisted **Reference** → **Record**,
and fixes RegistryHub as the **Addressability Boundary** — hierarchy ends there.

### RD-3 — Authority is a first-class record class, not metadata (Emergent)

PSU-005: the Core stores governance records but does not perform governance;
Authority is a first-class record class; evaluation is a service. Convergent:
ADR-0097 — authority lives in contracts, evaluators, and guards, never in the
hub (no register/unregister methods); ADR-0093 — registry authority is
Host-owned ("Registry ownership belongs to Host, not Boundary and not Engine",
`docs/adr/ADR-0093-amendment-review-registry-ownership.md:32`, RATIFIED 2026-10-01);
registry artefacts are governed **but are not themselves governance decisions**.

### RD-4 — Evidence and provenance are structural (Emergent)

The Assertion record grade carries Evidence / Provenance / Authority fields —
decided (PSU series). ADR-0105: trust **consumes** evidence and never creates
it; governance outcomes never rewrite provenance. ADR-0005: immutable 6-chain
provenance per entry (implemented in `RegistryEntry`, SAC-5). Reference classes
are distinct — identity / locator / registry / discovery references (PSU-007) —
and identity-bearing references carry `{ContractType, RecordId}` only.

### RD-5 — Lineage is relational, not lifecycle (Emergent)

Lineage is expressed through relationship verbs (supersedes, derived_from,
etc.), not through lifecycle mechanisms (PSU-007). Convergent: Lattice N-series —
bridges inherit identity via lineage, never retroactive rewrite; C-series —
contradictions are relationships, not deletion events; ADR-0100 — `lineage_digest`
as an identity responsibility ("recovery" and "provenance" among the eleven
identity responsibilities).

### RD-6 — The registry is persisted records + runtime projections (Emergent — closest recorded Q-1 answer)

PSU-006: registry artefacts are **persisted records from which runtime
projections are constructed**; collections are logical, not storage; minimum
logical storage categories are Knowledge / Registry / Governance; the platform
contract is identical across deployments; cross-store references are
relationships, not persistence dependencies. Convergent with the reconciliation
three-role separation: RegistryHub owns canonical **definitions** (definition-
ownership, not custody — RC-01/RC-10), Registry Storage persists, the runtime
hub is a projection facade.

### RD-7 — RegistryHub is a resolution substrate, not a registry-of-registries (Recovered)

ADR-0097 (Ratified): RegistryHub is a composite resolution substrate with
thirteen responsibilities H1–H13; explicitly NOT a registry-of-registries, NOT
a discovery surface, NOT a registration host; no register/unregister methods;
authority lives in contracts/evaluators/guards. Convergent with the topology
analysis: RegistryHub as a *component* is implementation mechanics; the
entrypoint *role* is architectural; topology nodes are ownership domains /
runtime boundaries / categories — test: "would still exist after any reasonable
change of implementation".

### RD-8 — Families keep meaning and authority local (Emergent)

The families pre-concern analysis and PSU series converge: a **Federated
Registry** is a locator surface holding "where" only; families keep meaning and
authority local; federating meaning by absorption is an anti-pattern
("Registry-Becoming-Authority"); taxonomy is single-ownership; exactly one
owning registry per category entry per level. Note the dual emergent sense of
"registry family" — intra-instance (Canonical / Runtime / Federation / Provider
/ Capability) vs cross-system (Chorais / Lattice / Synaptic) — dispositioned in §6.

### RD-9 — Fabric routes; fabric does not decide (Recovered — ratified)

ADR-0142 (Ratified): "Logical Unity / Physical Distribution"; AF-03: "Fabric
routes. Fabric does not decide."; topology neutrality including Registry
Semantics (IA-09 §1.1); Registry federation does not alter ownership or
meaning; Registry Artefacts are first-class Mesh Artefacts; per-fabric trust —
No Trust Transfer / No Acceptance Transfer / No Authority Federation; trust
evaluated at use, never cached; "Alignment is not merger". IA-09: a single
distributed fabric with mesh authority.

### RD-10 — Resolution may degrade; protection fails closed (Recovered — executed authority)

ACA-10 (executed 2026-11-18): resolution MAY degrade per policy; discovery,
visibility, governance, and access fail closed; degraded outcomes carry
identifying metadata. (Full statement §2.2.)

### RD-11 — Implicit decisions recovered from implementation observation (Implicit — graded per RA-P1)

Observations of the reference implementation that reveal decided behaviour,
usable as architecture signal but never as normative specification:
loud typed failure over silent fabrication (no fabricated registry output);
resolution states (Resolved / Archived / Retired / Unavailable / AccessDenied /
Broken) influence lifecycle decay, never authority; trust/visibility evaluated
at access/use, never cached; convergence reports `None` with no peer evidence —
no fabricated values (DEMO-ALIGNMENT B-3 SATISFIED).

---

## 4. Q-1..Q-8 — Per-Question Findings

### Q-1 — What constitutes a Registry?

**Recovered answer (composite, best-evidence):** A registry is a governed,
persisted collection of typed records with identity, authority, evidence, and
lineage, from which runtime projections are constructed — RD-6. The registry
is a **behavioural contract** (surface, resolution, access), not shared
storage; loud typed failure, no fabrication; storage substrate untouched by
the contract. The governance-programme registry is **descriptive**
(REG-2026-11-R1: "The registry is descriptive"; consult-then-refresh proposed,
never self-applied) — see §6 T-3.

**Acceptance state vs R-6 Q-1 criteria (independent of RegistryHub, language,
runtime, expressed as conceptual architecture):** material exists (RD-1..RD-11)
but **no formal definition exists anywhere in the corpus**. Formalisation is
D-1's job; the corpus provides the inputs. **Gap G-1.**

### Q-2 — What constitutes a Registry Object?

**Recovered candidates (all graded):**
- ADR-0002 `RegistryEntry` schema: id, category, namespace, version, metadata
  (7 pillars, ADR-0003 mandatory), provenance (6 chains, ADR-0005), security,
  adapter_config, timestamps. Grade: Proposed-but-authoritative.
- Sutarti registry **claim envelope**: registry_id, version, instance_id,
  authoritative_rank, capabilities, privacy, metadata; cross-instance entries
  require claim_hash + signature. Grade: implementation observation.
- PSU series **generic record model**: generic records + canonical operations +
  contract-driven behaviour; references carry `{ContractType, RecordId}`.
  Grade: advisory.

**Acceptance state vs Q-2 criteria (required / optional / implementation
properties explicitly separated):** the three candidate shapes overlap but
have never been reconciled into one object contract. **Gap G-2.**

### Q-3 — Minimum participation contract?

**Recovered fragments:** identity participation model (RD-1, RD-2); object
shape fragments (Q-2); loud-failure contract (RD-11); assertion-grade evidence
fields (RD-4). **No ratified minimum participation model exists.** The Q-3
acceptance criteria (implementation-neutral, versionable, extensible) are
unmet by the corpus and become the specification's work. **Gap G-3.**

### Q-4 — Identity?

**Recovered answer:** RD-1 + RD-2. Identity = `namespace/name@version`
(ratified ADR-0100) with the PSU/convergence properties (unique, immutable,
opaque, locally generatable, no central allocation, identity-before-persistence);
identity is layered against locator and discovery expression; Address →
Reference → Record (IA-03); RegistryHub is the addressability boundary;
ten identity categories with Registry Identity as one of them (ADR-0100);
version is part of identity. Identity is defined independently of
implementation, storage, and language — the Q-4 acceptance criteria are
**materially satisfied** at recovered level, pending formalisation (D-3).

**Open identity items:** issuance unratified (F10-OQ1/FC8 gate — validation
only, issuance explicit non-goal); identity retirement un-evidenced; ED-30
addressability boundary unowned. **Gaps G-4, G-5.**

### Q-5 — Authority?

**Classification (required by Q-5 acceptance): Authority is a CORE
architectural concept.** Rationale: RD-3 — Authority is a first-class record
class (PSU-005); registry authority is a Host-owned authority concern
(ADR-0093, ratified); authority lives in contracts/evaluators/guards, not in
the resolution substrate (ADR-0097, ratified); per-fabric doctrine prohibits
authority federation (ADR-0142, ratified); "absorbing hub = Registry-Becoming-
Authority" is an anti-pattern. No implicit treatment — the corpus decides
authority's architectural role repeatedly and consistently.

### Q-6 — Evidence?

**Classification (required by Q-6 acceptance): Evidence is a CORE
architectural concept.** Rationale: RD-4 — the Assertion grade carries
Evidence/Provenance/Authority fields as a decided structural matter; trust
consumes evidence and never creates it, and governance never rewrites
provenance (ADR-0105, ratified); 6-chain provenance is mandatory per entry
(ADR-0005 + implementation); convergence must align with actual evidence
(DEMO-ALIGNMENT B-3). Caveat carried to §6 T-4: provenance **durability**
(immutable-per-entry vs in-memory hub chains) is unreconciled in the corpus.

### Q-7 — Lineage?

**Classification (required by Q-7 acceptance): Lineage is a CORE
architectural concept.** Rationale: RD-5 — lineage is relational (relationship
verbs), structural in the record model (lineage_digest, ADR-0100), and the
mechanism by which cross-implementation participation preserves identity
(bridges inherit identity via lineage, never retroactive rewrite). The
lineage model supports future cross-implementation participation — the Q-7
acceptance criterion — provided the relational model is formalised.

### Q-8 — Minimum for separate implementations to share one logical surface?

**Recovered answer — the four shared minima (R-6 Q-8 acceptance framework):**
- **Shared Identity** — RD-1/RD-2: one identity vocabulary
  (`namespace/name@version` or successor), identity independent of
  implementation, locator never identity, identity-before-persistence.
- **Shared Meaning** — RD-6/RD-8: records + canonical operations +
  contract-driven behaviour; families keep meaning and authority local;
  single-ownership taxonomy; exactly one owning registry per category entry
  per level; meaning is never federated by absorption.
- **Shared Authority** — RD-3/RD-9: authority is record-class + evaluation
  service; authority stays local to ownership (No Authority Federation,
  ADR-0142); fabric routes, does not decide; Registry Artefacts are first-class
  Mesh Artefacts with ownership and meaning preserved.
- **Shared Discovery** — IA-04: **Discovery is Query**; registry-mode filters
  are key / namespace / version / author / category only (no payload
  semantics); discovery is a distinct mode (B8-8), fail-closed; trust and
  visibility evaluated at access/use, never cached (RD-11).

Without implementation-specific behaviour: the corpus further constrains this
via RD-7 (hub role vs component), RD-9 (topology neutrality), and RD-10
(resolution degradation never widens anything). **Unresolved for Q-8:** the
federation contract itself is unratified (ED-29 Unresolved Not Scheduled,
`.fugue/future/ED-29-registry-family-federation-model.md`); cross-family
reference semantics are unowned; the family advertisement record class is
undefined. **Gaps G-6, G-7, G-8.** Formalising the Q-8 answer is the
programme's RA-FED:5 outcome; this tranche records the recovered minima only.

---

## 5. Source Dispositions

Classification per R-3: Accepted / Modified / Rejected / Deferred, with
rationale. These are the Executor's recommendations pending the Authority's
WS-1 review determination.

### 5.1 Accepted (Applicable Decisions — carried into the input set)

| Source | Grade | Rationale |
|---|---|---|
| ADR-0093 (+ amendment, Ratified 2026-10-01) | Executed authority | Registry = Host-owned authority; registry never a fourth layer; Registry/Resolution split; single registry owner REQUIRED; P10 duplicate/shadow registries anti-pattern. Direct architecture input to D-1/D-2. |
| ADR-0097 (Ratified, AD-ECOS-C-R3, 2026-10-21) | Executed authority | RegistryHub = composite resolution substrate; H1–H13; NOT registry-of-registries/discovery/registration host; no register/unregister. Governs how the reference implementation is read (RA-P1). |
| ADR-0100 (Ratified) | Executed authority | Ten identity categories; Registry Identity = `namespace/name@version`; identity access host, never authority; freeze-based deterministic identity. Primary input to D-3. |
| ADR-0105 (Ratified) | Executed authority | Trust consumes evidence, never creates it; governance never rewrites provenance. Input to evidence model. |
| ADR-0142 (Ratified) | Executed authority | Logical Unity / Physical Distribution; fabric routes, does not decide; Registry federation preserves ownership + meaning; Registry Artefacts = first-class Mesh Artefacts. Input to Q-8 shared minima. |
| ACA-10 act + addenda (executed 2026-11-18) | Executed authority | Resolution failure doctrine D-1..D-7; PSU-006.16–.18 and PSU-007.15 affirmed. Input to resolution/availability model. |
| Identity–Locator–Discovery layered model (reconciliation) | Reconciliation record | The converged reconciliation answer; consistent with ratified ADR-0100/0142. Accepted as architecture input at reconciliation grade. |
| IA-03 Address → Reference → Record; RegistryHub = Addressability Boundary | Reconciliation record | Consistent with ratified identity doctrine; accepted as input. |
| IA-04 Discovery is Query (registry-mode filter set) | Reconciliation record | Consistent with fail-closed discovery doctrine; accepted as input. |
| IA-09 single distributed fabric, mesh authority | Reconciliation record | Consistent with ADR-0142; accepted as input. |
| PSU-006.16–.18, PSU-007.15 | Advisory, affirmed by ACA-10 | Accepted at the grade of the affirming act. |
| RD-6 persisted-records + projections model | Advisory (PSU-006) + reconciliation | Strongest recorded Q-1 answer; accepted as the working architecture input for D-1. |
| DEMO-ALIGNMENT truthfulness corrections (501 not_implemented; convergence-matches-evidence) | Programme record (EXECUTED) | Design truthfulness constraints; accepted as input. |
| ADR-0002..0007, 0018–0027, 0028–0032 core content (see 5.2 for status caveat) | Proposed-but-authoritative | Content largely implemented and consumed by ratified ADRs; accepted as de facto authoritative content. |

### 5.2 Modified (content carried, framing corrected)

| Source | Modification | Rationale |
|---|---|---|
| ADR-0001 (Runtime Registry Hub Architecture) | **Modified by ADR-0097** — hub framing superseded; never annotated | ADR-0097 redefines the hub's architectural role; ADR-0001 remains the ownership anchor (cited by ADR-0093) but its framing must be read through 0097. |
| ADR-0002..0040 (Proposed cluster) | **Modified — status reconciliation required** | Content authoritative de facto (implemented, consumed by ratified ADRs 0041–0045, 0093, 0097, 0100, 0102); status "Proposed" is drift, not defect of content. The specification must not inherit the status ambiguity. Highest-value disposition in the cluster. |
| ADR-0008 (federation readiness, `local_wins` default) | **Modified — superseded conceptually by ED-29 direction** | Open status; concept moved on; retained only as historical constraint evidence. |
| ADR-0006 (semver, compatibility) | **Modified where interacting** with sutarti same-major rule and Capability-vs-Plugin compatibility (open per ADR-0102 ×3 reaffirmation of deprecation semantics) | Reaffirmed core; boundary interactions unresolved (§6 T-8). |
| "Registry family" dual sense | **Modified — must be disambiguated in the taxonomy** | Intra-instance senses (Canonical/Runtime/Federation/Provider/Capability) vs cross-system senses (Chorais/Lattice/Synaptic) are different concepts sharing a name; RA-TAX:2 must allocate them (CC-6 work). |
| F-series feasibility "blocked in ratified terms" | **Modified — date-stamped** | Predates ADR-0142 ratification; DF-A is now ratified. Feasibility conclusions carried only with their date. |

### 5.3 Rejected (Outdated Decisions — not carried)

| Source / conclusion | Rationale |
|---|---|
| Absorption federates meaning ("Registry-Becoming-Authority") | Anti-pattern per RD-8; directly contradicts ratified ADR-0142 (federation preserves ownership and meaning) and RA-P4. |
| Named-graph second store | Rejected in source (PSU series E37); superseded by perspective-level access preference. |
| "Type = highest-level classification" (ACX-2 caution) | Rejected as an unexamined assumption; families are expected to become first-class (ACX-2; CC-6). The current RegistryHub organisation must not be projected onto the architecture. |
| Node-defined visibility; per-node semantics variance; in-corpus identity issuance | Rejected external concepts (external-concepts analysis). Consistent with ratified doctrine (fail-closed visibility, shared identity, issuance non-goal). |
| Engine-owned registry paths / fabricated registry output | Retired anti-patterns (ADR-0093 P10, S7, R5); confirmed rejected. |

### 5.4 Deferred (Out-of-scope or unratified — recorded, not commissioned)

| Item | Grade | Deferral basis |
|---|---|---|
| F:10 `distributed-fabric-model.md` (membership, leases, reconciliation pipeline, Multi-Lattice models) | Shared understanding, UNRATIFIED | Deferred pending ratification; consumed by citation only at stated grade. Fabric detail is NOT doctrine. |
| Multi-Lattice topology models (Intra-Mesh / Multi-Surface / Inter-Mesh Federation) | Shared understanding | Deferred (F11-FC9 / F10-FC11); also carries contradiction T-6. |
| ED-29 Registry Family Federation Model | Unresolved Not Scheduled (`.fugue/future/ED-29-registry-family-federation-model.md`) | Deferred to RA-FED:5's authority event; not commissioned here (R-2). |
| DF-B (membership doctrine), DF-C | Uncommissioned — ADR-0142 §8 "neither is commissioned herein" (verified `:8`) | Deferred; implementation authority reserved to successors. |
| Shim series ADR-0009, 0033–0040 | Proposed; X.9–X.10 timeline lapsed; legacy path still live-wired per ADR-0097 | Deferred / Requires Reassessment — no architecture input taken from the shim series. |
| F11-OQ2 (exchange agreement artefact), F10-OQ3 (deployment model) | Open questions | Deferred — multi-estate blockers recorded, not commissioned. |
| F9-FC1 (Discovery/Understanding goal convergence) | Deferred in source | Not a registry concern. |
| Sub-lattice composition (three undetermined readings) | Open in source | Deferred to later programme stages. |
| Federation / replication definition; API design | R-2 non-goals | Deferred to RA-API:4 / RA-FED:5 — recorded as open space (§8), never commissioned by this review. |
| Registry stub estate (merge API stub, MeshPropagation stub) | FCQR-dispositioned to SI-1 Distributed Runtime, "never standalone" | Deferred out of programme — consistent with R-4: FCQR concerns remain FCQR concerns. |

---

## 6. Contradictions and Tensions

The corpus contains the following unresolved tensions. Each is recorded as
open space for the specification (§8); none is resolved by this review —
resolution authority rests with the Authority and later tranches.

| # | Tension | Sources | Impact |
|---|---|---|---|
| T-1 | **Proposed-status drift.** ADR-0002..0040 remain "Proposed" while being implemented and consumed by ratified ADRs; no supersession map exists for the registry cluster (ACA-08 covered 0116–0144 only) | E-3 | The input set must carry their content without inheriting the status ambiguity; programme-level status reconciliation recommended (FCQR disposition territory, not REGISTRY-ARCHITECTURE debt — R-4). |
| T-2 | **Hub "owns" conflation.** F:10 says the shared RegistryHub "owns" definitions; RC-01/RC-10 say ownership = definition-ownership, not custody | E-2, E-5 | The specification must define "owns" precisely; the reconciliation reading (definition-ownership) is the accepted input. |
| T-3 | **"Registry" polysemy — governance vs runtime.** The governance programme registry is descriptive ("The registry is descriptive", REG-2026-11-R1) and never supersedes state; the runtime registry estate is authoritative for local objects | E-4 | The specification must fix one term for each; conflating them corrupts both authority and truthfulness models. |
| T-4 | **Provenance durability.** ADR-0005 immutable-per-entry provenance vs ADR-0100 in-memory hub chains — unreconciled | E-3 | Evidence model (Q-6) must resolve durability explicitly. |
| T-5 | **Trust-level divergence.** 3 vs 4 vs 3-evidenced trust levels across ADR-0018–0022 series | E-3 | Security-gate framing needs one canonical level set. |
| T-6 | **Multi-Lattice models assume a shared RegistryHub** while REGISTRY-ARCHITECTURE treats RegistryHub as the implementation being superseded | E-5 vs RA-P1 | Unreconciled; RA-FED:5 must resolve how the shared-surface objective maps onto the Multi-Lattice models — after those models are ratified. |
| T-7 | **Three category vocabularies.** RegistryCategory enum (8) vs Chorais hub built-ins (11) vs sutarti families (11) | E-4 (SAC-5) | Taxonomy input, not architecture defect — RA-TAX:2's raw material. |
| T-8 | **Compatibility semantics divergence.** Canonical CompatibilityPolicy vs sutarti same-major/minor≥ rule; Capability-vs-Plugin-vs-ADR-0006 interaction open per ADR-0102 | E-3, E-4 | The object/compatibility contract must reconcile; recorded as open space. |
| T-9 | **Five resolution regimes inconsistent** (RC-04/RC-05) | E-2 | Resolution state model needs one canonical set; ACA-10 doctrine constrains the answer. |
| T-10 | **Register vs Registry terminology collision.** The 43-class knowledge Register vs the Registry | E-2 | Naming disambiguation required in the specification. |
| T-11 | **ED-30 addressability boundary unowned.** Wildcards = discovery not addressability; contextual resolution fails closed mesh-wide; the boundary between registry-addressing and discovery has no recorded owner | E-1 | Open space for D-3/RA-FED:5. |
| T-12 | **Distributed-tier activation owner unrecorded** (REGISTRY-ARCHITECTURE vs SI-1) | E-4 | Recorded for the Authority's attention; per R-4 the FCQR disposition stands unless the Authority rules otherwise. |
| T-13 | **Dangling normative locators.** ADR-0010..0040 cite missing `docs/specs/registry/*`; specs live only in `archive/fugue_docs/` | E-3 | Corpus usable but citation integrity is degraded; noted, not repaired here (B9 additive baseline). |
| T-14 | **Convergence is polysemous.** ECOS-A code canonicalisation vs ECOS-F mesh knowledge re-evaluation ("Lattice does not perform conflict resolution — it performs knowledge re-evaluation") | E-4, E-5 | The programme's registry-convergence-v1 (RA-FED:5) must fix its sense. |
| T-15 | **Sub-lattice composition undetermined** (three readings) | E-5 | Deferred with the Multi-Lattice models. |

---

## 7. Architecture Inputs Accepted

The distilled input set for `registry-core-v1.md`, `registry-object-v1.md`,
`registry-identity-v1.md`, and the remainder of the programme. This is the
CC-1 payload — **pending Authority acceptance** (§0 note).

### AI-A Identity (→ D-3)

1. Registry Identity is `namespace/name@version`, version part of identity
   (ADR-0100, ratified — verified).
2. Identity properties: globally unique, immutable, opaque, locally
   generatable; central allocation prohibited; identity-before-persistence;
   runtime boundaries never appear in identifiers (PSU series, advisory).
3. Identity ≠ Locator ≠ Discovery Expression; locator never defines ownership,
   authority, or meaning; Address → Reference → Record; RegistryHub is the
   Addressability Boundary (reconciliation, consistent with ratified doctrine).
4. Identity issuance is a validation-only boundary today; issuance is an
   explicit non-goal (F10-OQ1/FC8 gate).
5. Ten identity categories exist with Registry Identity as one (ADR-0100).

### AI-B Object model (→ D-2)

6. Registry artefacts are persisted records from which runtime projections are
   constructed; collections are logical, not storage (PSU-006, advisory).
7. Generic records + canonical operations + contract-driven behaviour
   (PSU series, advisory).
8. Object shape candidates: RegistryEntry schema (ADR-0002, de facto),
   sutarti claim envelope (implementation), PSU generic record (advisory) —
   to be reconciled, not inherited.
9. The Registry/Resolution split holds: registry answers what exists / where /
   admissible / referable; resolution is engine capability (ADR-0093, ratified).
10. References carry `{ContractType, RecordId}` identity-only; reference
    classes identity / locator / registry / discovery are distinct (PSU-007).

### AI-C Core concept classifications (→ D-1)

11. Authority: **core** (RD-3; ratified ADR-0093/0097/0142).
12. Evidence: **core** (RD-4; ratified ADR-0105; durability tension T-4 open).
13. Lineage: **core**, relational not lifecycle (RD-5).

### AI-D Governance and truthfulness constraints (→ D-1)

14. RegistryHub = composite resolution substrate, not registry-of-registries,
    not discovery surface, not registration host (ADR-0097, ratified).
15. Registry ownership is singular and Host-owned; no duplicate/shadow
    registries (ADR-0093, ratified).
16. Trust consumes evidence, never creates it; governance never rewrites
    provenance (ADR-0105, ratified).
17. Resolution MAY degrade per policy; discovery/visibility/governance/access
    fail closed; degraded outcomes are identifiable (ACA-10, executed).
18. Loud typed failure; no fabrication; convergence reports no evidence rather
    than fabricating values (DEMO-ALIGNMENT, EXECUTED; implementation-observed).
19. The governance programme registry is descriptive and never supersedes
    state (REG-2026-11-R1) — distinct from the runtime registry estate (T-3).

### AI-E Surface and federation minima (→ Q-8, feeding RA-FED:5 later)

20. Families keep meaning and authority local; a federated registry is a
    locator surface ("where" only); absorption-federates-meaning is rejected;
    single-ownership taxonomy; one owning registry per category entry per level
    (advisory/pre-concern, consistent with ratified doctrine).
21. Registry federation preserves ownership and meaning; Registry Artefacts are
    first-class Mesh Artefacts; fabric routes, does not decide; no authority
    federation; trust evaluated at use, never cached (ADR-0142, ratified).
22. The entrypoint role is architectural; the hub component is mechanics
    (topology analysis, advisory).
23. Discovery is Query; registry-mode filters are key / namespace / version /
    author / category only; discovery is a distinct fail-closed mode (IA-04).
24. Minimum logical storage categories: Knowledge / Registry / Governance;
    platform contract identical across deployments (PSU-006, advisory).

### AI-F Programmatic constraints

25. RA-P1..P5 bind all synthesis: RegistryHub is the reference implementation,
    not the specification; specification precedes implementation; federation is
    first-class; the logical surface outranks any implementation; language is
    not architecture.
26. FCQR concerns are not inherited debt (R-4/A6); the stub-estate disposition
    to SI-1 stands as recorded.
27. "Recover Decisions not Documents" (R-5) governed extraction and governs
    reuse: later tranches consume this §7, not the underlying corpus, absent
    materially contradicting evidence (R-3 Success Condition).

---

## 8. Gaps — Open-Space Map

Questions the corpus does **not** answer. Recorded as open space only — this
review commissions nothing (R-2).

| # | Gap | Feeds |
|---|---|---|
| G-1 | No formal, implementation-neutral definition of "Registry" exists anywhere in the corpus | D-1 (Q-1) |
| G-2 | No reconciled Registry Object contract — three candidate shapes unreconciled (Q-2) | D-2 |
| G-3 | No ratified minimum participation model (Q-3): implementation-neutral, versionable, extensible contract absent | D-2, RA-API:4 |
| G-4 | Identity issuance unratified; identity retirement un-evidenced | D-3, successor programmes |
| G-5 | ED-30 registry-addressing boundary unowned (wildcards, contextual resolution, addressing-vs-discovery split) | D-3, RA-FED:5 |
| G-6 | No ratified federation contract (ED-29 Unresolved Not Scheduled) | RA-FED:5 |
| G-7 | Cross-family reference semantics unowned | RA-TAX:2 / RA-REL:3 |
| G-8 | Family advertisement record class undefined | RA-TAX:2 |
| G-9 | Discovery-expression grammar undefined | RA-API:4 |
| G-10 | Registry family dual sense unresolved (intra-instance vs cross-system) | RA-TAX:2 (CC-6) |
| G-11 | Compatibility model interaction (Capability / Plugin / ADR-0006 / sutarti rule) unresolved | D-2, RA-API:4 |
| G-12 | Provenance durability unresolved (T-4); resolution state set unreconciled (T-9) | D-2, RA-FED:5 |
| G-13 | No supersession map for the registry ADR cluster; status drift T-1 unresolved | Programme-level (Authority attention) |
| G-14 | Claim envelope has no recorded schema; distributed-tier activation owner unrecorded (T-12) | Successor programmes / Authority attention |
| G-15 | PSU-003 absent from the series (inventory verified §2.1) | Corpus integrity note only |

---

## 9. Verification Posture

**Personally verified this session (direct file reads/greps/listings):**

1. `platform-decisions/` directory inventory — 12 files, PSU-003 absent (§2.1).
2. ACA-10 authority determination + execution record locations; executed
   2026-11-18; addendum-only write scope naming ADR-0126/0129/0133 and
   PSU-006/PSU-007 (§2.2).
3. ADR-0100 Registry Identity row: `namespace/name@version`, authority
   "not the hub — RH-7" (`docs/adr/ADR-0100-architectural-identity-model.md:70–72`).
4. ADR-0093 amendment status ACCEPTED/RATIFIED 2026-10-01 and "Registry
   ownership belongs to Host" (`docs/adr/ADR-0093-amendment-review-registry-ownership.md:5–9, :32`); layer-model invariance and single-registry-owner property confirmed in the main ADR text.
5. ADR-0097 status "Ratified — AD-ECOS-C-R3, 2026-10-21"
   (`docs/adr/ADR-0097-registryhub-architectural-role.md:3`).
6. ADR-0142 DF-B/DF-C "neither is commissioned herein"
   (`docs/adr/ADR-0142-distributed-fabric-foundations.md:8`).
7. Registry-families pre-concern analysis status block: "Pre-Registration
   Analysis / NOT an ADR / NOT an Authority Act" (L7–16).
8. ADR-0002 "Status: Proposed" (`:7`).
9. `sutarti/registry/distributed.py` EXTENSION LAYER / does-NOT-replace
   framing (L100–106); `None` convergence with no peer evidence (L126–130).
10. PSU-002 "Record Identity"/"RecordId" (L273, L278).

**Relayed from read-only extraction passes (cited as given, not re-verified
line-by-line):** all other citations in §§3–8. Every such claim carries its
source grade per §1.3, and §7 items 1, 4, 6, 7, 14, 15, 16, 17, 21 — the
load-bearing ratified/executed set — are covered by the verified list above.
Any relayed citation promoted to load-bearing status by the Authority's review
should receive a targeted spot-check before CC-1 acceptance is recorded.

**Known corpus-integrity caveats carried forward:** dangling normative
locators (T-13), no registry-cluster supersession map (T-1), PSU-003 absence
(G-15). None blocks use of this review as the input set; all are recorded
rather than repaired (B9 additive baseline; historical records protected).

---

```text
END OF ARTEFACT

registry-architecture-corpus-review-v1.md
RA-CORE:1 deliverable D-4 — SUBMITTED for WS-1 Corpus Review Submission
Next authority event: WS-1 Corpus Review Submission review determination
```
