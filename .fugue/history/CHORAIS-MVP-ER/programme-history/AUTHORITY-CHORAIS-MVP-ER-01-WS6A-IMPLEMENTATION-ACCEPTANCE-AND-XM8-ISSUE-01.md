# AUTHORITY-CHORAIS-MVP-ER-01-WS6A-IMPLEMENTATION-ACCEPTANCE-AND-XM8-ISSUE-01

## Verbatim instrument text

Authority Disposition
WS6-A Implementation Acceptance, Identifier Ratification, XM8 Preservation and Closure Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-6, Cluster and Collective Cognition
Phase: WS6-A, Canonical Authored Cluster Execution
Classification: Implementation acceptance, bounded preservation authority and closure-readiness direction
Status: DRAFT FOR AUTHORITY ISSUE

Governing commission:

AUTHORITY-CHORAIS-MVP-ER-01-WS6A-CLUSTER-EXECUTION-AND-PAUSE-ADJUDICATION-01

Evidence:

tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6A-IMPLEMENTATION-EVIDENCE-01.md

1. Purpose

The Authority considers the completed WS6-A implementation and determines:

Acceptance of WS6A-D1..D14.
Acceptance of canonical Chord-authored cluster execution.
Ratification of the cluster-argument identifier rename.
Acceptance of the narrow certified-surface implementation.
Authorisation of consolidated XM8 preservation.
Treatment of the new-pin question.
Final WS6-A closure requirements.
Conditions for progression to WS6-B.

Implementation acceptance does not itself close WS6-A.

2. Implementation Acceptance

The Authority ACCEPTS WS6A-D1..D14 AS COMPLETED IMPLEMENTATION EVIDENCE, subject to the preservation requirements below.

Reported acceptance results
Population	Result
CS-A01..CS-A16	16/16 PASS
A-G01..A-G18	18/18 PASS
A-CS01..A-CS04	4/4 PASS
CLU-A01..CLU-A08	8/8 PASS
Targeted regression	84 passed, 4 subtests
Chord sanity	166/166
Full unit baseline	10,760 passed, 12 skipped, zero failed
XM8 lockdown	Four authorised discrepancies
Unexplained drift	Zero

The Authority accepts the reported canonical CLI demonstrations of:

CLU-A01: Authored cluster execution.
CLU-A03: Deterministic arbitration.
CLU-A04: Governance refusal.
CLU-A06: Downstream result consumption.

Determination

WS6-A IMPLEMENTATION: ACCEPTED, PRESERVATION PENDING.

3. Accepted Runtime Capability

The Authority accepts the bounded Option B implementation.

The accepted execution pathway is:

Chord-authored cluster → canonical lowering → canonical runtime → governed persona-member execution → deterministic arbitration → collective stage result → WS-3 binding → declared output.

Accepted capabilities
Authored cluster identity and version preservation.
Static member identity preservation.
Cluster-stage lowering.
Canonical cluster dispatch.
Existing PersonaExecutor delegation.
Existing WS-4 coordination.
Governance admission.
Cluster ceiling enforcement.
Deterministic first_non_empty arbitration.
Explicit failure and refusal.
Attributable collective result.
Generic WS-3 downstream consumption.
Existing member-level provenance.
EMR compatibility.

Capability boundary

This acceptance does not establish:

Cognitive consensus.
Weighted voting.
Blocking veto.
Institutional decision authority.
Cluster nesting.
Collective-output journalling.
Durable collective replay.

Those remain separately governed.

4. Identifier Rename Ratification

The Authority ACCEPTS AND RATIFIES the rename:

WS6A_AUTHORED_CLUSTER_ARGUMENT_KEY

to:

AUTHORED_CLUSTER_ARGUMENT_KEY

Accepted implementation surfaces
chord/ir/effective_builder.py
chorais/runtime/stage_executor.py
chord/bootstrap/assembly_lowering.py
tests/unit/test_ws6a_cluster_dispatch.py

The runtime marker remains:

"__authored_cluster__"

Naming qualification

