# ECOS-F-14-2 — Execution Record

Work Unit: ECOS-F:14:2 — WS-14-B Topology & Addressing Realisation
Commission: AUTHORITY-ECOS-F-14-2-COMMISSION-01
Addendum: AUTHORITY-ECOS-F-14-2-ADDENDUM-01 (BL-A-9 Object Addressability Model, AC-21..AC-26)
Sub-commission: AUTHORITY-ECOS-F-14-2B-COMMISSION-01 (F14-2B-D1..D5)
Charter: F14-CHARTER-TOPOLOGY.md (EG-14-F discharged by AUTHORITY-ECOS-F-14-CHARTER-APPROVALS-01)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-2-REVIEW-01

Execution date: 2026-12-02
Lattice HEAD at execution: 62296fa (ECOS-F-14-1 preservation baseline; all WS-14-B changes additive and uncommitted — review-ready, no preservation grant executed)

---

## 1. Executive Summary

WS-14-B executed against the preserved WS-14-A baseline (lattice HEAD
62296fa, Register Revision 14, clean tree). The workstream realises the
F:12 topology and addressability doctrine (ADR-0145, ADR-0146) as
executable implementation: derived topology, the executable node test,
the addressing engine with typed resolution failures, the locator-plane
renderings, the real DM-1 discovery chain, and the operator-facing CLI
estate. All commissioned backlog items are delivered, including the
addendum item BL-A-9 and the sub-commission deliverables F14-2B-D1..D5.

All gates pass. 35 packages test clean on both certified providers. The
regeneration gates are byte-stable. No Store semantics changed, so the
RC-11 restart obligations are not triggered.

Zero architectural divergence is reported: every construct is a
presentation of structure that already exists in register authority and
the realised estate (N-5). No D-3 candidate was activated. No standing
pause was lifted. No ADR-0145..ADR-0150 file was touched.

## 2. Deliverable-by-Deliverable Mapping

| Deliverable | Realisation |
|---|---|
| F14-2-D1 Topology Core | `internal/topology/topology.go` — `Derive` over register authority + realised estate (fail closed on nil store, empty register, repository refusal); single domain `core` (DT-6); seven boundaries (DOMAIN + five family scopes + REG-18-UNSCOPED OPERABILITY); locator-plane scopes `lattice://core/scope/<name>` (TD-7R/SL-1); containments; pairwise-disjointness verification (REG-8); `Validate` (6 checks); deterministic `Graph()` DOT rendering |
| F14-2-D2 Addressing Core | `internal/addressing/` — `identity.go` (Identity model, version carried never canonical), `address.go` (`ParseAddress`: object / registry-mode / locator kinds; AA-1 designation boundary enforced at parse; AM-6 locator kinds closed), `resolution.go` (`Resolver`: staged RG-1 authority consultation -> registry chain lookup -> chain-state -> layer-1 revalidation -> B-7 visibility gate; typed failure taxonomy INVALID-ADDRESS / AUTHORITY-BOUNDARY / NO-AUTHORITY / UNRESOLVED / VISIBILITY-DENIED / ESTATE-INCONSISTENCY), `objectmodel.go` (mechanical 45-class registry mapping matrix; routed overlay), `chain.go` (executable DM-1 discovery chain) |
| F14-2-D3 Discovery Realisation | `internal/addressing/chain.go` — the DM-1 chain Governance → Visibility → Discovery → Addressing/Resolution decomposed into six traced, non-reorderable stages (ADR-0133 Det.7) with checked monotonic narrowing, delegating discovery to the REAL B-8 executor (never a doctrinal model); DM-8 collection filter narrows, never widens |
| F14-2-D4 Node-Test Demonstration | `internal/topology/nodetest.go` — `EvaluateNodeTest` with closed N-2 surface taxonomies (authority-plane surfaces verified against the live derived estate; implementation-plane surfaces demonstrate where an estate runs, never node existence; unclassifiable surfaces fail closed); `CoreCandidate()` single-authority-domain demonstration; candidates evaluated, never persisted |
| F14-2-D5 Topology CLI Surface | `cmd/lattice/topology.go` (list/show/validate/graph/verify), `cmd/lattice/address.go` (list/show/resolve/verify/trace), `cmd/lattice/node.go` (list/show/address/verify + fail-closed create/remove) — all operating on real implementation state over the certified providers |
| F14-2-D6 Verification Estate | Unit golden+dark: `internal/topology/topology_test.go`, `internal/topology/nodetest_test.go`, `internal/addressing/addressing_test.go`; CLI golden+dark: `cmd/lattice/topology_addressing_test.go`; cross-provider integration provider-shake: `tests/topology_addressing_integration_test.go`; gate logs §8 |
| F14-2B-D1 Object Addressability Model | `internal/addressing/objectmodel.go` + companion specification `ECOS-F-14-2B-object-addressability-specification.md` |
| F14-2B-D2 Registry Mapping Matrix | `ObjectModel()` — mechanically derived over `gen.ContractClassIDs()` (45 classes, REG-17 discipline: never hand-listed); rendered in the companion specification §5 |
| F14-2B-D3 Resolution Engine | `Resolver.Resolve` — uniform staged mechanism for every mapped class (seam consultation → lookup → revalidation → B-7) |
| F14-2B-D4 Object Query Capability | `LookupAddresses(classFilter, schemeFilter)` — active tips only, canonical order; CLI `lattice address list -class/-scheme` |
| F14-2B-D5 Object Verification Suite | `addressing_test.go` (identity/parse/resolution/locator/retired/chain), `topology_addressing_test.go` (CLI), `topology_addressing_integration_test.go` (provider shake), plus `lattice address verify` (parse validity + resolve-twice determinism) and `lattice address trace` (identity-first procedure disclosure) |

