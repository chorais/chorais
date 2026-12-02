# ECOS-F-14-1 — Execution Record

Work Unit: ECOS-F:14:1 — WS-14-A Registry Realisation
Commission: AUTHORITY-ECOS-F-14-1-COMMISSION-01
Charter: F14-CHARTER-REGISTRY.md (EG-14-E discharged by AUTHORITY-ECOS-F-14-CHARTER-APPROVALS-01)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-1-REVIEW-01

Execution date: 2026-12-02
Lattice HEAD at execution: 605e6fe (ECOS-F-13-2 baseline; all WS-14-A changes additive and uncommitted — review-ready, no preservation grant executed)

---

## 1. Execution Summary

WS-14-A executed against the certified F:13 baseline (lattice HEAD 605e6fe,
Register Revision 14). All commissioned backlog items delivered:

| Backlog | Item | Outcome |
|---|---|---|
| BL-R-1 | Registry core operations (create / update / remove / enumerate / search / query / validate / reconcile / export / audit) | Complete — `internal/registry/registry.go` |
| BL-R-2 | Authority registry family | Complete — `FamilyAuthority` (FA- scope) |
| BL-R-3 | Topology registry family | Complete — `FamilyTopology` (FC- scope) |
| BL-R-4 | Capability registry family | Complete — `FamilyCapability` (FABRIC- scope) |
| BL-R-5 | Identity registry family | Complete — `FamilyIdentity` (FB- scope) |
| BL-R-6 | Routing registry family | Complete — `FamilyRouting` (FD- scope) |
| BL-R-9 | Registry relationships (lineage, ownership, authority association, hierarchy, inheritance) | Complete within single-estate posture — see §7 |
| BL-R-10 | Registry conformance evidence (REG-1..REG-18 mapping; golden/dark/integration) | Complete — §8, §10 |
| BL-R-7 / BL-R-8 | Federation / Collaboration registry single-estate surfaces | Machinery complete; class-scope designation surfaced for Authority disposition — §6 |

Deliverable coverage against the commission:

| Deliverable | Realisation |
|---|---|
| F14-1-D1 Registry Core | `Registry` over `repository.New(st, RegisterRevision, repository.WithRegistryMode())`; `RegisterRevision = 14` (RM-1) |
| F14-1-D2 Registry Families | Five declared families as scoped views over the single registry surface (REG-6/REG-7: families own nothing, grant nothing, transfer nothing) |
| F14-1-D3 Registry Query System | `Query` (canonical tip + retirement posture), `Search`/`SearchSpec`/`SearchHit` with states ANY / ACTIVE / RETIRED (rule `F14-1-SEARCH-STATE`) |
| F14-1-D4 Registry Validation | `Validate` (conditions-never-records report: generated-contract violations + RM-1/RM-2 posture findings), `Reconcile`, `Audit`, `Export` (ACTIVE / RETIRED / TOMBSTONE states) |
| F14-1-D5 Registry CLI Surface | `lattice registry <op>` — create / update / remove / enumerate / search / query / validate / reconcile / export / audit / families; flags `-provider -location -family -class -pattern -state -id -payload -file` |
| F14-1-D6 Registry Verification Estate | Unit golden+dark (`registry_test.go`, `family_test.go`), CLI golden+dark (`cmd/lattice/registry_test.go`), cross-provider integration (`tests/registry_integration_test.go`) |

Success measure SM-3 (Registry System Operational) is evidenced by §10: the
full operation surface executes golden and dark paths on both certified
providers (filesystem, sqlite) through library, family, CLI and integration
surfaces.

## 2. Implementation Inventory (lattice repository)

All changes are additive; the only modified tracked file is the three-line
CLI dispatch wiring in `cmd/lattice/main.go`. No existing surface semantics
were altered.

| Path | Role |
|---|---|
| `internal/registry/registry.go` | Registry core: ten operations, posture disclosure, rule labels `F14-1-CLASS`, `F14-1-SEARCH-STATE` (F14-1-D1/D3/D4) |
| `internal/registry/family.go` | Registry families: five declared scopes, scoped-view operations, rules `F14-1-FAMILY`, `F14-1-SCOPE` (F14-1-D2) |
| `internal/registry/registry_test.go` | Golden lifecycle + dark corpus + conditions-never-records assertions |
| `internal/registry/family_test.go` | Scope sourcing, disjointness, refusal atomicity, owns-nothing delegation, all five family fixtures |
| `cmd/lattice/registry.go` | CLI surface (F14-1-D5): `REGISTRY:` banners, non-conformant validate/reconcile exit 1, usage exit 2 |
| `cmd/lattice/registry_test.go` | CLI golden + dark + usage corpus |
| `cmd/lattice/main.go` | 3-line dispatch wiring for `registry` |
| `tests/registry_integration_test.go` | Cross-provider integration: full lifecycle on filesystem and sqlite, all five family fixtures, dark atomicity (INV-11-5) |

