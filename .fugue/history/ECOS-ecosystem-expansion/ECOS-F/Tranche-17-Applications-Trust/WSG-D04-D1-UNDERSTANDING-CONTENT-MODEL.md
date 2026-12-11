# D04-D1 — Understanding Content Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D1)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine or code, cited), **Inference** (reasoned from facts), **Assumption** (unverified). Design-only commission: nothing is implemented, nothing is run, no estate is touched (act §2).

## 1. Purpose and binding inputs

This deliverable defines the **Understanding Content Model of record**: what content enters understanding formation, in what form, under what conditions, and what must never enter. Binding inputs consumed: WSG-SYN-GAP1 (CF-SYN-1 source, Disposition-01 §9), SYN-EC1..EC4, the ratified Synthesis ownership model, SP-1..SP-6, and the doctrinal corpus of act §4. The `PCG-1..13` requirement set of WSG-SYN-GAP1 §3 is adjudicated here; identifiers PCG-n are retained for traceability.

## 2. The decisive doctrinal finding (Fact)

The doctrine **already specifies content projection**. IA-05 §7–8 defines the **Provider Input Package** as containing: Reasoning Goal, Understanding Strategy, Perspective, Lens Chain Identity, **Selected Knowledge**, Understanding Context, and System Prompt — and §8.4 states the provider "receives only the selected subset" of knowledge. understanding-model §13 lists **Knowledge State** as a replay input. The ratified formation chain therefore intends dereferenced knowledge content to reach the provider.

The Evidence-Dereference Gap (CF-SYN-1) is thus **not a doctrine gap — it is an implementation-posture gap**: the runtime request of record (`ProviderRequest{Goal, Strategy, WorkingSet, Conditioning}`, `internal/generation/provider.go:53-62`) carries corpus members as `RecordReference` identifiers only, with no store access anywhere in formation (`workingset.go:217-221, 300-330`; GAP1 W1–W5). Design-04's work is to specify the projection contract that closes that posture toward the already-ratified doctrine — not to invent new doctrine.

**Disclosed doctrine negatives** (Inference from the source review): the terms *dereference*, *projection*, *conditioning*, and *noise budget* do not appear in the doctrinal corpus; the doctrinal vocabulary is Provider Input Package / Selected Knowledge / Working Set / reattribution. This model therefore formally ratifies **Dereference** and **Projection** as composite terms of art — constructed from the ratified Provider Input Package doctrine, in the same manner the Composite Understanding Lifecycle was ratified (DESIGN-03-DISPOSITION-01 §7) — and does not present them as quoted doctrine.

## 3. The Dereference Model of record

Three dereference postures exist; every artefact class is assigned exactly one, and no implicit dereference remains (AC-D04-7):

| Posture | Definition | Classes of record |
|---|---|---|
| **DP-1 Dereference-and-Project** | The record is resolved from the estate at formation time and its content (or a defined projection of it) enters the provider request, pinned by content digest | Assertions, Relationships (corpus-scoped), Lenses (existing), Perspectives (existing), Accepted Engrams (when declared as inputs) |
| **DP-2 Dereference-by-Effect** | The record is resolved and influences formation, but enters the request only as digest/effect, never as prompt text | Perspective selection effects (existing); confidence basis evaluation |
| **DP-3 Identity-Only** | The record never enters the request; only its identifier/disposition does | Collections (in formation), governance context, provenance chain values beyond one-hop, Engram Candidates |

Current code posture vs model of record (Fact): Perspective and Lens already DP-1 (the working precedents — `internal/perspective/runtime.go` load; `internal/lens/conditioning.go:61-81`); Assertions, Relationships, Engrams, Collections are currently DP-3 or absent and move to their verdicts above; governance context and deep provenance remain DP-3 **by design, not by omission**.

## 4. Content Sufficiency Model — the DereferencedEvidenceBlock

The minimum schema projected per corpus assertion (grounded field-by-field in the ratified contract `gen:165-181`; every field carries its revision/knowledge-state pin per PCG-6):

```text
AssertionBlock {
  Id                          // identifier (identity, not content)
  RevisionPin                 // register revision + record revision/knowledge state (PCG-6) — REQUIRED
  ContentDigest               // SHA-256 of the dereferenced record as read (REQUIRED)
  Statement                   // the SVO knowledge text (PCG-1) — REQUIRED
  FactStatus                  // epistemic posture (PCG-2) — REQUIRED
  CanonicalConfidence         // held strength (PCG-2) — REQUIRED
  ProvenanceType              // Declared/Inferred/Correlated/Experiential/External (PCG-5) — REQUIRED, metadata only
  VisibilityClassification    // disclosure posture rides with the record (PCG-7) — REQUIRED
  DerivedFrom[] / Supersedes[]// presence + target refs, NOT dereferenced (PCG-3) — REQUIRED as refs
  Contradictions[]            // presence + target refs, NOT dereferenced (PCG-4) — REQUIRED as refs
  Evidence[]                  // one-hop RecordReferences (PCG-5) — USEFUL; deeper = Optional, depth-scoped
}
```

The minimum schema projected per corpus-scoped relationship (PCG-8; contract `gen:186-203`):

```text
RelationshipBlock {
  Id, Type, Direction (From → To), AcceptanceState, Confidence, Strength   // REQUIRED
  ContentDigest, RevisionPin                                              // REQUIRED
}
// Participants outside the declared corpus → the relationship is NOT projected (PCG-9, no widening)
```

Accepted-Engram block (only when an accepted Engram is a declared formation input):

