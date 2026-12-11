# TD3 — Ownership and Stewardship Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Packages: TD-WP5 (Tension Taxonomy), TD-4 (Ownership Analysis)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Determine whether Tension may arise from assertions, relationships, engrams,
understandings and governance activity; produce the tension taxonomy; and
assign ownership boundaries for each.

## 2. Tension Taxonomy (TD-WP5)

```
Tension (operational primitive — derived analytical signal)
 ├─ Assertion Tension
 │    opposing evidence chains for one assertion;
 │    confidence reversal across sources (I05 CE-3 posture)
 ├─ Relationship Tension
 │    supports vs contradicts across the same participants;
 │    provenance divergence for one relationship claim;
 │    sub-conflict pressure (below or beside the contradiction form)
 ├─ Understanding Tension
 │    divergent understanding outcomes for the same reasoning goal;
 │    MPV posture disagreement (disclosure obligation,
 │    cmd/lrv/provider_llm.go:173);
 │    digest divergence-of-record (TD-SYN-7 posture)
 ├─ Governance Tension
 │    repeated unresolved review of the same claim;
 │    repeated escalation without decision;
 │    competing trusted sources held open (I05 CE-2 posture)
 └─ Definition Tension (historical only — F:12 senses; not an
      operational axis; see TD8 for reconciliation)
```

Definition Tension is deliberately *not* an operational axis: it is the
F:12 sense family (programme tension, architectural tension T-6,
`concept:tension`), which remains untouched historical doctrine (TD8).

## 3. Per-Domain Ownership Analysis

### 3.1 Assertions

**May tension arise?** Yes. Two evidence chains for one assertion (I05 CE-1
conflicting evidence posture), and confidence reversal (0.92 → 0.12, CE-3)
create unresolved opposition across the assertion's scope.

**Derivation surface:** the assertion/knowledge estate packages read
assertion records and evidence references. Derivation is read-only over
record state.

**Ownership:** no stewardship service owns assertion tension as a domain
concern. The primitive (per TD2) is foundational; the assertion domain
*derives* it. Governance consumes it. No ownership change is made to the
assertion record classes.

### 3.2 Relationships

**May tension arise?** Yes — the most-developed case. SYN-TP1 established
that relationship confidence, strength, lifecycle and contradiction state are
Synaptic-owned (F:3 §7/§8), and that relationship tension is quantified
pressure below or beside the contradiction form.

**Derivation surface:** **Synaptic** (per the preserved SYN-TP1
determination). `classifyAgainstGraph` already computes the needed
primitives (participant-set equality, confidence deltas, negation-family
crossings); `ListContradictions` and impact assessment already expose the
conflict footprint ("claims in tension", trace.go:242).

**Ownership:** Synaptic owns *relationship tension derivation*; the primitive
itself is foundational (TD2). Synaptic proposes tension signals data-only
(`executed: false, grants: false`, ADR-0124 D-3).

### 3.3 Engrams / Engram Candidates

**May tension arise?** Yes, but only via their inputs. An engram candidate is
formed from understanding over knowledge under declared conditioning; tension
arises when the *understanding* that seeded the candidate diverges across
perspectives or providers, or when the candidate's evidence base carries
assertion or relationship tension.

**Boundary discipline (ratified, unchanged):** Engram Candidates are never
directly consumed (DESIGN-04 D-6); accepted engrams participate only when
explicitly declared. Tension derivation over engram state must not become a
path for candidate consumption. Derivation over an *accepted* engram's
recorded evidence is admissible; derivation over a *candidate* engram is
admissible only by the stewardship service that owns the candidate
(Synthesis), data-only.

**Ownership:** Synthesis derives understanding/engram-adjacent tension; the
candidate ownership model is not reopened.

### 3.4 Understandings

**May tension arise?** Yes. MPV posture disagreement is already a live
disclosure obligation at the provider boundary (provider_llm.go:173 —
"disclose the tension in EXPLANATION — never reconcile it away"), and replay
digest divergence is already treated as "a divergence of record — reported,
never repaired" (TD-SYN-7). Both are unresolved-opposition postures over
understanding state.

**Derivation surface:** Synthesis (via the generation carriage types —
`Conditioning`, `PerspectiveCarriage`, digest comparison in replay).

**Ownership:** Synthesis derives understanding tension. The LRV disclosure
obligation becomes, on any future implementation, a mechanical realisation of
the primitive's Understanding axis rather than prose-only contract.

### 3.5 Governance

**May tension arise?** Yes. Repeated review of the same claim, repeated
escalation without decision, and competing trusted sources held open (CE-2)
are governance-activity tensions.

**Derivation surface:** governance record state (decision records,
governance routing events). Derivation is read-only.

**Ownership:** governance **consumes** tension; it never derives its own
deciding evidence (ADR-0124 D-3). The reeval governance-routing pattern is
the consumer-side integration point of record.

## 4. Ownership Boundary Summary

| Domain | May tension arise | Derivation surface | Steward of the signal | Governance role |
|---|---|---|---|---|
| Assertion | Yes | knowledge-estate packages (read-only) | Deriving surface; primitive is foundational | Consumer (advisory) |
| Relationship | Yes | **Synaptic** (SYN-TP1 preserved) | Synaptic, data-only proposals | Consumer (advisory) |
| Engram (candidate) | Only via inputs | Synthesis only, data-only | Synthesis | Consumer (advisory) |
| Engram (accepted) | Yes, over declared evidence | Synthesis / declared consumers | Deriving surface | Consumer (advisory) |
| Understanding | Yes | **Synthesis** | Synthesis | Consumer (advisory) |
| Governance activity | Yes | governance record state (read-only) | Primitive (foundational) | Consumer (advisory) |
| Primitive itself | — | `internal/tension` (future act) | No stewardship service; infrastructure | Consumer (advisory) |

## 5. Stewardship Determination

Tension has **no stewardship service of record**. It is a foundational
primitive whose signals are *derived by* the domain services and *consumed
by* governance as advisory input. This is the same ownership posture as the
Repository Index (owned by the persistence layer, authoritative for nothing)
and the Understanding Event signal envelopes (owned by the event construct,
stewarded by nothing).

No existing ownership boundary is reopened, altered or weakened by this
determination: Synthesis ownership (C-2, binding), Governance decision
authority (C-3), and the Synaptic relationship plane (I05) all remain intact.

AC-T4 (stewardship ownership explained): SATISFIED.