WS5A_AUTHORED_PERSONA_ARGUMENT_KEY retains its phase prefix.

The asymmetry is accepted as a documented naming characteristic.

No further rename or general constant-normalisation exercise is authorised.

5. Certified-Surface Acceptance

The Authority accepts the reported WS6-A changes as bounded by the previously issued certified-surface schedule.

Required preservation

Zed SHALL confirm that:

Every modified certified surface was authorised.
No unrelated stage behaviour changed.
No second persona or cluster execution engine was introduced.
Existing WS-4 coordination remains authoritative.
Existing WS-3 binding remains authoritative.
Grammar and parser remain unchanged.
Existing governance and ceiling enforcement remain intact.
The runtime_loop.py contract description accurately reflects the accepted bounded cluster execution capability.

No general certified-surface release is granted.

6. XM8 Consolidated Re-freeze
6.1 Authority determination

The Authority CONDITIONALLY AUTHORISES FOUR EXISTING-ENTRY DIGEST RE-PINS, subject to exact verification.

Starting manifest

tests/fixtures/mvp/lockdown_manifest.json

SHA-256:

e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b

Membership: 398.

Authorised population

The complete four-entry population SHALL be taken from the final WS6-A drift ledger and re-freeze request.

The reported post-rename digest prefixes include:

File	Reported resulting digest prefix
chord/ir/effective_builder.py	c0f33e9c…
chorais/runtime/stage_executor.py	205132ef…
Fourth pinned surface	Exact path and digest required from ledger

The Executor SHALL identify all four pinned entries explicitly before execution.

No manifest edit is permitted using abbreviated digests.

6.2 Assembly-lowering new-pin determination

File:

chord/bootstrap/assembly_lowering.py

Reported digest prefix:

26187b5d…

The Authority determines:

NO NEW XM8 MEMBERSHIP IS AUTHORISED BY THIS ACT.

The file SHALL remain outside the manifest unless a separate membership determination establishes that it should be pinned.

Zed SHALL:

Preserve its current digest in the implementation evidence.
Identify the applicable existing preservation protection.
Record the reason for leaving it unpinned.
Return a new-pin recommendation if necessary.

The four existing-entry re-pins and any proposed new membership are separate decisions.

6.3 Mandatory pre-execution checklist

Before modifying the manifest:

This Authority act is formally recorded.
Repository HEAD and working-tree state recorded.
Starting manifest digest recomputed.
Membership verified at 398.
All four original pins verified.
All four resulting digests independently recomputed.
Complete values match the final drift ledger.
Identifier rename included in the resulting digests.
No intervening implementation change.
No additional unexplained drift.
Recoverable pre-edit manifest copy preserved.
All thirteen standing pauses respected.

Every precondition must PASS.

If the four-entry population cannot be reconciled exactly, Zed SHALL stop and return for Authority clarification.

6.4 Permitted preservation execution

After successful verification, Zed MAY:

Replace exactly four authorised existing digest entries.
Preserve all other manifest fields.
Preserve membership at 398.
Validate manifest JSON.
Recompute the final manifest SHA-256.
Run XM8 lockdown.
Reconcile the interim drift ledger.
Record the complete manifest diff.

No runtime implementation change is authorised by this section.

7. XM8 Acceptance Gates
Gate	Requirement
XM8-6A01	Four authorised entries re-pinned
XM8-6A02	Membership remains 398
XM8-6A03	No unrelated manifest changes
XM8-6A04	All resulting digests match
XM8-6A05	Lockdown fully green
XM8-6A06	No unexplained drift
XM8-6A07	Chord sanity remains green
XM8-6A08	Targeted regression remains green
XM8-6A09	Final manifest digest recorded
XM8-6A10	Interim ledger reconciled
XM8-6A11	Unpinned lowering surface disposition recorded
XM8-6A12	Historical evidence preserved

All twelve gates SHALL be evidenced.

8. Full Unit Regression Determination

The Authority accepts the recorded full-suite baseline:

10,760 passed / 12 skipped / zero failed.

The subsequent identifier rename was followed by:

