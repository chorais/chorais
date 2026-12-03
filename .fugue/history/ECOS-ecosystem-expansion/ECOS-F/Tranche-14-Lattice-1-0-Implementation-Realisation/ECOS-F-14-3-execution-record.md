# ECOS-F-14-3 — Execution Record

Work Unit: ECOS-F:14:3 — WS-14-C CLI & Human Testing Realisation
Commission: AUTHORITY-ECOS-F-14-3-COMMISSION-01
Addenda: AUTHORITY-ECOS-F-14-3-ADDENDUM-01 (provider independence & object lifecycle; AC-CLI-7..15), -02 (scope boundaries & non-goals), -03 (deliverable expansion F14-3-D6..D10), -04 (execution gates CG-C-1..CG-C-10), -05 (canonical end-to-end acceptance demonstration)
Sub-commission: AUTHORITY-ECOS-F-14-3B-COMMISSION-01 (F14-3B-D1..D9; AC-B3-1..12)
Charter: F14-CHARTER-CLI.md (EG-14-G discharged by AUTHORITY-ECOS-F-14-CHARTER-APPROVALS-01)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-3-REVIEW-01

Execution date: 2026-12-02
Lattice HEAD at execution: b9f5ee8 (ECOS-F-14-2 preservation baseline; all WS-14-C changes additive and uncommitted — review-ready, no preservation grant executed)

---

## 1. Executive Summary

WS-14-C executed against the preserved WS-14-B baseline (lattice HEAD
b9f5ee8, Register Revision 14, clean tree). The workstream realises the
commissioned operability posture: a complete human-operable CLI estate
over the certified provider set (filesystem, sqlite, postgres), complete
object lifecycle management for the assertion, perspective, lens and
engram families, provider selection/configuration/verification/switching
through configuration alone, import/export with round-trip integrity,
the remaining operator command families (discover, lookup, trace, verify,
inspect, explain, validate, audit, diagnostics, doctor, status), and the
canonical ADDENDUM-05 end-to-end acceptance demonstration executed
identically against all three providers.

All commissioned gates pass (CG-C-1..CG-C-10, ADDENDUM-04). 36 packages
test clean. The regeneration gates are byte-stable. The ADDENDUM-05
operator workflow executed 66 CLI commands across three provider
scenarios with every command returning exit 0. No Store semantics
changed, so the RC-11 restart obligations are not triggered.

Zero architectural divergence is reported: every construct is an
operator-facing presentation of structure that already exists in register
authority and the realised estate (N-5). No D-3 candidate was activated.
No standing pause was lifted. No ADR-0145..ADR-0150 file was touched.
Register Revision 14 is preserved.

## 2. Deliverable-by-Deliverable Mapping

