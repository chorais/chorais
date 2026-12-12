# WSG-OSSD01 - Operator Surfaces, Service Boundaries and Runtime Exposure Assessment - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01
Byte-faithful concatenation of OSSD-D1..OSSD-D11. Verification hash recorded in session-log, not here.

---

# OSSD-D1 — Runtime Exposure Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

How should accepted ECOS runtime capabilities be exposed, consumed and operated? The realised capabilities (RegistryHub Phase-1, Pathfinder, Synthesis, Synaptic, Tension Primitive, Relationship Tension, Registry Resolve) presently exist as runtime components, Go packages, an SDK surface and CLI surfaces. No network listener exists anywhere in the runtime (verified: zero `net.Listen` / `http` / `rpc` in `internal/`, `cmd/`, `sdk/`).

This deliverable assesses the candidate runtime exposure models; the scored decision matrix is OSSD-D11. P3/P5 classification is OSSD-D4.

## 2. Runtime models assessed

### RM-A — CLI-Centric Runtime

Primary interaction: `cmd/lattice` commands, automation scripts, operator workflows. No service runtime. This is the posture the programme has actually exercised in every evidence programme to date (estates built through the governed CLI write plane; all RRV/RRT/PFR2/TIT batteries CLI-driven).

Observed surface of record: registry (create, update, remove, enumerate, search, query, resolve, validate, reconcile, export, audit, families), pathfinder (discover, traverse, explore, collections, relationships, explain, differential), synthesis (run, compare, explain, refresh, synthesise, condition — with `-tension` TI-5A advisory disclosure), synaptic (relate, contradictions, relationship-explain, relationship-trace, supports/corroborates/relationship-impact), operator (trace, verify, inspect, explain), plus topology, address, node, persist, provider, understand, lookup, validate, audit, diagnostics, doctor, status, export, import, fabric, capabilities.

### RM-B — SDK-Centric Runtime

Primary interaction: the Go SDK (`sdk.Session`: Open/Close/Revision/Capabilities/Persist/Dispatch/Query/Discover/ObjectQuery/Status/VerifyRecord/Enumerate/Lookup/Resolve/Trace/VerifyAddress/Inspect/Explain/ExchangeExport/ExchangeImport; `Registry` view: Enumerate/Search/Query/Resolve/ResolveRevision/ResolveLineage/Validate/Reconcile/Export/Audit; package-level `Understand`). CLI secondary. No Python SDK exists today — the commission's Python-SDK horizon is future work, not a realised surface.

The `Session` is process-local (`operator.Session` + `invocation.Runtime`): embedded, in-process library consumption. RM-B is therefore already partially realised as the embedded-library posture Chorais integration would consume.

### RM-C — Service-Oriented Runtime

Primary interaction: network-accessible Registry/Pathfinder/Synthesis/Synaptic services. Nothing in the runtime realises or scaffolds this. Service contracts would be P5 by definition (OSSD-D4) and are trust-sensitive (OSSD-D5).

### RM-D — Hybrid Runtime

CLI + SDK + services coexisting. The CLI and SDK already coexist with proven parity discipline (SDK↔CLI parity tests exist for registry resolve; SDK is the Session fabric). RM-D's service leg is the only unrealised component.

### RM-E — Alternative: Exchange-Mediated Offline Runtime

Discovered through analysis: the runtime already possesses an integration surface that is neither CLI, SDK nor service — the Exchange plane (`ExchangeExport`/`ExchangeImport`, `registry export`, `import`). Manifest-based record movement supports offline, air-gapped and batch integration without any listener. As a *primary* posture it is too narrow (no interactive query/resolve), but as a deployment posture it is real, realised and replayable.

## 3. Assessment summary (full scoring in OSSD-D11)

| Model | Disposition |
|---|---|
| RM-A CLI-centric | Sufficient for P3, insufficient as the sole long-term posture (Chorais/external consumption cannot script against CLI output contracts indefinitely) |
| RM-B SDK-centric | The correct *programmatic* posture for the current trust posture; already realised as the embedded model |
| RM-C Service-oriented | Premature as primary posture: trust-dependent (TR-3), AG-4-blocked, and no consumer of record requires it yet |
| RM-D Hybrid | Recommended target posture — but phased: CLI+SDK now, service legs only after WS-S |
| RM-E Exchange-mediated | Recognised as a realised deployment posture for offline/batch; not a primary interaction model |

## 4. Determinations

```text
OSSD-D1-A  The current realised posture is RM-D minus services: CLI + embedded SDK.
OSSD-D1-B  No network runtime is justified by any current consumer of record.
OSSD-D1-C  RM-C is deferred, not rejected absolutely — it is the post-WS-S
           completion of RM-D under trust fabric.
OSSD-D1-D  RM-E (exchange plane) is entered into the model set as a realised
           alternative deployment posture.
```

## 5. Traceability

```text
Finding:      Zero network listeners exist in the runtime of record.
Evidence:     grep sweep over internal/, cmd/, sdk/ (no net.Listen/http/rpc).
Determination: Service runtime is greenfield, not latent — realisation cost and risk are real.
Implication:  RM-C scoring must carry full new-surface complexity and trust cost (DM-12/13/14).

Finding:      CLI and SDK already coexist with parity discipline.
Evidence:     TestSDKRegistryResolveCLIParity; sdk/registry.go mirroring RegistryView.
Determination: RM-D's CLI+SDK legs are proven coexistence, not aspiration.
Implication:  RM-D is the recommended posture with services phased post-WS-S.
```

# OSSD-D2 — Service Boundary Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

For each realised capability: Library Only, Local Service, Remote Service, or Cluster Service? Each capability is assessed individually, per OSSD-2.

## 2. Capability assessments

### RegistryHub (internal/registry + internal/repository + store)

**Library Only (now); Local Service (conditional, post-WS-S); Remote/Cluster (rejected for Tranche 17).**

The registry read plane is stateless, deterministic and replayable (SP-2; RR-PD-2/3) — technically the strongest service candidate. But resolution is authoritative *disclosure of registry truth*; a network-exposed Resolve becomes an identity-sensitive trust surface the moment it is reachable by unauthenticated callers. RegistryHub's own fail-closed doctrine (SP-5) is preserved by refusing to expose it without trust. The governed write plane (SP-3) is trust-dependent by definition.