## 3. BL-A and BL-T Completion Matrix

| Backlog | Item | Outcome |
|---|---|---|
| BL-A-1 | Lattice addressing model | Complete — `internal/addressing/address.go` (AM-6 declared implementation rendering; scheme classification; designation boundary AA-1) |
| BL-A-2 | Node addressing | Complete — `lattice://core/node/<id>` locator + object addresses `scheme://<id>` / `scheme://core/<id>` (AM-4) |
| BL-A-3 | Sub-lattice addressing | Complete within doctrine — locator-plane scopes `lattice://core/scope/<name>` only (TD-7R/SL-1; AC-17: never an authority construct, never a node) |
| BL-A-4 | Route addressing | Complete within single-estate posture — `lattice://core/route/**` routing-plane disclosure (register-declared FD- routing classes); concrete routes are knowledge objects addressed by their own schemes |
| BL-A-6 | Identity / location / lookup / resolution | Complete — `identity.go` + `resolution.go` (identity-first procedure: authority consulted before any lookup, RG-1) |
| BL-A-7 | Verification | Complete — `lattice address verify` (parse validity, designation validity, resolve-twice determinism) + test estate |
| BL-A-8 | Addressability ≠ Authority evidence | Complete — AA-1 refusals at parse, NO-AUTHORITY for `plugins://`, locator-plane disclosures, B-7-gated content delivery; executable tests assert refusal and withholding (§6 AC-7) |
| BL-A-9 | Object Addressability Model (addendum) | Complete — `objectmodel.go` + companion specification; 45/45 declared classes mapped; routed items disclosed (§9) |
| BL-T-1 | Lattice instances / families / sub-lattice structures | Complete — `topology.Derive` single domain (DT-6), family-scope boundaries, locator-plane scopes |
| BL-T-2 | Topology boundaries / containment / separation | Complete — seven derived boundaries, six containments, REG-8 disjointness verified at derivation and at validation |
| BL-T-3 | Topology discovery | Complete — mechanical derivation from register authority + realised estate (N-5: presents existing structure, never invents) |
| BL-T-4 | Topology verification | Complete — `Validate` (six checks) + `lattice topology validate/verify` |
| BL-T-5 | Discovery chain realisation | Complete — executable DM-1 chain with six traced stages, monotonic narrowing, real executor delegation (§2, F14-2-D3) |

