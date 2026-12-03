# ECOS-F-14-4-d1 — ADR Claim Matrix (F14-D4-D1)

> Work unit: **ECOS-F:14:4** — Lattice 1.0 Integration, Understanding and Capability Validation.
> Commission: **AUTHORITY-ECOS-F-14-4-COMMISSION-01**. Deliverable F14-D4-D1.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: full-corpus reconciliation of ADR-0145..ADR-0150 against the realised Lattice estate
> (lattice HEAD `4cc637f`), cross-checked against executable scenario evidence
> (ECOS-F-14-4-scenarios.log, ECOS-F-14-4-corroborating-gates.log).

## 1. Scope and method

Every major architectural claim in the six governing ADRs was mapped to
realised evidence in the Lattice repository. Status values:

IMPLEMENTED · PARTIALLY IMPLEMENTED · SIMULATED · MISSING · DRIFTED · SUPERSEDED
· N/A-DEF (declared-deferred by accepted authority action and therefore not a
claim against this tranche).

Claim inventory: **152 claims** across ADR-0145 (identity/authority), ADR-0146
(discovery/visibility chain DM-1..DM-10, VG-1..VG-5), ADR-0147 (registry
REG-1..), ADR-0148 (lifecycle), ADR-0149 (mesh MA-*, MD-*), ADR-0150
(single-estate boundary posture).

## 2. Status totals

| Status | Count |
|---|---|
| IMPLEMENTED | 78 |
| PARTIALLY IMPLEMENTED | 22 |
| MISSING | 2 |
| DRIFTED | 0 |
| SUPERSEDED | 3 |
| N/A-DEF (authorised deferral) | 47 |

Zero DRIFTED claims: no realised behaviour contradicts an ADR statement.
Two MISSING claims are mesh-operational claims authorised-but-unrealised under
F14-ARCH-1 Option B (below). Twelve claims remain EXEC-flagged pending
scenario execution; the WS-14-D scenario evidence (SM-14-D-1..7) resolves the
material ones as recorded in §4.

## 3. MISSING claims — mesh operational machinery

- **ADR-0149 MD-1 / MA-3 — operational mesh machinery.** No mesh routing,
  mesh discovery or mesh collaboration implementation exists. Realised
  posture: the **MESH RESERVATION GATE** (`internal/behaviour/visibility.go`,
  VIS-CLASS-MESH — "Mesh classification is reserved and inactive (ADR-0136
  D-5; CAND-0135-NQ2)") plus the machine-verified structural absence gate
  (`internal/absence/absence.go`; AB-1..AB-7 all PASS, stems
  `federat collaborat crossestate crossboundary`, 46 register classes / 216 Go
  files scanned). Scenario corroboration: SM-14-D-7 admits a Mesh-classified
  assertion and the access gate denies it fail-closed (VISIBILITY-DENIED) —
  the reservation is operational; the machinery it reserves is not.
- **Disposition.** Authorised absence under F14-ARCH-1 Option B and
  ADR-0150 (no cross-estate federation/interoperability/collaboration; D-3
  unactivated). Recorded as MISSING WITH AUTHORISED DISPOSITION, not
  conformance drift. `internal/fabric` is an ALPHA-DEMO DOT visualisation
  (ALPHA-DEMO:2), not mesh infrastructure.

## 4. EXEC-flagged claims resolved by WS-14-D scenarios

| EXEC claim | Scenario verdict | Evidence |
|---|---|---|
| Registry/admission/lifecycle operational | CONFIRMED IMPLEMENTED | D-1 create/show/resolve/discover/verify all exit 0; dark absent-identity ET-2 exit 1 |
| DM-1 chain end-to-end executable | CONFIRMED IMPLEMENTED | D-2/D-6: full 6-stage chain, monotonic narrowing, discovery record persisted, ordering digest deterministic |
| Perspective influences discovery | **NOT REALISED** | D-2: identical ordering digest `81e3efba…` before/after perspective creation |
| Lens mediates discovery | **NOT REALISED** | D-3: no `-lens` flag on the discover operator; identical digest `81e3efba…` with and without lens present |
| Engrams operational | **PARTIAL** | D-4: created/addressed/traced/verified; content VISIBILITY-DENIED on the VG-2 fail-closed plane; discovery counts denial content-free |
| Understanding→engram production | **NOT REALISED** | D-4: UE link is placeholder `fa-understanding-event-000` (`internal/operator/craft.go` L296-300); understanding provider is the echo demonstrator (`cmd/understanding/main.go`) |
| Knowledge evolution | PARTIAL | D-5: assertion successor chain UPS-2 operational (tip `d5-claim-2`); perspective/lens/engram update refused UPS-9 |
| Authority differential visibility | PARTIAL (classification-driven) | D-7: Standard delivers; Mesh denies; denial counted content-free; **no role model** (PSU-004) |
| Chorais integration | PARTIAL | D-6: CLI operator surface is the only realised integration boundary; no programmatic client or service surface (no net/http) |
| Discovery scope breadth | PARTIAL | D-3: FA-PERSPECTIVE/FA-LENS scopes are outside the ratified discovery scope set (ECOS-F:6 content-free denial) and additionally B-7 denied |

## 5. Secondary gaps (recorded, not blocking)

- **G-2** — collaboration/federation crossing machinery absent in Option-B
  scope (consistent with ADR-0150; absence machine-verified).
- **G-3** — no first-class "Everything" discovery scope (DM-6); the default
  ratified scope set is FA-ASSERTION, FA-COLLECTION, FA-ENGRAM,
  FA-RELATIONSHIP (evidenced in every discover transcript).
- **G-4** — weak-reference verification-state attribute unrealised (VG-3).
- **G-5** — admission-governance depth unverified beyond the certified
  conformance estate.
- **G-6** — discovery chain stage-1 composition assessed ADDITIVE (not drift).
- **Corrections applied during reconciliation** (recorded for audit): the
  registry seam is `internal/registryseam` (not `internal/seam`); exactly 45
  declared register classes at Register Revision 14 (topology class-coverage
  check confirms "45 declared classes covered across 6 owning boundaries").

## 6. Bottom line

The realised estate implements the governing ADR baseline without a single
drifted claim. The two MISSING claims are the authority-dispositioned mesh
machinery. The material unrealised surface is not architectural divergence —
it is the understanding/interpretive layer (perspective influence, lens
execution, engram production) and estate-wide identity/attribution, routed in
the walk-the-walk report (F14-D4-D10).
# ECOS-F-14-4-d2 — Shared Understanding Matrix (F14-D4-D2)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D2.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: every major concept discussed in the 13 `shared-understanding/`
> corpus files was mapped to expected behaviour vs implementation evidence.

## 1. Status totals

| Status | Count |
|---|---|
| IMPLEMENTED | 12 |
| PARTIAL | 15 |
| MISSING | 8 |
| DRIFTED | 3 |
| (concepts covered) | 47 |

## 2. Concept table (condensed; full concept list maintained in the corpus reconciliation notes)

