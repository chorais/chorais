# ECOS-F:9:4 — D-2: Request Model Realisation

> Deliverable of ECOS-F:9:4 (commission §4 D-2). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §3 (AC-9-4-2; the
> REVAL request realisation).
>
> **Status: REALISATION CANDIDATE** — executable, committed, gated; not
> ratified.

## 0. Position in the estate

D-2 realises the normative REVAL request of :9:2-D-1 §3 (REQ-9-02) as
executable structure: identity, trigger origin, pinned inputs, replay
context and provenance context, with validation rules attached at
admission (INV-9-1..INV-9-3, INV-9-15, INV-9-16).

## 1. The request surface (in-process)

```go
type Reference struct {
    Class      string // a member of the closed typed target set
    Identifier string // a certified record identity in that class
}
type Request struct {
    Trigger Reference        // exactly one
    Inputs  []Reference      // at least one (A-5), ordered
    Scope   map[string]any   // non-empty mapping (class contract)
}
```

Validation (grade-2, `checkGradeTwo`): A-5 (≥1 pinned input), A-2
(closed typed target set {ECOS-UNDERSTANDING, FA-ASSERTION,
FB-GOVERNANCE-RECORDS, FF-EVOLUTION-CANDIDATE}; discovery-expression
identifiers refused — references never embed), non-empty scope, A-3/A-6
vocabulary scans. Inputs are typed references, never raw values
(REQ-9-02; INV-9-3).

## 2. The durable record carriage (wire model)

The admitted record is the generated `gen.Reeval` type (Register
Revision 14, family F-ECOS-REEVAL; 17 contract fields):

| Field | Realisation |
|---|---|
| `Id` | `reeval-` + 28 hex chars of the request fingerprint (deterministic) |
| `Namespace` | `ecos/reeval` (PROPOSED — registration is an Authority act; commission §5) |
| `Name` / `Version` | `re-evaluation-record` / `1.0.0` (INV-9-1 identity tuple exactness) |
| `Trigger Origin` | The rendered trigger reference — wire string `class:identifier` |
| `Pinned Inputs` | `[]gen.RecordReference` — the ordered pinned input set (INV-9-15) |
| `Requested Scope` | The request scope, verbatim (non-empty mapping) |
| `Outcome Class` | Exactly one of RO-1..RO-5 (INV-9-12) |
| `Evaluation Basis` | The derivation basis: trigger, inputs, scope, rule, plus successor/review/deficiency/rationale when set |
| `Governance Routing Record` | The data-only routing payload (D-5) |
| `Replay Context` | The fully pinned replay context (D-6 §2; INV-9-16) |
| `Canonical Evaluation Digest` | sha256 over the digest-input surface (INV-9-9) |
| `Authority` | `Programme Authority (ECOS charter lineage)` |
| `Provenance` | `producing-event` (`reeval-event-` + 28 hex), domain ECOS, authority posture, CR-5 lineage, inputs-bound sorted |
| `Supersedes` / `DerivedFrom` | nil on engine construction — the record is acyclic: it references its inputs and trigger, never any ECOS-REEVAL record |
| `Metadata` | empty |

## 3. Deterministic identity (REQ-9-03; M7-3)

The record identity is a pure function of the request and the certified
estate: the fingerprint is sha256 over a canonical YAML serialisation
of `{trigger, inputs, scope, rule}` — the rule being the derivation
rule (E1-successor / E2-review-due / E3-default) or the deficiency code
for RO-5. The identity and producing event partition the digest
non-overlapping (`reeval-` + hex[:28]; `reeval-event-` + hex[28:56]).
Equivalent requests with identical pinned inputs against the same
certified state produce byte-identical records (T-GOLD-2), and an
identical re-evaluation is refused by the certified ET-1 duplicate
posture rather than silently re-admitted.

## 4. Trigger Origin wire-form decision (CR-9)

**Decision.** Trigger Origin is carried as the rendered wire string
`class:identifier` (e.g. `ECOS-UNDERSTANDING:01ARZ…`), with
`renderTriggerOrigin`/`parseTriggerOrigin` providing the round-trip.
The trigger is one typed reference rendered deterministically; replay
reconstruction parses it back into a typed reference (P-2) and fails
closed typed (FM-1) on any unparseable form. Rendered reference strings
never embed record content (INV-9-15; B-4 lineage).

## 5. Provenance context (REQ-9-02; REQ-9-06; M7-4)

Provenance carries the producing event, the ECOS domain, the authority
posture, the inputs-bound list (sorted, deterministic) and the lineage
element `initial realisation generation; no predecessor ECOS-REEVAL
record`. Provenance is append-only: CR-5 `AppendOnlyLineage` semantics
apply (verified by T-DARK-4 SR-4: append accepted, rewrite refused).
No provenance element carries a trust verdict, grant, acceptance
decision or governance determination (INV-9-13).

## 6. Identity posture

Record identities are deterministic canonical ULID-rooted record ids
minted from the request fingerprint; the identities of referenced
records are certified estate identities consumed by reference. Identity
issuance remains out of scope (IA-01 §15): the engine mints no
identity-system state, and every identity it carries is either derived
(its own) or referenced (the estate's).

## 7. Finding

**F-9-4-D2-1.** The REVAL request is fully realised at executable
grade: the in-process request, the durable wire carriage and the
deterministic identity all satisfy AC-9-4-2, with the trigger-origin
wire-form and the RO-2 outcome-class token recorded as CR-9 delta
register entries for Authority disposition.
