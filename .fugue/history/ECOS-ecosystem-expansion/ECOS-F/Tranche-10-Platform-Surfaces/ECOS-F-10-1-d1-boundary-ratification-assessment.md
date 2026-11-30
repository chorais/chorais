# ECOS-F:10:1 — D-1: Boundary Ratification Assessment

> Deliverable of ECOS-F:10:1 — Boundary Ratification
> (commission AUTHORITY-ECOS-F-10-1-COMMISSION-01 §4 D-1; ratification
> scope only — no implementation, no surface realisation, no executable
> surface).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligations served: BQ-1..BQ-5 (AC-10-1-1, AC-10-1-2).
> Sole source of truth: the accepted :10:0 estate (AUTHORITY-ECOS-F-10-0-
> REVIEW-01 adoptions AD-2..AD-10) + AUTHORITY-ECOS-F-12-MANDATE-REVISION-01.

## 1. Method

Every artefact adopted by AUTHORITY-ECOS-F-10-0-REVIEW-01 (AD-2..AD-10)
was re-assessed item-by-item against three ratification tests:

1. **Constitutional-conflict test** — does the item conflict with any
   ratified doctrine (SI-1, BX-9-1..9, SR-1..7, REQ-9-05/08, RI-5,
   CP4-C1..C8, BC-1..BC-8, the F:12 mandate revision, standing pauses)?
2. **Internal-consistency test** — does the item conflict with any other
   adopted :10:0 artefact?