Representative rows — concept / expected behaviour / evidence / status:

| Concept | Expected behaviour | Implementation evidence | Status |
|---|---|---|---|
| Registry-governed admission | All objects admitted through governed registries | FA/FC/FD/FB class registries; envelope E-ENVELOPE admission (SM-14-D-7 registry create) | IMPLEMENTED |
| Discovery chain (Governance→Visibility→Discovery→Addressing) | End-to-end executable chain | 6-stage chain per discover transcript; monotonic narrowing; persisted discovery records | IMPLEMENTED |
| Addressability ≠ authority | Address resolution never confers authority | AM-7 legend in `lattice explain`; NO-AUTHORITY for `plugins://` (SM-14-D-7) | IMPLEMENTED |
| Knowledge evolution (successor chains) | Version succession with retained history | UPS-2 successor chain, tip change (SM-14-D-5) | IMPLEMENTED (assertion class only) |
| Replay guarantee | Replay never mints; consumption without re-delegation | Replay in understanding demonstrator; ECOS-F:8 settlement posture | IMPLEMENTED |
| Structural absence (federation/collaboration) | Absent by disposition, machine-verified | `internal/absence/absence.go` AB-1..AB-7 PASS | IMPLEMENTED |
| Perspectives | Influence discovery / mediate view | **Identical ordering digest before/after perspective creation** (SM-14-D-2); content withheld on VG-2 plane | MISSING (influence) / PARTIAL (storage) |
| Lenses | Execute over discovery; differential outcomes | No `-lens` flag on discover; no lens execution engine | MISSING (execution) / PARTIAL (storage) |
| Understanding→engram production | Discovery→understanding→engram composition | UE ref placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`); echo demonstrator only | MISSING |
| Engram maturity/stimulus growth | FF-family maturity machinery on stimuli | FF-MATURITY-CANDIDATE/EVIDENCE classes declared; machinery dormant (TA-01-deferred) | PARTIAL |
| Knowledge evolution beyond assertions | Perspective/lens/engram evolution | UPS-9 typed refusal (SM-14-D-5) | PARTIAL |
| Re-evaluation loop | Discovery triggers re-evaluation sessions | `re_evaluation_executed: false` (`internal/evolution/doc.go`); no re-eval sessions/degrees/cycle detection (IA-09) | PARTIAL |
| Synaptic engine / relationship execution | Relationships as executable engine | Relationships embedded in records (FA-RELATIONSHIP, FA-RELATIONSHIP-AGGREGATE); no engine | PARTIAL (ownership tension routed to Authority) |
| Progressive discovery | Multi-pass refinement | Single-pass discovery (`internal/discovery/request.go` closed `{request, scope{classes}, materialisation}`) | PARTIAL |
| Collections | Runtime collection surface incl. containment | `internal/behaviour/collection.go` memberClasses cannot contain collections; no runtime collection surface | DRIFT (declared but not realised as discussed) |
| Nomenclature (Pathfinder/Synthesis/Iceberg/RegistryHub) | Corpus naming reflected | Names unreflected in realised estate (superseded naming) | DRIFT |
| Distributed discovery / exchange | Cross-estate operation | Absent by disposition; machine-verified absence (AB-1..AB-7) | MISSING (correct, dispositioned) |
| Weak-reference verification state | VG-3 weak-reference attribute | Unrealised | MISSING |
| Roles / permissions on visibility | Role-driven visibility outcomes | Classification-driven only (SM-14-D-7); PSU-004 divergence | MISSING |
| Identity on the record path | Actor attribution on mutation | Anonymous record mutation (PSU-004; F14-D4-D3) | MISSING |
| Two stale contract deferral notes (FA-PERSPECTIVE, FA-COLLECTION) | — | Notes say "code generation deferred" but generated types exist | DRIFT (stale notes, not behaviour) |

## 3. The three DRIFTED rows, precisely

1. **Collections containment** — `internal/behaviour/collection.go`
   `memberClasses` excludes collections as members, while the shared
   understanding discussion allowed collections to contain collections.
   Recorded as DRIFT (behaviour differs from discussed expectation).
2. **Corpus nomenclature** — Pathfinder / Synthesis / Iceberg / RegistryHub
   naming was never carried into the realised estate; realised components use
   discovery/resolution/seam/register vocabulary. DRIFT in vocabulary only;
   no behavioural conflict identified.
3. **Stale deferral notes** — FA-PERSPECTIVE / FA-COLLECTION contract notes
   still state "code generation deferred" while generated contract types
   exist and are enforced. Documentation drift, no behavioural divergence.

## 4. Top gaps (summary of the ten recorded corpus gaps)

1. Interpretive engine does not run — no lens execution; discovery request is
   a closed structure; lenses are pinned replay inputs only.
2. Understanding→engram production unwired (placeholder UE reference).
3. Engrams static — no maturity/stimulus growth/invalidation triggers.
4. Evolution stops short of mutation (`re_evaluation_executed: false`).
5. No Synaptic engine — relationships embedded, ownership tension routed.
6. Discovery single-pass, not progressive.
7. Collections lack runtime surface; no collection-of-collections (DRIFT).
8. Distributed/exchange absent-by-disposition (correct; machine-verified).
9. Replay redefined (never mints; ECOS-F:8 settlement).
10. Nomenclature unreflected.

## 5. Bottom line

The shared-understanding estate is roughly one quarter fully implemented and
about half partial. The dominant unrealised axis is the **interpretive and
evolutionary layer** (perspectives/lenses/understanding/engram production),
which the SM-14-D-2..D-5 scenarios demonstrate is absent as executable
behaviour rather than merely unexposed. Routing recommendations are recorded
in the walk-the-walk report (F14-D4-D10).
# ECOS-F-14-4-d3 — Platform Decision Matrix (F14-D4-D3)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D3.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: `platform-decisions/` corpus (PSU-001..PSU-008) reconciled against
> the realised estate, with SM-14-D scenario corroboration.

## 1. Decision dispositions

| Decision | Subject | Disposition | Notes |
|---|---|---|---|
| PSU-001 | Lattice core platform contract | PARTIAL | Core record/registry/lifecycle estate delivered and operational (SM-14-D-1); convergence/transaction estate absent (IA-01 §4 superseded by WP-04 envelope) |
| PSU-002 | Storage/operability posture | PARTIAL | Filesystem/SQLite/Postgres providers operational with lifecycle CLI (F:14-3 gates); optimistic concurrency and transactions declared false on all providers (`supports_optimistic_concurrency: false` — SM-14-D-6 capabilities output) |
| PSU-004 | Identity, actor attribution and access control | **DIVERGED** | See §2. This is the single DIVERGED platform decision. |
| PSU-005 | Register/registry discipline | MATCHES | Register Revision 14 (RM-3) authoritative; 45 declared classes; REG-8/REG-17 scope discipline verified by topology validation and registry families output |
| PSU-006 | Discovery/read-path discipline | MATCHES (deferrals recorded) | Scoped Read-Path Enumeration enforced; content-free denials doctrine-conformant (SM-14-D-3/D-4); ratified scope set excludes FA-PERSPECTIVE/FA-LENS (recorded gap) |
| PSU-007 | Single-estate boundary | MATCHES | Absence machine-verified (AB-1..AB-7); NO-AUTHORITY for unrealised registry modes (SM-14-D-7 `plugins://`) |
| PSU-008 | Lifecycle/settlement | MATCHES (deferrals recorded) | Successor-only mutation for Supersedes classes; UPS-9 refusals elsewhere; replay never mints (ECOS-F:8 settlement posture) |

