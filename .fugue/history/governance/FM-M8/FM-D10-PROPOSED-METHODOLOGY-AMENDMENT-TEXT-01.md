# FM-D10 — Proposed Methodology Amendment Text

Status: **DRAFT — NOT RATIFIED.** Prepared per commission §10/§13 as a proposal only; no methodology modification is effected by this document or by this assessment. Ratification, amendment or rejection is an Authority act. Style follows the FM-M7 directive convention (recorded verbatim on ratification; placed at `.fugue/history/governance/`).

---

```text
FM-M8
Fugue Methodology Directive
Work-State and Tranche Lifecycle Model

Status:      PROPOSED — awaits Authority ratification
Series:      Fugue Model methodology amendments (FM-M series)
Precedent:   D-ACT-1 bounded pattern; WS-5 recording determination;
             PWA-6/CR-05 disposition mechanism
Design inputs: WR-D1..D12; DACT1-D1..D12; D-ACT-1..4 instruments;
             FM-M6-CANDIDATE future concern (consumed by reference)
```

### 1. Purpose

Fugue recognises five record classes and a permissive Project Working Artefact
surface, but has no general lifecycle for dispositioning project working
artefacts or associating their continuing work with programme, tranche and
workstream governance. This directive supplies that lifecycle without
creating a new record class, archive location, or authority shortcut.

### 2. Ownership Rules (O)

O-1 Ownership of a project working artefact is established, in precedence
    order, by: (1) a live Authority commission naming the population;
    (2) the owning programme's authoritative state-domain records;
    (3) the programme registry (derived, non-authoritative); (4) the
    future-concern register. Naming or directory proximity is never
    ownership evidence.

O-2 An artefact with unresolved ownership is retained without mutation and
    classified as ownership-unresolved; it is an Authority decision input,
    never self-dispositioned.

O-3 An open tranche owns only what its commissions create or expressly
    name. Open status is not ownership of related artefacts.

### 3. Alignment Rules (A)

A-1 Project work enters a tranche only through formal commissioning under
    the serial-commissioning discipline in force (e.g. R-17-4).
A-2 A closed tranche is never reopened to preserve evidence; preservation
    into its record node is a byte-faithful, additive Authority act.
A-3 A programme without an open tranche receives artefact questions as
    decision inputs; a new tranche opens only via the tranche-open
    lifecycle under its own commission.
A-4 The existence of a work directory, candidate material or evidence
    never creates a tranche, activates an uncommissioned tranche, or
    constitutes implementation authority.

### 4. Routing Rules (W)

W-1 Every classified project working artefact routes to exactly one of:
    (A) continue under existing commission authority; (B) commission or
    work-unit proposal (no implementation before the instrument);
    (C) historical promotion/preservation under §6; (D) future-concern
    routing; (E) cross-programme return under §7; (F) ownership-unresolved
    hold under O-2.
W-2 Classification is never commissioning and never implementation authority.

### 5. Recording Rules (S, E)

S-1 Implementation narrative belongs to the owning tranche session log:
    work-unit creation, implementation transitions, authority changes,
    material governance observations, reconciliation outcomes, evidence
    references, acceptance and closure milestones.
S-2 A mid-tranche session log is established by Authority determination or
    ratified rule, with disclosure (no opening log; where pre-establishment
    narrative lives), an identity/record anchor, a pre-establishment status
    table by reference, and no retrospective duplication or backfill.
S-3 The session log records narrative only; it never duplicates the
    evidence corpus. External evidence is cited by exact path + stable
    locator (+ work unit, Authority instrument, validation status, digest
    where preservation requires).
S-4 Session logs live inside their owning tranche directory and cite other
    tranches' logs by path + locator; content is never duplicated across
    tranche boundaries.
S-5 The active-tranche Working-State record remains the authoritative
    current-position marker; the session log is the narrative record.
E-1 Evidence placement uses existing governed locations: test results at
    the configured results path; approved design artefacts in the
    approval-gated design directory; working-state governance documents in
    the programme state domain; Authority instruments in programme history.
E-2 A substantial project-scoped in-flight artefact with no compliant home
    requires a narrow Authority working-surface request; no default work
    directory is created.

### 6. Preservation and Retirement Rules (H, R)

H-1 Historical promotion follows the ten-stage Work-State Preservation
    Pattern: inventory → classify (assessment labels only) → verify
    ownership → authorise destination (existing permitted locations only;
    no new archive class) → preserve byte-faithfully → verify destination
    digests → map references additively → assess dependencies → determine
    retirement eligibility → retire only under authority.
H-2 Individual evidence artefacts are preserved in full; no summary or
    consolidated digest replaces them.
H-3 Historical documents are never rewritten to repair paths; reference
    corrections use additive mapping records (source path, destination,
    digests, citations, authority reference).
H-4 Pre-existing historical records are verified unmodified by any
    preservation act.
H-5 Reproducibility material is retained until its continuing necessity is
    separately determined.
R-1 Working-copy retirement requires: verified preservation; explicit
    population listing; reference mapping complete; no active consumer;
    no specialised-lifecycle prohibition; no unique-evidence loss; a
    recorded retirement manifest; recoverable snapshot before removal.
R-2 No partial deletion for inventory tidiness; no wildcard cleanup.
R-3 Any stage failure stops the affected population and returns it for
    Authority disposition; rollback never rewrites accepted history.

### 7. Cross-Programme Rules (X)

X-1 Cross-programme transfer requires verified ownership, owner-governance
    approval, an authorised destination, verified digests, a complete
    reference-migration plan, and individual attributability.
X-2 No transfer disrupts an active tranche, reopens a closed programme, or
    bypasses a specialised lifecycle.
X-3 Active material of another programme is retained in place.

### 8. Specialised-Record Precedence (P)

P-1 ADR candidates, accepted ADRs, future concerns/FCQR records and XM8
    preservation evidence follow their established lifecycles; nothing in
    this directive relocates, retires, closes or reassigns them through
    ordinary work-state disposition.
P-2 Where this directive and a specialised lifecycle could both apply, the
    specialised lifecycle governs.

### 9. Closure (C)

C-1 Recorded outputs of an open tranche are mutable while it is open and
    protected at closure, per the standing history exception.
C-2 Tranche closure consumes the session log, DECOR and recorded evidence
    as closure evidence; post-closure amendments require explicit
    Authority approval (Ratified Records semantics).

### 10. Relationship to Prior Instruments

This directive generalises the D-ACT-1 bounded precedent without converting
it into standing permission; it adopts the WS-5 recording determination's
C-1..C-3 semantics as general rules; it consumes FM-M6-CANDIDATE as a
design input and does not close it (disposition is a separate Authority
act). PWA-6/CR-05 remains the disposition mechanism where this directive
does not apply.
```

---

## Ratification Notes for the Authority

1. Rule numbering is provisional; the Authority may renumber on issue.
2. FM-D9 §1 lists the bounded skill amendments that would operationalise S-1..S-5, E-1..E-2, H-1..H-5 and R-1..R-3; alternatively a dedicated skill may carry the P-1..P-10 pattern.
3. Upon ratification the directive text should be recorded verbatim at `.fugue/history/governance/FM-M8/` (or the Authority-designated location) per the FM-M7 convention, and any application to specific programmes proceeds by the FM-M5/M7 application-record precedent.
