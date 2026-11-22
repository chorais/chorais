# ECOS-F:5:3 — Execution Record

## Work Unit

ECOS-F:5:3 Trust & Visibility Behaviours (behaviour-implementation work
unit of ECOS-F:5 Behaviour & Invariants; scope B-6, B-7, X-12; milestone
M-3; certification boundary CP-2).

## Commission

Recorded verbatim at `ECOS-F-5-3-commission-authority-act.md`
(recorded 2026-11-20). Commission date 2026-11-20; execution same day.

## Execution Method

Behaviour implementation per the commission (Type: Behaviour
Implementation; Scope B-6, B-7, X-12), executed scope-by-scope
(S-1..S-5) against the recorded authority sources and repository truth:

- Authority sources applied: approved ECOS-F:5 charter; G-7 Layer-2
  Validation Posture Amendment act (Layer-2 authority established;
  Engines Propose, Governance Decides); ECOS-F:5:0 deliverables
  (framework definition, behaviour inventory, routed-obligation
  reconciliation, design-input assessment, corpus-extension strategy,
  CP-2 preparation); ECOS-F:5:1/5:2 deliverables; accepted X-12
  disposition (destination ECOS-F:5:3); ECOS-F:5:3 commission act
  (S-1..S-5, FBR-1..FBR-5, DI-1..DI-4, T-1..T-15, AC-1..AC-39,
  C-1..C-9).
- ADR doctrine consumed verbatim: ADR-0134 D-4 (trust evaluated at use,
  outcome binds to the decision event, never cached; symmetric and
  transitive inference prohibited; fail-closed to None); ADR-0133 D-3/D-4/D-9
  (visibility evaluated at access, never cached; monotonic narrowing —
  never widens, no rescue; uniform fail-closed deny, content-free,
  Unavailable ≠ Denied); ADR-0138 D-1 (no policy, no obligation);
  ADR-0136 D-5 (Mesh reserved inactive); ADR-0125 D-3 (visibility
  policy expression form not enumerated).
- Implementation repository `lattice`: package `internal/behaviour/`
  only — new files `trust.go` (338), `visibility.go` (241),
  `estate.go` (150); `behaviour.go` extended (+30: constants,
  dispositions, five handler bindings, package doc) = 2,344 production
  lines total. Tests: new `trust_test.go` (270), `visibility_test.go`
  (212), `estate_test.go` (109); `integration_test.go` extended (+93) =
  2,066 test lines, 116 tests. No file outside `internal/behaviour/`
  created or modified; `internal/contract/gen` and `internal/store`
  untouched (DI-4 not triggered).

## Work Performed

| Scope | Output |
|---|---|
| S-1 B-6 trust evaluation | D-1 — ASSESS (evaluation-at-use → status gate → level resolution → confidence threshold → direction doctrine → lineage gate → resolution posture → X-12 hook); INHERIT (symmetry/transitivity prohibited — ADR-0134 named failures; direct posture observed); BOUNDARY (trust not transferable; estate-scoped; connectivity never trust); Trust Never Cached doctrine structurally held (no runtime trust state) |
| S-2 B-7 visibility evaluation | D-2 — assertion ACCESS (evaluation-at-access → presence → ambiguity [reachable over layer-1 duplicate keys, fail-closed] → Mesh reservation → governance-configured determination → proposal); collection ACCESS (policy expression not-evaluable ADR-0125 D-3 → D-7 lifecycle posture → propagation: monotonic narrowing / ghost posture / member-class gate / fail-closed half-path → determination proposal); Visibility Evaluated At Access; no path caching |
| S-3 X-12 estate policy consumption | D-3 — ESTATE-POLICY over FE-HEALTH-RECORDS: basis presence (no policy, no obligation — ADR-0138 D-1), per-entry vitality/retention/decay consumption in document order, unresolved-surface recording, consumption posture (never evaluated into grants; event-bound); shared `estate_policy` hook on trust and visibility events |
| S-4 layer-2 integration | D-4 — same corpus, same `Runtime.Evaluate` gate chain, same evidence machinery as 5:1/5:2; new integration suite over the accepted population (all held, zero violations, proposals on every access, double-pass byte-identical); 5:2 behavioural-substrate continuity verified — no discrepancy |
| S-5 governance boundary preservation | D-2 §5/D-3 §5/D-8 §3 — assess/evaluate/propose only; no trust or visibility grant exists as an outcome kind; zero proposals on fail-closed branches |
| D-5 | T-1..T-15 disposition (T-15 N/A with basis — DI-4 not met); 116/116 tests PASS; determinism per-suite + whole-run |
| D-6 | executable artefact inventory; 26-rule rule→code→test crosswalk (24 direct, 2 shielded disclosures); FBR-1..FBR-5; coverage-gap closure (two unasserted branches closed by direct test before submission) |
| D-7 | CP-2 impact: 8/8 components assessed; first executable no-cache evidence (C-6); CP-1 floor re-verified fresh (certify PASS) |
| D-8 | AC-1..AC-39 disposition; DI-4 basis record; disclosures R-1..R-5; recommendations REC-1..REC-3; constraints C-1..C-9 held |