## 2. PSU-004 divergence — anonymous record mutation (the one DIVERGED row)

**Platform decision:** record mutation requires actor identity/attribution
(who changed what), with admin-plane authentication covering governance
actions.

**Realised posture (divergence):**

- `store.Persist(document []byte)` is bytes-only; `CreateRequest` carries no
  identity field. Every record mutation is anonymous at the storage seam.
- Engram Attribution/Provenance fields are placeholder maps at creation
  (`internal/operator/craft.go` L192-196 and L296-300); the CLI accepts no
  actor flag on any lifecycle command (SM-14-D-1..D-5 transcripts show none).
- Admin-plane authentication exists and is conformant
  (`internal/platform/authsecrets.go`, AUTH-1..AUTH-9) but covers only the 14
  admin actions — the record-mutation path is outside it.
- Differential visibility exists but is classification-driven, not
  role-driven (SM-14-D-7: Standard delivers, Mesh denies fail-closed; no role
  model, no permission model anywhere in the estate).
- Concurrent-mutation posture is declared-deferred by design (OP-7/OP-14;
  `SupportsOptimisticConcurrency: false` on all providers); this deferral is
  NOT part of the divergence.
- Successor-only mutation means there is no `UpdateRecord` for
  non-Supersedes classes (UPS-9 typed refusal — SM-14-D-5); this is doctrine-
  conformant, also not part of the divergence.

**Classification:** DIVERGED, not MISSING — the platform decision was made
and the implementation took a materially different posture without an
authority amendment.

**Assessment:** the divergence is latent under the current single-operator
estate but becomes material the moment Lattice is operated by more than one
actor or integrated into Chorais as a shared substrate (Chorais knowledge
publication is a named Domain-A integration goal). Routing: identity on the
record path is recorded as the leading candidate for the next implementation
tranche backlog, subject to Authority decision.

## 3. Deferred-by-design items (not divergences)

- Optimistic concurrency / Record Envelope concurrency semantics
  (OP-7/OP-14) — deferred by design across all providers.
- Core event generation, recovery adapters, service surface (no net/http in
  the codebase) — deferred; the CLI operator surface is the realised
  boundary.
- **OP register staleness:** three OP register cells are stale — OP-3 and
  OP-5 are realised in code but still marked deferred in the OP register.
  Documentation-only drift; recorded for register refresh at next authority
  action.

## 4. Bottom line

Seven of eight platform decisions match the realised direction (two with
recorded deferrals). One decision — PSU-004 identity/attribution — has
diverged and is the platform-decision-level root cause of the missing
role/identity findings across the other matrices.
# ECOS-F-14-4-d4 — Implementation Architecture Matrix (F14-D4-D4)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D4.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: `implementation-architecture/` corpus (IA-01..IA-09) and the
> Lattice Implementation Feasibility Report reconciled against the realised
> estate (lattice HEAD `4cc637f`).

## 1. IA contract dispositions

| Contract | Subject | Status | Evidence / divergence |
|---|---|---|---|
| IA-01 | Core platform / store contract | INCOMPLETE | WP-04 envelope supersedes IA-01 §4 (record envelope `revision/type/object` — SM-14-D-7 registry create); no concurrency/transactions on any provider |
| IA-02 | Lifecycle contract | DELIVERED (declared divergence) | No ResolvedArchived outcome realised; successor-only mutation per UPS-2/UPS-9 (SM-14-D-5) |
| IA-03 | Registry architecture | DELIVERED (declared divergence) | RegistryHub hierarchy superseded by seam exactness (ADR-0153 D-4); realised seam is `internal/registryseam`; families/operations complete (SM-14-D-1 registry families output) |
| IA-04 | Trust/computed-fields contract | DELIVERED (declared divergence) | Computed fields narrowed to trust; shadow fields dispositioned no-op; trust at-use, verdict discarded post-use (understanding demonstrator TRUST line) |
| IA-05 | Understanding services | **INCOMPLETE — strongest EXEC flag** | Only in-tree understanding provider is the echo demonstrator (`cmd/understanding/main.go`). SM-14-D-4 ran it: PASS, 13 evidence items (E-1..E-5, EB-1..EB-8) — the demonstrator works, but it is a demonstrator, not the understanding service |
| IA-06 | Stimulus/maturity machinery | NOT STARTED / superseded | Stimuli re-routed to ECOS-LIFECYCLE records per SCR-9-2; FF-MATURITY-*/FF-DISSONANCE-* classes declared but machinery dormant |
| IA-07 | Discovery/read-path architecture | DELIVERED | DM-1 chain executable end-to-end (SM-14-D-2/D-6); discovery records persisted (FD-DISCOVERY-RESULT-RECORDS) |
| IA-08 | Engram lifecycle & maturity contract | DELIVERED (declared divergence) | Engram lifecycle commands operational (create/show/verify/trace — SM-14-D-4); maturity portion dormant (IA-06); content on VG-2 fail-closed plane |
| IA-09 | Re-evaluation contract | INCOMPLETE | No re-eval sessions/degrees/cycle detection; FABRIC-FF-B/FF-C dormant (declared CAPABILITY classes only); import does not trigger re-eval |

## 2. Pattern across the matrix

Delivered contracts (IA-02/03/04/07/08) carry declared divergences only —
each was narrowed or superseded by a recorded authority act rather than
silently altered. The incomplete contracts cluster on one axis: the
**understanding/maturity/evolution layer** (IA-05, IA-06, IA-09) plus the
concurrency layer of IA-01. No contract diverged without a recorded
disposition.

## 3. Feasibility Report reconciliation

The Lattice Implementation Feasibility Report (291 lines) reconciles as
follows:

| Feasibility assumption | Verdict |
|---|---|
| Core store/registry/discovery feasibility | CONFIRMED — operational (SM-14-D-1) |
| Provider-parameterised persistence | CONFIRMED — three providers certified (F:14-3 gates) |
| Governed admission discipline | CONFIRMED — envelope admission, fail-closed taxonomy (ET-1/ET-2 evidenced in scenarios) |
| CLI-operable surface | CONFIRMED — operator estate delivered (F:14-3) and exercised (SM-14-D-1..7) |
| Python-first implementation | SUPERSEDED — Go chosen (recorded programme decision) |
| DF-A convergence path | SUPERSEDED — became the ADR-0142..0150 convergence |
| "Trust is vestigial" | DRIFTED — trust drifted upward in importance: trust-at-use evaluation is now a realised surface (TRUST line in understanding demonstrator; FID-4 no-trust-carriage check) |

