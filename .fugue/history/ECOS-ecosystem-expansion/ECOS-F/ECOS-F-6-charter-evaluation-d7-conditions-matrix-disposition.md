# ECOS-F:6:C-01 Charter Evaluation — D-7
# Conditions Matrix Disposition

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:6:C-01
Charter Evaluation commission. The conditions-tracking matrix below
restates the authoritative matrix from the commission and records the
evidence-backed status each condition now holds. Statuses of
DISPOSITION PROPOSED are executor recommendations awaiting Authority
disposal; nothing here self-accepts or self-approves.

---

## Conditions Tracking Matrix (updated)

| ID | Condition | Required Outcome (commission) | Status at Commission | Status After Evaluation | Evidence |
|---|---|---|---|---|---|
| C-1 | Bind M-4 and define CP-3 | M-4 explicitly defined; CP-3 defined with certification scope, authority and completion criteria | OPEN | **CLOSED-BY-REDRAFT** | D-2 (M-4 definition, M4-1..M4-5, measurability/achievability/closure-suitability); D-3 (CP3-C1..C-8 boundary, expectations E-1..E-6, authority boundaries incl. AD-ECOS-D-5-CS-01); redraft sections "Milestone M-4" and "Acceptance Boundary — CP-3" |
| C-2 | Invocation-surface authorisation | Invocation surfaces explicitly in-scope, explicitly excluded, or explicitly routed elsewhere | OPEN | **DISPOSITION PROPOSED — authority confirmation at Charter Approval Determination** | D-4 (Option C: scoped minimal invocation surface in scope; B-2/B-11 → ECOS-F:7 G-6; B-10 → ECOS-F:8 G-4; platform shape → ECOS-F:10/PSU-001); redraft "Scoped Runtime Invocation Surface" + exclusion register |
| C-3 | B-9 / OP-3 boundary | Authority disposition defining ownership, dependency treatment and tranche boundary | OPEN | **DISPOSITION PROPOSED — authority confirmation at Charter Approval Determination** | D-5 (Option C: scoped read-path enumeration in scope; OP-1/OP-2/OP-4/OP-5 excluded to ECOS-F:11 O-1; SD-1 consequence owned); redraft "Scoped Read-Path Enumeration" + exclusion register |
| C-4A | RK-4 acceptance-boundary narrowing | Scope containment strategy documented | OPEN | **INCORPORATED** | Redraft implements the ECOS-F:5 chartered-behaviour-inventory pattern: explicit B-8/B-9 surface definitions, numbered exclusion register E-1..E-12, EBR/FBR executable-behaviour posture; D-6 narrows P-9/O-11 and excludes distributed discovery and Synaptic traversal |
| C-4B | G-3 / G-4 treatment | Governance disposition plan documented | OPEN | **INCORPORATED** | Redraft Governance Notes: G-3 (record-status grant, gates ECOS-F:7/B-11) and G-4 (ADR-C01/C02, gates ECOS-F:8/B-10) remain owning-authority acts, undischargeable by ECOS-F:6; RK-2 notes ECOS-F:6 execution as the latest recorded discharge window — recorded as an Authority-facing planning note, no action presumed |
| C-4C | SD-1 / R-1 inheritance | Explicit successor carriage confirmed | OPEN | **INCORPORATED** | Redraft Governance Notes + CP3-C6: SD-1 restart chain BINDING on every store-semantics change (the scoped enumeration may constitute one); R-1 PostgreSQL-availability precondition carried as standing verification precondition (SI-3) |
| C-4D | DI-1..DI-4 inheritance | Explicit successor carriage confirmed | OPEN | **INCORPORATED** | Redraft "Design Inputs": DI-1..DI-4 / OBS-V-01-A/B/C/F mandatory at every commission; DI-4 trigger rule BINDING (direct tests mandatory if `internal/contract/gen` or `internal/store` are modified) — now a live possibility given the scoped read-path enumeration |
| C-4E | Trust / Visibility doctrine retention | Consumption posture documented | OPEN | **INCORPORATED** | Redraft Governance Notes + CP3-C7 + M4-3: Trust Never Cached and Visibility Evaluated At Access are mandatory doctrines on the consuming surface; visibility-gated discovery evidenced at CP-3 |

## Matrix Integrity Notes

- The commission requires: "No condition may be recorded closed
  without supporting evidence." Every non-OPEN status above cites its
  evidence deliverable and the redraft section implementing it.
- C-1 is recorded CLOSED-BY-REDRAFT because both halves (M-4, CP-3)
  are fully defined with implementable content in the redraft — the
  same closure form the ECOS-F:5 charter evaluation used for its
  readiness conditions.
- C-2 and C-3 are recorded DISPOSITION PROPOSED, not CLOSED: each is
  an authority decision shaped by the commission ("an explicit
  authority disposition is required"; "an explicit authority
  recommendation is required"). The executor produces the
  recommendation; the Authority disposes it. The ECOS-F:5 precedent
  (approval determination disposing charter-evaluation
  recommendations as amendments) is the recorded disposal venue.
- C-4A..C-4E are advisory; INCORPORATED records that each has
  documented carriage in the redraft, satisfying the advisory
  required outcomes.
- Recorded-not-relitigated: the P-DES-01 wording observation
  (activated DECOR baseline referencing Register Revision 6) is
  recorded at R-01 D-4; this evaluation adds nothing to it.

## D-7 Output

```text
C-1    CLOSED-BY-REDRAFT (evidence: D-2, D-3, redraft)
C-2    DISPOSITION PROPOSED (evidence: D-4, redraft)
C-3    DISPOSITION PROPOSED (evidence: D-5, redraft)
C-4A..E INCORPORATED (evidence: redraft sections; D-6)
No condition closed without supporting evidence.
No condition silently dropped.
```

## End Of D-7