## 3. Discipline Gate Results

All gates executed at lattice HEAD 605e6fe + WS-14-A working tree; logs in
`tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/`:

| Gate | Result | Log |
|---|---|---|
| `go build ./...` | clean (exit 0) | ECOS-F-14-1-build.log |
| `go vet ./...` | clean (exit 0) | ECOS-F-14-1-vet.log |
| `gofmt -l` (WS-14-A artefacts) | empty | ECOS-F-14-1-gofmt.log |
| `go run ./cmd/registergen -verify` | REGENERATION GATE: PASS (empty diff) | ECOS-F-14-1-registergen-verify.log |
| `go run ./cmd/behaviourgen -verify` | BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans) | ECOS-F-14-1-behaviourgen-verify.log |
| `go test ./...` | 33 packages ok, 0 FAIL | ECOS-F-14-1-go-test.log |

Repo-wide gofmt note (disclosed, pre-existing, not WS-14-A): `gofmt -l .`
flags `internal/contract/gen/latticecontracts_gen.go` and
`internal/harness/harness.go`. Both are outside WS-14-A scope, both are
untouched by this work unit (tracked diff is `cmd/lattice/main.go` only),
and the generated file's formatting is owned by the regeneration gate,
which passes byte-stable. Recorded as a pre-existing observation for
Authority awareness; not remediated by WS-14-A.

## 4. RC-11 Restart Determination

**RC-11-1, RC-11-2, RC-11-3: NOT TRIGGERED.**

Rationale: the registry is an additive meaning-plane surface constructed
over the certified repository layer in Registry Mode. No store, admission,
enumeration, discovery, visibility, seam or lifecycle semantics were
modified — confirmed by the byte-stable regeneration gates (§3). The
registry consumes the existing RM-1/RM-2/INV-11-5 admission path; it
introduces no new store surface and no new restart-relevant state. Store
semantics are unchanged (§8, REG-10/RM-5 posture).

## 5. Conditions-Never-Records Discipline (REG-10, RM-5)

Every refusal and every read-only report is a condition, never a record:

- `Validate`, `Reconcile`, `Audit`, `Enumerate`, `Search` are read-only;
  they persist nothing.
- All admission refusals (ET-1: RM-1 stale revision, RM-2 undeclared class,
  `F14-1-SEARCH-STATE`, `F14-1-FAMILY`, `F14-1-SCOPE`, `F14-1-CLASS`;
  ET-2: absent record, absent predecessor/target) leave the estate
  byte-identical — asserted by `estateSnapshot` / `assertEstateUnchanged`
  in the unit corpus and `regSnapshot` / `assertRegSnapshotUnchanged` in
  the integration corpus (INV-11-5 evidence).
- No registry operation writes a governance or evidence record of its own
  activity; posture is disclosed, never recorded.

## 6. BL-R-7 / BL-R-8 — Federation and Collaboration Registry Single-Estate Surfaces

The WS-14-A authorisation (AUTHORITY-ECOS-F-14-CHARTER-APPROVALS-01)
authorises "single-estate portions of BL-R-7 and BL-R-8 consistent with
F14-ARCH-1". The executed posture is recorded here for Authority
disposition at review:

1. **Machinery is complete and family-agnostic.** The family construct
   (`FamilyRegistry`, §1 F14-1-D2) is a generic scoped-view mechanism: a
   future FEDERATION or COLLABORATION family is a declared-scope mapping
   entry, not new machinery. Nothing in the implementation forecloses
   either family.
2. **No class scope is declared for either family.** Register Revision 14
   declares no record classes designated as federation-registry or
   collaboration-registry holdings (FE-* are observation classes;
   FF-* are evolution/maturity/dissonance classes; FD-EXCHANGE-RECORDS is
   already scoped to the ROUTING family by declared prefix). Under REG-17
   (declared scope, never a hand-listed grammar) and REG-8 (split
   ownership prohibited), WS-14-A did not hand-designate a class scope for
   either family: doing so would be a quasi-authority act without a
   recorded designation.
3. **Doctrine alignment.** ADR-0148 FE-2 determines registry federation as
   a composed behaviour, not a separate architectural regime or estate,
   and REG-9 fences family-federation content to the :12:6 estate. The
   realised posture — no federation mechanism, no federation family, full
   single-registry operability — is consistent with that doctrine.
4. **Operability preserved.** All declared classes outside the five
   declared families remain fully operable through the unscoped Registry
   surface (REG-18 completeness posture), exercised by the unscoped-surface
   tests.

