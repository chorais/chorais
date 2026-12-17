# AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CONSOLIDATED-REFREEZE-01

> Recorded VERBATIM in programme history by the Executor (Zed) under the act's §6 Recording Requirements.
> Issued by the Authority (figurativelycthulhu), 2026-12-16 — §8: "WS5-B XM8 RE-FREEZE: AUTHORISED UPON ISSUE"; the covering assessment directs execution in the recommended sequence.

AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CONSOLIDATED-REFREEZE-01
Authority Act: WS5-B XM8 Preservation and Final Baseline Re-freeze

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS5-B
Classification: Bounded XM8 preservation act
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed WS5-B closure-readiness assessment and consolidated XM8 re-freeze request.

The Authority authorises preservation of the final accepted WS5-B implementation baseline.

2. Authorised manifest changes

Exactly three existing manifest entries may be re-pinned.

File	Authorised resulting SHA-256
chord/ir/effective_builder.py	67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0
chorais/runtime/stage_executor.py	64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655
chorais/runtime/runtime_loop.py	f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc

The current manifest digest is:

761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab

Membership SHALL remain 398.

No other manifest changes are authorised.

3. Mandatory pre-execution verification

Before editing the manifest, Zed SHALL:

Record repository HEAD and working-tree state.
Recompute the current manifest digest.
Verify all three original manifest entries.
Independently recompute all three proposed file digests.
Verify each change against its authorising instrument.
Confirm no additional pinned-file drift.
Confirm the full regression evidence corresponds to the final implementation baseline.
Preserve a recoverable pre-edit manifest copy.

Any unexplained discrepancy SHALL stop execution.

4. Execution authority

Upon successful verification, Zed MAY:

Replace exactly the three authorised digest values.
Preserve all other manifest entries.
Preserve the manifest schema.
Validate the resulting JSON.
Recompute the resulting manifest SHA-256.
Run XM8 lockdown.
5. Post-execution acceptance
Gate	Requirement
XM8-B01	Exactly three authorised entries changed
XM8-B02	Membership remains 398
XM8-B03	No unrelated manifest changes
XM8-B04	Resulting file digests match
XM8-B05	Lockdown fully green
XM8-B06	No unexplained drift
XM8-B07	Chord sanity remains green
XM8-B08	Regression baseline preserved
XM8-B09	Final manifest digest recorded
XM8-B10	Interim ledger rows 1–3 reconciled
6. Recording requirements

Zed SHALL produce:

WS5B-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md

The record SHALL include:

Original and final manifest digests.
Exact manifest diff.
Digest attribution chains.
Lockdown results.
Regression evidence.
Deviations.
Preservation completion recommendation.
7. Restrictions

No authority is granted to:

Modify runtime implementation.
Add or remove manifest members.
Change frozen API contracts.
Alter grammar or parser.
Reopen WS5-A.
Lift standing pauses.
Push commits remotely.
8. Final determination

WS5-B XM8 RE-FREEZE: AUTHORISED UPON ISSUE.

THREE DIGEST RE-PINS: AUTHORISED.

MANIFEST MEMBERSHIP: UNCHANGED.

POST-FREEZE LOCKDOWN: MUST BE FULLY GREEN.

WS5-B CLOSURE: SEPARATE AUTHORITY CONFIRMATION REQUIRED.

Authority: figurativelycthulhu

End of Authority Act.
