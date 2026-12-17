# RECEIPT-RECORD — VERBATIM AUTHORITY ADDENDUM

**Recorded by:** Zed (Executor), FM-M7 Fugue-Fast
**Recorded:** 2026-12-17
**Addendum:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01
**Controlling commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01 (recorded verbatim in programme-history immediately prior)
**Baseline at recording:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399 members, `locked`, X.M.8 — verified unchanged since the controlling commission's recording.
**Posture:** Explicit ordinal indexing ADDED TO D2 DESIGN SCOPE (D-1). Literal bracket indexing is the PREFERRED MVP IMPLEMENTATION (D-2); computed indexing is ASSESSMENT-ONLY (D-3). Existing WS-3 binding semantics SHALL remain compatible (D-4); no second binding resolver (D-5). Gate population extended to LANG-AP01..AP32; deliverable LANG-D18 added. Evidence-only: no grammar/parser modification, no runtime implementation, no WS-3 resolver modification, no XM8 modification, no new standing-pause exceptions, no remote push. Parser regeneration reserved for the second D2 implementation commission.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01
Explicit Ordinal Indexing, Typed Reference Paths and WS-3 Compatibility

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D
Milestone: D2, Expanded Language Design
Classification: Binding design-scope amendment, evidence-only
Status: DRAFT FOR AUTHORITY ISSUE

Controlling commission:

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01

1. Authority Determination

The Authority adds explicit ordinal index parsing and evaluation to the mandatory D2 language-design scope.

Chord SHALL be assessed for zero-based sequence indexing using bracket notation, including:

${a.b[0].result}

let x = a.b[0].result


And nested access:

${a.b[0].items[2].value}


These are proposed authored forms, subject to grammar verification.

Literal bracket indexing is the preferred MVP capability.

Computed indexing remains a separately assessed extension.

2. Required Semantics

The design SHALL establish:

Zero-based indexing.
Non-negative integer indices.
Deterministic sequence access.
Typed field/index path segments.
Nested field and index traversal.
Explicit out-of-range failure.
Explicit missing-field failure.
Rejection of negative and malformed indices.
No implicit string or byte indexing.
Preservation of existing mapping-key semantics.

Compatibility

Existing WS-3 references such as:

${stages.Deliberate.members.Rev.outputs.0.statement}


SHALL remain valid.

The proposed bracket equivalent:

${stages.Deliberate.members.Rev.outputs[0].statement}


SHALL resolve to the same typed value where the underlying object is a sequence.

A numeric mapping key SHALL NOT silently be reinterpreted as a sequence index.

3. AST, IR and Evaluation Contract

Zed SHALL assess a typed reference-path representation.

Conceptually:

reference:
  root: a
  segments:
    - field: b
    - index: 0
    - field: result


The design SHALL determine:

Grammar productions.
AST representation.
IR carriage.
Lowering and normalisation.
Literal index validation.
Computed-index feasibility.
Runtime evaluation.
WS-3 resolver reuse.
Replay and provenance implications.

No second binding resolver is authorised.

4. Additional D2 Acceptance Gates

The following gates are appended to the controlling commission.

Gate	Requirement
LANG-AP25	Bracket-index grammar specified
LANG-AP26	Typed field/index AST and IR representation specified
LANG-AP27	Zero-based literal indexing defined
LANG-AP28	Nested indexing defined
LANG-AP29	Computed indexing feasibility assessed
LANG-AP30	Numeric mapping-key ambiguity reconciled
LANG-AP31	Existing WS-3 references preserved
LANG-AP32	Invalid indices fail explicitly

LANG-AP01..AP32 SHALL be individually evidenced.

5. Additional Deliverable

LANG-D18: Ordinal Index Parsing, Evaluation and WS-3 Compatibility Assessment

The deliverable SHALL contain:

Proposed grammar.
AST/IR representation.
Lowering and evaluation contract.
Existing WS-3 compatibility.
Literal and computed index treatment.
Negative-path fixtures.
Certified-surface impact.
Parser-regeneration implications.
Recommended implementation phase.

6. Execution Restrictions

This addendum authorises:

Read-only source inspection.
Grammar and contract design.
Static compatibility assessment.
Proposed tests and fixtures.
Additive evidence and governance recording.

It does not authorise:

Grammar or parser modification.
Runtime implementation.
WS-3 resolver modification.
XM8 manifest modification.
New standing-pause exceptions.
Remote push.

The accepted WS6-C baseline and current WS6-D D1 implementation SHALL remain preserved.

7. Recording and Return

Zed SHALL:

Record this addendum verbatim.
Incorporate ordinal indexing into the D2 assessment.
Complete LANG-AP25..AP32.
Produce LANG-D18.
Reconcile the consolidated parser-regeneration plan.
Identify any frozen-contract conflict.
Return the expanded D2 design package.
Await the separate D2 implementation commission.

8. Final Authority Determination

D-1: Explicit ordinal indexing is ADDED TO D2 DESIGN SCOPE.

D-2: Literal bracket indexing is the PREFERRED MVP IMPLEMENTATION.

D-3: Computed indexing is ASSESSMENT-ONLY PENDING AUTHORITY DECISION.

D-4: Existing WS-3 binding semantics SHALL remain compatible.

D-5: No second binding resolver is authorised.

D-6: LANG-AP01..AP32 and LANG-D01..D18 are mandatory.

D-7: No behavioural implementation or parser regeneration is authorised.

D-8: XM8 and all standing-pause protections remain binding.

D-9: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: EXTEND WS6-D D2 DESIGN TO INCLUDE EXPLICIT ORDINAL INDEX PARSING AND EVALUATION

Ordinal indexing: Zero-based, typed and deterministic
Literal indexing: Preferred MVP capability
Computed indexing: Design assessment only
WS-3 compatibility: Mandatory
Parser regeneration: Reserved for second commission
Remote push: Not authorised

End of Authority Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01
