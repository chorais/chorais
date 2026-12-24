# F18-5 MATERIAL-CONFLICT STOP RETURN 01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5, Integrated Security, Trust, Registry and Mesh Acceptance
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: RECORDED / MATERIAL-CONFLICT STOP RETURN / NOT A MILESTONE RETURN

Disposition: F18-5 EXECUTION STOPPED UNDER COMMISSION §2 / §19 / NO GREEN, AMBER OR RED RETURN ISSUED / AWAITING AUTHORITY ADJUDICATION OR BOUNDED CORRECTIVE INSTRUMENT

This record is the §19 material-conflict STOP return. It is not a milestone return. Deliverables F18-5-D1 through F18-5-D12 are NOT produced as complete. The milestone disposition is STOPPED, not GREEN, not AMBER, not RED.

## 1. Execution status at STOP

| Item | Status |
| --- | --- |
| Instrument of record | AUTHORITY-ECOS-F-18-F18-5-FINAL-IMPLEMENTATION-RELEASE-01, ISSUED / BINDING / OPERATIVE (chorais 62ca9643, five instruments recorded verbatim at 0ac39218) |
| F18-5.0 Entry verification, contract reconciliation, integration threat model | COMPLETE — checkpoint recorded |
| F18-5.1 Identity, service, delegation and trust integration | COMPLETE — IA5-01..12 PASS |
| F18-5.2 CLI, service and Mesh integration | COMPLETE — E2E5-01..10 PASS over real boundaries (real lattice binary) |
| F18-5.3 Registry integrity and distributed authority | EXECUTED — RI5-01..12 executed; RI5-07 CAPTURED THE MATERIAL CONFLICT |
| F18-5.4 Partition, recovery and revocation | EXECUTED — MR5-01..14 PASS (failure-injection evidence exists) |
| F18-5.5 Provenance, risk and readiness assessment | PARTIAL — PS5 and RISK5 populations executed; TM4-08 / TM4-10 reassessment NOT completed (see §6) |
| F18-5.6 Full regression, preservation and milestone return | NOT EXECUTED as a milestone return — regression executed; return is this STOP |
| Deliverables F18-5-D1..D12 | NOT PRODUCED |
| 38 acceptance gates / 74 checklist items / 84 cases | NOT fully dispositioned — acceptance populations remain OPEN pending adjudication |
| Milestone return GREEN/AMBER/RED | NOT ISSUED |

The integration test infrastructure itself is recorded as the F18-5 test-infrastructure commit of record: lattice 9d370b0 (6 paths, per-path staging, local commit only, no push).

## 2. §19 STOP return requirements

### 2.1 Exact test that captures the material conflict

`TestRI507DuplicatePublicationDeterministic` (internal/f18integration/registry_integrity_test.go, ~lines 305-344).

The test PASSES by capturing the observed behaviour under a marked comment block: "CAPTURED OBSERVED BEHAVIOUR (possible material conflict)". It is not a failing test in the suite; it is the deterministic reproduction of the material conflict. The suite of record contains no failure other than the standing AB-3 exclusion-plane failure.

### 2.2 Reproduction

Reproduce deterministically:

1. Construct the three-node integration harness; provision a node with a governed registry policy and enrol a peer (real loopback boundaries).
2. Publish a registry record on the node through the node boundary (authenticated mesh exchange path) — succeeds, record resolves ResolutionValid.
3. Republish the same record content at the same revision through the same boundary, using the natural process clock (`distregistry.LifecycleOptions{}` with no fixed `Now`).
4. Observed: the republish does NOT return a Duplicate disposition. It succeeds as a republication with a NEW `PublishedAt` stamp and a NEW digest.
5. On the next synchronisation pass, `admitLocked` compares digests at equal revision, finds them different, and calls `writeConflict`.
6. Observed: the publisher's own live record resolves `ResolutionConflicting` — a node has quarantined its own valid publication through its own duplicate republication.

Reproduced under: `GOPROXY=off go test ./internal/f18integration/ -run TestRI507 -v -count=1`.

### 2.3 Responsible component

`internal/distregistry` — two cooperating code sites:

- `Publish` (store.go, ~line 127): stamps `r.PublishedAt = opts.Now.UTC()` and recomputes the digest on every publication call, including a same-revision republication of identical content.
- `admitLocked` (sync.go, ~lines 160-172): at equal revision, compares the incoming digest against the stored digest; any digest difference at equal revision is dispositioned as a conflict via `writeConflict`.

