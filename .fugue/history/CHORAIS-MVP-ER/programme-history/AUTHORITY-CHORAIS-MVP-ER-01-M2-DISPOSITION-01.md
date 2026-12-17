# AUTHORITY-CHORAIS-MVP-ER-01-M2-DISPOSITION-01

**Recorded verbatim from Authority issue.**

Filing note (Executor): recorded under `AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01` §7 checkpoint protocol. Filing-attributed repository state: HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged, no commits); XM8 manifest independently recomputed `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` / membership **399** / locked / X.M.8 — exact match. Recording-only additive act; no behavioural, grammar, Registry, EMR, manifest or consensus edits performed by this record.

---

WS6-C Milestone M2: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Milestone: M2, Effective IR PPRST
Disposition: GREEN, ACCEPTED. CONTINUE TO M3.

1. M2 Acceptance

The Authority accepts the implementation reported in WS6C-M2-PPRST-IMPLEMENTATION-REPORT-01.md.

Acceptance area	Result
M2 unit tests	17 PASS
Targeted regression	1,267 passed, 38 subtests
Runtime/governance regression	212 passed, 7 subtests
Certified-surface compliance	PASS
XM8 unexplained drift	Zero
Registry modifications	None
Architectural deviations	None

M2 is accepted without additional conditions.

2. Identity Contract Ratification

The Authority accepts the implemented PPRST schema:

ws6c-member-registry:1.0


The following implementation determinations are confirmed:

Programme scope: <scena>@<version>.
Stage identity: Authored stage name, not positional lowering identity.
Logical member ID: Deterministic SHA-256 over programme scope, stage identity and authored symbol.
Output identity: {member_id, output_index}, carried on runtime output documents in M3/M4.
Parallel-action aliases: Carried for attribution, but excluded from collective PPRST membership.
Selection policy: authored_exact_ref@1, dormant and single-candidate.

The Authority also accepts the correction preventing Effective IR rebuilding from silently discarding authored aliases.

These decisions preserve the separation between stable logical identity and selected canonical persona identity.

3. Preservation

The three M2 interim ledger entries are accepted as attributable authorised drift:

chord/ir/types.py
chord/ir/effective_builder.py
New PPRST test file.

The XM8 manifest remains unchanged:

SHA-256: 7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081

Membership: 399.

No re-freeze is authorised at this checkpoint.

4. M3 Implementation Authority

The Authority explicitly directs CONTINUE TO M3.

Zed SHALL implement the accepted Group B scope:

Preserve authored alias and logical member ID through cluster execution.
Publish the additive alias-keyed member view.
Preserve existing unaliased member keys and result shapes.
Preserve canonical persona name/version separately.
Implement zero-based sequence indexing in the existing _lookup_path.
Support typed alias-indexed WS-3 references.
Preserve existing WS-3 joins and selected-value bindings.
Fail explicitly on unknown aliases, missing outputs and invalid indices.
Preserve the no-silent-canonical-fallback invariant.
Avoid any second resolver or identity-selection subsystem.
Mandatory M3 acceptance

Zed SHALL demonstrate:

Two aliases referencing the same canonical persona remain distinguishable.
The following reference resolves correctly when the corresponding output exists:
${stages.Deliberate.members.Rev.outputs.0.statement}

Legacy unaliased references remain compatible.
No Registry or consensus-engine modification occurs.
All authorised XM8 drift is recorded.
Targeted runtime and binding regression remains green.
5. Next Checkpoint

At M3 completion, Zed SHALL return:

WS6C-M3-ALIAS-BINDING-IMPLEMENTATION-REPORT-01.md

The report SHALL include exact test results, negative-path evidence, certified-surface attribution and the interim XM8 ledger.

M4 SHALL NOT COMMENCE WITHOUT AN EXPLICIT AUTHORITY CONTINUE DIRECTION.

Final Authority Determination

M2: ACCEPTED, GREEN
M3: AUTHORISED TO COMMENCE
M4–M7: NOT YET RELEASED
XM8: 399 MEMBERS, LOCKED
WS6-D: COMMITTED, UNOPENED
Remote push: NOT AUTHORISED

Authority: figurativelycthulhu

End of M2 Authority Checkpoint.