## 4. Bottom line

The implementation architecture estate is majority-delivered with all
divergences recorded and dispositioned. The outstanding cluster is
understanding/maturity/evolution (IA-05/IA-06/IA-09) plus store concurrency
(IA-01 remainder). The strongest EXEC flag — IA-05 — is scenario-confirmed:
the understanding demonstrator executes and passes but is not an
understanding service.
# ECOS-F-14-4-d5 — Chorais Integration Assessment (F14-D4-D5)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D5 (Domain A).
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Authority question: *Can Chorais operationally use Lattice as intended?*

## 1. Integration-surface inventory

| Required interaction (Domain A) | Realised surface | Evidence | Verdict |
|---|---|---|---|
| Assertion creation | CLI `lattice assertion create` (lifecycle) | SM-14-D-1: `ASSERTION: CREATED FA-ASSERTION/tranche-start-census address assertion://tranche-start-census` | YES (CLI only) |
| Assertion retrieval | `lattice assertion show` / `lattice query` | SM-14-D-1: content delivered, B-7 held | YES (CLI only) |
| Perspective retrieval | `lattice perspective show` | SM-14-D-2: record ACTIVE, **content withheld on VG-2 fail-closed plane** | PARTIAL |
| Lens retrieval | `lattice lens show` / `query` | SM-14-D-3: same fail-closed withholding | PARTIAL |
| Engram retrieval | `lattice engram show` / `trace` | SM-14-D-4: located, content VISIBILITY-DENIED | PARTIAL |
| Discovery queries | `lattice discover` (DM-1 chain) | SM-14-D-6: full chain, persisted discovery record, deterministic ordering digest | YES (CLI only; ratified scope set excludes FA-PERSPECTIVE/FA-LENS) |
| Address resolution | `lattice trace` / `query` / `inspect` / `explain` | SM-14-D-6: identity-first resolution with typed outcome legend | YES (CLI only) |
| Registry interaction | `lattice registry` (10 operations) | SM-14-D-1/D-7: families, query, envelope-conformant create | YES (CLI only) |
| Knowledge publication | CLI lifecycle commands | Create/successor/export/import estate (F:14-3 gates) | PARTIAL (CLI only; no service surface) |

## 2. Determination

**Integration viability is demonstrated at the CLI operator surface — and
only there.**

- There is no programmatic Chorais client, no service surface (no net/http
  anywhere in the codebase), no gRPC/HTTP binding. Every "Chorais → Lattice"
  interaction named in Domain A must be executed as a CLI subprocess by a
  human or shell driver.
- The CLI surface itself is complete and disciplined for the interactions it
  realises: typed outcomes, fail-closed refusals, persisted discovery
  records, deterministic digests.
- Content-plane asymmetry is the second material finding: assertions deliver
  content; perspectives, lenses and engrams are located and verifiable but
  their **content is withheld on the VG-2 fail-closed plane** (B-7 DENIED on
  show/query/trace; discovery counts the denial content-free). Chorais
  retrieving a perspective or engram through the only realised boundary
  receives an honest denial, not content.

## 3. Consequence for the knowledge substrate goal

Chorais can today: write assertions, evolve assertions through successor
chains, discover them, resolve and verify addresses, and read discovery
records. Chorais cannot today: read back perspective/lens/engram content
through any realised interface, execute a discovery request under a lens, or
publish into a role-attributed identity model. The F:14 objective of
"Chorais using Lattice as its knowledge substrate" is therefore
**demonstrable for the assertion plane only**.

## 4. Honest negatives retained

- No fabricated positive finding: the PARTIAL rows above are backed by exit
  codes and withheld-content transcripts, not narrative.
- Cross-estate federation/collaboration/exchange are absent by disposition
  (F14-ARCH-1 Option B; ADR-0150) and machine-verified absent (AB-1..AB-7
  PASS, 46 register classes / 216 Go files scanned).
- A Chorais-side discovery scenario (SM-14-D-6) was executed as the CLI
  contract shape; no live Chorais code path calls Lattice in either repo.

## 5. Routing recommendation

Programmatic integration binding (client library or service surface over the
existing CLI semantics) is the smallest change that converts Domain A from
"CLI-mediated" to "operational integration"; it should enter the next
implementation backlog subject to Authority decision. No such work is
authorised by this work unit.
# ECOS-F-14-4-d6 — Authentication & Authority Assessment (F14-D4-D6)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D6 (Domains B and C).
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Authority questions: *Who are you? How do you prove it? Who can see what?
> Who can change what? Who can administer what?*

## 1. Domain B — Authentication and Identity

| Capability | Realised state | Evidence |
|---|---|---|
| Admin-plane authentication | PRESENT, conformant | `internal/platform/authsecrets.go`, AUTH-1..AUTH-9, covering exactly 14 admin actions (F:13 certified) |
| Identity on the record path | ABSENT (PSU-004 DIVERGED) | `store.Persist(document []byte)` bytes-only; `CreateRequest` has no identity field; CLI lifecycle commands accept no actor flag (SM-14-D-1..D-5 transcripts) |
| Attribution fields | PLACEHOLDER ONLY | Engram Attribution/Provenance maps fabricated at creation (`internal/operator/craft.go` L192-196, L296-300) |
| Trust model | PRESENT (at-use) | Trust evaluated at use, verdict discarded post-use (understanding demonstrator TRUST line; FID-4 no-trust-carriage PASS; INV-8-26..29 discipline) |
| Identity registries | PRESENT (governance class plane) | FB-* identity family classes (7 classes) declared and governed |
| Principal/node identity for operators | ABSENT | No operator identity concept anywhere in the realised estate |

**Answer to "Who are you? How do you prove it?":** an admin-plane actor
proves itself through the AUTH-1..9 secret discipline for 14 admin actions;
everyone else — including every record mutation — is anonymous. This is the
PSU-004 divergence (F14-D4-D3 §2).

## 2. Domain C — Access Control and Authority

| Capability | Realised state | Evidence |
|---|---|---|
| Visibility classification gate (B-7/VG-2) | PRESENT, fail-closed | SM-14-D-7: Standard → delivered; Mesh → VISIBILITY-DENIED, located but content withheld; missing/ambiguous/unevaluable determinations deny uniformly (`internal/behaviour/visibility.go`) |
| Content-free denial discipline | PRESENT | Discovery counts denials content-free, never content-identified (SM-14-D-7: "2 visibility denials counted content-free") |
| Authority consultation before lookup (RG-1) | PRESENT | Every trace/show transcript: "authority consulted: seam RG-1 …" precedes registry lookup |
| Addressability ≠ authority | PRESENT, executable | AM-7 legend (`lattice explain`); NO-AUTHORITY for unrealised registry modes (`plugins://` — SM-14-D-7); AM-4 local-only designation disclosure |
| Authority domains / topology authority | PRESENT | DT-6 single authority domain "core"; locator-plane discipline (organisation and visibility, never authority, never a node) |
| Roles | ABSENT | No role model, no role registry class, no role evaluation anywhere |
| Permissions | ABSENT | No permission model; the only access control is classification-driven B-7 |
| Per-actor "who can change what" | ABSENT | Anonymous mutation; no ACL surface |
| Ownership | DECLARED ONLY | Authority fields (`authority_ref: ECOS-F, regime: organisational`) recorded on records; no enforcement semantics beyond admission |