The two behaviours are individually defensible (fresh timestamps; strict equal-revision digest comparison) but their composition is not idempotent under a non-fixed clock: a publisher republishing its own identical record advances the digest, and the anti-conflict comparison then quarantines the record it just published.

### 2.4 Affected contract

- Accepted F18-4 REG4-07 — duplicate publication handled deterministically. The F18-4 REG4-07 evidence was generated under a fixed test clock (`matrixNow`); under the process clock the accepted behaviour does not hold. This is an accepted-predecessor contract whose evidence does not generalise.
- Touches F18-5-AC-17 (stale, duplicate and conflicting updates safely handled) — the duplicate leg cannot be GREEN-dispositioned.
- Commission §2 binding restriction engaged: "Changes to accepted F18-1 through F18-4 product implementations are not automatically authorised." No corrective product change was made.

### 2.5 Security impact

NONE. The failure mode is fail-closed:

- The record is quarantined (`ResolutionConflicting`), never silently replaced.
- No authority is created; registry discovery remains authority-free (INV-04 intact).
- No revocation bypass; anti-rollback and terminal-revocation guards are untouched (INV-07 intact).
- No secret exposure; no provenance loss.
- Impact class: availability/correctness only — a node can degrade its own live record into conflict state by republication of identical content.

### 2.6 Minimum proposed correction (PROPOSAL ONLY — NOT IMPLEMENTED)

In `internal/distregistry` `Publish`, disposition equal-revision duplicates BEFORE the `PublishedAt` re-stamp and digest recompute. Two acceptable shapes, at Authority discretion:

- Option A (narrow): in `Publish`, when the stored record has equal revision and the recomputed digest of the candidate (with the existing `PublishedAt` preserved) is identical, return the Duplicate disposition without mutating the stored record.
- Option B (semantic): treat semantic-identical equal-revision republication as Duplicate preserving the existing record wholesale; only genuinely differing content at equal revision proceeds to conflict quarantine.

In both options: conflicting content at equal revision MUST still quarantine (SYNC-06/RI5-09 preserved); stale revisions MUST still be rejected (SYNC-05/RI5-08 preserved); terminal-revocation guards MUST remain untouched (SYNC-09/RI5-10 preserved); no accepted contract other than the defective composition may be modified.

This correction is NOT authorised by this record. A separate bounded corrective instrument is required before any modification to `internal/distregistry`.

### 2.7 Acceptance impact

The following cannot be GREEN-dispositioned while the conflict stands:

- REG4-07 (accepted F18-4 contract — evidence no longer generalises under the process clock).
- F18-5-AC-17 duplicate leg.
- RI5-07 (duplicate update idempotent) — currently dispositioned CAPTURED / MATERIAL CONFLICT.
- SYNC-04 (duplicate update idempotent) — same underlying composition.
- F18-5 milestones cannot proceed to a complete D1..D12 return; the 38-gate / 74-item / 84-case populations remain OPEN.

## 3. Adjudicated NOT material — recorded as return observations

The following integrated observations were assessed and adjudicated NOT material conflicts. They are recorded here for the successor record; none was "fixed" and no product surface was touched:

| Observation | Assessment |
| --- | --- |
| Publisher-local `Resolve` returns UNTRUSTED for the node's own records | Fail-closed; no accepted contract requires a node's own records to resolve VALID locally. Informational. |
| `Publish` authorises on the CLAIMED `PublisherNode` versus the local RegistryPolicy | Governance-bounded: publication is gated by the local policy decision; identity binding is enforced at the transport boundary. Informational for successor hardening. |
| Mesh audit stream lacks a dedicated delegation-identifier field | Provenance remains reconstructible via the union of the service surface (delegation recorded) and mesh surface (peer, credential, op, outcome). Recorded against ADR-0157 reconciliation below. |
| ADR-0157 PR-1: no request-correlation identifier across CLI → service → mesh boundaries | Gap RECORDED via executed evidence (`t.Logf` in PS5-09), never manufactured. Successor obligation. |
| ADR-0157 PR-2: refused admissions carry no principal identifiers | Gap RECORDED as above. Fail-closed refusals are secret-free by design; identifier enrichment is a successor decision. |
| ADR-0157 PR-5: `GovernanceGrantsUsed` not present in the durable mesh audit schema | Gap RECORDED as above. Grants are evaluated and enforced locally at the receiving node; durable attribution is a successor obligation. |