3. **Superiority test** — if an amendment is contemplated, is it
   demonstrably superior to ratification (Problem / Impact / Reason, per
   the commission's ratification expectations)?

The commission's default posture — **Ratify rather than Replace** — is
honoured throughout: the assessment found **no constitutional conflict
and no internal inconsistency**, therefore **no amendment and no
rejection** is proposed for any adopted item. Two *annotations* (F10-R-5
repository posture; F10-R-8 marker elevation) are recorded — these
clarify grounding and feed the D-2 reservation dispositions without
altering any normative content.

## 2. Platform Surface taxonomy — PS-1..PS-8 (BQ-1)

| ID | Surface | Verdict | Justification |
|---|---|---|---|
| PS-1 | Deployment | **RATIFY** | Within mandate (opening act TO-1); single-node per SI-1; consume-class grounding verified against the estate (D-3 §3). No conflict. |
| PS-2 | Configuration | **RATIFY** | Operational-parameter plane only; PB-8 (not governance state) and PB-10 (deny-by-default) bound it against F10-R-6. No conflict. |
| PS-3 | Authentication | **RATIFY** | Operator-legitimacy only; PB-3 and the D-4 §2.1 facet split keep identity architecture in F:12 (F12-A). No conflict. |
| PS-4 | Secrets | **RATIFY** | "Secrets protect operation; secrets do not create trust" is carried verbatim as PB-2; absence-of-persistence is an evidence obligation (OC-4), not a documentation note. No conflict. |
| PS-5 | Packaging | **RATIFY** | Generalises the demonstrated REGENERATION GATE discipline (byte-reproducibility precedent from F:8/F:9 estates) to distribution; PB-12 anchors register integrity. No conflict. |
| **PS-6** | **Distribution** | **RATIFY** | See mandatory-topic review §2.1. Packaging and transport integrity are distinct failure domains; the commission's RP-1 position (no rejection basis) is confirmed. |
| PS-7 | Operations | **RATIFY** | Day-to-day control plane; PB-4/OB-1 prevent governance drift; `cmd/restartcheck` posture grounds restart purity (OC-5). No conflict. |
| **PS-8** | **Observability** | **RATIFY** | See mandatory-topic review §2.2. Without an explicit surface, observability leaks ad hoc into every other surface; the surface concentrates the F10-R-8 defence. RP-2 confirmed. |

### 2.1 Mandatory-topic review — PS-6 Distribution

**Problem considered:** distribution was not enumerated in the opening
act; adopting it expands the surface estate beyond the commission list.
**Assessment:** the :10:0 production-condition analysis (D-1 §4) shows
transport integrity is exercised by all three validated estates and is a
failure domain distinct from artefact construction — conflating them
would place receive-side verification inside the builder, weakening both.
**Doctrine check:** PS-6 is consume-class over artefacts; it carries no
identity/federation semantics (explicitly excluded — F12-B territory) and
no execution topology (SI-1). The L2-R linkage is the opposite of
expansion: PS-6 is designed *not* to foreclose estate-scoped naming
(handoff note HN-2). **Verdict: RATIFY — as part of the permanent F:10
boundary estate** (mandatory-review topic answered in the affirmative).

### 2.2 Mandatory-topic review — PS-8 Observability

**Problem considered:** observability could drift into assessment
(F10-R-8, RV-4). **Assessment:** the surface definition already owns
"the boundary between operational records and certified evidence
records" (D-1 §3 PS-8) and its must-not clause prohibits evaluation,
scoring and re-evaluation triggering. The drift risk is real but is
answered structurally: PB-11 evidence-class separation + the X-6 dark
test + the non-assessment marker (elevated to a normative format-contract
requirement by RV-4 disposition, D-2 §5). Removing PS-8 would not remove
the risk — it would only de-concentrate it. **Verdict: RATIFY — as part
of the permanent F:10 boundary estate**, with the RV-4 strengthening
condition attached (D-2 §5).

## 3. Included/excluded responsibilities — I-1..I-7, E-1..E-12

| Family | Verdict | Justification |
|---|---|---|
| I-1..I-7 (included) | **RATIFY** | Each row maps 1:1 to the opening act's TO-1..TO-7 and to ratified surfaces; I-7 (certified-boundary preservation) is the tranche-level preservation obligation and is consistent with E-1..E-12. |
| E-1..E-3 (settled estates, M-6/M-7, CP-4) | **RATIFY** | Directly mirror opening-act non-objectives; binding. |
| E-4..E-9 (distributed execution; F:12 candidates E-6 Identity, E-7 Snapshot Runtime, E-8 Sub-Lattice family, E-9 scale extensions) | **RATIFY** | Consistent with AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 (F12-A/B/C routings) and SI-1; L2-R-1..L2-R-4 confirm deferral-with-review rather than abandonment (L2-R-2). |
| E-10..E-12 (no new reasoning capability; no trust evaluation; no certification-floor/family change) | **RATIFY** | Carry CP-4 doctrine (no new family; CP-5 DOES NOT EXIST) and trust use-time doctrine unchanged. |

## 4. Boundary constraints — PB-1..PB-12 (BQ-2)

All twelve constraints **RATIFY** as **binding tranche constraints**.
Each preserves a ratified doctrine without modifying it:

| ID | Constraint | Verdict | Doctrine carried (unchanged) |
|---|---|---|---|
| PB-1 | Consumption, never redefinition | **RATIFY** | TO-7; F10-R-1 response |
| **PB-2** | Secrets never create trust | **RATIFY — cornerstone** | Trust use-time only (ECOS-CON-TRUST-01 lineage); F10-R-2 |
| **PB-3** | Authentication ≠ Identity | **RATIFY — cornerstone** | F:12 mandate revision F12-A; F10-R-3 |
| **PB-4** | Administrative access never invalidates governance | **RATIFY — cornerstone** | Governance-determines chain (F:9 SR lineage); F10-R-4 |
| **PB-5** | No certified-surface bypass | **RATIFY — cornerstone** | M8-9 anchor; OB-5 |
| PB-6 | Replay and lineage preservation | **RATIFY** | REQ-9-08; RP-1..RP-6; AppendOnlyLineage |
| PB-7 | Single-node posture | **RATIFY** | SI-1 |
| PB-8 | Configuration is not governance state | **RATIFY** | F10-R-6 response |
| PB-9 | Zero grant propagation | **RATIFY** | REQ-9-05 carried onto the platform plane |
| PB-10 | Fail-closed operations | **RATIFY** | Estate-wide fail-closed posture (RI-5, nil-resolver lineage) |
| PB-11 | Evidence-class separation | **RATIFY** | EV-9-B/X/C separation; F10-R-8 response |
| PB-12 | Register and regeneration integrity | **RATIFY** | Register Revision 14 lineage; REGENERATION GATE |

### 4.1 Mandatory-topic review — PB-2, PB-3, PB-4, PB-5 (cornerstones)

The commission's RP-3 position (candidate cornerstone constraints) is
**confirmed**: these four constraints each guard a distinct, historically
validated doctrine flank (secrets/trust, authentication/identity,
operator/governance, bypass/integrity) that no other constraint
duplicates. They are designated **cornerstone F:10 boundary constraints**
— the constraints against which specification review weighs any proposed
surface behaviour first. Cornerstone designation strengthens review
priority; it adds no new normative content beyond ratification.

## 5. Interaction model — C/S/X and X-1..X-9 (BQ-3)

- **C/S/X three-class model — RATIFY as normative.** Every future
  surface element must be classified into exactly one class at
  specification time; unclassified interactions are specification
  findings, never implementations.
- **X-1..X-9 — RATIFY as normative verification requirements.** The
  catalogue becomes the mandatory negative-verification (dark-test)
  inventory for F:10 realisation-stage work (D-8 §4 T-DARK-first
  discipline), each mapped to its binding constraint:
  X-1→PB-9/OB-2, X-2→PB-8/PB-10, X-3→PB-2, X-4→PB-4/OB-1, X-5→PB-12
  (gate-based), X-6→PB-11, X-7→PB-2/PB-3, X-8→PB-6/OC-5, X-9→PB-5/OB-5.
  Class-X status is fail-closed by construction: an X-class interaction
  observed in any F:10 artefact is a violation, not a design option.

## 6. Risk register — F10-R-1..F10-R-10 (BQ-4)

All ten risks **RATIFY** as the **governing standing risk register** for
F:10 (superseding the four-risk opening register, as adopted at :10:0
AD-8). Ratings and defences carry unchanged from D-6 §3.

### 6.1 Mandatory-topic review — F10-R-5 Packaging-Truth Divergence

The commission's RP-5 position (likely primary tranche risk) is
**confirmed**: MEDIUM-HIGH remains the highest rating in the register,
and the risk directly threatens replay and certification continuity
(M7-3, CP4-C5 lineage). **Factual annotation (repository posture
advanced):** at :10:0 execution the lattice repository carried the
uncommitted F:9 realisation estate; **this session's read-only
verification finds the repository clean at commit `ed01f50`
("ECOS-F-9 changes"), `go build ./...` PASS and the REGENERATION GATE
PASS (empty diff, Register Revision 14 unchanged).** The
uncommitted-estate precondition is therefore **cleared at repository
level**; the risk itself remains live as a process risk (packaged
artefacts vs repository truth) and its normative response is
strengthened via RV-3 (D-2 §4): repository-truth posture becomes a
mandatory section of the packaging specification at :10:2.

### 6.2 Mandatory-topic review — F10-R-8 Observability-to-Assessment Drift

Confirmed as the register's doctrine-sensitive risk (RF-21 at :10:0
review). The defence chain is ratified as a unit: PB-11 (evidence-class
separation) + X-6 (dark test) + **non-assessment marker elevated to
normative format-contract requirement** (RV-4 disposition, D-2 §5).
Verdict: RATIFY with the strengthening attached.