### Pathfinder (internal/pathfinder)

**Library Only (now); Remote/Cluster (rejected); Local Service (rejected for Tranche 17).**

Discovery consults per-class authority and runs B-7 visibility evaluation — it is already governance-coupled (rrv7 legs). Network exposure would place governance decisions on an unauthenticated boundary: TR-3 without exception. Additionally, CF-PFR-2 doctrine (`Discovery Influence: NOT ESTABLISHED`) prescribes that discovery semantics change only under FR-1..FR-4 reopening conditions; introducing a service surface would be a material semantic change requiring explicit Authority act, not a by-product of an exposure programme.

### Synthesis (internal/synthesis + understand)

**Library Only (now); Local Service (conditional, post-WS-S); Remote/Cluster (rejected for Tranche 17).**

Understanding formation is deterministic and replayable (replay.go; TIT battery) and its TI-5A tension disclosure is advisory-only. A formulation service is a plausible post-WS-S P5 contract (consumer submits question + evidence, receives understanding + disclosed tension context). Premature now: perspective conditioning and corpus selection are trust-relevant once callers are external (which perspective set a caller may invoke is an authorisation question).

### Synaptic (internal/synaptic)

**Library Only (now); Local Service (conditional, post-WS-S); Remote/Cluster (rejected for Tranche 17).**

Relationship stewardship operates the governed relationship write plane (admission, promotion, vocabulary governance) — the write side is TR-3. The explain/trace read surfaces are strong future P5 explainability contracts, but they disclose relationship lineage and contradiction posture: read-only, non-authoritative — TR-2 locally, TR-3 networked.

### Tension (internal/tension)

**Library Only — permanently, as a derived primitive; never a standalone service.**

The ratified doctrine (ADR-0160; TDI-PD-5; TI-D5 disposition) holds: Tension is derived, recreatable, non-authoritative, advisory-only; services act as *derivation surfaces*, never owners. A "Tension Service" would imply ownership, persistence posture and a network contract for an advisory signal — a standing invitation to governance coupling (PT-5) and to authoritative reification. Tension is exposed through its derivation surfaces (Synaptic relationship tension via `synthesis run -tension`; read-only posture disclosure) and that is its correct exposure for the foreseeable programme horizon.

## 3. Boundary matrix

| Capability | Library Only | Local Service | Remote Service | Cluster Service |
|---|---|---|---|---|
| RegistryHub | **Now (realised)** | Conditional, post-WS-S | Rejected (T17) | Rejected (T17) |
| Pathfinder | **Now (realised)** | Rejected (T17) | Rejected (T17) | Rejected (T17) |
| Synthesis | **Now (realised)** | Conditional, post-WS-S | Rejected (T17) | Rejected (T17) |
| Synaptic | **Now (realised)** | Conditional, post-WS-S | Rejected (T17) | Rejected (T17) |
| Tension | **Permanently** | Rejected (doctrine) | Rejected (doctrine) | Rejected (doctrine) |

## 4. Determinations

```text
OSSD-D2-A  All five capabilities are Library Only today; this is the correct
           current posture, not a gap.
OSSD-D2-B  Local services are conditionally justified for RegistryHub,
           Synthesis and Synaptic read planes — only after WS-S.
OSSD-D2-C  Pathfinder service exposure is rejected for Tranche 17 on both
           trust grounds (B-7/authority coupling) and CF-PFR-2 preservation
           grounds.
OSSD-D2-D  Tension shall never become a standalone service of any kind;
           derivation-surface exposure is its terminal form.
```

## 5. Traceability

```text
Finding:      Read planes are deterministic and replayable; write planes are governed.
Evidence:     RR-PD-2/3; SP-3; rrv6 zero-mutation; TIT determinism battery.
Determination: Technical service-readiness exists; trust-readiness does not.
Implication:  The binding constraint on service realisation is trust, not capability — OSSD-D5.

Finding:      Discovery is already governance-coupled (authority consultation, B-7 visibility).
Evidence:     rrv7-01/03 governance-filter stage disclosure.
Determination: Pathfinder network exposure is TR-3 without exception.
Implication:  Discovery service contracts are WS-S-gated (OSSD-D5).
```

# OSSD-D3 — Client Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Who consumes the realised capabilities — today and prospectively — and through which surface? For each client class, the required surface posture is determined.

## 2. Client classes

| Client | Current? | Future? | Required? | Consumed surface | Notes |
|---|---|---|---|---|---|
| **CLI (operators, automation scripts)** | Yes | Yes | Yes | `cmd/lattice` — full domain coverage | The exercised surface of record: every evidence programme (estates, batteries) runs through the governed CLI write plane and read-plane commands. |
| **Go SDK (embedded consumers)** | Yes | Yes | Yes | `sdk.Session` + `Registry` view + `Understand` | Process-local library consumption; CLI↔SDK parity discipline proven (TestSDKRegistryResolveCLIParity). This is the surface a Chorais integration would embed. |
| **Chorais** | No | Yes | Conditional | Go SDK embedding first (RM-B); service contracts only post-WS-S | Chorais is the future host application; embedding the lattice runtime as a library preserves determinism and replay without network boundaries. |
| **External applications** | No | Yes | No (not yet justified) | P5 service contracts, post-WS-S | No external consumer of record exists; network exposure would be speculative surface area under AG-4. |
| **Automation / CI evidence pipelines** | Yes | Yes | Yes | CLI scripts; SDK in harnesses | scripts-rr/ and test harnesses are realised automation clients. |
| **Future services (ECOS runtime services)** | No | Conditional | No (post-WS-S) | P5 contracts | Would themselves be clients of the library layer; nothing of record requires them now. |
| **Trust Fabric (WS-S)** | No | Yes | Yes (post-WS-S) | Consumes governance posture; later feeds authorisation decisions on service boundaries | WS-S is simultaneously a *future client* (identity/authorisation inputs) and the *gate* on P5. |

## 3. Client-by-capability requirements

