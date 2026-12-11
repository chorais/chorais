# TDI-D4 — Tension Assessment Generation Model

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D4 (Assessment Generation Model)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable determines how TensionAssessments are generated: on
demand, cached, materialised for evidence, or hybrid. The recommendation
must align with the ratified persistence doctrine — **Tension is Derived
(P-2), authoritative persistence rejected, FA-TENSION not authorised; any
future materialisation is evidence only** (ADR-0160 §7; CAV-3).

## 2. Generation Options Assessed

### G-1 Generated On Demand

The assessment is computed when a consumer requests it (or when a provider
pipeline derives it as part of its own operation) and is never stored.

- **Replay:** trivially satisfied — there is nothing stored to replay
  against; every read is a re-derivation under the current
  DerivationRevision and current record digests.
- **Recovery:** trivially satisfied — nothing to recover.
- **Auditability:** satisfied through recompute: any historical assessment
  can be reconstructed by re-running the derivation over the recorded
  contributor states (R1, TDI-D5).
- **Determinism:** structurally guaranteed (pure functions, TDI-D2 §3).
- **Governance burden:** minimal — governance consumes advisory signals
  that are always current-state.
- **Storage cost:** zero.

### G-2 Cached

A transient cache of recently derived assessments keyed by content-scoped
identity (TDI-D1 §4).

- Acceptable **only** as a pure performance cache whose key is the full
  assessment identity (scope, axis, canonical contributors, revision). A
  cache hit must be indistinguishable from a recompute; cache entries
  expire when any contributor digest changes or the revision changes.
- Must never be consulted as a source of record; a cache miss always
  recomputes.

### G-3 Materialised For Evidence

Assessments written out as evidence artefacts (e.g. into a session log,
acceptance report, or fixture evidence directory) at the moment of
derivation.

- **Explicitly permitted by ratified doctrine** — "any future
  materialisation is evidence only" (ADR-0160 §7) — but only under
  separate authorisation for the specific materialisation surface.
- A materialised assessment carries its full contract identity plus
  materialisation provenance (TID-ID4). It evidences *what was derived*;
  it is never the *source* of what is derivable — recompute always wins
  over a materialised artefact when the two disagree, and the disagreement
  is itself a reportable determinism failure.

### G-4 Hybrid

On demand as primary, with (a) a pure identity-keyed cache as an optional
secondary, and (b) evidence-grade materialisation only where separately
authorised.

## 3. Determination

**RECOMMENDED: G-4 hybrid, with G-1 on-demand derivation as the primary
and default model.**

- **On demand is the primary and only default.** This is the direct
  runtime expression of P-2: tension exists as a measurement activity, not
  as stored state. A system that never materialises tension still fully
  possesses the primitive.
- **Caching (G-2) is secondary and optional**, permitted only under the
  pure-identity-key discipline in §2 G-2. It is an implementation
  optimisation, not a doctrine surface; a future implementation may omit
  it entirely.
- **Materialisation (G-3) is evidence-grade only and requires separate
  authorisation** for each surface (acceptance reports, fixture evidence,
  session logs). This commission does not authorise any materialisation
  surface.

| Option | Verdict | Governing reason |
|---|---|---|
| G-1 On demand | **Adopted — primary** | Direct expression of P-2; zero persistence; replay by recompute |
| G-2 Cache | Conditional — secondary only | Pure identity-keyed cache only; never a source of record |
| G-3 Evidence materialisation | Conditional — separate authorisation required | ADR-0160 §7 "evidence only"; not authorised by this commission |
| Authoritative persistence (FA-TENSION) | Rejected — prohibited | Ratified: FA-TENSION not authorised (ADR-0160 §7) |

## 4. Consumer and Producer Read Model

Reference read surfaces (declared in `internal/tension/contracts.go`):

```
// Derive-and-assess in one step (primary path).
Assess(signal TensionSignal) (TensionAssessment, error)

// Convenience for consumers holding records, not signals:
// the plane reconstructs the signal from recorded contributor state
// using the registered derivation functions for the axis, then assesses.
AssessScope(axis, scope string) (TensionAssessment, error)
```

Properties:

- `Assess` is pure relative to (signal, policy). `AssessScope` reads
  recorded state through the provider-registered derivation functions but
  still scores via the same pure path — no assessment path bypasses
  `assessment.go`.
- No write surface exists for assessments. The package exposes no API by
  which an assessment could become stored authoritative state. This is a
  structural guarantee aligned with CAV-3/CAV-5.

## 5. Evidence-Grade Materialisation Discipline (for future authorisation)

Where a future commission authorises an evidence surface, the materialised
artefact must:

1. carry the full contract identity (TID-ID1) and `DerivationRevision`;
2. carry materialisation provenance: who/what derived it, when, against
   which contributor digests (TID-ID4);
3. be labelled evidence, not record — never referenceable as the source of
   a tension determination;
4. yield to recompute on any disagreement, with the disagreement treated
   as a determinism defect of record.

This discipline mirrors how the programme already treats derived evidence
(SignalEnvelopes, IDX artefacts) and the I05 evidence corpus.

## 6. Traceability

| # | Finding | Evidence | Determination | Implication |
|---|---|---|---|---|
| TR-D4-1 | Doctrine permits evidence-only materialisation but forbids authoritative persistence | ADR-0160 §7; CAV-3/CAV-5 | G-4 hybrid with G-1 primary; G-3 gated behind separate authorisation | No write surface exists on the package (§4) |
| TR-D4-2 | Replay-by-recompute is the natural posture for derived-only primitives | TD4 Persistence & Replay Analysis; derived-signal precedents (`internal/understandingevent/signals.go`, `internal/repository` IDX) | On-demand generation makes audit a recompute, not a lookup | R1 deterministic recompute path (TDI-D5 §3) |
| TR-D4-3 | A cache must never become a de-facto record | Identity rule TID-ID1 makes content-scoped keys exact | §2 G-2: identity-keyed, digest-invalidated, recompute-on-miss | Cache is an optimisation, omittable without doctrine loss |
| TR-D4-4 | A stale or divergent materialised artefact must not silently win | "Evidence only" doctrine; replay determinism (ADR-0160 §8) | §5 rule 4: recompute wins; divergence is a determinism defect of record | Materialised evidence is self-verifying |
| TR-D4-5 | Consumers need both signal-based and record-based entry points | Provider model (TDI-D3): providers emit signals; consumers often hold records | §4 two-path read model; both converge on the pure scoring path | No assessment path bypasses `assessment.go` |

## 7. Assumption Register (this deliverable)

| ID | Assumption | Status |
|---|---|---|
| A-1 | Tension remains deterministic | Verified: single pure scoring path; cache/materialisation cannot alter outputs |
| A-2 | Replay requirements are achievable | Verified: on-demand model makes every audit a deterministic recompute |
| A-3 | All derivation providers share a common contract | Verified: both read paths use the same assessor interface |
| A-4 | No authoritative persistence required | **Ratified** (ADR-0160 §7) — enforced structurally (no write surface) |
| A-5 | Existing service boundaries remain valid | Verify at implementation: `AssessScope` reads recorded state via provider-registered functions only |

## 8. Deliverable Tracking (TDI series)

See TDI-D1 §8 (consolidated matrix; all ten delivered, none yet accepted).