Note on BL-A-5 (federation addressing): federation addressing is a D-3
future-programme concern (cross-estate federation) and is not in the
authorised BL-A set (the charter authorises BL-A-1..4, 6..8). Structural
absence is disclosed, never simulated (F:13 posture HR-1/GAP-1 carries
forward; the FEDERATION/COLLABORATION family-designation absence was
accepted as structural absence at AUTHORITY-ECOS-F-14-1-REVIEW-01,
F14-R-1).

## 4. HR-2 / GAP-2 Disposition

HR-2 / GAP-2 (Node-Test capability, inherited from the F:13 certification
continuation obligations CC-2) is **discharged by this workstream**:

- The node test is executable: `topology.EvaluateNodeTest` over the live
  derived estate, with closed N-2 surface taxonomies.
- The single-authority-domain demonstration executes against the real
  implementation: `lattice node verify -id core` returns QUALIFIED over
  both certified providers (provider shake, §8).
- The negative posture is honest: implementation-only candidates and
  unclassifiable surfaces fail closed with loud reasons, asserted by
  `TestNodeTestImplementationOnlyRefuses`, `TestNodeTestUnknownSurfaceFailsClosed`,
  `TestNodeVerifyImplementationCandidateRefused` (exit 1).

Disposition recommended: **CLOSED — realisation evidence complete**. Final
closure is reserved to AUTHORITY-ECOS-F-14-2-REVIEW-01.

## 5. CLI Capability Inventory

All commands operate on real implementation state over the certified
providers (`-provider filesystem|sqlite|postgres -location L`). Mock-only
demonstrations do not exist.

| Command family | Operations | Exit discipline |
|---|---|---|
| `lattice topology` | list, show, validate, graph, verify | validate/verify non-conformant → 1; usage → 2 |
| `lattice address` | list (-class, -scheme), show, resolve, verify, trace (-address) | refusal kinds → 1; VISIBILITY-DENIED → 0 honest outcome; usage → 2 |
| `lattice node` | list, show (-id), address (-id), verify (-id / -payload / -file), create (refused), remove (refused) | create/remove → 1 authority-boundary refusal BEFORE provider open; usage → 2 |

An operator unfamiliar with the internals can:

- inspect topology: `lattice topology list/show/graph` (boundaries,
  scopes, containment, DOT graph),
- validate topology: `lattice topology validate/verify` (six checks +
  node-test verdict),
- inspect an address: `lattice address show` (kind, scheme, plane,
  designation — no authority consulted at parse),
- resolve and trace: `lattice address resolve/trace` (staged procedure,
  typed failures, honest negatives),
- verify determinism: `lattice address verify` (resolve-twice equivalence),
- run the node test: `lattice node verify` (declared candidate documents:
  `{name, basis[]}` or `{name, surfaces[]}`).

AC-20 evidence: the CLI corpus (`cmd/lattice/topology_addressing_test.go`)
asserts operator-visible disclosure on every golden path.

## 6. Acceptance Criteria Matrix (AC-1..AC-26)

