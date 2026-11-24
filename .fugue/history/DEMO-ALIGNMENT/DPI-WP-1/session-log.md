# DPI-WP-1 Session Log

**Programme:** DEMO-ALIGNMENT
**Work Package:** DPI-WP-1 — Demonstration Provenance Integrity (Governance & Provenance Surface)
**Authority Basis:** DPI-WP-1-COMMISSION-01
**Log Class:** Programme-level work-package record (spans tranches)
**Status:** OPEN
**Immutability:** Append-only (T-3). Existing entries are never rewritten.

---

## §1 — Commission Receipt (2026-11-24)

DPI-WP-1-COMMISSION-01 received and recorded verbatim below. No paraphrase,
no summarisation: this record is the receipt of the commissioning act.

```markdown
# COMMISSIONING ACT
## DPI-WP-1-COMMISSION-01
### Demonstration Provenance Integrity

**Programme:** DEMO-ALIGNMENT

**Work Package:** DPI-WP-1  
**Title:** Governance & Provenance Surface

**Authority Basis:**
- AD-P7-WP7-REVIEW-01 (R-8)
- AD-DEMO-AL1-CLOSURE-01 §6
- AD-DEMO-AL2-CLOSURE-01 §6
- DEMO-ALIGNMENT Strategic Direction
- DA-P1 Truthfulness

**Classification:**
Capability Recovery
Truthfulness Enhancement
Institutional Surface

**Status:** COMMISSIONED

---

# 1. Purpose

DPI-WP-1 exists to make the programme's evidence chain visible.

The platform already possesses:

- governance records;
- authority records;
- session histories;
- closure determinations;
- runtime trace artefacts;
- execution evidence.

What is presently missing is a truthful, governed, read-only surface through
which those records can be inspected.

The objective is therefore not to create evidence.

The objective is to expose evidence that already exists.

---

# 2. Strategic Objective

Every demonstrated claim should be traceable to at least one of:

Runtime State
Recorded Evidence
Authority Determination

The Demonstration Provenance Integrity work package creates the first
institutional surface supporting that objective.

---

# 3. Scope

## DPI-A
Governance Record Surface

Read-only visibility into:

.fugue/
authority determinations
charters
closures
session histories
programme records

Subject to allow-listed traversal and governance controls.

---

## DPI-B
Provenance Surface

Read-only visibility into:

outputs/traces/
trace records
execution artefacts
provenance chains
evidence references

No fabrication or synthesis permitted.

---

## DPI-C
Evidence Linking

Establish navigable linkage between:

Claim
    ↓
Evidence
    ↓
Runtime Artefact
    ↓
Authority Record

where such linkage already exists.

Missing linkage shall be shown as Unknown rather than inferred.

---

## DPI-D
Narrative Integrity Alignment

Resolve the carried-forward AL:2 issue regarding narrative wording.

Specifically review:

/personas

and related narrative surfaces for claims exceeding demonstrable evidence.

Wording shall be aligned to actual capability.

Capability shall not be inflated to match wording.

---

# 4. Explicit Non-Scope

This work package shall NOT:

- introduce synthetic governance records;
- fabricate provenance chains;
- infer missing authority decisions;
- expose unrestricted filesystem access;
- modify historical records;
- create certification capability;
- implement AL:4 recovery work.

Those concerns remain assigned elsewhere.

---

# 5. Work Streams

## DPI-W1
Governance Inventory

Catalogue candidate authoritative sources.

Output:

DPI-GOVERNANCE-INVENTORY.md

---

## DPI-W2
Trace Inventory

Catalogue candidate provenance sources.

Output:

DPI-PROVENANCE-INVENTORY.md

---

## DPI-W3
Surface Design

Define:

- routes;
- controls;
- read-only guarantees;
- Unknown-state handling;
- authority boundaries.

Output:

DPI-SURFACE-DESIGN.md

---

## DPI-W4
Evidence Mapping

Map representative claim chains.

Output:

DPI-EVIDENCE-MAP.md

---

## DPI-W5
Implementation & Verification

Construct the authorised surfaces.

Generate verification evidence.

Output:

DPI-IMPLEMENTATION-EVIDENCE.md

---

# 6. Truthfulness Rules

The following rules are binding.

## T-1

Unknown evidence shall be displayed as:

Unknown

never inferred.

---

## T-2

Absent provenance shall be displayed as:

Unavailable

never fabricated.

---

## T-3

Historical records are immutable.

Interpretation may be added.

Original evidence may not be rewritten.

---

## T-4

Every displayed provenance assertion must originate from an existing
recorded artefact.

---

## T-5

Read-only surfaces must remain read-only.

No authority action may be issued through the provenance surface.

---

# 7. Acceptance Criteria

## DPI-AC-1
Governance Surface Exists

The implemented surface can successfully locate and display approved
governance records.

---

## DPI-AC-2
Trace Surface Exists

The implemented surface can successfully locate and display approved
trace artefacts.

---

## DPI-AC-3
Evidence Chains Are Demonstrable

At least five representative chains can be navigated from:

Claim
→ Evidence
→ Artefact
→ Authority

with supporting evidence.

---

## DPI-AC-4
Unknown Is Truthful

Missing records display as Unknown or Unavailable and never as implied
success.

---

## DPI-AC-5
Read-Only Guarantees Verified

No mutation pathway exists through any exposed DPI route.

---

## DPI-AC-6
Historical Integrity Preserved

No historical record is altered as part of implementation.

---

## DPI-AC-7
Narrative Wording Reconciled

Carried-forward AL:2 narrative issues are resolved without overstating
capability.

---

## DPI-AC-8
Authority Boundaries Preserved

The surface provides visibility only and cannot be confused for an
authority engine.

---

## DPI-AC-9
Demonstration Provenance Integrity Established

A reviewer can independently trace a demonstrated claim to supporting
evidence through the implemented surface.

---

# 8. Acceptance Evidence

The completion package shall contain:

DPI-WP-1-EVIDENCE.md
DPI-WP-1-ACCEPTANCE.md
DPI-WP-1-CLOSURE-BRIEF.md

with explicit evaluation of DPI-AC-1 through DPI-AC-9.

---

# 9. FM-M7 Authority Model

The following execution model is authorised.

Inventory
    ↓
Design
    ↓
Implementation
    ↓
Verification
    ↓
Acceptance

Intermediate methodology reviews are not required.

Authority returns only if:

- new capability scope is introduced;
- truthfulness cannot be maintained;
- governance boundaries are exceeded;
- write capabilities become necessary.

---

# 10. Strategic Outcome

Successful completion establishes the programme's first
institutional trust surface and provides the foundation for:

DEMO-AL:4 Capability Alignment

DEMO-AL:3 Runtime Alignment

DEMO-AL:5 Demonstration Validation

while reducing the distance between:

Demonstration
and
Evidence

to a directly inspectable path.

---

**ACCEPTANCE AUTHORITY:** Delegated under FM-M7

**COMPLETION CONDITION:**
DPI-AC-1 through DPI-AC-9 PASS

**NEXT AUTHORITY EVENT:**
DPI-WP-1 Completion Bundle
(or exception-triggered review)

---

**DETERMINATION:** COMMISSIONED

**STATUS:** OPEN

---
END OF ACT
```