Module import verification.
Targeted regression.
Chord sanity.
XM8 reconciliation.

Determination

No additional full-suite run is required solely because of the mechanical identifier rename.

The existing full-suite evidence remains accepted with its attribution.

Future testing policy

For WS6-B and subsequent implementation phases:

The full unit suite SHALL run once at implementation completion against the final implementation baseline.

If failures are identified, Zed SHALL remediate the failures, execute targeted confirmation tests, then rerun the complete suite to verify the corrected baseline.

A fully passing suite SHALL NOT be rerun merely for documentation, recording, preservation-only changes or Authority review.

This policy does not waive mandatory targeted or integration testing.

9. WS6-A Closure Readiness

After the re-freeze, Zed SHALL return:

XM8-6A01..12 evidence.
Final manifest digest.
Fully green lockdown.
Final Chord sanity.
Targeted regression confirmation.
Preservation of the accepted full-unit baseline.
Certified-surface compliance.
Pause #1/#2 exception expiry assessment.
Remaining concerns and qualifications.
Final WS6-A closure recommendation.

Closure rule

WS6-A SHALL NOT be marked CLOSED by the Executor.

Formal closure requires separate Authority confirmation.

10. Pause Exception Expiry

The Authority confirms that the WS6-A-specific exceptions to pauses #1 and #2 expire upon formal WS6-A closure.

Outside those exceptions:

Pause #1: RETAINED.

Pause #2: RETAINED.

Pause #5 and O-R10 remain binding.

The post-WS6-C standing-pause review remains mandatory.

No permanent cluster unfencing is established by WS6-A acceptance.

11. Recording Direction

Zed SHALL:

Record this instrument verbatim.
Record WS6-A implementation acceptance.
Preserve the identifier-rename evidence.
Verify and execute the authorised XM8 re-freeze.
Record the final manifest digest.
Reconcile the drift ledger.
Preserve all accepted test evidence.
Append the preservation milestone to the tranche session log.
Update active-tranche Working State additively.
Return the WS6-A closure-readiness package.
Leave WS6-B/C/D and WS-7 unopened.
Make no remote push.

No new .fugue/work/ population is authorised.

12. Final Authority Determination

D-1: WS6A-D1..D14 are ACCEPTED.

D-2: WS6-A implementation is ACCEPTED WITH PRESERVATION PENDING.

D-3: The cluster-argument identifier rename is RATIFIED.

D-4: The certified-surface implementation is ACCEPTED WITHIN ITS BOUNDED AUTHORITY.

D-5: Exactly four existing XM8 digest re-pins are CONDITIONALLY AUTHORISED.

D-6: XM8 membership remains 398.

D-7: assembly_lowering.py new-pin inclusion is NOT AUTHORISED.

D-8: The mechanical rename does NOT REQUIRE A NEW FULL-SUITE RUN.

D-9: XM8-6A01..12 are MANDATORY.

D-10: WS6-A closure remains AUTHORITY-RESERVED.

D-11: WS6-B may proceed only after WS6-A preservation and closure.

D-12: Pauses #1/#2 remain retained outside their narrow exceptions.

D-13: WS6-C/D and WS-7 remain unopened.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT WS6-A IMPLEMENTATION AND AUTHORISE BOUNDED XM8 PRESERVATION
WS6-A: IMPLEMENTATION ACCEPTED
XM8: FOUR-ENTRY RE-FREEZE CONDITIONALLY AUTHORISED
WS6-B: AWAITING SEPARATE COMMISSION
Remote push: NOT AUTHORISED

End of Authority Disposition.

AUTHORITY-CHORAIS-MVP-ER-01-WS6A-IMPLEMENTATION-ACCEPTANCE-AND-XM8-ISSUE-01

## Filing note (additive Executor record)