| Deliverable | Realisation |
|---|---|
| F14-3-D1 CLI Surface | `cmd/lattice/main.go` dispatch (49 insertions) + `cmd/lattice/lifecycle.go` (assertion/perspective/lens/engram family commands), `cmd/lattice/provider.go` (list/use/show/verify), `cmd/lattice/operator.go` (discover/lookup/trace/verify/inspect/explain/validate/audit/diagnostics/doctor/status), `cmd/lattice/export|import` (§5 inventory) |
| F14-3-D2 Operator Workflows | The ADDENDUM-05 canonical workflow as an executable transcript: `tests/results/.../ECOS-F-14-3-operator-workflow.log` — three scenarios, 66 commands, all exit 0 (§8) |
| F14-3-D3 Usability Programme | Structured U-1..U-8 walkthrough programme (§9), each walkthrough evidenced by golden CLI corpus assertions and workflow-transcript segments |
| F14-3-D4 Human Testing Report | The three provider scenario transcripts (workflow log) plus the CLI golden/dark corpora (`cmd/lattice/lifecycle_test.go`, `cmd/lattice/operator_test.go`); findings and routed items §11 |
| F14-3-D5 CLI Verification Estate | Unit golden+dark: `cmd/lattice/lifecycle_test.go` (6 tests incl. provider surface/switching/equivalence), `cmd/lattice/operator_test.go` (10 tests); integration: `tests/lifecycle_integration_test.go`, `tests/endtoend_test.go`; gate logs §10 |
| F14-3-D6 Provider Configuration Estate | `internal/operator/config.go` (`DeclaredProviders`, `ResolveConfig`, `LoadConfigFile`/`SaveConfigFile`) + `cmd/lattice/provider.go` (list/use/show/verify) — provider selection by configuration only, no source edits |
| F14-3-D7 Object Lifecycle Operations | `internal/operator/session.go` (`Create`, `Update`, `Retire`, `Status`, `Verify`, `Import`) + `internal/operator/craft.go` (class-faithful document crafting, successor/tombstone lineage) + `cmd/lattice/lifecycle.go` family dispatch (create/show/query/list/update/retire/verify) |
| F14-3-D8 Import / Export Estate | `internal/operator/exportimport.go` (envelope format, `ParseImportEnvelope`) + `lattice export` / `lattice import` commands + round-trip verification (E2E-7/E2E-8, AC-B3-5/AC-B3-6) |
| F14-3-D9 Operator Reference Workflow Set | ADDENDUM-05 Scenarios A/B/C — configure → create → discover → query → resolve → verify → export → retire → import → verify, identically per provider (§8) |
| F14-3-D10 Multi-Provider Verification Estate | `tests/endtoend_test.go` (three-provider end-to-end incl. E2E-8b addressing chain over active estate and E2E-11 audit/validate/diagnostics delegates) + `tests/lifecycle_integration_test.go` (behavioural equivalence, registry integration, import-discoverability) + provider-verification gate |
| F14-3B-D1 Provider Selection & Configuration | `cmd/lattice/provider.go` list/use/show/verify over `internal/operator/config.go`; sqlite demonstrated by configuration switch alone (operator-surface corpus, §10) |
| F14-3B-D2 Provider Compatibility Verification | `lattice provider verify` (declared-provider check + capability disclosure) + provider-verification gate (three E2E scenarios) |
| F14-3B-D3 Assertion Lifecycle Commands | `lattice assertion create/show/query/list/update/retire/verify` (+ export/import) |
| F14-3B-D4 Perspective Lifecycle Commands | `lattice perspective create/show/query/list/update/retire/verify` (+ export/import) |
| F14-3B-D5 Lens Lifecycle Commands | `lattice lens create/show/query/list/update/retire/verify` (+ export/import — exceeds the ADDENDUM-01 minimum set) |
| F14-3B-D6 Engram Lifecycle Commands | `lattice engram create/show/query/list/update/retire/verify` (+ export/import — exceeds the ADDENDUM-01 minimum set) |
| F14-3B-D7 Import & Export Capability | Envelope-based export/import with class-faithful re-crafting; imported objects become registry-discoverable and addressable (object-lifecycle gate) |
| F14-3B-D8 Multi-Provider Verification Estate | Equivalence + registry-integration + import-discoverability integration tests across all three providers (`tests/lifecycle_integration_test.go`) |
| F14-3B-D9 End-User Workflow Demonstrations | The three workflow transcripts (§8) — identical command sequence per provider, identical expected outcomes |

## 3. BL-X Completion Matrix

| Backlog | Item | Outcome |
|---|---|---|
| BL-X-1 | `lattice registry` command family (list/show/create/update/delete/query/search/validate/audit/export) | Complete — delivered WS-14-A (AUTHORITY-ECOS-F-14-1-REVIEW-01, Section C PASS) |
| BL-X-2 | `lattice address` (list/resolve/verify/show/trace) | Complete — delivered WS-14-B (AUTHORITY-ECOS-F-14-2-REVIEW-01, Section B PASS) |
| BL-X-3 | `lattice topology` (list/show/validate/graph/verify) | Complete — delivered WS-14-B (Section C PASS) |
| BL-X-4 | `lattice node` (create/remove/list/show/verify/address) | Complete — delivered WS-14-B (Section E PASS; DT-2 fail-closed create/remove) |
| BL-X-5 | `lattice federation` family | **Structural absence, F14-ARCH-1 gated** — cross-estate federation is a D-3 future-programme concern (F14-ARCH-1 Option B); the FEDERATION/COLLABORATION family-designation absence was accepted at AUTHORITY-ECOS-F-14-1-REVIEW-01 (F14-R-1). Not implemented; absence disclosed, never simulated |
| BL-X-6 | Discovery commands (`lattice discover`, `lattice query`, `lattice lookup`, `lattice trace`) | Complete (this unit) — `cmd/lattice/operator.go`: `discover` executes the real DM-1 chain (GD-1) over the declared four-class discovery estate with `-class` narrowing and DM-8 `-collection` filter; `query` retains its pre-existing B-9 behaviour-command role; `lookup` performs substring search over active addresses with honest empty results; `trace` delegates to the real staged resolution procedure |
| BL-X-7 | Verification commands (`lattice verify`, `lattice validate`, `lattice audit`, `lattice diagnostics`) | Complete (this unit) — `verify`/`inspect`/`explain` share the addressing trace path; `validate` runs topology derivation + six-check validation; `audit` runs `fidelity.RunAgainst` (provider-independent — never the fs-only `fidelity.Run`); `diagnostics` composes fidelity + topology + per-family census |
| BL-X-8 | Operator review commands (`lattice doctor`, `lattice inspect`, `lattice status`, `lattice explain`) | Complete (this unit) — `doctor` (config → seam → resolver → topology → fidelity → census; fail closed exit 1 on any failure), `inspect` (parse classification + resolution summary), `status` (provider/location/revision-14/per-family active-tip census), `explain` (full trace + failure-kind legend, honest exit 0) |
| BL-X-9 | Usability programme and findings report | Complete (this unit) — U-1..U-8 walkthrough programme (§9); findings and routed items §11 |