### Executor Receipt Notes (additive interpretation, T-3 compliant)

- Commission accepted. Execution proceeds under FM-M7: Inventory → Design →
  Implementation → Verification → Acceptance, without intermediate authority
  reviews. Exception triggers only per §9.
- Evidence outputs will be recorded under
  `tests/results/DEMO-ALIGNMENT/DPI-WP-1/`.
- Layout observation recorded for W1/W2 accuracy: repository root contains
  `sutarti/` (operator origin package), `tests/` (test estate),
  `presence/` (frontend), `.fugue/` and `outputs/` (evidence estates). The
  import namespace `chorais.*` is distinct from the on-disk package location.

---

## §2 — W1 Governance Inventory Complete (2026-11-24)

`DPI-GOVERNANCE-INVENTORY.md` produced at
`tests/results/DEMO-ALIGNMENT/DPI-WP-1/`. Corpus surveyed: 28 authority
determinations, 190 session logs, 24 programme record-set directories
under `history/`; programmes index; state roots; named root reports.
Allow-list proposal recorded; `work/` and `future/` excluded (DEMO-AL:4
intake may revisit). No records modified (T-3).

---

## §3 — W2 Provenance Inventory Complete (2026-11-24)

`DPI-PROVENANCE-INVENTORY.md` produced. `outputs/traces/` verified: 129
JSON artefacts, 0 parse failures, uniform `cognition_run_trace` v1 schema
(10 top-level keys), actor types persona/cluster. Integrity-chain fields
observed verbatim (`verified: null` treated as Unknown; empty hash
strings rendered Unavailable). No synthesis (T-2).

---

## §4 — W3 Surface Design Complete (2026-11-24)

`DPI-SURFACE-DESIGN.md` produced: six GET-only READ routes across DPI-A
(governance index/records/detail), DPI-B (trace index/detail), DPI-C
(evidence-map); allow-listed traversal controls; Unknown/Unavailable
semantics table; read-only guarantees; AC coverage map.

---

## §5 — W5 Implementation Complete (2026-11-24)

- `sutarti/web/governance.py` — new read-only visibility module.
- `sutarti/web/api.py` — six routes mounted; structured 404s.
- `sutarti/web/authorisation.py` — six ROUTE_PERMISSIONS READ entries
  (published at GET /api/security/policy).
- DPI-D: `/personas` tagline aligned to evidence; presence build
  regenerated into `chorais/web/static/` (disclosed build refresh).
- `tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py` — 30 tests,
  DPI-AC names asserted by name.

Defect found and fixed during verification: `_describe` compared record
class against root labels when computing immutability; corrected to use
the record id's root label.

---

## §6 — W5 Verification Complete (2026-11-24)

- DPI suite: 30/30 passed (`DPI-test-output.txt`).
- Inherited invariants (authorisation + P6 truthfulness): 35 passed
  (`DPI-inherited-invariants-output.txt`; recorded via pytest direct
  invocation because the runner's 30s per-file timeout is shorter than
  the inherited suite's ~42s runtime).
- No pre-existing `.fugue/history/**` file modified or deleted (AC-6;
  git status survey recorded in the completion package).
- No exception triggers fired. Under FM-M7 delegated completion authority,
  DPI-AC-1..9 recorded PASS in `DPI-WP-1-ACCEPTANCE.md`.

---

## §7 — AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 Receipt (2026-11-24)

Authority determination AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 was issued by
Programme Authority and entered verbatim into the programme record as
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01.md`.

Disposition recorded:

- DPI-WP-1 CLOSED; all nine acceptance criteria ratified PASS; no variance.
- DEMO-AL:4 (Capability Alignment) OPENED.
- AL4-WP-1 (Telemetry & Monitoring Recovery) COMMISSIONED as the first
  work stream; acceptance criteria AL4-T1..T6 binding.
- Mesh, Chaos, Stress and Performance recovery remain non-scope until
  telemetry completes.

Execution of AL4-WP-1 proceeds under the DEMO-AL:4 session log
(`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-4/session-log.md`).

---