## 7. Operator model (BQ-5)

The operator model **RATIFY** as **normative** for F:10 specification:

| Component | Verdict | Justification |
|---|---|---|
| Three roles (OP-DEPLOY, OP-CONFIG, OP-OPS) | **RATIFY** | Minimal role inventory is a deliberate boundary-defence property; secrets/packaging as procedural obligations avoids custodian-role concentration (F10-R-2). |
| Administrative actions A-1..A-14 | **RATIFY as closed catalogue** | Any action outside the catalogue is a specification finding requiring Authority disposition — never an implementation opportunity. |
| Controls OC-1..OC-7 | **RATIFY** | Each control evidences a binding PB/OB constraint (OC-3→PB-12, OC-4→PB-2, OC-5→PB-6/X-8, OC-6→PB-11, OC-7→PB-4/PB-8). |
| Boundaries OB-1..OB-6 | **RATIFY** | OB-1..OB-3 carry governance/authority/trust doctrine onto the operator plane; OB-4 (findings-not-acts) is the anti-drift mechanism; OB-5 (no bypass) and OB-6 (standing-pause respect) complete the perimeter. |

## 8. F:10/F:12 classification matrix

**RATIFY — reaffirmed unchanged** (D-4 §2.7). Identity, Snapshot
Runtime, Sub-Lattice Realisation, Concurrency, Sharding and B-13 remain
routed to ECOS-F:12 (F12-A/F12-B/F12-C/G-8). Per RV-2: classification is
not realisation; routing is not approval. The mesh/distributed-execution
distinction (mandate revision §6) is carried verbatim (AE-3): estate-
relative addressing awareness is the only permitted multi-estate
awareness; execution awareness is prohibited. Handoff notes HN-1..HN-3
remain interaction identifications, not capability obligations.

## 9. Binding doctrine identification (commission §4 D-1 requirement)

The following becomes **binding F:10 tranche doctrine** upon Authority
ratification at AUTHORITY-ECOS-F-10-1-REVIEW-01:

1. **PB-1..PB-12** — binding boundary constraints; **PB-2..PB-5
   designated cornerstones**.
2. **C/S/X** — normative interaction classification obligation.
3. **X-1..X-9** — normative dark-test inventory (fail-closed).
4. **F10-R-1..F10-R-10** — governing standing risk register.
5. **Operator model** — normative: three roles; closed catalogue
   A-1..A-14; controls OC-1..OC-7; boundaries OB-1..OB-6.
6. **I-1..I-7 / E-1..E-12** — authoritative responsibility allocation.
7. **PS-1..PS-8** — governing surface taxonomy (incl. PS-6, PS-8).

Carried unchanged (not created by this tranche): SI-1; REQ-9-05;
REQ-9-08; RI-5 posture; SR-1..SR-7; BX-9-1..BX-9-9; BC-1..BC-8;
CP4-C1..C8; Register Revision 14 lineage; M-6/M-7 definitions; the
thirteen standing pauses.

## 10. Ratification summary

| Verdict | Count | Items |
|---|---|---|
| RATIFY | **all** | PS-1..PS-8; I-1..I-7; E-1..E-12; PB-1..PB-12 (cornerstones PB-2..PB-5); C/S/X; X-1..X-9; F10-R-1..F10-R-10; operator model (roles, A-1..A-14, OC-1..OC-7, OB-1..OB-6); classification matrix |
| AMEND | 0 | — |
| REJECT | 0 | — |
| Annotations (non-normative) | 2 | F10-R-5 repository posture advanced (§6.1); F10-R-8 marker elevation via RV-4 (§6.2, D-2 §5) |

No constitutional conflict was discovered; the amendment burden
(Problem / Impact / Reason + superiority proof) was therefore never met
by any candidate change. The :10:0 estate ratifies as a coherent whole.

*End of D-1.*