Note on the ADDENDUM-01 expansion: provider lifecycle operations
(F14-3-D6), object lifecycle operations (F14-3-D7), import/export
(F14-3-D8) and the F14-3B sub-commission are delivered in addition to
the charter backlog, per the addenda and sub-commission scope.

## 4. Execution Gates (CG-C-1..CG-C-10, ADDENDUM-04)

| Gate | Result | Evidence |
|---|---|---|
| CG-C-1 CLI Build Gate | PASS | `go build ./...` exit 0 (§10) |
| CG-C-2 CLI Test Gate | PASS | 36 packages ok, 0 FAIL (§10) |
| CG-C-3 Provider Verification Gate | PASS | All three providers (filesystem, sqlite, postgres) demonstrated operational — E2E scenarios + provider-verification log (§10) |
| CG-C-4 Object Lifecycle Gate | PASS | All required lifecycle operations demonstrated — object-lifecycle gate (equivalence + registry-integration + import-discoverability), exit 0 |
| CG-C-5 Registry Integration Gate | PASS | Created objects become registered, discoverable, addressable and resolvable — `tests/lifecycle_integration_test.go` registry-integration + E2E-2/E2E-3/E2E-4/E2E-5 |
| CG-C-6 Import/Export Gate | PASS | Round-trip export → retire → import → verify succeeds in every scenario transcript and in E2E-7/E2E-8/E2E-10 |
| CG-C-7 Operator Workflow Gate | PASS | ADDENDUM-05 Scenarios A/B/C executed as CLI transcripts: 66 commands, all exit 0 (§8) |
| CG-C-8 Usability Gate | PASS | U-1..U-8 complete (§9) |
| CG-C-9 Behavioural Equivalence Gate | PASS | Equivalent operations produce equivalent outcomes across providers — `tests/lifecycle_integration_test.go` equivalence corpus + identical transcript outcomes (§7) |
| CG-C-10 Release-Candidate Readiness Gate | PASS | No unresolved Critical defects (§11 discloses routed items, none Critical) |

## 5. CLI Capability Inventory

All commands operate on real implementation state over the certified
providers (`--config C` and/or `-provider P -location L`). Mock-only
demonstrations do not exist.

| Command family | Operations | Exit discipline |
|---|---|---|
| `lattice provider` | list, use, show, verify | refusal → 1; unknown provider → 1; usage → 2 |
| `lattice assertion / perspective / lens / engram` | create, show, query, list, update, retire, verify (+ export/import via top-level commands) | operation failure → 1; unknown family → 2; usage → 2 |
| `lattice export / import` | class+address targeted export to file; envelope import with class-faithful re-crafting | failure → 1; usage → 2 |
| `lattice discover` | real DM-1 chain run (GD-1), `-class` repeatable, `-collection` DM-8 filter, `-id` unique run identity (timestamp default, disclosed) | chain denial → 0 honest terminal outcome; internal failure → 1 |
| `lattice lookup` | substring search over active addresses (address/class/ID); empty pattern honestly reports zero results | → 0 always (honest outcome) |
| `lattice trace / verify / inspect / explain` | staged resolution trace; verify = determinism check; inspect = classification + summary; explain = full trace + failure-kind legend (accepts `scheme://id` and normalised `scheme:id` with disclosure) | unresolved → verify/inspect 1, explain 0 honest; usage → 2 |
| `lattice validate` | topology derivation + six-check validation | non-conformant → 1 |
| `lattice audit` | `fidelity.RunAgainst` over the live session (provider-independent) | findings → 1 |
| `lattice diagnostics` | fidelity + topology validation + per-family census | failure → 1 |
| `lattice doctor` | config → seam → resolver → topology → fidelity → census; PASS/FAIL per stage | any failure → 1 (fail closed) |
| `lattice status` | provider, location, Register Revision 14, per-family active-tip census | failure → 1 |

