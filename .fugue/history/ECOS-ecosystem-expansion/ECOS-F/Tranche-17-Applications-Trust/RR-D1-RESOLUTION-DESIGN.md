# RR-D1 — Resolution Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Question of record

RegistryHub owns Meaning Stewardship through Registration, Definition Management, Revision Disclosure, Meaning Governance and Resolution. All Phase-1 capabilities are realised except Resolution. This deliverable records the design of the realised capability: deterministic resolution of registry entries into authoritative registry targets, per RR-1 through RR-7 of the commission.

Resolve means: **given an identifier, determine the authoritative registry target.** It does not mean Search, Inference, Discovery, Understanding or Recommendation (RR-6).

## 2. Design decisions of record

### D-1 — Verdict model: classification, not lookup

Resolve is an identifier classification operation, not an exact-reference lookup. Three structured verdicts are carried on `ResolveResult`:

```text
FOUND       exactly one authoritative target resolved
NOT_FOUND   the identifier matches no registry target
AMBIGUOUS   the identifier matches more than one target; no silent winner selected (CE-2)
```

NOT_FOUND and AMBIGUOUS are definitive, honest outcomes of the classification itself — they are verdicts, not errors.

Invalid identifiers are structurally different: an identifier that cannot be classified cannot produce a resolution posture at all, so invalidity is a typed ET-1 refusal (`F14-1-RESOLVE-IDENTIFIER`). This is a documented divergence from Query, whose absent reference is ET-2: Query performs an exact reference lookup, where absence is failure to find a known-shaped thing; Resolve classifies an identifier against the register, where "no target" and "no unique target" are determinate classification outcomes. The divergence is disclosed in the package header of record (`internal/registry/resolve.go`) and is behaviour, not doctrine amendment.

### D-2 — Identifier grammar (RR-1), verbatim

No trimming, no inference:

```text
CLASS/ID   qualified — exactly one separator, both segments non-empty,
           the class declared (RM-2 read path)
ID         bare — no separator, non-empty
otherwise  invalid — typed ET-1 (F14-1-RESOLVE-IDENTIFIER)
```

Undeclared classes and out-of-scope qualified identifiers also refuse typed (F14-1-CLASS / F14-1-SCOPE): scope constrains, never empowers (REG-6/REG-7).

### D-3 — Candidate population: canonical order only

Bare resolution scans `EnumerateAllState()` — the canonical listing, already in sorted order — and preserves that order in the match set. Zero matches → NOT_FOUND; one match → FOUND; more than one → AMBIGUOUS with the sorted competing set disclosed. No candidate is invented, expanded, ranked or filtered by relevance. This is the structural guarantee behind RR-6: the operation is a deterministic classification over register truth.

### D-4 — Found posture mirrors Query exactly

For a present reference, the FOUND posture reuses the Query posture machinery rather than inventing a parallel truth model:

| Posture field | Source |
|---|---|
| `State`, `Current` (tip) | `CurrentOf` |
| `RetiredBy`, `TombstoneFor` | canonical listing |
| `Superseded` | `ref != tip && TombstoneFor empty` |
| `Lineage` | `SpineOf` (root→tip) |
| `Document`, `DerivedFrom` | materialised **only** when `ChainActive` or the resolved ref is itself the tombstone |

The document materialisation rule is Query's current-truth rule verbatim, including the interior-ref behaviour: the served document is the **tip's** document even when the resolved reference is an interior (superseded) revision — resolution discloses posture; it never serves stale content as current truth (RR-D3 §4).

### D-5 — Deprecated determination (RR-3)

The registry lifecycle declares no separate deprecated state. The terminal postures are:

- **superseded-interior** — disclosed via `Superseded` with the current tip and lineage
- **retired** — disclosed via `State`/`RetiredBy` with the tombstone
- **resolved tombstone** — discloses itself as current truth of the retirement act

Revision disclosure (`RegisterRevision`) is carried on **every** verdict, per SP-4/RM-1.

### D-6 — Read-plane purity (RR-5)

`Resolve` holds no mutable state, consults no wall clock, no randomness and no environment, and writes nothing. The only records admitted anywhere in the evidence programme entered through the governed CLI write plane (RR-D6 §2). Zero-mutation is proven by digest manifest before/after (RRV-6).

### D-7 — Discovery isolation (RR-6)

Resolve shall Locate, Identify and Return. It shall not Search, Expand, Recommend, Infer or Discover. No resolve path invokes Pathfinder, generates candidates, ranks by relevance, or writes a discovery record. The boundary is structurally enforced and behaviourally proven in RR-D4.

### D-8 — Scoped views

`FamilyRegistry.Resolve` implements scoped resolution: qualified identifiers outside the family scope refuse ET-1 (`F14-1-SCOPE`); bare identifiers filter to the family's declared classes only. The unscoped surface requires declared classes (RM-2).

## 3. Rejected alternatives

| Rejected | Reason |
|---|---|
| NOT_FOUND/AMBIGUOUS as ET-2 errors | They are classification outcomes; erroring them would erase the RR-4 requirement that the caller distinguish which failure occurred from the verdict alone |
| Silent winner on ambiguity (first match) | Prohibited by CE-2; would introduce ordering-dependent truth |
| Ranking or relevance ordering of candidates | Discovery behaviour; prohibited by RR-6 |
| Trimming / normalising identifiers before grammar evaluation | Grammar is verbatim (RR-1); normalisation is inference |
| Separate truth model for resolve posture | Parallel truth models drift; Query posture is the accepted current-truth machinery |
| Persisting resolution outcomes | Resolve is stateless read plane (SP-2); outcomes are derivable on demand |

## 4. Traceability

```text
Finding:                                   Resolution is identifier classification, not reference lookup.
Evidence:  internal/registry/resolve.go header; resolve_test.go (NOT_FOUND/AMBIGUOUS as verdicts).
Determination:  Documented divergence from Query ET-2 behaviour.
Implication:    Callers distinguish failure kinds from the verdict itself (RR-4).

Finding:     Bare scan reads canonical sorted order.
Evidence:    resolveBare over EnumerateAllState; rrv3-01 sorted candidate disclosure.
Determination:  Deterministic candidate population.
Implication:    Replay equivalence and discovery isolation (RR-7, RR-6).
```