## 4. Full regression of record

Command: `GOPROXY=off go clean -testcache && GOPROXY=off go test ./... -v -count=1` (log preserved at /tmp/f18_5_regression_stop.txt during the session).

| Metric | F18-4 accepted baseline | F18-5 STOP-return result |
| --- | --- | --- |
| Top-level tests | 1,988 | 2,054 |
| Passed | 1,984 | 2,050 |
| Failed | 1 | 1 |
| Skipped | 3 | 3 |
| Subtests passed | 1,657 | 1,835 |

Delta: +66 top-level (12 IA5 + 10 E2E5 + 12 RI5 + 14 MR5 + 12 PS5 + 6 RISK5) and +178 subtests, all attributed to the new `internal/f18integration` population. Zero unexplained failures.

Sole failure: `TestAbsenceGoldenEstate` — standing, unwaived, AB-3-attributed exclusion-plane failure with the baseline 2-occurrence iceberg signature (`TestIRT18NoNetworkNoFederation`, stem `federat`). CARRIED / NOT WAIVED.

The three gated live-LLM skips remain attributed.

## 5. Preservation evidence

| Item | Evidence |
| --- | --- |
| Lattice implementation commit | 9d370b0 — 6 paths exactly (internal/f18integration/{harness,identity_authority,e2e5,registry_integrity,partition_recovery,provenance_risk}_test.go), 4,714 insertions, ZERO product-line changes |
| Product baseline of record | f6c1663 (accepted F18-4) — HEAD lineage f6c1663 ← 9d370b0; no accepted surface (internal/identity, internal/trustfabric, internal/service, internal/distregistry, internal/mesh, internal/profile, cmd/lattice) modified |
| Staging | Exact per-path `git add` of the six test files; never a directory add |
| Remote push | NONE — local commits only |
| Thirteen standing pauses | UNLIFTED |
| Protected surfaces, pins, ADRs | UNCHANGED |
| Historical RED evidence | PRESERVED |
| Pre-existing scratch | UNTOUCHED (lattice 29 scratch entries; chorais scratch intact; the three flagged external-provenance *ALL_DELIVERABLES.md aggregates remain untouched under separate adjudication) |
| gofmt / go vet | CLEAN on all new code |
| AB-3 golden signature | Preserved — the E2E attribution test was named TestE2E510CompleteIntegratedAttributionPreserved specifically to avoid introducing a new exclusion-plane stem occurrence |

## 6. Carried qualifications — unchanged

- TM4-08 cross-node principal confusion: MEDIUM / CARRIED. F18-5 reassessment NOT completed at STOP — RISK5-01..03 executed evidence exists (same-name principals distinct, no remote principal substitution, credential-owner binding) but the full §F18-5-F reassessment with disposition reduction requires the integrated milestone to complete. Disposition remains MEDIUM / CARRIED.
- TM4-10 partition-induced stale trust: MEDIUM / CARRIED. MR5-07/08/09/10 executed evidence exists (revocation during partition survives recovery, trust expiry enforced, recovery reauthenticates and reevaluates); residual revocation-lag exposure is inherent and unchanged. Disposition remains MEDIUM / CARRIED.
- TestAbsenceGoldenEstate: AB-3-attributed / CARRIED / NOT WAIVED.
- CI-platform controls: SPECIFICATION-BOUND / NOT OPERATIONALLY CERTIFIED.
- Three flagged external-provenance *ALL_DELIVERABLES.md aggregates: RESERVED FOR SEPARATE ADJUDICATION.
- Security-risk register: LATTICE-F18-SEC-013 registered additively for this material conflict (see .fugue/future/risks/LATTICE-F-18-SECURITY.md); SEC-001..012 dispositions unchanged.

## 7. STOP declaration

F18-5 execution is STOPPED under commission §2 / §19. Zed has not modified any accepted product surface, has not weakened any test, has not reinterpreted any requirement and has not expanded scope. The milestone return (GREEN/AMBER/RED) and deliverables D1..D12 are withheld pending Authority adjudication of the material conflict or issuance of a bounded corrective instrument.

STOP.