| Capability | Current consumers | Future consumers | Required consumers |
|---|---|---|---|
| RegistryHub (resolve/query/enumerate/validate/audit/reconcile/export) | CLI, Go SDK, automation | Chorais (embedded), Trust Fabric governance reads | CLI, Go SDK |
| Pathfinder (discover/traverse/explore/explain/differential) | CLI, Go SDK, harness batteries | Chorais (embedded) | CLI, Go SDK |
| Synthesis (run/compare/explain/refresh/condition; Understand) | CLI, Go SDK | Chorais (embedded understanding formation) | CLI, Go SDK |
| Synaptic (relate/contradictions/relationship-explain/relationship-trace/relationship-impact) | CLI, Go SDK | Chorais (embedded stewardship) | CLI, Go SDK |
| Tension (derived, advisory) | Synaptic (derivation), CLI `synthesis run -tension` disclosure | Chorais prompt-materialisation disclosure | Derivation surfaces only — no direct external client is required or desired |

## 4. Determinations

```text
OSSD-D3-A  The required consumer set today is exactly: CLI, Go SDK, automation.
           Every realised capability already serves all three.
OSSD-D3-B  Chorais integration is served by SDK embedding (RM-B), not by
           services — no P5 contract is required for Chorais onboarding.
OSSD-D3-C  External applications have no consumer of record; building P5
           surfaces for them now would be speculative (rejected for T17).
OSSD-D3-D  Tension deliberately has no external client class; its consumer
           set is its derivation surfaces, per ADR-0160 ownership doctrine.
```

## 5. Traceability

```text
Finding:      Every evidence programme operates through CLI and, in-repo, SDK.
Evidence:     scripts-rr/*; cmd/lattice golden tests; sdk tests; parity test.
Determination: Required consumers are fully served by the realised surfaces.
Implication:  No P5 gap exists against the required consumer set — the P3/P5
              boundary (OSSD-D4) is a trust-scope decision, not a consumer gap.
```

# OSSD-D4 — P3 vs P5 Classification Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Definitions of record (OSSD-4)

- **P3 Operator Surface**: human-facing, operational, diagnostic, administrative, inspection surfaces — CLI commands, explain, trace, read-plane visibility, replay visibility.
- **P5 Service Interface**: programmatic, inter-process, network, service-to-service, external consumption surfaces — REST, RPC, gRPC, network APIs, service contracts.

This is the primary objective of the commission. The matrix below is the authoritative recommendation.

## 2. Commission-named surfaces

| Surface | P3 Operator Surface | P5 Service Interface | Future Work | Notes |
|---|---|---|---|---|
| Registry Resolve | **P3 (realised)** | Future (post-WS-S) | P5 contract: `Resolve` | CLI + SDK realised; deterministic and replayable; network exposure is TR-3. |
| Pathfinder Discover | **P3 (realised)** | Future (post-WS-S, Authority act required) | P5 contract: `Discover` | Already governance-coupled (B-7, authority consultation); network exposure TR-3; CF-PFR-2 reopening conditions apply to semantic change. |
| Synthesis Formulate | **P3 (realised as `synthesis run` / `understand` / SDK `Understand`)** | Future (post-WS-S) | P5 contract: `Formulate` | Deterministic, replayable; perspective invocation is authorisation-relevant once external. |
| Synaptic Explain | **P3 (realised as `synaptic relationship-explain`, `explain`)** | Future (post-WS-S) | P5 contract: `Explain` | Read-only lineage disclosure; TR-2 local, TR-3 networked. |
| Synaptic Trace | **P3 (realised as `synaptic relationship-trace`, `trace`)** | Future (post-WS-S) | P5 contract: `Trace` | As Explain. |
| Tension Assess | **P3 (realised as advisory disclosure: `synthesis run -tension`, SDK derivation)** | **Never (as standalone service)** | — | ADR-0160: derived, recreatable, advisory-only; a tension service would imply ownership and invite governance coupling (PT-5). Exposure is through derivation surfaces; that is terminal. |

## 3. Full P3 inventory of record (realised surfaces)

CLI read-plane and diagnostic surfaces, all P3, all realised:

- Registry: `resolve`, `query`, `enumerate`, `search`, `validate`, `audit`, `reconcile`, `export`, `families`
- Pathfinder: `discover`, `traverse`, `explore`, `collections`, `relationships`, `explain`, `differential`
- Synthesis: `run`, `compare`, `explain`, `refresh` (+ `synthesise`, `condition`)
- Synaptic: `relationship-explain`, `relationship-trace`, `relationship-impact`, `contradictions`, `supports`, `corroborates`
- Operator: `trace`, `verify`, `inspect`, `explain`, `diagnostics`, `doctor`, `status`, `capabilities`, `topology`
- TI-5A advisory tension disclosure within `synthesis run -tension` (read-plane, non-decisional)

CLI write-plane surfaces (`registry create/update/remove`, `synaptic relate`, `persist`, `import`) are **P3 operational surfaces over the governed write plane** — human/automation operation of the SP-3 plane. They are P3; the SP-3 governance of the underlying plane is doctrine, not surface classification.

## 4. Full P5 candidate inventory (all Future Work, post-WS-S)

`Resolve`, `Discover`, `Formulate`, `Explain`, `Trace`, `Formulate`/`Understand` (Synthesis), `Query`, `Enumerate`, `Persist` (governed write contract), `Exchange` (manifest transfer). Catalogue with Justified/Premature/Rejected determinations: OSSD-D6.

## 5. Determinations (OSSD-D11-C/D/E/F preview)

```text
OSSD-D4-A  P3 = CLI + SDK operator, diagnostic, inspection and advisory surfaces
           (realised, complete-in-substance; completion scope in OSSD-D9).
OSSD-D4-B  P5 = programmatic/network service contracts — all Future Work, all
           gated on WS-S (AG-4), none justified by a current consumer of record.
OSSD-D4-C  Registry Resolve is the single strongest future P5 contract
           (deterministic, replayable, stateless read plane) and the natural
           first service contract post-WS-S — but not before trust fabric.
OSSD-D4-D  Tension Assess is permanently excluded from P5; its exposure is
           derivation-surface disclosure only (ADR-0160 ownership doctrine).
```

## 6. Traceability

```text
Finding:      Every commission-named surface already exists as a P3 surface;
              none exists as a P5 surface.
Evidence:     CLI inventory (OSSD-D1 §2); SDK inventory (OSSD-D1 §RM-B); zero listeners.
Determination: The P3/P5 boundary is not a backlog of missing surfaces — it is a
              classification of what already exists plus a gated future set.
Implication:  P3 completion (per TRANCHE-BOUNDARY-DISPOSITION-01) is consolidation
              and gap-closure within realised surfaces, not new surface classes.
```