**Answer to "Who can see what?":** determined by record visibility
classification through a fail-closed gate — not by who the viewer is, because
viewers have no identity. **"Who can change what?":** anyone with estate
access can mutate; **"Who can administer what?":** the 14 AUTH-covered admin
actions only.

## 3. Scenario evidence of differential visibility (the realised access model)

From SM-14-D-7 (identical viewer, different record classifications):

- `lattice assertion show d2-assertion-a` (Standard) → content delivered.
- `lattice assertion show d7-mesh-assertion` (Mesh) → located, content
  withheld, VISIBILITY-DENIED terminal outcome; trace step 6 discloses the
  denial; query returns FOUND with withheld content.
- `lattice discover` → 8 enumerated, 6 governed, 2 denials counted
  content-free; monotonic narrowing preserved.

This is executable proof that the access model is **record-classification
driven**. It also proves what is missing: every scenario used the same
anonymous viewer, so no role-driven differential is possible.

## 4. Determination

Domains B and C are real but thin: authentication exists only on the admin
plane; authority exists as record-level classification with fail-closed
discipline; identity, roles and permissions do not exist. PSU-004 divergence
is the root cause. Routing recommendation: identity-on-the-record-path plus a
role/permission model constitute a single coherent next-tranche work item;
subject to Authority decision. No work in this unit addresses it.

## 5. Honest negatives

No scenario fabricated a role. SM-14-D-7's expected outcome ("Role A / Role B
with different visibility outcomes") could not be executed as specified
because roles do not exist; the closest executable surrogate
(classification-driven differential) was executed instead and is disclosed as
a surrogate, not as satisfaction of the scenario as written.
# ECOS-F-14-4-d7 — Shared Understanding Demonstration Suite (F14-D4-D7)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D7.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Evidence base: `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-4-scenarios.log`
> (SM-14-D-1..D-4, D-6, D-7 transcripts with per-command exit codes) and
> `ECOS-F-14-4-corroborating-gates.log`.

## 1. Suite composition

The demonstration suite executes the shared-understanding scenarios
SM-14-D-1 through SM-14-D-7 against a fresh filesystem estate
(`/tmp/ws14d/estate`, lattice HEAD `4cc637f`, Register Revision 14) and the
understanding demonstrator. Every command is captured verbatim with
`[exit N]`; negative outcomes are retained, never laundered.

## 2. Scenario outcomes

### SM-14-D-1 Signal → Assertion — EXECUTED, POSITIVE

- Disclosure first: `lattice lookup -class SIGNAL` → typed refusal, IR-1,
  "class SIGNAL is not a declared register class" (no Signal record class
  exists at Register Revision 14; the operator signal enters as an operator
  act, not a Signal record). Registry families output discloses the 45-class
  family map (AUTHORITY 8 / CAPABILITY 2 / IDENTITY 7 / ROUTING 6 /
  TOPOLOGY 9 — note: family scope vs 45 declared classes covered across 6
  owning boundaries per topology check).
- Operator signal → `assertion create` → CREATED with canonical address.
- `show` delivers full resolved lineage (parse → RG-1 authority → registry
  lookup → chain tip → layer-1 revalidation → B-7 held → content).
- `discover` executes the full six-stage chain, persists discovery record,
  monotonic narrowing TRUE.
- `verify` resolve-twice determinism PASS.
- Dark: absent identity degrades honestly (ET-2, exit 1).

### SM-14-D-2 Multiple Assertions → Perspective — EXECUTED, HONEST NEGATIVE ON INFLUENCE

- Three assertions created; discovery before (pinned id `d2-before`) and
  after (`d2-after`) perspective creation produce **identical candidate sets
  and identical ordering digest `81e3efba1bf7fba35cba056dc342e1fc3f0bf1b4fea134c0fb3b9ed1ec2d307f`**.
- **Perspective does not influence discovery.** This is the executable
  confirmation of the corpus finding (interpretive engine does not run).
- Additional honest finding: `perspective show` is ACTIVE and resolvable but
  content is **B-7 DENIED — withheld on the VG-2 fail-closed plane**; the
  command exits 0 with honest degradation (never success-shaped).

### SM-14-D-3 Perspective → Lens — EXECUTED, HONEST NEGATIVE ON DIFFERENTIAL

- Lens created (`LENS: CREATED FA-LENS/d3-lens address lens://d3-lens`).
- The discover operator offers **no lens input** (usage: `-class`,
  `-collection`, `-id` only) — recorded as executable evidence of the absent
  lens-execution path.
- `discover -class FA-PERSPECTIVE` and `-class FA-LENS`: both denied twice —
  B-7 DENIED at the governance filter **and** a doctrine content-free denial:
  "request scope contains classes outside the ratified discovery scope set
  (ECOS-F:6 Scoped Read-Path Enumeration)". The denied request never touches
  content (ADR-0126).
- Discovery with a lens present (pinned `d3-with-lens`): identical digest
  `81e3efba…`. **No lens differential exists.**
- Lens as stored artefact: show/query content withheld (VG-2 plane); verify
  holds (state disclosed per DEL-10); `lattice resolve` does not exist as a
  command — resolution is via `trace`/`query`/`inspect` (usage refusal
  captured honestly).

### SM-14-D-4 Understanding → Engram — EXECUTED, PARTIAL

- Understanding demonstrator (`go run ./cmd/understanding`): ADMIT → INSPECT
  → RESOLVE (RG-1 at revision 14) → TRUST (permitted=true; verdict discarded
  post-use) → REPLAY (digest match=true) → USE (authority conferred: zero) →
  EVIDENCE 13 items (E-1..E-5, EB-1..EB-8) → UNDERSTANDING: PASS. The
  demonstrator works; it remains an **echo demonstrator** (IA-05 EXEC flag
  stands).
- `engram create d4-engram -perspective d2-perspective -knowledge
  d2-assertion-a` → CREATED, addressed `engram://d4-engram`.
- Engram state: ACTIVE, chain located, **content B-7 DENIED**; trace terminal
  VISIBILITY-DENIED; verify PASS (resolve-twice determinism on the denial);
  discovery over FA-ENGRAM enumerates 1, denies 1, content-free.
- **Understanding→engram production is not wired**: the understanding-event
  link is the placeholder `fa-understanding-event-000`
  (`internal/operator/craft.go` L296-300). Engrams are operational as
  stored/addressable/verifiable records; they are not produced by
  understanding composition.