**Item for Authority disposition:** whether the single-estate portion of
BL-R-7/BL-R-8 is (a) accepted as realised by items 1–4 above, or (b)
requires an explicit declared-scope designation act (a governance act,
outside WS-14-A authority). No further WS-14-A action is recommended
absent Authority direction.

## 7. BL-R-9 — Registry Relationships (single-estate posture)

Realised within the single estate and the F14-ARCH-1 Option B scope:

| Relationship | Realisation |
|---|---|
| Lineage | Successor/tombstone chains over the repository index: `Update` (UPS-1), `Remove` (DEL-1/DEL-2), `Query` discloses `Tip`, `State`, `RetiredBy`, `TombstoneFor`; `Search` discloses chain state; `Export` discloses ACTIVE/RETIRED/TOMBSTONE per record |
| Ownership | REG-8 posture: ownership attaches to the owning Authority Domain, never to a family; family membership never changes ownership (scope constrains, never empowers) |
| Authority association | REG-1/REG-10: the registry is the domain's governed meaning-plane surface and an Exercise Point, never an authority source; every operation exercises authority under the recorded RM-1/RM-2/INV-11-5 gates |
| Hierarchy / inheritance | Single-estate posture: one registry surface, five declared families composing the domain's scope (REG-18); no nested or hierarchical registry estates exist to relate |
| Federation membership / route participation | **Not realised — conformant absence.** Cross-estate and cross-boundary participation are F14-ARCH-1-excluded and remain D-3 future-programme concerns; REG-18 (registry independent of federation) and FE-2 (registry federation is composed behaviour, not a separate mechanism) are honoured by structural absence |

## 8. REG Conformance Matrix (BL-R-10)

Mapping of the realised registry surface to ADR-0147 (REG-1..REG-18),
F12-RFC-REG-01 and the C-4/C-5/C-9 dispositions. Evidence references are
test suites from §1 F14-1-D6.

| Rule | Doctrine | Realisation | Evidence |
|---|---|---|---|
| REG-1 | Registry is the governed meaning-plane surface; not the domain, not a node, not a federation participant | `Registry` over repository Registry Mode; no authority, no boundary semantics | registry_test golden/dark |
| REG-2 | Responsibilities: admission, canonical arbitration, taxonomy holdings, posture disclosure | Create/Update/Remove admission; Query canonical-tip arbitration; Enumerate/Search holdings; Posture/Audit RM-11 disclosure | registry_test, integration lifecycle |
| REG-3 | Non-responsibilities: no authority origination, no ontology authorship, no governance ownership | Registry holds no authority state; refusals are conditions; validation is layer-1 conformance only | family_test owns-nothing; registry_test dark |
| REG-4 | Relationship map: domain owns-and-exercises; collections supported-without-containing; AKS served-without-constituting | Domain ownership exercised via admission gates; collections/AKS surfaces not in WS-14-A scope (no contrary realisation) | registry_test posture |
| REG-5 | Entrypoint role architectural; hub component is implementation | `lattice registry` CLI is the operator entrypoint; no RegistryHub component claimed | cmd/lattice/registry_test |
| REG-6 | Families exist as governance constructs | `FamilyRegistry` scoped views; families declare structure only | family_test scope sourcing |
| REG-7 | Families own nothing, grant nothing, transfer nothing | Scoped ops delegate after enforcing declared scope; scope constrains, never empowers | family_test owns-nothing delegation |
| REG-8 | Split ownership prohibited; at most one family per class | Prefix-disjoint family scopes; `FamilyOf` resolves at most one family | family_test disjointness |
| REG-9 | ADR-0159 federation content fenced to :12:6 | No family-federation machinery introduced | family_test (absence); §6 |
| REG-10 | No new authority surface | All refusals ET-1/ET-2 conditions; no governance records written by registry ops | registry_test conditions-never-records |
| REG-11 | Registry authority vs registry trust separation | Trust posture records held as FB-class data through ordinary admission; registry issues no trust verdicts | family_test FB fixture |
| REG-12 | Exercise-point operations under recorded governance | Every mutation routed through RM-1/RM-2/INV-11-5 repository Registry Mode gates | registry_test golden/dark |
| REG-13 | Exercise Point, not Authority Source (AD-12-4-R3) | Admission governed by declared register posture; registry never self-originates admissibility | registry_test RM-1/RM-2 dark |
| REG-14 | Layering: ontology ⊃ taxonomy ⊃ meaning ⊃ registry holdings | Class scope sourced from generated contract layer (taxonomy); one canonical entry per meaning (tip resolution); registry as arbiter surface | family_test scope; registry_test query |
| REG-15 | Canonical meaning through governed admission | Create/Update/Remove route generated-contract validation + Registry Mode gates; Query serves only current truth (retired content never served as current) | registry_test lifecycle; integration |
| REG-16 | Taxonomy ownership follows authority | Family scopes derived mechanically from the declared register; no registry-side taxonomy authorship | family_test scope sourcing |
| REG-17 | Scheme/routing declaration: declared scope, no global grammar | Family-to-class mapping is prefix-declared scope over `gen.ContractClassIDs()`; never hand-listed | family_test scope sourcing |
| REG-18 | Registry independent of federation; composition completeness | Classes outside every family fully operable unscoped; no federation participation machinery | registry_test unscoped ops; §6, §7 |
| F12-RFC-REG-01 | CLOSED (AD-12-8-R6); closure estate owned by ADR-0150 | No registry-federation mechanism created (FE-2 composed behaviour); single-estate completeness preserved | §6, §7 |
| C-4 | RECLASSIFIED (cross-estate taxonomy assignment routed to :12:5) | No cross-estate taxonomy assignment performed; single-estate scope only | F14-ARCH-1 conformance, §9 |
| C-5 | RESOLVED-BY-LAYERED-OWNERSHIP-MODEL | Domain-owned default; family ownership structurally impossible (families own nothing) | family_test owns-nothing |
| C-9 | RESOLVED-BY-RETIREMENT (flattened-mirror assumption retired) | No flattened-mirror or RegistryHub assumption realised; entrypoint role only (REG-5) | cmd/lattice/registry_test |