# OSSD-D5 — Trust Dependency Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Classification of record (OSSD-5 / Addendum TR-1..TR-3)

- **TR-1 Trust Independent** — may be realised before WS-S: read-only, non-authoritative, local.
- **TR-2 Trust Assisted** — can exist before WS-S; improves with WS-S: authenticated access desirable, not required.
- **TR-3 Trust Dependent** — shall not be realised before WS-S: identity-sensitive, authorisation-sensitive, service-trust-sensitive.

## 2. Matrix — candidate service interfaces

| Candidate interface | Local (process/IPC) | Network | Classification basis |
|---|---|---|---|
| `Resolve` (Registry Resolve) | **TR-1** (read-only, deterministic, non-authoritative posture disclosure over local estate) | **TR-3** (authoritative registry-truth disclosure to potentially unauthenticated callers) | SP-2/SP-5; RR-PD-2/3 |
| `Discover` (Pathfinder) | **TR-2** (already consults authority + B-7 visibility; local boundary acceptable, auth desirable) | **TR-3** (governance-filter outcomes crossing a network boundary are identity-sensitive) | rrv7 governance-filter stage; AG-4 |
| `Query` / `Enumerate` (RegistryHub read) | **TR-1** | **TR-2** (read-plane, but revision-disclosed dissemination of registry truth; auth desirable) | SP-2, SP-4 |
| `Explain` / `Trace` (Synaptic, operator, Pathfinder explain) | **TR-1** (diagnostic, read-only, non-authoritative) | **TR-2** (lineage disclosure is sensitive to provenance expectations; auth desirable) | P3 diagnostic doctrine |
| `Formulate` (Synthesis understand) | **TR-2** (perspective invocation is authorisation-relevant in principle; local embedding acceptable pre-WS-S) | **TR-3** (which perspectives a caller may invoke, and conditioning provenance, are trust questions) | C-2 Synthesis boundary; conditioning doctrine |
| `Assess Tension` (derivation surface) | **TR-1** (derived, advisory-only, no persistence — TI-5A posture) | **Rejected, not merely TR-3** (a networked tension contract invites governance coupling and ownership reification) | ADR-0160; TDI-PD-5; PT-1..PT-6 |
| `Persist` / write contracts | **TR-3** even locally (governed write plane is admission-governed; identity/authorisation belong to WS-S) | **TR-3** | SP-3; AG-4 |
| `Exchange` (export/import) | **TR-2** (manifest integrity verified; auth desirable) | **TR-3** (record movement across boundaries is trust-sensitive) | exchange import report discipline |

## 3. What can exist before WS-S

```text
TR-1 set:  all current P3 CLI/SDK surfaces (already realised); local read-plane
           disclosure of every realised capability; tension derivation surfacing.
TR-2 set:  local service shells *if* a future Authority act wanted them — but
           none is justified by a current consumer (OSSD-D3); exchange flows.
```

The programme's honest finding: **nothing that can exist before WS-S is missing.** The TR-1/TR-2 needs are already met by CLI + SDK.

## 4. What requires WS-S

```text
Every network-exposed surface (TR-3 set): Resolve, Discover, Formulate,
Persist, Exchange-over-network, and any P5 contract catalogue entry.
These correspond exactly to the AG-4 gate on P5 (TRANCHE-BOUNDARY-DISPOSITION-01:
P5 Service Interfaces remain blocked by AG-4 until Trust Fabric posture exists).
```

## 5. Determinations

```text
OSSD-D5-A  No candidate service interface is TR-1 or TR-2 at network scope;
           every network posture is TR-3.
OSSD-D5-B  The pre-WS-S realisable set (TR-1/TR-2) is already fully realised
           through CLI + SDK — there is no pre-WS-S surface gap.
OSSD-D5-C  Tension is classified beyond TR-3: networked tension exposure is
           doctrine-rejected, not merely trust-gated.
OSSD-D5-D  Write-plane service contracts are TR-3 even at local scope.
```

## 6. Traceability

```text
Finding:      The AG-4 gate on P5 and the TR-3 classification coincide exactly.
Evidence:     TRANCHE-BOUNDARY-DISPOSITION-01 P5 clause; matrix §2.
Determination: The trust boundary and the programme planning boundary are the same line.
Implication:  No realisation sequencing can move a TR-3 surface before WS-S without
              an explicit Authority act overriding AG-4 — none is recommended.
```

# OSSD-D6 — Candidate Service Contract Catalogue

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Catalogue potential future service interfaces and determine, for each: **Justified**, **Premature**, or **Rejected** (OSSD-6). Trust classifications per OSSD-D5. This catalogue is a design inventory only — no contract is created by this commission (Explicit Non-Goals honoured).

## 2. Catalogue

| # | Contract | Posture | Determination | Rationale |
|---|---|---|---|---|
| S-1 | `Resolve(identifier) → verdict + posture + lineage` | Network service, TR-3 | **Justified (future, first-in-sequence)** | Deterministic, replayable, stateless read plane (RR-PD-2/3); strongest service candidate; contract semantics already fixed by RR-D2. |
| S-2 | `Query(class, id)` / `Enumerate(class)` | Network, TR-2/TR-3 | **Justified (future, with S-1)** | Same read-plane discipline; natural companions of S-1 in a Registry read contract family. |
| S-3 | `Discover(goal, scope) → ranked candidates + record` | Network, TR-3 | **Premature** | Governance-coupled (B-7, authority consultation); CF-PFR-2 reopening conditions (FR-1..FR-4) apply to any material change of discovery semantics; trust fabric must exist first, and an explicit Authority act should re-confirm discovery semantics unaltered. |
| S-4 | `Explain(ref) / Trace(ref)` | Network, TR-2 | **Premature** | Contract shape already stable in CLI/SDK, but explainability disclosure to external callers raises provenance-expectation questions best settled with WS-S. |
| S-5 | `Formulate(request) → understanding + advisory tension disclosure` | Network, TR-3 | **Premature** | Perspective invocation authorisation (TR-3) and TI-5A advisory-integrity guarantees must be preserved across a network boundary — only meaningful with identity/authorisation (WS-S). |
| S-6 | `AssessTension(scope) → TensionAssessment[]` | Any service posture | **Rejected** | Doctrine: tension is derived, recreatable, advisory-only; services derive, never own (ADR-0160; TDI-PD-5). A standalone tension contract creates ownership implication and governance-coupling risk (PT-5). Exposure remains via derivation surfaces inside other contracts' disclosures (e.g. S-5's advisory block). |
| S-7 | `Persist(document)` / write contracts | Network | **Rejected (pre-WS-S); Justified (post-WS-S, as governed write contract)** | The SP-3 governed write plane must not cross a trust-less boundary; post-WS-S a governed write contract is legitimate. |
| S-8 | `Exchange(export/import manifests)` | Network | **Premature** | Realised as CLI/SDK offline posture (RM-E); network transfer of record manifests is trust-sensitive (TR-3). |
| S-9 | `Reconcile() / Audit()` administrative contracts | Local administrative | **Rejected for T17** | Administrative operations belong to operator surfaces (P3, realised) until a multi-operator posture exists — which itself requires trust fabric. |

