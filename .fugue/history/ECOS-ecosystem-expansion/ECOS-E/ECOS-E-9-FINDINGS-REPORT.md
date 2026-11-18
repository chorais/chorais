# ECOS-E:9 — Findings Report

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

ECOS-E:9 (Provider Capability Negotiation & Feature Model) is executed
against its commissioned mandate. This report consolidates the deliverable
package, reports new findings of record, and states honest findings.
No authority act is performed; disposition remains with authority.

## Deliverable package

1. Capability Taxonomy Report — four-class taxonomy; valid/rejected/aliased
   verdicts; three capabilities added to the candidate list.
2. Capability Declaration Report — `capabilities()` as single source of
   truth; registry projection; controlled vocabulary; X7A
   misadvertisement diagnostics.
3. Capability Negotiation Report — Discover → Match → Resolve → Fallback →
   Reject; required/preferred/optional; declared-only fallback.
4. Provider Selection Report — admission/selection/resolution/fallback
   stages; ADR-0102 matching-engine pattern; anti-leak boundary.
5. Delete Capability Assessment — INV-9-1 verdict: optional capability +
   optional capability-gated protocol operation; silent no-op prohibited.
6. Continuity Capability Assessment — `continuity_class` +
   `durability_conditions`; replay-survivability Boundary-derived.
7. Capability Versioning Report — source-versioned, additive evolution,
   tolerant readers, loud failures, registry-identity impact.
8. Capability Negotiation Matrix — definitive 13-row × 5-provider matrix;
   every commission "Assess" replaced with evidence-backed verdicts.
9. ADR Impact Assessment — no amendment to ADR-0109/0110/0113; recommend
   **ADR-0114 — Memory Provider Capability Model**, authorised for
   candidate generation.

## Acceptance matrix

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| CAP-1 | Capability taxonomy determined | ✓ | Taxonomy Report |
| CAP-2 | Capability classes determined | ✓ | Taxonomy Report (Classes A–D) |
| CAP-3 | Declaration model determined | ✓ | Declaration Report |
| CAP-4 | Negotiation model determined | ✓ | Negotiation Report |
| CAP-5 | Selection model determined | ✓ | Provider Selection Report |
| PRV-1 | SQLite assessed | ✓ | Matrix row evidence |
| PRV-2 | Redis assessed | ✓ | Matrix row evidence |
| PRV-3 | Qdrant assessed | ✓ | Matrix row evidence |
| PRV-4 | InMemory assessed | ✓ | Matrix row evidence |
| PRV-5 | Faiss assessed | ✓ | Matrix row evidence |
| NEG-1 | Capability discovery assessed | ✓ | Negotiation Report §1 |
| NEG-2 | Capability matching assessed | ✓ | Negotiation Report §2 |
| NEG-3 | Capability fallback assessed | ✓ | Negotiation Report §4 |
| NEG-4 | Continuity negotiation assessed | ✓ | Continuity Assessment |
| NEG-5 | Negotiation recommendations produced | ✓ | Negotiation Report §5 |
| DEL-1 | Delete capability assessed | ✓ | Delete Assessment |
| DEL-2 | `supports_delete` assessed | ✓ | Delete Assessment (Optional) |
| DEL-3 | Protocol impact assessed | ✓ | Delete Assessment §Protocol |
| DEL-4 | Provider impact assessed | ✓ | Delete Assessment §Provider |
| DEL-5 | Recommendation produced | ✓ | Delete Assessment §Recommendation |
| ADR-1 | Existing ADR impacts assessed | ✓ | ADR Impact Assessment |
| ADR-2 | Amendment need assessed | ✓ | ADR Impact Assessment (none) |
| ADR-3 | New ADR need assessed | ✓ | ADR Impact Assessment (ADR-0114) |
| ADR-4 | ADR recommendations produced | ✓ | ADR Impact Assessment |
| ADR-5 | ADR guidance produced | ✓ | ADR Impact Assessment |

