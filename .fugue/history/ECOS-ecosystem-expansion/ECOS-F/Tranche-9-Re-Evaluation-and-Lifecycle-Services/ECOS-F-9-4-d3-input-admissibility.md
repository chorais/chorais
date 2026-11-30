# ECOS-F:9:4 — D-3: Input Admissibility Implementation

> Deliverable of ECOS-F:9:4 (commission §4 D-3). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §3 (AC-9-4-3; RI-1..6
> and A-1..A-7 realised; invalid inputs fail closed).
>
> **Status: REALISATION CANDIDATE** — executable, committed, gated; not
> ratified.

## 0. Position in the estate

D-3 realises the accepted :9:2 input model (RI-1..RI-6, A-1..A-7) as
executable admissibility: every invalid request fails closed typed, and
every estate-grounded deficiency resolves to a first-class RO-5 outcome
rather than silence (REQ-9-10; INV-9-11).

## 1. The closed typed target set (RI-1..RI-3, RI-6; INV-9-2)

| Input class | Surface |
|---|---|
| `ECOS-UNDERSTANDING` | RI-1 — accepted Understanding Artefacts (via the certified understanding path) |
| `FA-ASSERTION` | RI-2-adjacent certified assertions (via the certified assertion path) |
| `FB-GOVERNANCE-RECORDS` | RI-3 — determinations (certified estate records) |
| `FF-EVOLUTION-CANDIDATE` | RI-6 — evolution candidates (certified estate records) |

Every trigger and input is a typed reference into this set; the class
is validated (`checkReferenceFrame`), the identifier must be a certified
record identity (A-1 at grade 1), and references never embed content
(INV-9-15). FB/FF inputs are consumed as governed estate records; the
engine enumerates them for successor detection only where a Supersedes
surface exists (FB/FF carry none and fall through to the next rule).

## 2. Two-grade admissibility (CR-9 delta register)

The realised model classifies inadmissibility in two grades:

- **Grade 2 — request-shape refusal.** Conditions under which *no
  admissible record could exist regardless of estate state*. These
  resolve to typed failures (ff8/ff9) with **zero persistence**:
  - A-5: zero pinned inputs (ff9) — the class contract requires at
    least one pinned input.
  - A-2: untyped reference, class outside the closed typed target set,
    discovery-expression identifier (ff8) — INV-9-2/INV-9-15.
  - Empty requested scope (ff9) — the class contract requires a
    non-empty mapping (`Requested Scope` value rule); an empty scope
    could never be carried by an admissible record.
  - A-3: trust vocabulary in scope keys (ff9) — the must-not-travel
    vocabulary, verbatim (INV-9-13 posture).
  - A-6: prohibited-machinery vocabulary in scope keys (ff8) — the
    absence-guarantee vocabulary (INV-9-14 posture).
- **Grade 1 — estate-condition classification.** Conditions that are
  well-formed requests *about* estate state that does not admit
  evaluation. These resolve to **RO-5 first-class outcomes** — durable,
  routable, typed-deficiency records:
  - A-1: dangling trigger or pinned input → `DEF-A-1-EXISTENCE`.
  - A-7: pause-gated capability vocabulary in the scope →
    `DEF-A-7-PAUSE` (BX-9-6; thirteen standing pauses UNLIFTED).

The grade boundary is the contract's own admission posture: grade-2
conditions could never pass record validation, so the engine refuses
them before derivation; grade-1 conditions produce records that
themselves document the deficiency for governance consumption.

## 3. Realised admissibility decisions (CR-9 delta register)

- **RI-4/RI-5 fail-closed posture.** RI-4 (lifecycle events) and RI-5
  (stimuli) have no register class in the closed typed target set at
  Revision 14 — they are unrepresentable as typed references. The
  realised posture is therefore **fail closed**: a request whose inputs
  claim RI-4/RI-5 surfaces is inadmissible (A-2 grade-2), and stimuli
  reach the engine only as trigger *origins* (ST-9-4 lineage), never as
  evaluation inputs (LC-1; :9:3-D-1 SA-9-4).
- **Admission-never-resolves posture for A-1.** The family contract
  notes existence enforcement "at admission and use"; the realised
  enforcement point is the **engine gate** (grade-1 derive), because a
  dangling reference is an *estate* condition, not a record-shape one —
  admission itself cannot enumerate the estate. Documented
  interpretation; recorded for Authority disposition (CR-9).
- **Identity-carriage pins for non-understanding input digests.**
  Replay-context input digests for non-Understanding classes are pinned
  as identity-carriage entries (class:identifier form) where the estate
  exposes no canonical content digest; the Understanding input digest
  remains the canonical content digest (INV-9-16).

## 4. Vocabulary posture (A-3/A-6/A-7; CR-9 delta register)

- `trustMarkers` — the INV-9-13 must-not-travel vocabulary, **verbatim**
  from the certified trust estate (`trust verdict`, `trust grant`,
  `authority grant`, `acceptance decision`, `trust interpretation`,
  `trust evaluation`, `trust outcome`, `trust state`, `trust posture`).
- `machineryMarkers` — the INV-9-14 absence-guarantee vocabulary,
  **adapted** to the RE-EVALUATE surface: `engram`, `distributed
  execution`, `federation`, `mesh propagation`, `scheduler`,
  `scheduling engine`, `stimulus engine`, `projection engine`,
  `trust cache`, `trust caching`, `trust storage`, `trust persistence`,
  `layer-a`.
- `pauseMarkers` — derived from the recorded pause vocabulary:
  ADR-RX-01 markers, **P1** (cluster execution / cluster activation /
  unfencing), **P2** (provider-path transport / CLI Mode B), **C7**
  (multi-node networked). Scans are key-based and recursive over maps
  and sequences; values are never scanned (the key-only coverage
  limitation is carried as FCQR-8-07, ownership unchanged).

## 5. Verification anchors (T-DARK-1; AC-9-4-3)

T-DARK-1 exercises ten subtests: A-5, A-2 ×3, empty scope, A-3, A-6
(all grade-2 → typed ff9/ff8, zero persisted), A-1 and A-7 (grade-1 →
RO-5 + exactly one persisted record each), and A-4 (derivation is
read-only — no estate mutation across evaluation). Every invalid
request failed closed; every grade-1 deficiency produced its typed
deficiency code. All subtests PASS.

## 6. Finding

**F-9-4-D3-1.** Input admissibility is fully realised: RI-1..RI-6 are
consumable through the closed typed target set (RI-4/RI-5 fail closed
as unrepresentable), A-1..A-7 are each enforced at their realised
grade, and no invalid input path exists that persists, grants or
silently proceeds (AC-9-4-3, AC-9-4-14, AC-9-4-15).