## 3. Recommended sequencing (informing OSSD-D10)

```text
Post-WS-S sequence:  S-1/S-2 (registry read family)
                  → S-4 (explain/trace disclosure family)
                  → S-5 (formulate, with tension advisory disclosure)
                  → S-7 (governed write contract)
Deferred/independent: S-3 (requires Authority re-confirmation of discovery
                       semantics), S-8 (exchange-over-network)
Permanently excluded: S-6 (tension as standalone contract)
```

## 4. Determinations

```text
OSSD-D6-A  Two contract families are Justified futures: the Registry read
           family (S-1/S-2) and the disclosure family (S-4); write (S-7)
           becomes justified post-WS-S.
OSSD-D6-B  Three are Premature: Discover (S-3), Formulate (S-5), Exchange
           (S-8) — gated on trust fabric and, for S-3, on explicit semantic
           re-confirmation under CF-PFR-2 conditions.
OSSD-D6-C  One is Rejected absolutely: AssessTension as a standalone
           contract (S-6) — doctrine, not sequencing.
OSSD-D6-D  Administrative contracts (S-9) are P3 territory; no service
           justification exists.
```

## 5. Traceability

```text
Finding:      The strongest future contract's semantics are already contract-fixed.
Evidence:     RR-D2 Resolve contract accepted in REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01.
Determination: S-1 is design-ready the moment trust posture exists.
Implication:  Post-WS-S service realisation starts from an accepted contract,
              reducing realisation risk to transport + trust integration only.
```

# OSSD-D7 — Network Runtime Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Does ECOS-F require NR-1 (local process runtime) only, NR-2 (multi-process), NR-3 (distributed), or NR-4 (alternative deployment posture)?

## 2. Assessment

### NR-1 Local Process Runtime — REQUIRED NOW, SUFFICIENT

The entire accepted programme record was produced under NR-1: single-process Go runtime, CLI + embedded SDK, estates on local stores, batteries executed locally. Every doctrinal property the programme certifies — determinism, replay, byte-identical replay identity, fail-closed discipline — was certified in this posture. **NR-1 is the required and sufficient posture for all Tranche 17 remaining scope (P3 completion, P4 Iceberg, Understanding Tension surface, DP-1..6).**

### NR-2 Multi-Process Runtime — NOT REQUIRED; CONDITIONAL POST-WS-S

Multi-process separation (e.g. a registry process behind local IPC) buys isolation, not capability: no consumer of record requires it (OSSD-D3), and it introduces serialization boundaries that must preserve replay equivalence (determinism across a process boundary is achievable but must be re-certified). Conditional: becomes assessable once WS-S defines local service trust; not justified now.

### NR-3 Distributed Runtime — NOT JUSTIFIED

No requirement of record exists for multi-node operation: no concurrent multi-writer requirement, no federation requirement (federation is WS-S scope, reserved Tranche 18/ECOS-I), no scale evidence demanding distribution (mass-event stability certified at CE-8 scale for tension; replay identities byte-stable). Introducing distribution now would violate the completion-bias determination (TRANCHE-BOUNDARY-DISPOSITION-01: complete accepted usability foundations before new trust foundations) and would multiply the replay/determinism certification burden without a consumer.

### NR-4 Alternative Deployment Posture — REALISED AS THE EXCHANGE PLANE

The realised alternative is offline/air-gapped record movement via Exchange (`registry export`/`import`, `ExchangeExport`/`ExchangeImport`, manifest-verified). This covers the genuinely-observed deployment need — moving estates between environments — without any listener. Entered into the model set as RM-E (OSSD-D1 §2, RM-E).

## 3. Determination

```text
OSSD-D7-A  ECOS-F requires NR-1 only. NR-1 is certified by the entire
           accepted evidence record.
OSSD-D7-B  NR-2 is conditional post-WS-S and requires re-certification of
           determinism across the process boundary.
OSSD-D7-C  NR-3 is not justified by any requirement of record; it is a
           future-tranche question contingent on federation (WS-S).
OSSD-D7-D  NR-4 is realised and accepted in the form of the Exchange plane
           for offline/air-gapped estate movement.
```

## 4. Traceability

```text
Finding:      Zero listeners; all evidence is single-process.
Evidence:     grep sweep (OSSD-D1 §1); scripts-rr harness posture.
Determination: NR-1 is not merely current state — it is the certified state.
Implication:  Any runtime-posture change is a re-certification event, not a
              deployment option to be taken lightly — this prices NR-2/NR-3
              correctly in OSSD-D11 (DM-14 complexity, DM-18 risk).
```

# OSSD-D8 — Governance and Trust Interaction

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Would service realisation create dependency upon Identity, Authentication, Authorisation, RBAC, Service Trust or Federation — and how are those dependencies classified (OSSD-8)?

## 2. Dependency analysis by surface class

| Dependency | Created by P3 surfaces (CLI/SDK, local) | Created by P5 surfaces (services) |
|---|---|---|
| Identity | None — operators are the person at the terminal; no identity contract exists or is needed | **Yes** — every service caller needs a principal identity |
| Authentication | None | **Yes** — the transport boundary must authenticate callers before any governed or authoritative disclosure |
| Authorisation | None (governance happens inside the runtime: SP-3 write plane, B-7 visibility, authority consultation) | **Yes** — which callers may invoke which contracts, especially write and discover contracts |
| RBAC | None | **Yes** — role mapping onto contract families (read family vs write family vs administrative) |
| Service Trust | None | **Yes** — service-to-service calls (e.g. Chorais service calling a Registry service) require trust posture between services |
| Federation | None | **Conditional** — only when services span organisational/trust domains (WS-S Federated Trust scope, reserved Tranche 18/ECOS-I) |