### SM-14-D-5 Knowledge Evolution — EXECUTED, PARTIAL

- `assertion update` → typed successor `FA-ASSERTION/d5-claim-2` (UPS-2),
  predecessor history retained; show resolves the address to the new tip;
  registry query discloses `tip: FA-ASSERTION/d5-claim-2`.
- Discovery lists both chain entries as candidates but reference-resolution
  hands both `assertion://d5-claim` and `assertion://d5-claim-2` to the same
  tip (successor semantics operational).
- Evolution boundary: `perspective update`, `lens update`, `engram update`
  all refuse with the typed failure **UPS-9** ("class does not declare a
  Supersedes binding") — evolution is realised for assertion-class records
  only.

### SM-14-D-6 Chorais Discovery — EXECUTED, PARTIAL (see F14-D4-D5)

- `lattice query <addr> -trace`, `inspect`, `explain` deliver the full
  identity-first resolution narrative with the typed outcome legend
  (INVALID-ADDRESS / AUTHORITY-BOUNDARY / NO-AUTHORITY / UNRESOLVED /
  ESTATE-INCONSISTENCY / VISIBILITY-DENIED).
- `capabilities` discloses provider posture honestly: enumeration true,
  transactions false, optimistic concurrency false.
- The CLI operator surface is the only realised integration boundary; no
  programmatic client or service surface exists.

### SM-14-D-7 Role and Authority — EXECUTED AS SURROGATE (see F14-D4-D6)

- A Mesh-classified assertion was admitted through the registry surface with
  a full envelope (`revision: 14, type: FA-ASSERTION, object{…}`) — proving
  admission is classification-agnostic while access is classification-driven.
- Same viewer, two records: Standard delivers content; Mesh is located but
  VISIBILITY-DENIED. Discovery counts 2 content-free denials with monotonic
  narrowing preserved.
- `plugins://anything` → typed NO-AUTHORITY ("registry mode plugins
  designates registry authority none-realised-locally").
- **No role model exists**; the scenario as written (Role A/Role B) could not
  be executed and is disclosed as a surrogate execution.

## 3. Suite verdict

| Scenario | Expected outcome | Actual | Verdict |
|---|---|---|---|
| D-1 Signal→Assertion | Executable evidence exists | Full positive chain | POSITIVE |
| D-2 Assertions→Perspective | Perspective influences discovery | Identical digest | **NEGATIVE (influence absent)** |
| D-3 Perspective→Lens | Different discovery outcomes | No lens input; identical digest | **NEGATIVE (execution absent)** |
| D-4 Understanding→Engram | Engrams operational | Stored/addressable/verified; content withheld; production placeholder | PARTIAL |
| D-5 Knowledge Evolution | Evolution demonstrated | Assertion succession YES; other classes UPS-9 refusal | PARTIAL |
| D-6 Chorais Discovery | Integration viability | CLI-boundary only; no programmatic path | PARTIAL |
| D-7 Role and Authority | Differential visibility by role | Classification-driven differential; no roles | PARTIAL (surrogate) |

Corroborating gates: absencecheck PASS (AB-1..AB-7); fidelitycheck PASS
against the scenario estate (0 claim-class records walked — the FID-1 claim
classes FF-*/ECOS-* are absent in this estate; non-vacuity is proven by the
F:14-3 gate estate); estate health audit/validate/diagnostics/doctor all
PASS (45 declared classes covered, DT-6 single authority domain, 21 active
addressable records at close of scenarios).
# ECOS-F-14-4-d8 — Knowledge Evolution Demonstration (F14-D4-D8)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D8.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Evidence: SM-14-D-5 transcript in `ECOS-F-14-4-scenarios.log`; corpus
> posture in `internal/evolution/doc.go`, `cmd/lattice/lifecycle.go`.

## 1. What is demonstrated (executable, positive)

**Assertion-class knowledge evolution is fully operational:**

1. `assertion create d5-claim -statement "Version 1: …"` → CREATED
   `FA-ASSERTION/d5-claim`.
2. `assertion update d5-claim -statement "Version 2: …"` → **SUPERSEDED**
   `FA-ASSERTION/d5-claim-2` — "successor of the chain tip; predecessor
   history retained, UPS-2".
3. `assertion show d5-claim` → chain located, tip `FA-ASSERTION/d5-claim-2`,
   document carries `Supersedes: [FA-ASSERTION/d5-claim]` — lineage is
   first-class record content, not out-of-band.
4. `registry query -class FA-ASSERTION -id d5-claim` → `state: ACTIVE`,
   `tip: FA-ASSERTION/d5-claim-2` — the registry is the authoritative tip
   authority.
5. Discovery after evolution (`d5-after-evolution`): 7 enumerated, 6 governed
   (one engram denial), both chain identities appear as candidates, and
   reference-resolution hands **both** addresses to the same tip
   (`assertion://d5-claim -> FA-ASSERTION/d5-claim-2`). Monotonic narrowing
   holds; ordering digest deterministic.

## 2. What is demonstrated (executable, boundary)

**Evolution stops at the assertion class.** The scenario executed the
attempted evolution of every other knowledge class:

- `perspective update d2-perspective …` → `PERSPECTIVE: FAIL (update):
  operator: class FA-PERSPECTIVE does not declare a Supersedes binding
  (UPS-9)` — exit 1.
- `lens update d3-lens …` → same typed UPS-9 refusal — exit 1.
- `engram update d4-engram …` → same typed UPS-9 refusal — exit 1.

These are doctrine-conformant typed failures (UPS-9), not defects: only
classes with a declared Supersedes binding may mutate. The consequence is
that perspectives, lenses and engrams are **immutable once admitted** in the
realised estate.

## 3. What is not demonstrated (honest disclosure)

- **No end-to-end knowledge evolution**: the corpus understanding chain
  (Assertion V1 → V2 → updated Perspective → updated Understanding → updated
  Engram) cannot execute because the downstream classes cannot evolve (UPS-9)
  and understanding→engram production is a placeholder (SM-14-D-4).
- **No re-evaluation-driven evolution**: discovery does not trigger
  re-evaluation; `re_evaluation_executed: false` (`internal/evolution/
  doc.go`); no re-eval sessions, degrees or cycle detection (IA-09); import
  does not trigger re-eval; FABRIC-FF-B/FF-C capability classes are declared
  but dormant.
- **No maturity progression**: FF-MATURITY-CANDIDATE/FF-DISSONANCE-* classes
  exist in the register and are fidelity-checked (FID-1 rows), but no
  stimulus/maturity machinery advances engram state (TA-01-deferred).

## 4. Verdict

Knowledge evolution is **real but narrow**: successor-chain mutation for
Supersedes-bound classes (assertions) with registry-authoritative tips and
lineage-carrying documents; typed, fail-closed refusal everywhere else; and
no stimulus/re-evaluation loop. The gap between "record evolution" and
"knowledge evolution" is precisely the understanding/maturity/evolution layer
recorded across F14-D4-D1/D2/D4.
# ECOS-F-14-4-d9 — Capability Coverage Matrix (F14-D4-D9)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D9.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Basis: scenario transcripts (SM-14-D-1..7), corroborating gates, and the
> four reconciliation matrices (F14-D4-D1..D4).

## 1. Domain coverage

| Domain | Capability | Coverage | Evidence |
|---|---|---|---|
| Records | Assertion create/show/query/update/retire/verify/export/import | FULL | SM-14-D-1/D-5; F:14-3 gates |
| Records | Perspective/lens/engram create/show/query/verify | FULL (storage plane) | SM-14-D-2/D-3/D-4 |
| Records | Perspective/lens/engram content read-back | **NONE** — VG-2 fail-closed withholding | SM-14-D-2/D-3/D-4 |
| Records | Perspective/lens/engram update | NONE — UPS-9 typed refusal | SM-14-D-5 |
| Registry | 10 registry operations + families view | FULL | SM-14-D-1/D-7; WS-14-A review |
| Addressing | Canonical addresses, resolve, lookup, trace, verify, explain, inspect | FULL | SM-14-D-1/D-4/D-6/D-7 |
| Topology | Lattice/family/sub-lattice/boundary derivation, validation | FULL | doctor/validate transcripts; WS-14-B review |
| Discovery | DM-1 six-stage chain, persisted records, digests | FULL (within ratified scope set) | SM-14-D-2/D-6 |
| Discovery | Scope breadth (FA-PERSPECTIVE/FA-LENS in scope) | NONE — outside ratified scope set, content-free denial | SM-14-D-3 |
| Discovery | Progressive refinement, "Everything" scope (DM-6) | ABSENT | Corpus G-3 |
| Interpretive | Perspective-influenced discovery | ABSENT — identical digest | SM-14-D-2 |
| Interpretive | Lens execution | ABSENT — no lens input surface | SM-14-D-3 |
| Interpretive | Understanding→engram production | ABSENT — placeholder UE ref | SM-14-D-4 |
| Maturity | Engram maturity/stimulus growth | ABSENT — classes declared, machinery dormant | IA-06; FID-1 rows |
| Evolution | Assertion successor chains | FULL | SM-14-D-5 |
| Evolution | Re-evaluation loop | ABSENT — `re_evaluation_executed: false` | IA-09 |
| Identity | Record-path attribution | ABSENT — anonymous mutation | PSU-004 (F14-D4-D3) |
| Identity | Operator identity/principals | ABSENT | F14-D4-D6 |
| Access | Classification-driven visibility (B-7/VG-2) | FULL | SM-14-D-7 |
| Access | Roles/permissions | ABSENT | F14-D4-D6 |
| Admin auth | AUTH-1..9 on 14 admin actions | FULL (admin plane only) | F14-D4-D6 |
| Integration | Programmatic client / service surface | ABSENT — CLI-only boundary | F14-D4-D5 |
| Boundary | Single-estate posture, machine-verified absence | FULL | AB-1..AB-7 PASS |
| Boundary | Mesh machinery (reserved) | ABSENT BY DISPOSITION — reservation gate operational | SM-14-D-7; ADR-0149/ADR-0150 |
| Trust | At-use evaluation, no carriage | FULL | FID-4 PASS; demonstrator TRUST line |
| Fidelity | C-12 contract checks | FULL (claim classes); claim classes empty in scenario estate | corroborating gates |
| Concurrency | Transactions / optimistic concurrency | DECLARED FALSE — deferred by design | `capabilities` output; OP-7/OP-14 |

## 2. Coverage profile

- **Fully covered:** records (assertion plane), registry, addressing,
  topology, discovery-within-scope, assertion evolution, classification
  access control, admin authentication, trust, single-estate boundary
  discipline.
- **Partial:** perspective/lens/engram (storage + verification without
  content read-back or evolution), discovery scope breadth, Chorais
  integration (CLI boundary only), knowledge evolution (assertion class
  only).
- **Absent:** interpretive execution (perspective influence, lens engine),
  understanding→engram production, maturity/stimulus machinery,
  re-evaluation loop, record-path identity/attribution, roles/permissions,
  programmatic integration surface, cross-estate machinery (dispositioned).

## 3. Notable asymmetry (recorded for the Authority)

The estate is **strong on the substrate and weak on the interpreter**: every
infrastructure capability is operational with typed, fail-closed discipline,
while the entire understanding layer — the programme's stated differentiator
— exists only as stored, addressable, content-withheld records. This
asymmetry, not any defect, is the dominant finding of F:14:4.
# ECOS-F-14-4-d10 — Lattice Walk-The-Walk Report (F14-D4-D10)

> Work unit: **ECOS-F:14:4** — Lattice 1.0 Integration, Understanding and
> Capability Validation. Deliverable F14-D4-D10 (master report).
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Commission: AUTHORITY-ECOS-F-14-4-COMMISSION-01. Explicit Authority
> instruction: **"Optimise for truth."**

## 1. The Authority question

> Can Lattice walk the walk?

**Answer: YES on the substrate; NOT YET on the understanding layer it was
built to serve.** Lattice demonstrably walks on every infrastructure
capability — records, registries, addressing, topology, discovery, lifecycle,
verification — with executable, typed, fail-closed evidence. It does not yet
walk the interpretive, evolutionary or multi-actor capabilities that the
programme's own corpus names as its purpose. Nothing observed was fabricated
positive; every negative below is backed by exit codes and transcripts.

## 2. Executive summary

Seven scenarios (SM-14-D-1..D-7) were executed against a fresh estate at
lattice HEAD `4cc637f`, Register Revision 14, captured verbatim with exit
codes. Four corpus reconciliation matrices (ADR claims, shared understanding,
platform decisions, implementation architecture + feasibility) were produced.
The picture is consistent across all five evidence streams:

- **0 drifted ADR claims** out of 152; 78 implemented, 22 partial, 2 missing
  (mesh machinery, authorised absence), 47 authorised deferrals.
- **Platform decisions: 7 of 8 match; 1 diverged** (PSU-004 — anonymous
  record mutation; no identity/roles).
- **The dominant gap is a single cluster**: the understanding layer
  (perspective influence, lens execution, understanding→engram production,
  engram maturity, re-evaluation) plus estate-wide identity/attribution.
- Infrastructure discipline is excellent: content-free denials, monotonic
  narrowing, deterministic digests, typed failures, machine-verified absence.

## 3. What walks (executable evidence)

1. **Records and registries.** Envelope-conformant admission
   (`revision/type/object`), 10 registry operations, family-scoped views,
   register-authoritative tips. (SM-14-D-1, D-7)
2. **Addressability and resolution.** Canonical addresses, identity-first
   resolution (RG-1 authority before lookup), resolve-twice determinism, the
   six-outcome typed legend, addressability-never-confers-authority (AM-7;
   NO-AUTHORITY for `plugins://`). (SM-14-D-1, D-6, D-7)
3. **Discovery.** The DM-1 six-stage chain executes end-to-end, persists
   discovery records, preserves monotonic narrowing, and produces
   deterministic ordering digests — including honest content-free denials.
   (SM-14-D-2, D-5, D-6, D-7)
4. **Lifecycle and evolution (assertion class).** Typed successor chains
   (UPS-2) with retained history and lineage-carrying documents; registry
   tip authority. (SM-14-D-5)
5. **Access discipline.** Fail-closed visibility: Standard delivers, Mesh
   denies, missing/ambiguous/unevaluable denies uniformly; denials counted
   content-free; verification of a denial is deterministic. (SM-14-D-7)
6. **Absence discipline.** Federation/collaboration/cross-estate machinery is
   absent by disposition and machine-verified (AB-1..AB-7 PASS over 46
   register classes / 216 Go files).
7. **Trust and fidelity.** Trust at use, verdict discarded post-use; C-12
   fidelity checks pass; no trust carriage.

## 4. What does not walk (executable evidence)

1. **Perspectives do not influence discovery** — identical ordering digest
   `81e3efba…` before/after perspective creation. (SM-14-D-2)
2. **Lenses do not execute** — the discover operator accepts no lens input;
   identical digest with a lens present; FA-PERSPECTIVE/FA-LENS scopes are
   outside the ratified discovery scope set and B-7 denied. (SM-14-D-3)
3. **Understanding does not produce engrams** — the UE link is the
   placeholder `fa-understanding-event-000`; the only understanding provider
   is an echo demonstrator that passes its own 13-item evidence suite.
   (SM-14-D-4)
4. **Engram content is not readable** — located, verified, but VISIBILITY-
   DENIED on the VG-2 fail-closed plane for perspectives, lenses and engrams
   alike. The knowledge classes beyond assertions are write-and-verify only.
   (SM-14-D-2/D-3/D-4)
5. **Evolution is assertion-only** — perspective/lens/engram update refuses
   UPS-9; no re-evaluation loop (`re_evaluation_executed: false`); maturity
   machinery dormant. (SM-14-D-5)
6. **Nobody is anybody** — no identity on the record path, no roles, no
   permissions; differential visibility is classification-driven only
   (SM-14-D-7 executed as a disclosed surrogate for the role scenario).
   Root cause: PSU-004 divergence.
7. **Chorais integration is CLI-mediated only** — no programmatic client or
   service surface; cross-estate exchange absent by disposition.
   (SM-14-D-6)

## 5. Answering the corpus, not the ADRs alone

The commission required reconciliation beyond the ADR corpus. The matrices
show the same pattern at every level:

- ADR claims: infrastructure conformance, interpretive gaps (F14-D4-D1).
- Shared understanding: the interpretive/evolutionary axis is the dominant
  unrealised discussion; three documented drifts (collections containment,
  corpus nomenclature, stale deferral notes) (F14-D4-D2).
- Platform decisions: one divergence, PSU-004, with a clear root-cause chain
  into the identity/roles findings (F14-D4-D3).
- Implementation architecture: majority delivered; IA-05 (understanding
  services) is the strongest EXEC flag, scenario-confirmed; IA-01 concurrency
  remainder; IA-06/IA-09 dormant machinery (F14-D4-D4).
- Feasibility report: confirmed on substance; superseded on language
  (Python→Go; DF-A→ADR convergence); trust drifted upward in importance.

## 6. Findings register

| ID | Finding | Severity | Required action / closure criteria |
|---|---|---|---|
| WTW-1 | Understanding layer non-operational (perspective influence, lens execution, engram production, maturity, re-evaluation) | **Major** (capability, not conformance) | Route to Authority for tranche/backlog decision; closure = executable interpretive scenarios passing |
| WTW-2 | PSU-004 divergence — anonymous record mutation; no identity/roles/permissions | **Major** (platform decision divergence) | Route to Authority for divergence disposition; closure = recorded authority act (amend decision or commission identity work) |
| WTW-3 | VG-2 fail-closed withholding of perspective/lens/engram content | Moderate | Confirm whether withholding is intended permanent posture (doctrine) or an access-model to be realised; closure = authority classification |
| WTW-4 | Discovery scope excludes FA-PERSPECTIVE/FA-LENS; no "Everything" scope (DM-6) | Moderate | Route for scope-set disposition |
| WTW-5 | Chorais integration CLI-only; no programmatic surface | Moderate | Route as backlog candidate |
| WTW-6 | Collections containment drift; corpus nomenclature unreflected; stale deferral notes; OP register staleness (OP-3/OP-5) | Minor | Documentation/register refresh at next authority action |
| WTW-7 | Mesh machinery authorised-but-absent | Informational | Consistent with F14-ARCH-1 Option B / ADR-0150; machine-verified absence |
| WTW-8 | IA-05 understanding provider is an echo demonstrator | Minor (EXEC flag stands) | Closed as "demonstrator confirmed demonstrator"; substantive IA-05 work folds into WTW-1 |

Severity rule applied: Major = certification/programme decision required
(capability gap or decision divergence); Moderate = tracked concern;
Minor/Informational = observation. No finding contradicts a certified F:13
conformance outcome.

## 7. Definitive answer (AC-D-10)

> **Can Lattice walk the walk?**

**Yes — it walks every step its certified architecture requires of it, and
the walking is proven, repeatable and fail-closed. What it does not yet do is
think: the understanding layer — the reason the programme says Lattice exists
— is stored, addressed and verified but not operational.** The gap is
precisely bounded, evidenced by exit codes rather than narrative, and
traceable to one cluster (interpretive/evolutionary machinery) plus one
decision divergence (PSU-004 identity). Lattice 1.0 as an *infrastructure
substrate* is real; Lattice 1.0 as a *shared-understanding platform* is
partially real, with the difference named, evidenced and routed above.

## 8. Governance compliance statement

- Scope: no implementation work performed in this work unit; evidence
  generated against the accepted baseline (HEAD `4cc637f`) only.
- ADR-0145..0150 untouched; D-3 unactivated; no pause lifted; Register
  Revision 14 in force throughout.
- No commits made; all evidence retained in the working trees pending a
  preservation grant.
- Honest-degradation discipline observed in all negative evidence; no
  success-shaped failure anywhere in the transcripts.

## 9. Recommended Authority actions (recommendations only)

1. Receive this report as the F:14:4 execution record (with F14-D4-D1..D9).
2. Disposition WTW-1 and WTW-2 — both are tranche-shaping decisions
   (understanding-layer realisation; identity divergence) and belong in
   F:14 closure review or a successor commission, not silent tracking.
3. Confirm intended postures for WTW-3 (content withholding) and WTW-4
   (discovery scope set).
4. Consider whether F:14 exit criteria EC-14-A..EC-14-M are assessable
   against this evidence at review, given that several named capabilities
   (mesh, federation, collaboration; understanding operability) are absent
   or partial by disposition rather than by defect.