| AC | Criterion | Result | Evidence |
|---|---|---|---|
| AC-1 | Every commissioned backlog item implemented | PASS | §3 matrix (BL-A-1..4, 6..8; BL-T-1..5) + BL-A-9 addendum |
| AC-2 | All required deliverables exist | PASS | §2 mapping (F14-2-D1..D6; F14-2B-D1..D5) |
| AC-3 | Address model executable and testable | PASS | `TestParseAddressValid`, `TestParseAddressRefusals`, `TestSchemeForClass`, `TestResolveDelivers` |
| AC-4 | Topology model executable and testable | PASS | `TestDeriveSingleEstate`, `TestValidateConformant`, `TestGraphDeterministic` |
| AC-5 | Node-test demonstration executes against real implementation | PASS | `TestNodeTestCoreQualifies`, provider shake `TestProviderShakeNodeVerdicts`, CLI `TestNodeVerifyCoreQualifies` |
| AC-6 | Discovery-chain end-to-end resolution | PASS | `TestChainEndToEnd` (enumerated 2 → governed 1 → collected 1 → discovered 1 → designated 1 → resolved 1, monotonic, digest disclosed) |
| AC-7 | Addressability ≠ Authority evidenced by executable tests | PASS | AA-1 parse refusal (`TestParseAddressForeignDesignation`), NO-AUTHORITY (`TestResolveNoAuthority`), VISIBILITY-DENIED withholding (`TestResolveVisibilityDenied`), DT-2 node create/remove refusals (`TestNodeCreateRemoveRefused`) |
| AC-8 | CLI operates against real implementation state | PASS | All CLI tests seed real providers; no mock path exists in the command implementations |
| AC-9 | Golden tests exist | PASS | Golden paths across unit, CLI and integration corpora |
| AC-10 | Dark tests exist | PASS | Refusal/withholding corpus: parse refusals, AA-1, NO-AUTHORITY, UNRESOLVED, retired-withheld, N-2 refusals, unclassifiable fail-closed, node create/remove |
| AC-11 | Integration tests exist | PASS | `tests/topology_addressing_integration_test.go` (cross-provider shake, five scenarios) |
| AC-12 | Regeneration gates pass | PASS | registergen PASS (empty diff); behaviourgen PASS (empty diff, 0 orphans) — §8 |
| AC-13 | `go test ./...` passes | PASS | 35 packages ok, 0 FAIL — §8 |
| AC-14 | `go vet ./...` passes | PASS | exit 0 — §8 |
| AC-15 | `go build ./...` passes | PASS | exit 0 — §8 |
| AC-16 | gofmt verification passes | PASS for WS-14-B artefacts | Repo-wide `gofmt -l` flags only the two pre-existing files (F14-R-2 posture carried from WS-14-A) — §8 |
| AC-17 | No divergence from ADR-0145 / ADR-0146 | PASS | DT-6 single domain; N-2 closed taxonomies; TD-7R/SL-1 locator-plane-only sub-lattice posture; AM-6 declared renderings disclosed as implementation renderings, never an adopted global grammar; AM-4 local-only designation; DT-2 refusal posture |
| AC-18 | No D-3 activation | PASS | §9 governance statement; no cross-estate, federation-realisation or D-3 surface exists in the diff |
| AC-19 | No Store semantic change requiring RC-11 restart | PASS | §8 RC-11 determination: NOT TRIGGERED (byte-stable regeneration gates) |
| AC-20 | Operator can inspect topology and addressing through the CLI | PASS | §5 inventory + CLI disclosure corpus |
| AC-21 | Every durable object family has a declared registry mapping | PASS | `ObjectModel()` over all 45 declared classes (mechanical, REG-17); companion specification §5 |
| AC-22 | Every mapped object family has a canonical address format | PASS | `AddressPattern = scheme://<id>` per class; locator and registry-mode formats declared; companion specification §4 |
| AC-23 | Every mapped object family resolvable through the addressing system | PASS | Uniform staged `Resolve` mechanism; `TestResolveDelivers` and locator/registry-mode corpus; companion specification §3 |
| AC-24 | Every mapped object family locatable through registry queries | PASS | `LookupAddresses` walks every declared class in canonical order; `TestAddressListCommand`; `-class/-scheme` filters |
| AC-25 | Object addressability demonstrated through executable verification | PASS | identity round-trip, parse classification, resolution outcomes, determinism, provider shake |
| AC-26 | Authority can select any object family and demonstrate lookup/resolution/inspection/verification through operator-visible interfaces | PASS | `lattice address list -class <CLASS>` / `show` / `resolve` / `verify` / `trace` accept any declared class or scheme; demonstrated for FA-ASSERTION and locator planes in the CLI corpus; uniform mechanism for the remaining classes (§5) |

