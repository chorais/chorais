# ECOS-F:6:0 D-8 — Execution Readiness & Recommendations

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-7 purpose; deliverable D-8). States
execution readiness of the ECOS-F:6 baseline and submits
recommendations to the Authority. No implementation performed; no work
unit self-commissioned; no opening or acceptance action taken.
Submitted for the ECOS-F:6:0 Disposition Review; no self-acceptance
occurs.

---

# 1. Execution Readiness Determination

**READINESS: READY.** The approved charter has been transformed into
an executable tranche baseline:

| Baseline element | State |
|---|---|
| B-8 discovery inventory (D-1) | Complete — 10 items, each with owner/runtime surface/evidence destination/acceptance destination |
| B-9 query inventory (D-2) | Complete — 14 items, same completeness |
| IA-04 conformance matrix (D-3) | Complete — §1–§18 + findings + non-goals allocated; §11/§12 carry explicit architectural no-op dispositions; no clause unallocated |
| Invocation surface boundaries (D-4) | Defined — INV-1/INV-2 owned entry points; consumed behaviours tabled; ECOS-F:7/8/10/12 ownership explicitly preserved |
| Enumeration boundaries (D-5) | Defined — ownership split per the adopted C-3 disposition; OP-1/OP-2/OP-4/OP-5 excluded to ECOS-F:11; DI-4/SD-1 consequences recorded |
| Successor inputs (D-6) | Reconciled — SI-1..SI-6 all dispositioned with destinations |
| CP-3 planning (D-7) | Complete — C-1..C-8 planned with producer/consumer/evidence/verification/acceptance |

# 2. Key Establishment Findings (repository-truth)

1. **No enumeration exists today.** The realised `Store` interface
   exposes Capabilities/Persist/Retrieve/Exists only; realising the
   Scoped Read-Path Enumeration requires an additive, read-only
   extension of `internal/store` and all three providers
   (fs/sqlite/postgres).
2. **DI-4 is live.** That extension triggers OBS-V-01-F: direct
   provider tests become mandatory at the implementation unit. The
   rule is carried as a live obligation (charter DI-4 posture: carried,
   not presumed inapplicable).
3. **SD-1 is mandatory.** Store read semantics change ⇒ SD-1 restart
   chain on all three certified providers with fresh roots and fresh
   processes; R-1 PostgreSQL-availability precondition status shall be
   recorded, never assumed.
4. **`cmd/lattice` is a placeholder** (`func main() {}`) — the
   discovery/query portion of the declared placeholder (SI-1) is
   realisable within the Scoped Runtime Invocation Surface; nothing
   beyond it.
5. **Intrinsic fields derive from the realised register.** IA-04 §8
   exemplars are queryable only where Register Revision 11 actually
   defines them per class (43 classes / 426 fields / 259 invariants);
   nothing is invented (E-1/E-7); `internal/contract/gen` remains the
   sole validation authority.
6. **IA-04 §11/§12 (projections/shadow fields)** are realised as
   architectural no-ops: ECOS-F:6 consumes realised documents through
   bounded enumeration; no projection store, shadow serialisation,
   secondary index or generated column is constructed (OP-4-adjacent →
   ECOS-F:11). Conformance is honoured by absence and evidenced by
   read-only/non-mutation tests.

# 3. Recommendations to the Authority

R-1 (sequencing): commission ECOS-F:6:1 as the discovery/query
implementation establishment-and-execution unit (or split
inventory-to-code as the Authority prefers), with the D-1..D-5
designations as its binding baseline and DI-1..DI-4 restated as
mandatory design inputs.

R-2 (store work): direct the enumeration implementation unit to treat
the `Store` interface extension as additive read-path capability only —
Persist/Retrieve/Exists semantics and the WP-04 envelope unmodified —
with DI-4 direct provider tests and SD-1 restart re-execution executed
in the same unit, not deferred.

R-3 (corpus): discovery/query fixtures (positive, negative, boundary,
dark-path, fail-closed, ambiguity) are mandatory corpus expansion
under the charter; SI-2 kind-complete coverage remains explicitly
optional — recommend keeping it uncommissioned unless certification
quality later demands it.

R-4 (certification posture): hold the CP-3 work unit to the charter
certification expectations — no sampling, fresh execution, discovery-
only authority, CP-1/CP-2 floors — mirroring the ECOS-F:5:5 + V-01
pattern including an independent validation review before closure.

R-5 (boundary watch): the invocation surface must not creep — any
wiring beyond what M-4 requires (B-2 residual, B-10, B-11, B-13,
platform packaging) routes to its recorded owner (ECOS-F:7/8/12/10)
and should be rejected at implementation-unit review.

# 4. Residual Observations (non-blocking)

| ID | Observation | Class |
|---|---|---|
| OBS-6:0-A | Planned runtime-surface designations (package-level names in D-1/D-2) are designations, not mandates; the implementation unit may refine internal package layout within the defined boundaries without further authority, provided owner/boundary/evidence obligations hold | Planning note |
| OBS-6:0-B | Registry discovery mode (IA-04 §16) over realised lattice records is bounded by class-scoped FROM resolution; registry federation and mesh routing remain excluded (IA-09 non-goal; charter E-6) — conformance tests shall evidence the fail-closed mesh posture (`VIS-CLASS-MESH`) | Planning note |
| OBS-6:0-C | `internal/record` is an empty directory in lattice; envelope authority lives in `internal/store/envelope.go` (WP-04). No action required; noted to prevent false assumptions about a record-envelope package | Repository note |

# 5. Completion Statement Position

The commissioned completion statement is demonstrably satisfied by
D-1..D-7 as summarised in §1: discovery and query execution scope
fully inventoried; IA-04 obligations completely mapped; invocation and
enumeration boundaries explicitly defined; successor inputs and
inherited obligations reconciled; CP-3 execution planning completed;
no implementation has occurred (zero lattice writes; establishment
artefacts exclusively in the tranche record directory); authority
boundaries remain intact.

End of D-8.