- **Filed verbatim** at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6A-IMPLEMENTATION-ACCEPTANCE-AND-XM8-ISSUE-01.md` on receipt, 2026-12-16.
- **Repository state at filing**: HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; working tree = accepted EMR-II-A estate + WS6-A edit set + additive recording; no commits, no remote push.
- **Pre-execution checklist (§6.3): ALL PRECONDITIONS PASS** — instrument formally recorded (this filing); HEAD/working-tree recorded; starting manifest digest independently recomputed `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b` (exact match); membership verified 398; all four original pins verified in the manifest at their ledger pre-edit values; all four resulting digests independently recomputed with complete (non-abbreviated) values matching the final WS6-A drift ledger exactly; identifier rename included in the resulting digests (effective_builder and stage_executor post-rename values); no intervening implementation change; no additional unexplained drift; recoverable pre-edit manifest copy preserved at `.fugue/preservation/manifest-snapshots/lockdown_manifest.pre-WS6A-REFREEZE-01.json` (digest `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b`); all thirteen pauses respected.
- **Four-entry authorised population (explicit, from the final drift ledger)**: `chord/ir/effective_builder.py` → `c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4`; `chord/bootstrap/chord_to_scena.py` → `76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23`; `chorais/runtime/stage_executor.py` → `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2`; `chorais/runtime/runtime_loop.py` → `703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae`.
- **Re-freeze executed (§6.4)**: exactly four `files`-section entries replaced by complete-value surgical line substitution (a first attempt using full JSON re-serialisation was REVERTED before acceptance because it reformatted 192 lines — the accepted execution produced a complete manifest diff of exactly four changed lines at manifest lines 172, 176, 257, 268); the manifest's `rebaseline` historical records were verified untouched (including the historical `"to": "fc3ec616…"` record that shares a value with a re-pinned digest); all other manifest fields preserved; membership 398 preserved; manifest JSON revalidated.
- **FINAL MANIFEST DIGEST (XM8-6A09)**: `d7cfbe583140752753f630cf557bbf66c3cb32352ce1fefe7533a2fc2ac04c33` — membership 398, status `locked`, version `X.M.8`, epochs and `locked_surfaces` unchanged.
- **Acceptance gates (§7)**: XM8-6A01 PASS (four authorised entries re-pinned); XM8-6A02 PASS (membership 398); XM8-6A03 PASS (complete manifest diff = exactly 4 lines); XM8-6A04 PASS (all four resulting digests match ledger values; lockdown verifies all 398 members); XM8-6A05 PASS (lockdown 3 passed / 404 subtests / 0 failed — fully green, zero SUBFAILs); XM8-6A06 PASS (zero unexplained drift; interim ledger reconciled to DISCHARGED); XM8-6A07 PASS (chord sanity 166/166, 0 errors); XM8-6A08 PASS (targeted regression 102 passed + 4 subtests across the WS6-A, WS5-A and EMR targeted suites); XM8-6A10 PASS (ledger reconciled); XM8-6A11 PASS (unpinned lowering-surface disposition recorded in the WS6-A evidence doc); XM8-6A12 PASS (all historical evidence preserved unchanged; this filing is additive; pre-edit manifest snapshot preserved).
- **Unpinned assembly-lowering disposition (§6.2, D-7)**: `chord/bootstrap/assembly_lowering.py` digest `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d` preserved in the WS6-A evidence doc; existing preservation protection = XM8 non-membership is compensated by (a) the attributed WS6-A drift-ledger row 3 with pre/post digests, (b) the accepted WS6-A evidence doc digest of record, and (c) targeted regression coverage of the `lower_cluster_stages` pathway (chord sanity 166/166 exercises the module through the fixture corpus). Reason for leaving unpinned: D-7 authorises no new XM8 membership in this act. **New-pin recommendation (Authority-reserved, separate decision)**: recommend pinning `assembly_lowering.py` at the next natural consolidation point (e.g. the WS6-B/C re-freeze), because it is now an accepted certified implementation surface of the canonical cluster pathway; until pinned, its protection remains evidence-record-based rather than manifest-verified.
- **Closure posture (D-10)**: WS6-A closure remains AUTHORITY-RESERVED; the closure-readiness package is returned to the Authority; the Executor has NOT marked WS6-A CLOSED. Pauses #1/#2 exceptions remain operative until formal closure (§10).