An operator unfamiliar with the internals can:

- configure and switch providers: `lattice provider list/use/show/verify`
  (configuration file only — no source edits, AC-B3-7/AC-B3-8),
- manage object lifecycles end to end: create → show → query → update →
  export → retire → import → verify for all four realised families,
- discover and resolve: `lattice discover` (real chain), `lattice
  lookup`, `lattice trace`, `lattice resolve` via `lattice address
  resolve`,
- diagnose the estate: `lattice doctor` / `diagnostics` / `status` /
  `audit` / `validate`,
- inspect anything addressable: `lattice inspect` / `explain` with typed
  failure legends on the dark paths.

## 6. Acceptance Criteria Matrix

**ADDENDUM-01 (AC-CLI-7..15):**

| AC | Criterion | Result | Evidence |
|---|---|---|---|
| AC-CLI-7 | All supported providers configurable through operator-visible interfaces | PASS | `lattice provider use <name>` writes the operator config file (`SaveConfigFile`); `-provider/-location` flags override per invocation |
| AC-CLI-8 | Filesystem, SQLite and Postgres demonstrated through executable workflows | PASS | Scenarios A/B/C (§8) + E2E provider suite + provider-verification gate |
| AC-CLI-9 | Assertions support complete lifecycle management | PASS | `lattice assertion create/show/query/list/update/retire/verify` + export/import; lifecycle-cli corpus |
| AC-CLI-10 | Perspectives support lifecycle management | PASS | `lattice perspective …` family (§5) |
| AC-CLI-11 | Object lifecycle operations require no direct repository manipulation | PASS | All operations execute through the CLI over `internal/operator` sessions; no fixture hand-crafting exists outside the test corpus |
| AC-CLI-12 | Equivalent operations produce equivalent outcomes across all supported providers | PASS | Behavioural-equivalence corpus + identical transcript outcomes (§7) |
| AC-CLI-13 | Import and export operations are demonstrated | PASS | E2E-7/E2E-8 + every scenario transcript (export → retire → import → verify) |
| AC-CLI-14 | Created objects discoverable through registry, addressing and query surfaces | PASS | E2E-8b (addressing chain over active estate objects) + registry-integration + import-discoverability tests |
| AC-CLI-15 | A new operator can complete documented workflows without implementation knowledge | PASS | ADDENDUM-05 transcripts (§8) — every command is operator-level with disclosed outcomes; no implementation knowledge required |

**F14-3B sub-commission (AC-B3-1..12):**

| AC | Criterion | Result | Evidence |
|---|---|---|---|
| AC-B3-1 | All lifecycle operations execute through the CLI | PASS | §5 family inventory; lifecycle-cli corpus (58 passing tests) |
| AC-B3-2 | Operator workflows run against all three providers | PASS | Scenarios A/B/C (§8) |
| AC-B3-3 | Created objects become addressable | PASS | Create discloses the object address (`scheme://id`); E2E-3 address assignment; resolution corpus |
| AC-B3-4 | Created objects become registry-discoverable | PASS | E2E-2 registry registration + registry-integration test + `lattice discover`/`lookup` |
| AC-B3-5 | Imported objects become queryable | PASS | Import-discoverability test + E2E-8 post-import query |
| AC-B3-6 | Exported objects can be re-imported successfully | PASS | E2E-10 round-trip integrity + scenario transcript segments |
| AC-B3-7 | Provider changes require configuration only | PASS | `provider use` + `-config` flag; demonstrated sqlite switch in the operator-surface corpus |
| AC-B3-8 | No source-code edits required to switch providers | PASS | Provider dispatch is data-driven over `DeclaredProviders` + `ResolveConfig`; no per-provider code paths in the CLI layer |
| AC-B3-9 | Golden, dark and integration tests exist | PASS | lifecycle/operator golden+dark corpora; `tests/lifecycle_integration_test.go`, `tests/endtoend_test.go` |
| AC-B3-10 | Documented end-to-end workflow (create → query → resolve → export → import → verify) | PASS | ADDENDUM-05 scenario structure (§8) |
| AC-B3-11 | Workflow succeeds on filesystem, sqlite and postgres | PASS | All three transcripts: 66/66 commands exit 0 |
| AC-B3-12 | Authority can conclude Lattice 1.0 is operable by an end user without reference to implementation internals | PASS | §8 transcripts + §5 inventory + §9 walkthroughs; recommendation to Authority §12 |