```text
EngramBlock {
  Id, Understanding content (the understanding statement of record)  // REQUIRED — this IS knowledge for later formation
  SourceKnowledge[] refs, Provenance class, Attribution, Digest, RevisionPin  // REQUIRED
  // Accepted-state authority metadata (approval, acceptance state) is carried as identity/metadata, never as authority delegated to the provider
}
```

**Sufficiency rule**: every provided item is stamped (RevisionPin + ContentDigest) or it is **refused, not defaulted** (PCG-6). Unstamped content cannot be replayed and therefore cannot be admitted (replay doctrine, D04-D4).

## 5. Engram determination (act §9 — the three-way question)

The Authority requires an explicit choice. Determination of record:

**Accepted Engram → Context-Only-as-Declared-Input; Engram Candidate → Never Directly Consumed.**

- An **accepted Engram**, when declared as a formation input, participates as knowledge (doctrine: engrams are "composite and first-class participants in later understanding" — knowledge-ontology F:1.5, F:1.11; IA-05 §6.3 admits engrams to the working set; PSU-008 admits engrams as understanding inputs). Its *understanding content* is projected (DP-1) because that content is precisely "what was understood" — it is knowledge for the new formation. Its acceptance/authority metadata is metadata, not delegated authority.
- An **Engram Candidate** is never directly consumed by the provider. The candidate is the *output* of formation and the *input to governance* — the ratified ownership model (Synthesis constructs; Governance evaluates admissibility; DESIGN-03-DISPOSITION-01 §5) makes the candidate's consumption a governance act, not a formation act. A provider consuming its own in-flight candidate would collapse formation and governance into one concern and break the boundary the programme just ratified.

The distinction is explicit and enforceable: `EngramCandidate` remains a formation-output type with no read path into any `ProviderRequest` construction site (all three construction sites audited: `cmd/lattice/understand.go:357-358`, `internal/synthesis/synthesis.go:276`, `cmd/lrv/main.go:1177`).

## 6. Conditions of projection (act §7 assertions; §8 relationships)

| Field class | Condition of provision |
|---|---|
| Statement, FactStatus, CanonicalConfidence | Always, for every declared corpus member |
| RevisionPin, ContentDigest, VisibilityClassification | Always — admission precondition |
| DerivedFrom / Supersedes / Contradictions | Always as **refs + presence**; the referenced records are **not** dereferenced (no widening). A superseding record is marked, not discounted silently |
| Evidence chain | One hop by default (direct evidence references, not dereferenced); deeper chains **Optional**, only when a future act scopes dereference depth |
| Provenance | Type-level always; full chain values never in the prompt (noise budget NB-2) |
| Relationships | Projected only when **both participants are declared corpus members**; Type, Direction, AcceptanceState, Confidence, Strength always; relationship Evidence/Provenance/PerspectiveContext **Not Included** |
| Participation meaningfulness | Yes — grounded: RELATIONSHIP INFLUENCE = DEMONSTRATED (AUTHORITY-…-02-DISPOSITION-01 §5). Corpus-scoped relationship awareness is evidence-backed, not speculative |

## 7. What must never enter formation (boundary of record)

1. **Non-declared estate content** — no widening beyond declared references plus corpus-internal relationships (PCG-9). Discovery is Pathfinder's stewardship (service-nomenclature model; RegistryHub = Meaning, Pathfinder = Discovery).
2. **Governance decision surfaces** — ReviewedBy/ApprovedBy never carried or fabricated; the provider receives no authority (TD-SYN-4; governance-model §2: governance manages authority/trust "rather than the content of the artefacts").
3. **Governance-refusal semantics** — a visibility-restricted record is refused or disclosed per its classification, never silently included (PCG-7).
4. **Unstamped content** — refused, never defaulted (§4 sufficiency rule).
5. **Engram Candidates** (§5) and **in-flight governance context** (the use-time trust verdict is discarded, never persisted — `internal/understanding/trust.go:27-72` — and never projected).

## 8. Fail-closed dereference validation (closes GAP1 W3)

Dereference is an explicit, validated step. Typed refusals of record (new contract classes for IMPLEMENTATION-04 to realise, assessed against the established classification discipline):

| Condition | Behaviour |
|---|---|
| Phantom reference (no such record) | Typed refusal — **fail closed** (closes W3: ENG-N2 becomes exercisable) |
| Estate record revision ≠ RevisionPin | Typed refusal (stale-pin) — replay/formation may never read content that does not match its pin |
| Content digest ≠ ContentDigest pin | Typed refusal (content drift) — the RAT-RS14-F5 posture extended to corpus content |
| Visibility-restricted record | Typed refusal or disclosed restriction per classification |
| Superseded record declared as current | Provided with explicit supersession marker (never silently treated as current) |

## 9. Compatibility (AC-D04-8)

The model preserves: the ratified ownership model (candidate ≠ accepted; governance handoff unchanged); SP-1..SP-6 (stewardship derivation, read-plane posture, fail-closed); the no-widening boundary; provider provenance (extended with a **Dereference Manifest** — the set of projected content digests — so lineage records *which content the formation actually read*); `lrv` untouched (read-only reference; the structural chain does not fork — WS-D-UR-01 C5); the SDK boundary. Replay implications are specified in D04-D4; per-field classification in D04-D2.

## 10. Disclosed absences

- The DereferencedEvidenceBlock schema is a design contract; the wire encoding is an Implementation-04 concern.
- Perspective Confidence Profiles on corpus assertions were not exercised in the session evidence; their projection is classified **Optional** (D04-D2) by contract reading, not execution (same disclosure as GAP1 §6).
- The engram-as-declared-input surface does not exist in the CLI of record; its commissioning (flags, contract) is an Authority decision point recorded in D04-D6.
