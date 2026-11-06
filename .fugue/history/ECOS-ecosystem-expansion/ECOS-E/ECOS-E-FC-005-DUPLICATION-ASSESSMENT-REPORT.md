# ECOS-E-FC-005 — Duplication Assessment Report

**Work Unit:** ECOS-E-FC-005 — Execution Memory Boundary Assessment
**Assessment Area:** F-5 Duplication Assessment
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

---

## The Historical Posture, Restated and Reopened

The previous programme posture discouraged duplicate representations of
programme state. This commission explicitly authorises evaluating whether
duplication between execution memory and provider memory is justified.

## Where Duplication Exists Today

Duplication is not hypothetical — it is the **designed behaviour** of the
persona/scena memory path:

1. `memory_writeback` appends the entry to `memory_state.entries`
   (execution memory) **and** attempts `backend.write(entry)` (provider
   memory) — the same content in both families by construction.
2. `memory_retrieve` merges provider results **with** the buffer contents —
   a transient second copy at read time.
3. The stage-executor scope store duplicates nothing (it has no provider
   counterpart) — the family that most needs persistence duplicates
   nothing; the family with duplication is the one whose provider hop is
   broken.

## Is Overlapping Data Justified? — By Purpose

| Purpose | Does duplication serve it? | Evidence-based assessment |
|---|---|---|
| **Determinism** | **Yes.** The in-execution buffer gives the execution a stable, private view that cannot be mutated mid-run by other executions writing to the shared substrate (E:8B P-B2 demonstrated exactly that mutation risk on shared substrates). A deterministic run needs its working set isolated from concurrent substrate mutation; a buffer copy provides that. | P-B2; buffer deep-copied with context |
| **Replay** | **Yes, conditionally.** Replay requires re-deriving the same execution-visible memory. The buffer alone dies with the execution; the provider record alone is shared/mutable. The *pair* — persisted record + attributed producer identity — is what makes replay reconstructible. Duplication plus identity attribution (currently absent) is the replay-enabling combination. | INV-005-1; correlation_id determinism (E:8B R-5) |
| **Isolation** | **Yes, for writes.** Buffer isolation prevents the executing run's in-progress memory from leaking to peers before it is committed. Provider-side isolation is separately achieved by namespaces. The two mechanisms serve different isolation granularities (run-private vs deployment) and are complementary, not redundant. | E:8B two-step gradient finding |
| **Persistence** | **No — duplication is orthogonal.** Only the provider side persists. Duplication neither provides nor harms persistence; the missing piece is the working bridge hop, not an extra copy. | Bridge Report BR-3 |

## Is the Current Duplication Sound?

**The principle is defensible; the implementation is not yet.** The current
copies are:

- **Shape-divergent** — the buffer stores plain dicts (`persona/timestamp/
  value/mode`); providers store `MemoryEntry` records. The two
  representations are not translations of each other; nothing maps one to
  the other. This is *accidental* duplication (two shapes for one concept),
  not *controlled* duplication (one concept, purpose-shaped per layer).
- **Unidentified** — neither copy carries execution identity, so the
  provider copy cannot be attributed to the buffer copy's producer.
- **Unowned at the boundary** — no component maintains consistency between
  the copies (Bridge Report: no lifecycle owner).

## Recommendation (advisory)

1. **The anti-duplication posture should be relaxed for this boundary** —
   evidence supports *controlled duplication* as serving determinism and
   isolation directly, and replay conditional on identity attribution.
2. **Controlled** means: one logical record, two purpose-shaped
   representations, with (a) an agreed translation at the bridge hop and
   (b) producer identity carried in both. The current shape divergence
   fails both conditions and should be treated as drift to converge, not
   as the model to ratify.
3. The stage-executor family's *absence* of duplication is not a virtue —
   it reflects the absent bridge, and any future bridge would introduce
   the same duplication question there.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| DEL-4 (content) | Duplication report produced | ✅ Purpose-by-purpose assessment; controlled-duplication recommendation |

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.