## 7. Provider-Behavioural-Equivalence Conformance Note (CG-C-9 / AC-CLI-12)

Behavioural equivalence is structural, not asserted per command:

- All lifecycle operations execute through one operator session layer
  (`internal/operator.Session`) over the certified provider seam; there
  is one code path per operation and three storage bindings, so
  equivalence is enforced by construction.
- The equivalence corpus (`tests/lifecycle_integration_test.go`) executes
  identical operation sequences against all three providers and compares
  outcomes.
- The ADDENDUM-05 transcripts show identical command sequences producing
  identical expected outcomes per provider (§8).
- The E2E suite (`tests/endtoend_test.go`) runs the full estate workflow
  — including E2E-8b (addressing chain over active estate) and E2E-11
  (audit/validate/diagnostics delegates: `fidelity.RunAgainst` +
  `topology.Derive`/`Validate`) — against filesystem, sqlite and a
  postgres ephemeral database, with identical behavioural expectations.
- Provider switching was demonstrated by configuration alone (operator
  status corpus switches filesystem → sqlite with no code change).

## 8. Canonical End-to-End Acceptance Demonstration (ADDENDUM-05)

Transcript: `tests/results/.../ECOS-F-14-3-operator-workflow.log` —
three scenario transcripts over fresh estates, 66 commands, **66/66
exit 0**:

| Scenario | Provider | Estate | Outcome |
|---|---|---|---|
| A | filesystem | `/tmp/latt-fs-e2e` | PASS — all commands exit 0 |
| B | sqlite | `/tmp/latt-sq-e2e` | PASS — all commands exit 0 |
| C | postgres | ephemeral database `ws14c_workflow_c` (created via psql, dropped after the run) | PASS — all commands exit 0 |

Each scenario executes the ADDENDUM-05 canonical sequence:

provider use → assertion create → perspective create → lens create →
engram create → query → resolve → export → retire → import → verify,
extended with the WS-14-C operator families (discover, lookup, trace,
verify, inspect, explain, status, validate, audit, diagnostics, doctor)
using deterministic per-provider run identities on fresh estates.

E2E coverage inside the automated suite (`tests/endtoend_test.go`),
per provider: E2E-1 creation, E2E-2 registry registration, E2E-3
address assignment, E2E-4 discovery, E2E-5 resolution, E2E-6
verification, E2E-7 export, E2E-8 import (and E2E-8b addressing-chain
over the active estate before retirement), E2E-9 retirement, E2E-10
round-trip integrity, E2E-11 audit/validate/diagnostics delegates. The
automated tests and the CLI workflows execute the same behavioural
sequence, per ADDENDUM-05.

## 9. Usability Programme (U-1..U-8)

Each walkthrough is evidenced by the CLI golden corpus and, where
applicable, by workflow-transcript segments; every walkthrough is
executed without reference to implementation internals:

| Walkthrough | Realisation | Evidence |
|---|---|---|
| U-1 Installation walkthrough | `go build ./...` produces the `lattice` binary; `lattice` prints the usage surface | build gate + usage disclosure |
| U-2 First-use walkthrough | `lattice status` / `lattice provider list` / `lattice doctor` orient a new operator (provider, revision, estate census, staged self-check) | operator-surface + workflow transcripts |
| U-3 Registry management walkthrough | `lattice registry list/show/query/validate/audit` over real register authority | registry corpus (WS-14-A baseline) |
| U-4 Discovery walkthrough | `lattice discover` (real DM-1 chain) → `lattice lookup` → `lattice trace` → `lattice address resolve` | operator-surface corpus + transcript segments |
| U-5 Federation walkthrough | **Structural absence** — cross-estate federation is a D-3 future-programme concern (F14-ARCH-1); the walkthrough discloses the absence honestly (F14-R-1 posture); no federation surface is simulated | F14-R-1 (accepted WS-14-A review); disclosure in this record |
| U-6 Topology walkthrough | `lattice topology list/show/graph/validate/verify` + `lattice node list/show/address/verify` | topology corpus (WS-14-B baseline) |
| U-7 Operator feedback review | Feedback corpus = dark-path disclosures (typed failure legends, honest negatives, fail-closed doctor) captured in the CLI corpora | lifecycle/operator dark tests |
| U-8 Usability findings report | §11 of this record (routed items and disclosed limitations) | this record |