## 9. F14-ARCH-1 Conformance (Option B, single estate)

The F14-ARCH-1 disposition (Option B) authorises registry-family,
collaboration and federation machinery within the certified single-estate
model and does not authorise cross-estate federation, cross-estate
interoperability, cross-boundary collaboration, D-3 activation or ADR-0150
amendment.

WS-14-A conforms by construction:

- Single estate only: one registry surface over one store; no second
  estate, no cross-estate references, no super-registry (ADR-0148 XE-4
  negations honoured).
- No cross-boundary collaboration machinery (collaboration channels,
  routing, visibility) — S-6 remains WS-14-B/D-scoped.
- No cross-estate federation machinery — S-5 remains WS-14-B/D-scoped.
- ADR-0145..ADR-0150 untouched; Register Revision 14 unchanged (RM-12:
  registry realisation operates on registry constructs, not the register).
- No D-3 candidate activated; no standing pause lifted.

## 10. Verification Command Record

```
go test ./internal/registry/... -v        PASS (unit golden + dark)
go test ./cmd/lattice/ -run TestRegistry  PASS (CLI golden + dark + usage)
go test ./tests/ -run TestRegistry -v     PASS (cross-provider integration:
                                          lifecycle, families, dark corpus —
                                          filesystem and sqlite)
go test ./...                             PASS (33 packages, 0 failures)
go vet ./...                              clean
go build ./...                            clean
gofmt -l (WS-14-A artefacts)              empty
go run ./cmd/registergen -verify          REGENERATION GATE: PASS (empty diff)
go run ./cmd/behaviourgen -verify         BEHAVIOURAL CORPUS GATE: PASS
```

Integration highlights (tests/registry_integration_test.go):

- Full lifecycle (create → update → remove → retired-posture query)
  completes on both filesystem and sqlite providers.
- All five registry families admit their declared fixtures with correct
  class attribution and registry-mode posture disclosure (RM-11).
- Dark corpus: undeclared-class admission refused (RM-2, ET-1); terminal
  retirement retry refused (DEL-2, ET-2); every refusal estate-atomic
  (INV-11-5); scoped query of an in-scope retired record resolves with
  retired posture and never serves retired content as current (REG-15).

## 11. Out-of-Scope / Deferred (unchanged posture)

- WS-14-B (topology & addressing realisation) and WS-14-C (CLI & human
  testing realisation) remain commissioned and unexecuted by this record.
- S-5 federation realisation and S-6 collaboration realisation remain
  F14-ARCH-1-scoped to the single estate and are WS-14-B/D work.
- BL-R-4 capability-registry HR-6/GAP-6 discharge opportunity (scheme
  enumeration posture) is available to WS-14-B addressing work; not
  discharged by WS-14-A.

## 12. Execution Integrity

- No architectural determination made or reopened; ADR-0145..ADR-0150
  untouched (tracked diff: `cmd/lattice/main.go` 3-line wiring only).
- No Store-semantics change (§4); regeneration gates byte-stable (§3).
- No commit executed: the working tree remains review-ready pending
  AUTHORITY-ECOS-F-14-1-REVIEW-01 and any subsequent preservation grant.
- No standing pause lifted; no D-3 candidate activated; Register Revision
  14 unchanged throughout.
