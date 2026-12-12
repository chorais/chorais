# P3-D7 — Surface Consistency Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do all operator surfaces of record behave consistently in naming, diagnostics, error reporting, traceability and replay reporting under CF-WSG-4 and CF-WSG-5 (P3-7)?

## 2. Consistency assessment

Assessed across the surfaces of record (`cmd/lattice` domain surfaces, `cmd/lattice-exchange`, `sdk`). Status vocabulary: **CONSISTENT** · **CONSISTENT-WITH-DISCLOSED-VARIATION** (variation is deliberate, disclosed, and doctrine-grounded).

| Dimension | Assessment | Finding |
|---|---|---|
| Naming | CONSISTENT | Domain-prefixed verb model of record holds: `registry <op>`, `pathfinder <op>`, `synaptic <op>`, `synthesis <op>`, plus base-plane verbs. New SDK surfaces follow the same verb vocabulary 1:1 (`Collections/Traverse/Explore/SurveyRelationships/Explain`; `RelationshipContradictions/RelationshipExplain/RelationshipTrace`). No invented synonyms. |
| Identity rendering | CONSISTENT | Canonical `CLASS/id` identity rendering holds across both surfaces (`FA-RELATIONSHIP/<id>`, `FA-COLLECTION/<id>`, `FD-DISCOVERY-RESULT-RECORDS/<id>`); the SDK `RecordRef.String()` and `Reference.String()` render the identical form. |
| Diagnostics | CONSISTENT | Service-identity banners of record (`SYNAPTIC: OK`, `PATHFINDER: …`, `REGISTRY: …`) on success; typed failure rendering on stderr with non-zero exit on failure. SDK surfaces return typed, wrapped errors with the `sdk: <domain> …: %w` prefix preserving the internal classification sentinels (`errors.Is` chain, ET-1/ET-2). |
| Error reporting | CONSISTENT | Fail-closed refusals render the refusal reason of record on both surfaces: unbounded traversal refused (PF-E105 posture), undeclared depth refused, outside-vocabulary filter refused, unknown identities refused. Dark cases are asserted on both surfaces in the acceptance battery. |
| Traceability | CONSISTENT | Provenance/lineage disclosure is field-for-field through the SDK mirrors; promotion-chain trace and missing-link disclosure render identically (A1 AC-11); discovery session explanation reconstructs from the record's own content on both surfaces (VR-4). |
| Replay reporting | CONSISTENT | Replay-relevant disclosures (depth defaulting, dead-end/depth-bound termination, shown/total count deltas, contradiction impact keys) are deterministic and identical across surfaces; no surface invents its own replay vocabulary. |
| Disclosure vocabulary | CONSISTENT | The "disclosed, never silent / never fabricated" vocabulary of record is preserved verbatim in the new surfaces' disclosures and tests. |

## 3. Disclosed variations

- **V-1** CLI renders human-oriented banners and aligned disclosure blocks; SDK returns structured data. Presentation differs; content does not. This is the accepted hybrid-surface-maturity posture (SP-6).
- **V-2** The exchange CLI (`lattice-exchange`) retains its flag-mode interface (`-mode export|import`) distinct from the `lattice` subcommand grammar — a disclosed, accepted legacy posture of the Model-1 exchange fabric realisation (LRV2 P2), unchanged by this commission.

## 4. Determination

**Surface consistency: CONSISTENT** under CF-WSG-4 and CF-WSG-5, with two disclosed variations, neither of which is a defect.