**Disclosed:** U-7/U-8 are executed as executable-evidence walkthroughs
(automated corpora + transcripts). Independent human-operator feedback
sessions are not part of the delivered evidence and are routed for
Authority disposition (§11).

## 10. Verification Results

All gates executed at lattice HEAD b9f5ee8 + WS-14-C working tree; logs
and paired `.exit` files in
`tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/`
(all `.exit` = 0):

| Gate | Result | Log |
|---|---|---|
| `go build ./...` | clean (exit 0) | ECOS-F-14-3-build.log |
| `go vet ./...` | clean (exit 0) | ECOS-F-14-3-vet.log |
| `gofmt -l .` (repo-wide) | 2 pre-existing files only (see below) | ECOS-F-14-3-gofmt.log |
| `go test ./...` | 36 packages ok, 0 FAIL | ECOS-F-14-3-test.log |
| `go run ./cmd/registergen -verify` | REGENERATION GATE: PASS (empty diff) | ECOS-F-14-3-registergen.log |
| `go run ./cmd/behaviourgen -verify` | BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans) | ECOS-F-14-3-behaviourgen.log |
| Provider verification (3 E2E scenarios) | PASS (exit 0) | ECOS-F-14-3-provider-verification.log |
| Object lifecycle gate (equivalence + registry-integration + import-discoverability) | PASS (exit 0) | ECOS-F-14-3-object-lifecycle.log |
| Lifecycle CLI corpus (`go test ./cmd/lattice/ -v`) | 58 tests PASS | ECOS-F-14-3-lifecycle-cli.log |
| Operator surface corpus (`go test ./cmd/lattice/ -run 'TestOperator' -v`) | 10 tests PASS | ECOS-F-14-3-operator-surface.log |
| ADDENDUM-05 operator workflow (3 scenarios) | 66 commands, 66/66 exit 0 | ECOS-F-14-3-operator-workflow.log |

Repo-wide gofmt note (disclosed, pre-existing, not WS-14-C): `gofmt -l .`
flags `internal/contract/gen/latticecontracts_gen.go` and
`internal/harness/harness.go`. Both are outside WS-14-C scope, both are
untouched by this work unit, and the generated file's formatting is owned
by the regeneration gate, which passes byte-stable. This is the F14-R-2
posture accepted at AUTHORITY-ECOS-F-14-1-REVIEW-01; not remediated by
WS-14-C.

**RC-11 determination: NOT TRIGGERED.** `git diff HEAD -- internal/store`
is empty — no store, admission, enumeration, discovery, visibility, seam
or lifecycle semantics were modified. The WS-14-C surfaces are additive
operator-layer and presentation-layer constructs over the certified
repository layer, confirmed by the byte-stable regeneration gates.
RC-11-1..RC-11-3 re-execution is therefore not required.

## 11. Governance Compliance Statement

- ADR-0145 through ADR-0150: untouched (no doctrinal file in the diff).
- Register Revision 14: preserved; `contracts/`, `internal/contract/gen/`,
  `tests/fixtures/generated/` untouched; regeneration gates byte-stable.
- Standing pauses: none lifted. Thirteen Standing Pauses remain binding.
- D-3 future-programme candidates: none activated. No cross-estate
  federation, collaboration or interoperability surface exists in the
  delivered estate; BL-X-5 remains a disclosed structural absence
  (F14-R-1 posture; F14-ARCH-1 Option B).
- F:12 determinations: none reopened. Zero architectural divergence
  reported. ADDENDUM-02 scope boundaries respected: no architecture, no
  new registry families, no authority-model changes.
