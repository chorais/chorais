# SYN-I05-D8 — Persistence Placement Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D8 (act §"Required Deliverables"; binds WSG-SYNP5 relationship persistence placement)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable determines the authoritative storage location and record structure for relationships, the ownership boundaries with Lattice, and the preservation interaction with Iceberg (act WSG-SYNP5 objective: "Outcome: Permanent placement doctrine").

## 2. Determination of record

**Relationships persist as FA-RELATIONSHIP records inside the declared estate, through the certified admission pipeline — there is no parallel relationship store.**

- **Authoritative location (Fact):** the estate of record (`store.Store` via `fs.Open(location)`, the same estate surface Lattice already stewards). Verified: every battery leg relates into an estate and every promoted record is recoverable from it (`relationship-explain`/`relationship-trace` read back the persisted records — legs 20–22).
- **Record structure (Fact):** contract-typed FA-RELATIONSHIP envelopes with lifecycle rungs (`rel-cand-*` Proposed, `rel-assert-*` Supposed, `rel-act-*` Accepted), decision records in FB-GOVERNANCE-RECORDS, and contradiction entities as FA-RELATIONSHIP records (`rel-con-*`) — D2 §2.
- **Admission path (Fact):** persistence flows through the certified admission pipeline (ADR-0154 D-2) under the admission floor (ADR-0116 D-3): a relationship record must carry non-empty Authority and Behaviour, Perspective Context, Derived From and Contradictions references, and Evidence answering PR-4 (ADR-0157). **Fact:** no FA-RELATIONSHIP record can exist in the estate without these; the battery's crafted fixture (`fa-relationship-901`) passes the same floor, proving the pipeline is the single path.

## 3. Ownership boundaries (Fact)

- **Synaptic** owns relationship *stewardship* (formation, classification, lifecycle, contradiction surfacing) — the write path.
- **Lattice** owns *persistence governance* — the estate, the store contract, the admission pipeline. Synaptic writes through Lattice's certified path; it does not define storage semantics.
- **Iceberg** owns *preservation* — retention of prior revisions and history. Synaptic never deletes; superseded or revised claims survive as lineage.

This is the accepted stewardship chain of record (DESIGN-05-DISPOSITION-01 §7): relationships are **not simply knowledge records** — they are FA-RELATIONSHIP class records stewarded by Synaptic, persisted by Lattice, preserved by Iceberg. The class distinction is the boundary; the estate is shared infrastructure.

## 4. Evolution and revision placement (Fact)

Relationship updates persist as **Derived-From lineage, never mutation** (ADR-0118 D-7/D-8 lineage discipline; act §SYNAPTIC ENTITY MODEL "Relationship Revision"). Mechanism: a new claim about an existing relationship enters governance as a revision candidate (Stage 3); a promoted successor carries Derived-From references to its predecessor; confidence history is preserved on reversal (CE-3 reason records both confidences; both records persist). **Fact:** the admission floor requires non-empty Derived From on every relationship record, so unlineaged overwriting is structurally impossible.

## 5. Preservation interaction (Fact + Inference)

**Fact:** lifecycle rungs are never deleted — candidate, assertion and accepted records of one chain all persist and are trace-reconstructable (AC-11; leg 21). **Inference:** because every rung is an immutable persisted record, Iceberg's preservation doctrine applies to the full chain without any Synaptic-side preservation logic — preservation emerges from record immutability, which is exactly why the assertion's permanent-lineage classification (D2 §3) holds. SYN-P5-T3 (deleted relationship → prior revision retained by Iceberg) is satisfied structurally: Synaptic has no delete path at all.

## 6. Placement evidence (Fact — batch leg)

The mass-import leg persisted 13 records for 1203 submissions (candidates/assertions/decision/accepted/negation-rung/contradiction entity — one record set per distinct claim chain), all inside `/tmp/synaptic-estate-batch` (`06-relate-batch-mass-import.txt`: `records persisted: 13`), and the contradiction entity is queryable from that same estate (leg 07). No records escaped the estate; no secondary store was created.

## 7. Determination

Permanent placement doctrine: FA-RELATIONSHIP records in the declared estate via the certified admission pipeline, lineage-based evolution, no parallel store, no delete path, preservation by record immutability. Determination: **REALISED**.