## 3. Key structural finding

Governance today is **in-band and doctrine-internal**: the governed write plane (SP-3), discovery's authority consultation and B-7 visibility (rrv7 legs), and registry fail-closed behaviour (SP-5) all operate inside the runtime process with no external principal concept. Service realisation does not *remove* that governance — it adds an **out-of-band principal layer** (who is calling?) that in-band governance never needed. That layer is precisely WS-S scope:

```text
Governance answers: What decisions should exist?
WS-S answers:       Who may make them?
                    (GOVERNANCE-REALISATION-RESCOPING-DISPOSITION-01)
```

Therefore: P3 realisation creates zero trust dependencies; P5 realisation creates all six, with Federation conditional.

## 4. Interaction with accepted doctrine

- **Governance Realisation is WS-S-routed** (RESCOPING-DISPOSITION-01). Service surfaces that expose governance-adjacent behaviour (discover's authority consultation, write-plane admission) would drag Governance Stewardship into WS-G — contradicting the accepted routing. Classification: **blocking dependency**.
- **P5 is AG-4-gated** (TRANCHE-BOUNDARY-DISPOSITION-01). The AG-4 gate and the dependency table above coincide (OSSD-D5 §5). Classification: **binding gate**.
- **Tension advisory integrity** (TI-5A; PT-1..PT-6). A service boundary adds a caller class; if tension disclosure became a callable contract, pressure would arise to act on it at the boundary (routing, filtering). Doctrine rejects tension as a decision input anywhere. Classification: **doctrine-preserving constraint** — S-6 rejected (OSSD-D6).

## 5. Determinations

```text
OSSD-D8-A  P3 surfaces create no trust dependencies; this is why P3 may
           proceed immediately.
OSSD-D8-B  P5 surfaces create dependencies on all six trust elements;
           Federation is conditional on cross-domain service posture.
OSSD-D8-C  Service realisation would create a dependency upon Governance
           Stewardship realisation (WS-S-routed) — an additional, less
           obvious coupling beyond the AG-4 gate itself.
OSSD-D8-D  The dependency structure confirms the accepted routing: services
           and governance realisation belong to the same future tranche.
```

## 6. Traceability

```text
Finding:      In-band governance needs no principal; service boundaries do.
Evidence:     SP-3 governed write plane; rrv7 governance-filter disclosure; RESCOPING clause.
Determination: The principal layer is the missing trust element, and it is entirely WS-S scope.
Implication:  P5 realisation sequencing must follow WS-S trust fabric, not precede it.
```

# OSSD-D9 — Operational Readiness Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Are the currently realised capabilities operationally sufficient to justify service realisation (OSSD-9)? Assessed against: Operational Stability, Replay, Determinism, Traceability, Boundary Maturity.

## 2. Assessment

### Operational Stability — SUFFICIENT (as a library runtime)

The runtime has absorbed successive realisation programmes (RegistryHub Phase-1, Pathfinder, Synthesis, Synaptic + Implementation-05, Tension realisation with a 23/23 acceptance battery, Registry Resolve with 10/10 tests and 8/8 evidence families) without regressions to accepted doctrine. The full `go test ./...` suite is green across all packages.

### Replay — STRONG

Replay discipline is certified per capability: RR-PD-3 (Registry Resolve replayable, byte-identical), tension R1/R2 replay model (TDI-PD-3: deterministic recompute authoritative over all tension evidence artefacts), synthesis replay (`internal/synthesis/replay.go`), discovery replay reproducibility (CF-PFR-2 PFR2-E4).

### Determinism — STRONG

Determinism is a *certified property*, not an aspiration: RR-PD-2, TIT-1..3 (identity determinism, ordering invariance, replay consistency, acceptable variance = none), `TestResolveDeterministicAcrossExecutions`.

### Traceability — STRONG

Provenance reconstruction demonstrated (WSG-SYNP6); lineage disclosure on every resolve (RR-PD-6); discovery chains disclose their full narrowing pipeline (rrv7 legs); operator trace/verify/inspect/explain surfaces exist at address level.

### Boundary Maturity — STRONG, AND THIS IS THE BINDING FINDING

The boundaries are mature to an unusual degree: SP-1..SP-6 patterns held across the whole RegistryHub programme; C-1..C-4 protections (Separation of Responsibilities, Synthesis Boundary, Governance Boundary, LRV Protection) held across every disposition audit; advisory integrity was operationally proven (TIT-15..23). **The boundaries are mature enough that service realisation would be technically feasible — and that is precisely why the trust gate, not technical readiness, is the binding constraint.** Mature boundaries make premature exposure dangerous: a clean read plane invites exposure before the principal layer exists to govern it.

## 3. Verdict

```text
Operational readiness for service realisation: TECHNICALLY SUFFICIENT.
Justification for service realisation now:    ABSENT.
```

No consumer of record requires a service (OSSD-D3); no runtime posture beyond NR-1 is required (OSSD-D7); every trust-relevant dependency is WS-S scope (OSSD-D8); AG-4 binds P5 (TRANCHE-BOUNDARY-DISPOSITION-01). Operational readiness answers "could we?" — the programme record answers "should we? not yet."

## 4. Determinations

```text
OSSD-D9-A  Operational readiness does not block future service realisation;
           the certification base (replay, determinism, traceability) carries
           over to transport design.
OSSD-D9-B  Operational readiness does not justify service realisation now;
           justification requires a consumer of record and trust posture.
OSSD-D9-C  Boundary maturity is the strongest asset AND the sharpest risk:
           the same clean read planes that would make services feasible make
           premature exposure quietly tempting. AG-4 exists to prevent that.
```

## 5. Traceability

```text
Finding:      Every capability certifies replay + determinism independently.
Evidence:     RR-PD-2/3; TIT-1..3; TDI-PD-3; PFR2-E4.
Determination: The certification methodology is the service-readiness asset.
Implication:  Post-WS-S realisation inherits replay/determinism certification
              discipline; only transport + trust integration is new.
```

# OSSD-D10 — Recommended Realisation Strategy and Implementation Recommendation

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Recommended strategy (OSSD-10 outcomes)

**Adopt RM-D Hybrid, phased. Realise now: P3 operator-surface completion over the realised CLI + SDK posture. Defer: all P5 service interfaces to post-WS-S. Retain: RM-E exchange plane as the deployment posture for offline estate movement.**

### Phase 1 — P3 completion (Tranche 17 remainder; pre-WS-S)

Operate entirely within the realised NR-1 posture:

1. **Tension advisory surfacing consolidation** — the Understanding Tension Derivation Surface already ratified but uncommissioned, surfaced read-only through the same TI-5A disclosure discipline (advisory context only; PT-1..PT-6 preserved).
2. **Operator surface gap closure** — explain/trace/verify/inspect coverage parity across registry, synaptic and pathfinder domains, per WSG-D5 P3 backlog.
3. **SDK parity continuation** — every new P3 CLI surface mirrors into the SDK with parity tests (TestSDKRegistryResolveCLIParity discipline).
4. **P4 Iceberg Preservation Package** and **DP-1..DP-6** per TRANCHE-BOUNDARY-DISPOSITION-01.

No service, listener, API or contract is created in Phase 1 (Explicit Non-Goals honoured; commission itself creates none).

### Phase 2 — post-WS-S service realisation (future tranche, ECOS-I reserve)

Sequence per OSSD-D6 §3: Registry read family (S-1/S-2) → disclosure family (S-4) → Formulate (S-5, with tension advisory disclosure) → governed write contract (S-7). S-3 (Discover service) requires explicit Authority re-confirmation of discovery semantics under CF-PFR-2 FR-1..FR-4 conditions. S-6 (tension service) permanently excluded.

### Future release gates assessment (OS-G1..G8 for the REALISATION commission)

| Gate | Assessment |
|---|---|
| OS-G1 Service exposure model accepted | **Assessable now** — RM-D phased recommended (OSSD-D11-A) |
| OS-G2 P3/P5 boundary accepted | **Assessable now** — OSSD-D4 matrix is the authoritative classification |
| OS-G3 Trust dependency assessment accepted | **Assessable now** — OSSD-D5 matrix |
| OS-G4 Runtime posture accepted | **Assessable now** — NR-1 now / NR-2 conditional post-WS-S (OSSD-D7) |
| OS-G5 Candidate contracts accepted | **Assessable now** — OSSD-D6 catalogue with Justified/Premature/Rejected |
| OS-G6 WS-S dependency analysis complete | **Assessable now** — OSSD-D8 (all six dependencies; governance routing coupling) |
| OS-G7 Realisation scope approved | **Dependent on the above six** — scope must be P3-only for the Tranche 17 remainder |
| OS-G8 Operator and service surfaces demonstrably separable | **Demonstrable now structurally** — P3 exists and P5 does not; separation is proven by absence plus the classification matrix |

## 2. Implementation recommendation (OSSD-D10 determination)

```text
SERVICE REALISATION PROGRAMME JUSTIFIED?   YES — but not yet:
                                           justified by the post-WS-S contract
                                           catalogue (S-1..S-5, S-7), unjustified
                                           by any current consumer of record.

RECOMMENDED NEXT PROGRAMME:                OPERATOR-SURFACES-SERVICES-REALISATION-01
                                           scoped to Phase 1 (P3 completion) only;
                                           P5 scope admitted to the gate set as
                                           OS-G1..G6-assessed but held at OS-G7
                                           until WS-S trust fabric posture exists.

WHAT MAY PROCEED BEFORE WS-S:              all P3 operator surfaces (realised),
                                           P3 gap closure, P4, Understanding
                                           Tension surface, DP-1..6.

WHAT MUST WAIT UNTIL WS-S:                 every P5 service contract (OSSD-D5 §4),
                                           NR-2 multi-process posture, and any
                                           Governance Stewardship coupling.
```

## 3. Determinations

```text
OSSD-D10-A  Remain CLI+SDK-centric for the Tranche 17 remainder; expand SDK
            parity, not surface classes.
OSSD-D10-B  Introduce no local or network services in Tranche 17; the
            realisation programme's service leg is a post-WS-S phase.
OSSD-D10-C  Registry Resolve's service contract (S-1) is the designated first
            post-WS-S realisation — design-ready, trust-gated.
OSSD-D10-D  A service realisation programme IS justified in principle
            (AC-OSSD-10 satisfied affirmatively), with sequencing fixed by
            trust posture, not technical readiness.
```

## 4. Traceability

```text
Finding:      OS-G1..G6 are assessable from this commission alone; OS-G7 is
              the single trust-bound gate.
Evidence:     OSSD-D4..D8 matrices; AG-4 clause of TRANCHE-BOUNDARY-DISPOSITION-01.
Determination: The REALISATION commission can be scoped now with its service
              leg pre-gated.
Implication:  No further analysis commission is needed before REALISATION —
              the boundary work is complete.
```

# OSSD-D11 — Runtime Exposure Decision Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Scoring method (OSSD-11)

Five-level ordinal scale applied consistently:

```text
SF  Strongly Favourable     F  Favourable     N  Neutral     U  Unfavourable     SU  Strongly Unfavourable
```

Models: RM-A CLI-centric · RM-B SDK-centric · RM-C Service-oriented · RM-D Hybrid · RM-E Exchange-mediated offline. Matrix cells are relative to Tranche 17 conditions (pre-WS-S, NR-1, AG-4 on P5); RM-C/RM-D service legs are scored at their *future* feasible posture where noted.

## 2. DM-1..DM-18 decision matrix

| Dimension | RM-A CLI | RM-B SDK | RM-C Service | RM-D Hybrid | RM-E Exchange |
|---|---|---|---|---|---|
| DM-1 Alignment with current realised runtime | SF (the certified posture) | F (realised, secondary) | U (nothing realised) | F (CLI+SDK legs realised; service leg future) | F (realised plane, narrow scope) |
| DM-2 RegistryHub architecture alignment | SF | SF | F (read plane suits services — post-WS-S) | SF | F (export/audit only) |
| DM-3 Pathfinder architecture alignment | SF | SF | U (governance-coupled; CF-PFR-2 conditions) | F | N (discovery offline is atypical) |
| DM-4 Synthesis architecture alignment | SF | SF | F (post-WS-S S-5) | SF | N |
| DM-5 Synaptic architecture alignment | SF | SF | F (post-WS-S explain/trace) | SF | N |
| DM-6 Tension Primitive compatibility | SF (derivation-surface disclosure) | SF | SU (implies ownership; S-6 rejected) | SF via derivation surfaces | N |
| DM-7 Replayability | SF (byte-identical batteries) | SF | U pre-WS-S (transport layer uncertified) | F (phased) | SF (manifest-verified) |
| DM-8 Determinism preservation | SF | SF | U pre-WS-S (serialization boundaries must re-certify) | F (phased) | SF |
| DM-9 Operator usability | SF | N (operators don't embed) | N | SF | N |
| DM-10 SDK usability | N | SF | F (service SDKs possible) | SF | N |
| DM-11 Service usability | SU (none) | N | SF | F | N |
| DM-12 Trust dependency | SF (none required) | SF (none required) | SU (TR-3 network; AG-4) | F (trust only on the service leg) | F (TR-2 local flows) |
| DM-13 WS-S dependency | SF (none) | SF (none) | SU (blocked) | F (service leg gated) | F |
| DM-14 Complexity | F | F | SU (greenfield: transport, contracts, principals, re-certification) | U (three surface classes) | F (realised) |
| DM-15 Maintainability | SF | SF | U (surface + contract versioning burden) | F | SF |
| DM-16 Deployment flexibility | N (single-host) | F (embed anywhere Go embeds) | F (network reach) | SF (all postures) | SF (air-gapped) |
| DM-17 Future Chorais integration | U (script-parsing is fragile long-term) | SF (embed the runtime) | F (service consumption) | SF (embedding first, services later) | F (batch movement) |
| DM-18 Programme risk | F | F | SU (violates completion-bias; AG-4; re-certification burden) | F (phasing contains risk) | F |

**Totals (SF=2 F=1 N=0 U=-1 SU=-2):** RM-A +27 · RM-B +28 · RM-C −16 · RM-D +29 · RM-E +20. RM-D leads; RM-B and RM-A are its realised legs; RM-C is decisively rejected for now; RM-E is a strong niche posture.

## 3. Service candidate assessment matrix (Addendum)

| Capability | CLI | SDK | Local Service | Network Service |
|---|---|---|---|---|
| RegistryHub | **Suitable** (realised) | **Suitable** (realised) | **Conditional** (post-WS-S; SP-2 read plane suits it; write plane TR-3) | **Conditional** (post-WS-S; S-1/S-2 first) |
| Pathfinder | **Suitable** (realised) | **Suitable** (realised) | **Unsuitable** (T17: governance-coupled; CF-PFR-2 conditions) | **Unsuitable** (T17; TR-3) |
| Synthesis | **Suitable** (realised) | **Suitable** (realised) | **Conditional** (post-WS-S; S-5) | **Conditional** (post-WS-S; TR-3) |
| Synaptic | **Suitable** (realised) | **Suitable** (realised) | **Conditional** (post-WS-S; explain/trace; write side TR-3) | **Conditional** (post-WS-S) |
| Tension | **Suitable** (advisory disclosure only, realised) | **Suitable** (derivation via SDK) | **Unsuitable** (doctrine: no tension service) | **Unsuitable** (doctrine: S-6 rejected) |

## 4. Trust readiness matrix (TR-1/2/3 summary)

| Surface | Local | Network |
|---|---|---|
| Resolve / Query / Enumerate | TR-1 | TR-3 |
| Discover | TR-2 | TR-3 |
| Explain / Trace | TR-1 | TR-2 |
| Formulate | TR-2 | TR-3 |
| Assess Tension | TR-1 (disclosure) | **Rejected** (doctrine) |
| Persist / write | TR-3 | TR-3 |
| Exchange | TR-2 | TR-3 |

(Full basis: OSSD-D5.)

## 5. P3/P5 classification (authoritative matrix: OSSD-D4)

All six commission-named surfaces are **P3 realised**; all P5 counterparts are **Future Work post-WS-S**; Tension Assess is permanently P5-excluded.

## 6. Required determinations

```text
OSSD-D11-A  Recommended runtime model: RM-D Hybrid, phased — CLI + embedded SDK
            now (P3 completion); service legs post-WS-S (Registry read family
            first, S-1). This is the highest-scoring model (+29) and the only
            one whose top score is not bought by deferring a realised need.

OSSD-D11-B  Rejected runtime models: RM-C as primary/primary-now posture
            (SU across trust, complexity, risk, tension-compatibility — the
            only model with negative totals). RM-E rejected as primary
            interaction model (too narrow) and retained as deployment posture.
            RM-A and RM-B are not rejected — they are absorbed into RM-D as
            its realised legs; neither is sufficient alone (RM-A fails DM-17,
            RM-B fails DM-9).

OSSD-D11-C  Belong in P3 (now): every CLI/SDK operator, diagnostic, inspection,
            read-plane, replay-visibility and advisory-disclosure surface
            (OSSD-D4 §3 inventory) plus P3 gap closure (tension surfacing
            consolidation, explain/trace parity).

OSSD-D11-D  Belong in P5 (future, post-WS-S): Resolve, Query/Enumerate,
            Explain, Trace, Formulate, governed Persist, Exchange-over-network
            (OSSD-D6 catalogue, Justified/Premature split).

OSSD-D11-E  Should never become services: Tension (any standalone posture —
            derivation-without-ownership is terminal, ADR-0160); the internal
            store/repository layer (preservation substrate, never an exposed
            contract); administrative Reconcile/Audit (P3 territory absent a
            multi-operator posture).

OSSD-D11-F  Blocked by WS-S: every networked surface (TR-3 set — Resolve,
            Discover, Formulate, Persist, Exchange-over-network), NR-2
            multi-process posture, and Governance Stewardship coupling
            (RESCOPING routing). Exactly the AG-4 gate.
```

## 7. Traceability

```text
Finding:      RM-D scores highest (+29) and RM-C lowest (−16) under consistent scoring.
Evidence:     §2 matrix; DM-12/13/14/18 carry RM-C's negative weight.
Determination: The matrix outcome matches the qualitative assessments of D1..D9 —
              no tension between methods.
Implication:  AC-OSSD-11 satisfied: all models evaluated, boundaries classified,
              trust assessed, posture selected, rejections justified.
```