Investigations: INV-9-1 (Delete Assessment), INV-9-2 (Declaration Report —
`capabilities()` sufficient as-is; projection added), INV-9-3 (Negotiation
Report), INV-9-4 (Continuity Assessment). All four commissioned
investigations discharged.

## New findings of record

These findings were not anticipated by the commission; they are submitted
for authority acceptance as inventory and evidence refinements.

- **INV-9-5 — Capabilities are decorative; two disconnected capability
  systems exist.** `capabilities()` is implemented by all five backends but
  its only consumer is the write gate (`write_pipeline.py:218-225`, reading
  `supports_write`, always `True`). Separately, the registry holds
  `MemoryCapabilities` metadata that is never projected to consumers. The
  platform advertises capabilities twice and negotiates them zero times.
- **INV-9-6 — Faiss misadvertisement.** Faiss declares
  `"index": "faiss-compatible"`, but no faiss import exists; the backend is
  pure in-process dictionaries and ephemeral. Its honest continuity class is
  `execution-only`.
- **INV-9-7 — Qdrant durability is self-declared and unverified.**
  `persistence: "durable"` carries no conditions. Under the declaration
  model it requires `durability_conditions` or downgrades to Unknown.
- **INV-9-8 — Redis/Qdrant implement none of the four JSON CRUD operations,
  including `write_json`.** Prior inventories underreported this; the gap is
  masked by `MemoryRuntime` fallbacks, and the `read_json` fallback is a
  **wrong-key read hazard** — an undeclared fallback returning another key's
  value.
- **INV-9-9 — Embedder heterogeneity makes cross-backend scores
  incomparable.** SQLite/Redis/Qdrant share a 4-dim ord-hash embedder;
  InMemory uses sha256 8-dim; Faiss is pluggable. The protocol docstring
  reserves `model_name`/`max_top_k` (`backend.py:173-182`); no backend
  implements either.
- **INV-9-10 — Namespace enforcement is asymmetric.** Write-side tagging is
  universal; retrieve-side enforcement varies from full (InMemory: ns+key+source)
  to namespace-only (**Faiss — correcting prior inventory claims that
  key/source were honoured**) to none (SQLite/Redis/Qdrant, with the
  wrong-key hazard on Redis/Qdrant).
- **INV-9-11 — No fallback machinery exists anywhere.** All memory
  resolution is single-name fail-loud. The only soft behaviours are
  accidental (default-True write gate; retrieval kwargs fallback) — both
  converted by the negotiation model into fail-loud rejections or declared
  fallback chains.
- **INV-9-12 — Delete is absent from the protocol and falsified at the
  runtime layer.** `MemoryRuntime.delete_json` is a silent no-op reporting
  success while deleting nothing (PF-MEM-004 evidence; Delete Assessment).

## Honest findings

- E:9 is a **planning tranche**: no code, protocol, provider, or ADR changes
  were made. No tests were run. All evidence is file:line-verified reading
  produced by two parallel evidence agents.
- The capability model is **design, not implementation**. Realisation
  (projection wiring, negotiation enforcement, vocabulary registration,
  delete operation) is implementation work under successor governance.
- The matrix is evidence-backed as of today's code and will change as
  providers evolve — which is why the Versioning Report governs its
  mutation.
- Three candour defects (INV-9-6, INV-9-7, INV-9-12) should be repaired
  before capability data becomes machine-readable truth.

## Constraint compliance summary

C-1 (capabilities ≠ semantics), C-2 (no execution-awareness), C-3
(ADR-0109 compliance), C-4 (absence expressible) are honoured throughout
the deliverable package; each report carries its own compliance section.
Non-scope was respected: no protocol implementation, no architecture,
topology, lifecycle, or boundary changes.

## Recommendation to authority

1. Accept the findings of record (INV-9-5…9-12) as inventory and evidence
   refinements.
2. Authorise **CAND-0114** (ADR-0114 — Memory Provider Capability Model)
   through the established candidate-generation pathway.
3. Route protocol-change authorisation (optional `delete` operation) to
   implementation-time review per E:8E closure terms.
4. Dispose ECOS-E:9.

Awaiting authority disposition — not self-created.