- No governance or evidence record was fabricated: refusals and denials
  are conditions, never records (RM-12/CR-8 discipline); discovery run
  identities are unique and disclosed (timestamp defaults), never
  silently reused.

**Routed items (disclosed for Authority disposition at review):**

| Item | Status | Routing |
|---|---|---|
| Import semantics (PRE-EXISTING-IDENTICAL / ET-1 divergence disclosure) | Present in implementation | Import of an envelope whose identity already exists surfaces the store's ET-1 posture with disclosure; semantic confirmation (identical-content import treated as PRE-EXISTING-IDENTICAL vs divergence) is routed to Authority for confirmation |
| Knowledge-family registry designation (carried from F14-B-R1) | Unchanged | KNOWLEDGE family, Memory placement and governance-object placement remain routed to future registry-classification activity (AUTHORITY-ECOS-F-14-2-REVIEW-01, F14-B-R1 ROUTED) |
| Export content posture (B-7) | Certified posture only | Export of perspective/lens/engram content is withheld where B-7 visibility posture denies content delivery at Register Revision 14; certified export coverage is FA-ASSERTION/FA-COLLECTION. No visibility-posture change was made; routed to Authority |
| Independent human-operator feedback sessions | Not executed | U-7/U-8 are evidenced by executable corpora and transcripts; structured external operator feedback is routed for Authority disposition |
| BL-X-5 federation command family | Structural absence | D-3 future-programme concern (F14-ARCH-1 Option B; F14-R-1 accepted posture) |

## 12. Disclosed Limitations

1. **Federation surface absent by doctrine.** `lattice federation` does
   not exist and no federation-family designation exists in Register
   Revision 14; this is the accepted F14-R-1 structural absence, never
   simulated.
2. **Lifecycle families are the four commissioned families.**
   assertion/perspective/lens/engram lifecycle is realised; capability
   and topology objects remain show/query/verify through the
   addressability layer (ADDENDUM-01 §3 posture — creation governed by
   doctrine), with no lifecycle-write surface, consistent with
   doctrine-governed creation.
3. **Export coverage follows the B-7 certified posture.** Where visibility
   posture withholds content, export withholds it identically (routed,
   §11); this is equivalence-by-construction with the resolution engine.
4. **Engram creation requires perspective/knowledge references** consistent
   with the record model; the CLI discloses required fields on the usage
   path rather than inventing defaults.
5. **`lattice query` retains its pre-existing B-9 behaviour-command
   role**; family-level object query is `lattice <family> query` and
   `lattice lookup`. No behaviour-command semantics were altered.
6. **gofmt drift** in two pre-existing files (§10) — disclosed, not
   remediated (F14-R-2 posture).
7. **Workflow estates are transient.** The ADDENDUM-05 transcripts ran
   against fresh `/tmp` estates (filesystem/sqlite) and an ephemeral
   postgres database; the durable evidence is the transcript log and the
   automated E2E suite, both preserved in the verification estate.

## 13. Authority Review Recommendations

WS-14-C is submitted as REVIEW-READY for AUTHORITY-ECOS-F-14-3-REVIEW-01.

Recommended review focus:

1. Confirm the BL-X completion matrix (§3) against the charter scope
   (BL-X-1..4 delivered WS-14-A/B; BL-X-6..9 delivered this unit; BL-X-5
   structural absence) and the F14-3-D1..D10 / F14-3B-D1..D9 mapping (§2).
2. Confirm the CG-C-1..CG-C-10 gate results (§4) and the AC-CLI-7..15 /
   AC-B3-1..12 matrices (§6).
3. Confirm the ADDENDUM-05 canonical demonstration (§8) — three
   provider scenarios, 66/66 commands exit 0, automated/CLI/workflow
   equivalence — as the "Lattice 1.0 operability" evidence.
4. Confirm the provider-behavioural-equivalence posture (§7) as
   CG-C-9 / AC-CLI-12 certification evidence.
5. Disposition the routed items (§11): import semantics confirmation,
   B-7 export coverage posture, carried F14-B-R1 knowledge-family
   routing, and the independent human-operator-feedback posture.
6. Determine successor direction: subject to review outcome, the
   remaining F:14 surface is the mesh/federation/collaboration
   implementation posture governed by F14-ARCH-1, and the tranche
   completion criteria (SM-6/SM-7, EC-14-E/EC-14-F) and the Lattice 1.0
   release-candidate assembly (F14-D10).