## Deliverables Produced

```text
ECOS-F-5-3-commission-authority-act.md                (recorded commission)
ECOS-F-5-3-execution-record.md                        (this record)
ECOS-F-5-3-d1-trust-behaviour-implementation-report.md
ECOS-F-5-3-d2-visibility-behaviour-implementation-report.md
ECOS-F-5-3-d3-x12-estate-policy-implementation-report.md
ECOS-F-5-3-d4-behaviour-integration-report.md
ECOS-F-5-3-d5-behaviour-test-verification-report.md
ECOS-F-5-3-d6-executable-artefact-inventory.md
ECOS-F-5-3-d7-cp2-impact-evidence-assessment.md
ECOS-F-5-3-d8-execution-record-recommendations.md
```

Location: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-5-Behaviour-Invariants/`.

## Verification Executed (fresh, 2026-11-20)

```text
go build ./... && go vet ./...         PASS
go test ./internal/behaviour/ -v       PASS (116 tests, 116 --- PASS)
go test ./... -count=1                 PASS (13 ok packages)
go run ./cmd/registergen -verify       PASS (REGENERATION GATE: empty diff —
                                       layer-1 corpus byte-identical)
go run ./cmd/certify                   PASS (CERTIFICATION: PASS — CP-1
                                       battery)
go run ./cmd/behaviourgen -verify      PASS (empty diff, 0 orphans)
```

## Authority Clarification Compliance (FBR-1..FBR-5)

A rule is not a behaviour; a behaviour exists only when runtime code
executes it. Every chartered 5:3 behaviour exists as executable source
code bound in the `handlers` registry, is exercised by tests (31 new,
116 total PASS), produces observable behavioural outcomes on typed
surfaces with deterministic YAML evidence, and survives
repository-truth inspection (D-6: file-by-file inventory, entry points,
crosswalk, working-tree position). No dead code, isolated
implementation, disconnected module or unused execution path exists
(D-4 §4). Repository truth supersedes implementation narrative (C-9).

## Constraints Verification

- C-1 Register Revision 11 authoritative — untouched; regeneration
  gate empty diff (AC-27).
- C-2 CP-1 floor — full battery re-executed PASS fresh (D-7 §2).
- C-3 CP-2 target — progressed (8/8 components), not executed (D-7).
- C-4 thirteen standing pauses unlifted — none touched (AC-32).
- C-5 Schema ≠ Governance; C-6 Engines Propose, Governance Decides —
  structural: outcome taxonomy contains no governance kind; all
  governance-bound outputs are proposals with `governance: true`
  (AC-31).
- C-7 trust evaluation shall never grant trust — no trust-granting
  outcome exists; fail-closed branches emit zero proposals (AC-33).
- C-8 visibility evaluation shall never grant visibility — same
  posture (AC-34).
- C-9 repository truth supersedes implementation narrative — verified
  by working-tree inspection (D-6 §1, D-8 AC-35..AC-38).

## Design-Input Carriage

DI-1 (OBS-V-01-A) acknowledged, preserved, not reclassified; DI-2
(OBS-V-01-B) acknowledged, preserved, not redefined; DI-3 (OBS-V-01-C)
accepted multiplicity posture honoured (ghost posture applied at the
propagation seam per G-7 A-3); DI-4 (OBS-V-01-F) not triggered —
`internal/contract/gen` and `internal/store` untouched, basis recorded
(D-8 §2). No design input was resolved or reclassified (no authority
exists).

## Disclosures for Authority Review

1. Layer-1 duplicate-key posture: duplicate Visibility Classification
   keys pass layer-1 conformance, making the VIS-CLASS-AMBIGUITY branch
   reachable at layer 2 — fail-closed tested and disclosed; recorded as
   an observation of the layer-1/layer-2 seam, not a defect claim; no
   correction made or authorised (D-8 R-1).
2. Three layer-1-shielded defence-in-depth branches disclosed with
   their shielding gates (D-8 R-2; consistent with the 5:2 F-5
   posture).
3. Two initially unasserted rule branches were closed by direct test
   before submission; battery re-run; all gates PASS (D-8 R-3).
4. All test inputs are in-memory mutations of accepted fixtures; no
   fixture file or index touched (D-8 R-4).
5. Estate outcomes carry OwningADR "X-12 disposition (ECOS-F:5:3)";
   ADR-0138 D-1 cited in detail text where it governs (D-8 R-5).

## Disposition

**ECOS-F:5:3 — EXECUTION COMPLETE.** Submitted for Authority
Disposition Review. No self-acceptance occurs; the work unit is not
accepted by this record. Next authority activity per the commission:
ECOS-F:5:3 Disposition Review. ECOS-F:5:4 is NOT commissioned (serial
commissioning). All thirteen standing pauses remain unlifted.
