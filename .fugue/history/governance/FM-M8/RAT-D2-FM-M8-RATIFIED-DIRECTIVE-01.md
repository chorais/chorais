# RAT-D2 — FM-M8 Ratified Directive Text

**Status:** RATIFIED — per AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01 (R-1 RATIFY WITH AMENDMENT; recorded verbatim at `AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01.md`).
**Recording basis:** disposition §13 ("Incorporate the amended O-1 wording. Preserve all other accepted FM-D10 rules. Record FM-M8 as RATIFIED. Preserve the draft and ratification history.").
**Amendment traceability:** the sole change from the DRAFT text (`FM-D10-PROPOSED-METHODOLOGY-AMENDMENT-TEXT-01.md`, preserved unmodified) is the replacement of O-1's ownership-precedence wording with the Authority's amended "Authoritative Ownership Determination" wording (disposition §3). Every other rule is reproduced as drafted. Line-level deviations: none beyond O-1 and this header.

---

```text
FM-M8
Fugue Methodology Directive
Work-State and Tranche Lifecycle Model

Status:      RATIFIED — per AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-
             IMPLEMENTATION-DIRECTION-01 (2026-12-15); forward-only
             adoption; operationalisation via separate implementation
             commission AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01
Series:      Fugue Model methodology amendments (FM-M series)
Precedent:   D-ACT-1 bounded pattern; WS-5 recording determination;
             PWA-6/CR-05 disposition mechanism
Design inputs: WR-D1..D12; DACT1-D1..D12; D-ACT-1..4 instruments;
             FM-M6-CANDIDATE future concern (consumed by reference;
             disposition at RAT-D3)
Amendment:   O-1 ownership wording amended by ratification disposition §3
```

### 1. Purpose

Fugue recognises five record classes and a permissive Project Working Artefact
surface, but has no general lifecycle for dispositioning project working
artefacts or associating their continuing work with programme, tranche and
workstream governance. This directive supplies that lifecycle without
creating a new record class, archive location, or authority shortcut.

Ratification boundary: FM-M8 creates no new Fugue record class, no new
archive location, does not replace the existing tranche lifecycle, creates
no automatic implementation authority, authorises no unrestricted archival
or deletion, does not supersede ADR/FCQR/XM8 governance, and does not
retrospectively modify accepted historical records.

### 2. Ownership Rules (O)

O-1 Authoritative Ownership Determination (AMENDED WORDING, ratification
    disposition §3): Ownership of a project working artefact SHALL be
    established through: (1) an applicable Authority instrument explicitly
    identifying the artefact population or its owning commission; (2) the
    owning programme's authoritative state-domain records. Where those
    sources do not establish ownership, the following MAY inform an
    ownership recommendation: the programme registry; the future-concern
    register; existing historical provenance; related programme or tranche
    records. However, derived registry information, future-concern routing
    and directory proximity SHALL NOT independently establish ownership or
    authorise transfer. Where authoritative ownership remains unresolved,
    O-2 SHALL APPLY: RETAIN WITHOUT MUTATION AND RETURN FOR AUTHORITY
    DETERMINATION.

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
    Pattern (ratified at disposition §9): inventory → classify (assessment
    labels only) → verify ownership → authorise destination (existing
    permitted locations only; no new archive class) → preserve
    byte-faithfully → verify destination digests → map references additively
    → assess dependencies → determine retirement eligibility → retire only
    under authority.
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
design input for its work-state and tranche-lifecycle scope (disposition at
RAT-D3; residual themes scope preserved in the concern) and does not close
the concern. PWA-6/CR-05 remains the disposition mechanism where this
directive does not apply (ratification R-8). FM-M8 does not override
R-17-4 or any existing multi-programme commissioning restriction
(disposition §11). Adoption is forward-only (ratification R-6); the
directive is operationalised through bounded amendment of existing Fugue
governance skills (Option A, ratification R-4), per the separately issued
implementation commission.
```

---

## Ratification Notes (recorded)

1. **O-1 amendment (sole substantive change).** The draft's ownership-precedence list (commission → state domain → registry → future register as establishing sources) is replaced by the disposition §3 wording: authoritative sources are Authority instruments and state-domain records; registry, future-concern register, historical provenance and related records are *recommendation-informing only* and never independently establish ownership or authorise transfer. O-2 wording remains as drafted and is incorporated by reference into amended O-1.
2. **Ten-stage pattern ratified** at disposition §9 with the seven binding protections; H-1 cites the ratified pattern.
3. **Operationalisation deferred.** This directive is ratified as governance text; skill operationalisation (FM8-I01..I16) occurs only under `AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01` (dual-repository scope per Addendum FM-M8-SKILL-DISTRIBUTION-01). Until that commission executes, PWA-6/CR-05 and existing skill text remain the operative procedures (ratification R-8, §14 boundary).
