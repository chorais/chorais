# ECOS-F:8:1 — D-2 Typed Reference Model

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** Commission question Q2.
> Defines all required reference categories; every reference complies
> with ADR-0151, ADR-0152 and Registry Seam resolution. No new
> reference format is introduced beyond the adopted `{ContractType,
> RecordId}` structure (ADR-0151 D-4: "this ADR changes no reference
> format").

---

## 1. Governing reference law (consumed unchanged)

- **L1/L2 layering (ADR-0152 D-A):** every reference is an **L2
  reference** — the deterministic, persistable expression of an L1
  identity in context. References resolve to **zero or one** artefact.
  Renderings may vary; semantic equivalence is mandatory.
- **Determinism of intent (ADR-0152 D-I):** a persisted form is a
  reference only when it is deterministic in intent — addressing
  zero-or-one identity. Any wildcard/filter/expansion form is a
  discovery expression and is **never persisted** on the class.
- **Churn policy (ADR-0151 D-4):** detection is the failure semantics —
  stale or dangling references fail loudly and typed **at use time**;
  lineage is the succession semantics; **no proactive reference-repair
  obligation exists**.
- **Locator discipline (ADR-0152 D-C):** locators (L3) are operational
  and mutable; they are **never persisted where deterministic
  references are required**. No class reference may be a locator.
- **Designation semantics (ADR-0152 D-D):** a designation references
  authority and never confers it; resolution cannot widen authority
  scope.
- **Seam resolution (M6-7):** all reference resolution occurs
  exclusively through the Registry Seam (D-5).

## 2. Reference categories

Six reference categories, R-C1..R-C6. Every reference instance carries:
target identity (L1: `namespace/name@version` of the target), reference
type (one of R-C1..R-C6), and the `{ContractType, RecordId}` reference
structure. All categories resolve through the Registry Seam.

### R-C1 — Source knowledge references

What the Understanding Event derived understanding *of*.

| Property | Realisation |
|---|---|
| Target | Knowledge records in the certified estate (lattice knowledge surfaces), by their L1 identity |
| Layer | L2 reference; L1 identity of the target never altered |
| Cardinality | One or more; a record with zero source references is inadmissible (nothing describes nothing — admission validation obligation, D-4) |
| Provenance binding | Carried into PR-3 Lineage / PR-4 Evidence as the derivation basis |
| Failure semantics | Stale/dangling source reference → loud typed failure at use (FF-4 class); never repaired proactively |
| Prohibitions | Never an embedded copy of the source (reference-not-copy, :8:0 D-2 #18); never a discovery expression (ADR-0152 D-I) |

### R-C2 — Understanding references

References to predecessor/sibling Understanding Artefacts.

| Property | Realisation |
|---|---|
| Target | `ecos/understanding/<name>@<version>` identities only |
| Two sub-kinds | **Lineage sub-kind** (`supersedes` / `derived_from`): mandatory on identity-constituting events (ADR-0151 D-3/D-4). **Synthesis sub-kind**: an artefact that synthesises prior understanding records its inputs here |
| Layer | L2 reference |
| Failure semantics | Loud typed failure at use; no repair |
| Prohibitions | Never self-referential (no identity may reference itself); never a rewrite of a predecessor — a new version is a new identity (L-3) |

### R-C3 — Evidence references

PR-4 Evidence realisation: what supports the claims the artefact makes.

| Property | Realisation |
|---|---|
| Target | Evidence records: source knowledge records, execution evidence of the producing Understanding Event, or other provenance-carried records |
| Layer | L2 reference |
| Provenance binding | Constitutes the PR-4 element (D-3 §2) |
| Failure semantics | Unanswerable PR-4 at admission → FF-9 fail closed (INV-8-9) |

### R-C4 — Lineage references

PR-3 Lineage realisation: how the declaration reached its present state.

| Property | Realisation |
|---|---|
| Target | Predecessor identities, producing-event identifiers, and the chain of transformations (production → admission) |
| Layer | L2 reference |
| Provenance binding | Constitutes the PR-3 element |
| Monotonicity | Append-only; extends, never rewrites (CR-5; INV-8-7) |

### R-C5 — Replay references

Pinned-input carriage for deterministic replay (R-2).

| Property | Realisation |
|---|---|
| Content | Every replay-required input: knowledge state, perspective, lens chain, reasoning goal, strategy, provider, provider version, model version, context (:8:0 D-7 R-2) — carried as provenance (PR-3/PR-4) or as **canonical digests** |
| Layer | L2 references and digests; digests are integrity context, feeding PR-6 |
| Determinism | Replay consumes only pinned inputs; no unpinned ambient state (INV-8-21) |
| Failure semantics | Unpinable required input → typed failure, fail closed, never approximated or substituted (R-6; INV-8-23) |
| Provider independence | Replay outcomes do not depend on which provider persistence rides on (R-3; M6-9) |

### R-C6 — Boundary references

Engram-side linkage, realised strictly under B-4.

| Property | Realisation |
|---|---|
| Direction | Outbound declarative linkage only: the artefact may be *referenced by* Engram Construction; the artefact holds no constructive linkage of its own |
| Form | Typed references only (IR-3 pattern; ACA-09 D-6); never embedded copy; never a discovery expression (B-4) |
| Authority | Zero — the linkage confers no authority in either direction (B-2, B-3) |
| Construction prohibition | No field, structure or machinery performs or pre-stages Engram Construction (B-1; INV-8-15); any proposal that does → D-CON-1 CR-3 (B-5) |

## 3. Reference compliance matrix

| Obligation | R-C1 | R-C2 | R-C3 | R-C4 | R-C5 | R-C6 |
|---|---|---|---|---|---|---|
| ADR-0151 identity compliance (target L1 unchanged) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| ADR-0152 D-A L2 layer (deterministic, 0..1) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| ADR-0152 D-I (no discovery expression persisted) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| ADR-0151 D-4 loud typed failure at use | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| No proactive repair | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| Registry Seam resolution only (M6-7) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| Never a persisted locator (ADR-0152 D-C) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| Trust-free (no trust content carried) | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |

## 4. Non-objectives

No reference format change (ADR-0151 D-4 posture preserved); no locator
persistence; no discovery-expression persistence; no federation surface;
no Engram construction machinery; no trust carriage of any kind.

*End of D-2.*