## 7. Discovery-Chain Conformance Note (RR-13-2 posture)

The chain is an executable realisation over the real B-8 discovery
executor, not a reimplementation of doctrine:

- Stage 1 consults authority per scope class through the seam (RG-1) and
  evaluates B-7 per candidate through the behaviour runtime (VG-2,
  evaluation-at-access, ADR-0133 Det.7) over one shared corpus view —
  the same consumption path discovery itself uses.
- Governance-filter equality is the conformance evidence: with no
  collection filter, governanceAdmitted == discovered (both are B-7
  outcomes over the same corpus), asserted by `TestChainEndToEnd`.
- Monotonic narrowing (enumerated ≥ governed ≥ collected ≥ discovered ≥
  designated ≥ resolved) is a checked property with fail-closed violation.
- Negative outcomes are honest and content-free: visibility denials are
  counted, never content-identified; a discovery denial is terminal,
  routed and disclosed, never an error (`TestChainOutOfScopeDenial`).
- DM-9 access alignment: access is evaluated at access time through the
  behaviour runtime for every retrieval path in the chain and the
  resolver; no retrieval path bypasses B-7. The resolution engine reuses
  `behaviour.Evaluate` — the gate is consumed, never reimplemented.

## 8. Verification Results

All gates executed at lattice HEAD 62296fa + WS-14-B working tree; logs
and paired `.exit` files in
`tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/`:

| Gate | Result | Log |
|---|---|---|
| `go build ./...` | clean (exit 0) | ECOS-F-14-2-build.log |
| `go vet ./...` | clean (exit 0) | ECOS-F-14-2-vet.log |
| `gofmt -l .` (repo-wide) | 2 pre-existing files only (see below) | ECOS-F-14-2-gofmt.log |
| `go test ./...` | 35 packages ok, 0 FAIL | ECOS-F-14-2-test.log |
| `go run ./cmd/registergen -verify` | REGENERATION GATE: PASS (empty diff) | ECOS-F-14-2-registergen.log |
| `go run ./cmd/behaviourgen -verify` | BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans) | ECOS-F-14-2-behaviourgen.log |

Repo-wide gofmt note (disclosed, pre-existing, not WS-14-B): `gofmt -l .`
flags `internal/contract/gen/latticecontracts_gen.go` and
`internal/harness/harness.go`. Both are outside WS-14-B scope, both are
untouched by this work unit, and the generated file's formatting is owned
by the regeneration gate, which passes byte-stable. This is the F14-R-2
posture accepted at AUTHORITY-ECOS-F-14-1-REVIEW-01; not remediated by
WS-14-B.

**RC-11 determination: NOT TRIGGERED.** No store, admission, enumeration,
discovery, visibility, seam or lifecycle semantics were modified — the
WS-14-B surfaces are additive meaning-plane and presentation-plane
constructs over the certified repository layer, confirmed by the
byte-stable regeneration gates. RC-11-1..RC-11-3 re-execution is therefore
not required.

**Provider shake result:** topology derivation (graphs identical), node
verdicts (identical renderings), resolution outcomes (identical),
retired-chain posture (identical), and chain ordering digests (identical)
are equal across filesystem and sqlite over an identical corpus.

## 9. Governance Compliance Statement

- ADR-0145 through ADR-0150: untouched (no doctrinal file in the diff).
- Register Revision 14: preserved; `contracts/`, `internal/contract/gen/`,
  `tests/fixtures/generated/` untouched; regeneration gates byte-stable.
- Standing pauses: none lifted. Thirteen Standing Pauses remain binding.
- D-3 future-programme candidates: none activated. No cross-estate
  federation, cross-boundary collaboration, or federation/collaboration
  family designation exists in the delivered estate (REG-17 declared-scope
  discipline preserved; see the routed items below).
