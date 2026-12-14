# MVP-GOV1-01 — Resolution-Locus Determination and Identifier Designation

Recorded verbatim from the Authority decision of 14 December 2026. Append-only programme-history record; no alteration to prior accepted evidence.

Provenance: resolves the AD-12 §10.3 GOV-1 gate of AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01 (recorded at `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01.md`), adjudicating the enforcement-point finding recorded in `AD-DISPOSITION-LEDGER-01.md` (work dir `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01`). Also carries the Authority's identifier designation of the concern as MVP-GOV1-01. Consumed by the issued WS3-A implementation commission (`AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md`, same directory).

---

## Part 1 — GOV-1 determination (verbatim)

Recommended GOV-1 determination

Decision: APPROVE WITH CONDITIONS

The existing resolution locus may host binding-source eligibility enforcement, consuming _effective_governance_metadata.

However:

No new governance authority may be invented by the resolver.
Existing memory-operation preflight remains authoritative.
Existing tool-invocation governance remains authoritative.
Binding resolution must not bypass either enforcement boundary.
Prohibited references must fail before the dependent operation executes.
Refusal evidence must identify the source root, requested path, consuming stage and governing decision.
Reserved runtime keys must remain inaccessible through author-facing bindings.
Missing or unavailable governance context must fail closed where authorisation is required.

Mandatory GOV-1 acceptance tests

| Test | Required outcome |
|---|---|
| GOV1-01 | Authorised input reference resolves |
| GOV1-02 | Prohibited binding source is refused |
| GOV1-03 | Reserved runtime key cannot be accessed |
| GOV1-04 | Refusal prevents dependent System Probe execution |
| GOV1-05 | Memory reference preserves existing preflight |
| GOV1-06 | Tool invocation preserves existing governance |
| GOV1-07 | Refusal provenance is attributable |
| GOV1-08 | Missing required authority fails closed |
| GOV1-09 | No competing governance mechanism introduced |
| GOV1-10 | Existing governance regressions remain green |

WS3-A commissioning posture

I would now issue the prepared WS3-A implementation commission, incorporating this GOV-1 determination.

Its implementation scope should remain focused on:

C-8a reference resolution.
Binding-producer wiring.
The five qualified roots.
Explicit unresolved-reference diagnostics.
Hosted-input carriage.
Binding provenance.
B-G-1 reserved-key protection.
System Probe SP-A1..SP-A4 validation.

WS3-B, interpolators and persistent memory implementation remain separately gated.

The interim XM8 ledger must continue to track every authorised pinned-surface change. The consolidated re-freeze remains deferred until WS-3 completion, as previously determined.

Final recommendation

GOV-1: APPROVE THE CANONICAL RESOLUTION LOCUS WITH THE TEN ACCEPTANCE TESTS ABOVE.

WS3-A: READY FOR SEPARATE IMPLEMENTATION COMMISSION.

WS3-B/C/D: NOT AUTHORISED BY THIS DECISION.

WS-5: REMAINS UNOPENED.

Authority: figurativelycthulhu

The next instrument should be the formal WS3-A implementation commission, incorporating the GOV-1 ruling and the accepted D10 test population.

---

## Part 2 — Identifier designation clarification (verbatim)

Updated designation

Identifier: MVP-GOV1-01
Title: Binding-Level Governance and Admission
Owning programme: CHORAIS-MVP-ER-01
Initial workstream: WS-3
Status: OPEN, Authority decision required (AD-12)

Scope remains unchanged

The concern addresses:

Governance of runtime value resolution.
Authorisation of binding access.
Prevention of restricted-value leakage.
Provenance and attribution.
Governance enforcement before values reach consumers.

Recording direction for Zed

Replace references to GOV-1 with MVP-GOV1-01 in the WS-3 design package and decision register.
Record an explicit identifier-mapping note: GOV-1 → MVP-GOV1-01.
Preserve historical documents unchanged, using additive clarification records where required.
Ensure the concern remains owned by the Chorais MVP programme, not the historical GOV programme.
Preserve AD-12 and its existing decision requirements.

This is an identifier clarification only. It does not alter scope, authority, priority or acceptance criteria.

Authority: figurativelycthulhu

---

## Executor recording note (Zed, 14 December 2026)

- Part 1's determination is recorded as the authoritative adjudication of the §10.3 finding; the ten GOV1-01..10 tests enter the WS3-A acceptance population alongside C8A-01..10 and SP-A1..A4.
- Part 2's designation applies to all newly issued WS-3 documents. The WS-3 design package D1–D14 and the ratified instrument record are **preserved unchanged** per ratification §18 ("No historical evidence shall be retrospectively rewritten") and Part 2's own "Preserve historical documents unchanged" direction; the explicit mapping note (GOV-1 → MVP-GOV1-01) recorded at `MVP-GOV1-01-IDENTIFIER-MAPPING-RECORD-01.md` (work dir `AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01`) and additively in `AD-DISPOSITION-LEDGER-01.md` serves as the replacement mechanism for historical references. All references to GOV-1 in preserved documents SHALL be read as MVP-GOV1-01.
- Ownership: MVP-GOV1-01 is owned by programme CHORAIS-MVP-ER-01 (this programme), not the historical GOV programme.
- AD-12 and its existing decision requirements are preserved unaltered; the determination adds the approved enforcement locus and its conditions on top of them.