- F:12 determinations: none reopened. Zero architectural divergence
  reported. All discovered discipline questions are routed, not resolved
  (§10 routed items).
- No governance or evidence record was fabricated: refusals and denials
  are conditions, never records; candidates are evaluated, never
  persisted (RM-12/CR-8 discipline).

**Routed items (disclosed for Authority disposition at review):**

| Item | Status | Routing |
|---|---|---|
| New KNOWLEDGE registry family (addendum proposal) | Not implemented | A new family designation is a register amendment (RM-12/CR-8); placement follows the register mechanically (REG-17). Routed to Authority. |
| Memory (conceptual object) | Unroutable | No declared lattice record class named Memory exists in Register Revision 14; cannot be mapped without a record-model amendment. Routed to Authority. |
| Programme governance objects (ADR, Commission, Review, Charter, Workstream, Gate, Mandate, Directive) | Partially mapped | These live in the programme governance estate, not the lattice record estate; only lattice-declared governance records (FB-GOVERNANCE-RECORDS) are mapped. |
| Sub-Lattice (conceptual object) | Locator-plane only | TD-7R/SL-1 lawful residual sense rendered as `lattice://core/scope/<name>`; never an authority construct, never a node. |
| Concrete route addresses (`lattice://core/route/<x>`) | Undeclared rendering | Only `route/**` is declared in the single-estate posture (AM-6); concrete routing surfaces are knowledge objects addressed by their own schemes. |

## 10. Disclosed Limitations

1. **Node-test candidates are evaluated, never persisted.** There is no
   register class for node-test records; persisting them would require a
   record-model amendment (RM-12/CR-8), outside the commissioned scope.
   Evaluation is stateless and repeatable; candidate documents are
   supplied by the operator (`-payload` / `-file`).
2. **Sub-lattice posture is locator-plane only** (TD-7R/SL-1, AC-17):
   scopes organise and disclose visibility; they are not authority
   constructs and not topology nodes. No cross-estate sub-lattice exists.
3. **Concrete route addressing is undeclared** beyond `lattice://core/route/**`
   (AM-6 closed locator kinds); concrete routes resolve as knowledge
   objects via their own schemes.
4. **`lattice query/lookup/inspect/doctor/status/explain` are not
   implemented** — WS-14-C scope (AUTHORITY-ECOS-F-14-3-COMMISSION-01).
   `lattice query` exists in its pre-existing B-9 behaviour-command role.
5. **Node `list` discloses the single realisable node** (DT-6 reduction):
   exactly one node exists; admission/retirement are authority acts with
   no CLI surface (DT-2 refusal posture).
6. **Discovery effective scope** is the four-class declared discovery
   estate (FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP);
   requests beyond it receive the honest content-free denial, disclosed
   and terminal.
7. **gofmt drift** in two pre-existing files (§8) — disclosed, not
   remediated.

## 11. Authority Review Recommendations

WS-14-B is submitted as REVIEW-READY for AUTHORITY-ECOS-F-14-2-REVIEW-01.

Recommended review focus:

1. Confirm the BL-A/BL-T completion matrix (§3) and the AC-1..AC-26
   matrix (§6) against the commissioned scope and the addendum.
2. Confirm the HR-2 / GAP-2 closure disposition (§4).
3. Confirm the provider-shake evidence (§8) as provider-independence
   certification evidence.
4. Disposition the routed items (§9): KNOWLEDGE family placement, Memory
   unroutability, governance-object mapping posture, and the DM-9 /
   RR-13-2 conformance note (§7).
5. Determine successor direction: subject to review outcome, WS-14-C
   (CLI & Human Testing Realisation) and the mesh/federation/collaboration
   implementation posture governed by F14-ARCH-1 remain the remaining
   commissioned realisation surface.

Companion artefact: `ECOS-F-14-2B-object-addressability-specification.md`
(BL-A-9 deliverable — identity, address, resolution, registry-mapping and
verification models over the full 45-class register).
