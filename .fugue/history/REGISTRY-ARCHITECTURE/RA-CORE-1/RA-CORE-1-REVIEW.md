# RA-CORE:1 — Registry Core — Tranche Review

```text
Artefact:   RA-CORE-1-REVIEW.md (required output of RA-CORE-1-REVIEW-01 §5)
Programme:  REGISTRY-ARCHITECTURE
Tranche:    RA-CORE:1 — Registry Core
Status:     SUBMITTED — closure determination reserved to the Authority
            (next authority event: AD-RA-CORE-1-REVIEW-01)
Date:       2026-11-25
Commission: RA-CORE-1-REVIEW-01 (APPROVED; verbatim:
            programme-history/AUTHORITY-RA-CORE-1-REVIEW-01.md)
Reviewer:   ZED (Executor) — this review recommends; it does not determine.
            Per the commission §9, neither conclusion (complete / not
            complete) was assumed.
```

---

## 1. Review Scope and Evidence Base

Reviewed per commission §2:

| Evidence | Locator |
|---|---|
| D-4 corpus review | `RA-CORE-1/registry-architecture-corpus-review-v1.md` (ACCEPTED — AD-WS1-CORPUS-REVIEW-01 §3; CC-1 SATISFIED §4) |
| D-1 core specification | `RA-CORE-1/registry-core-v1.md` (ACCEPTED — AD-WS2-REGISTRY-CORE-01 §3) |
| D-2 object specification | `RA-CORE-1/registry-object-v1.md` (ACCEPTED — AD-WS2-REGISTRY-CORE-01 §3) |
| D-3 identity specification | `RA-CORE-1/registry-identity-v1.md` (ACCEPTED — AD-WS2-REGISTRY-CORE-01 §3) |
| Session log | `RA-CORE-1/session-log.md` §1–§10 — opening, WS-1 execution and acceptance, WS-2/WS-3 execution and acceptance, both acts recorded |
| DECOR | `RA-CORE-1/DECOR.md` — rulings R-1..R-8; routed items (T-12 resolved, T-1/G-13 routed); WS-1 completion record; mirrored to `.fugue/state/REGISTRY-ARCHITECTURE/tranche-decor.md` |
| Authority determinations | 8 acts filed verbatim in `programme-history/`: OPEN-01, A1, RA-1-COMMISSION-01, PHASE-3A-CONFIRMATION, OPEN-ACCEPTANCE-01, WS1-CORPUS-REVIEW-01, WS2-REGISTRY-CORE-01, RA-CORE-1-REVIEW-01 |
| Registry state | `.fugue/programmes/INDEX.md` — REGISTRY-ARCHITECTURE at OPEN · ACTIVE-TRANCHE (refresh 48); row re-verified accurate this session; no registry write required by the review |
| Results | `tests/results/REGISTRY-ARCHITECTURE/RA-CORE-1/` exists, empty — no test outputs were produced; the commission defines no test obligation for an architecture-specification tranche (see §6.8) |

---

## 2. Review Findings (RQ-1..RQ-6)

### RQ-1 — Architectural / Implementation / Accidental separation

```text
SATISFIED
```

Three independent separations exist and were accepted: the Essential /
Optional / Implementation concept table (registry-core-v1 C-6); the Required
(RP-1..6) / Optional (OP-1..6) / Implementation property classes
(registry-object-v1 §2); and the corpus shape reconciliation, which classifies
RegistryEntry, the claim envelope, and PSU generic-record mechanics as
projections of one conceptual model (registry-object-v1 §4). The category
vocabularies, precedence ordering, conflict policies, and storage keys are
all Implementation-class by these tables. The separation is not decorative:
RA-TAX:2's raw material (T-7 vocabularies) is explicitly routed to the
Implementation class.

### RQ-2 — Registry definable independently of RegistryHub / Python / Storage / Runtime

```text
SATISFIED
```

registry-core-v1 C-1 defines the Registry with no reference to any
implementation, language, storage engine, or runtime; C-4 makes the
reference implementation a projection and states that where implementation
and definition diverge, the definition governs. The commission §12 success
condition ("What is the Registry?" answerable without Python/Go/Lattice/
RegistryHub) is met by C-1 + C-5 alone. WF-6 (accepted as a governing
architectural principle, R-8) confirms the semantic-surface framing.

### RQ-3 — Identity sufficiently specified

```text
SATISFIED
```

Q-4 SATISFIED per AD-WS2-REGISTRY-CORE-01 §4. registry-identity-v1 supplies:
the identity-first principle formalising WF-7 (I-1); eight normative
properties including stability-across-implementations (I-2, IP-1..IP-8); the
ratified canonical form with version as part of identity (I-3); the
Identity/Locator/Discovery layering and Address → Reference → Record chain
(I-4/I-5); identity-confers-no-authority (I-7); lineage-only continuity
(I-9); a validation-oriented posture preserving the issuance non-goal
(I-10/I-11). Open items (issuance mechanics, retirement, ED-30) are recorded
as open with destinations — recorded gaps, not specification defects.

### RQ-4 — Authority, Evidence, Lineage correctly classified

```text
SATISFIED
```

Q-5/Q-6/Q-7 SATISFIED; WF-8 CONFIRMED the CORE classification of all three
(R-8). Each classification carries rationale in registry-core-v1 §4,
grounded in ratified doctrine (ADR-0093/0097/0105/0142) and the recovered
decisions RD-3/RD-4/RD-5. The classification was made in the document the
Authority reserved it for (WF-5), was reviewed against that reservation, and
was confirmed.

### RQ-5 — Stable foundation for RA-TAX:2

```text
SATISFIED
```

The foundation comprises: the Authoritative Input Set v1 (R-7 — recovery
closed); ratified definitions (C-1, O-1, I-3) that taxonomy work must
respect but does not need to re-derive; the Essential/Implementation
separation, which tells RA-TAX:2 exactly which corpus material is raw
input (category vocabularies, family dual sense); and the open-space map
(G-7 cross-family reference semantics, G-8 family advertisement class,
G-10 family dual sense, CC-6 allocation rules) which is precisely the
taxonomy tranche's work list. The R-6 acceptance criterion for AC-7 —
"outputs sufficient to enable RA-TAX:2 chartering without additional
historical deep dives" — is met under R-7's Recover-Once-Reuse-Many-Times
doctrine.

### RQ-6 — Any unresolved issue preventing closure

```text
NONE PREVENTS CLOSURE
```

Every unresolved item in the tranche estate falls into one of four classes,
none of which is a mandate defect:

1. **Authority-routed** — T-12 (resolved by ownership separation), T-1 and
   G-13 (routed to FCQR / GOV-DEBT-1; programme may observe/reference/
   classify only).
2. **Reserved by programme structure** — federation, convergence (RA-FED:5),
   APIs (RA-API:4), taxonomy and families (RA-TAX:2), relationship semantics
   (RA-REL:3). Q-8's PARTIALLY SATISFIED result is the designed outcome of
   this reservation, confirmed by the Authority.
3. **Recorded open space with destinations** — durability mechanism (T-4),
   ED-30 ownership, identity retirement, issuance mechanics, compatibility
   interaction (T-8). Each is recorded in the specifications' open-items
   sections with a destination tranche; none blocks any acceptance criterion.
4. **Governance-integrity observations** — dangling ADR locators (T-13),
   PSU-003 absence (G-15), results directory empty (§6.8 below). Recorded,
   non-blocking.

---

## 3. Acceptance Assessment (AC-1..AC-7)

| AC | Criterion (RA-1-COMMISSION-01 §11) | Assessment | Evidence |
|---|---|---|---|
| AC-1 | All architecture corpus sources reviewed | **SATISFIED** | SAC-1..SAC-5 covered (corpus review §2); WF-1 CONFIRMED; CC-1 SATISFIED |
| AC-2 | Registry definition established | **SATISFIED** | registry-core-v1 C-1..C-6; Q-1 SATISFIED; D-1 ACCEPTED |
| AC-3 | Registry Object definition established | **SATISFIED** | registry-object-v1 O-1..O-6, RP/OP separation; Q-2/Q-3 SATISFIED; D-2 ACCEPTED |
| AC-4 | Identity model established | **SATISFIED** | registry-identity-v1 I-1..I-11; Q-4 SATISFIED; WF-7 CONFIRMED; D-3 ACCEPTED |
| AC-5 | Architecture corpus reconciled | **SATISFIED** | corpus review §5 dispositions (Accepted/Modified/Rejected/Deferred with rationale), §6 tensions T-1..T-15; Authority routed T-12/T-1/G-13 |
| AC-6 | Architectural concepts clearly separated from implementation details | **SATISFIED** | registry-core-v1 C-6; registry-object-v1 §2; corpus shape reconciliation; RQ-1 above |
| AC-7 | Outputs sufficient to enable RA-TAX:2 chartering without additional historical deep dives | **SATISFIED** | Authoritative Input Set v1 (R-7); RQ-5 above; §4 successor assessment below |

All seven acceptance criteria are satisfied on the evidence, each anchored
to an Authority acceptance already on record.

---

## 4. Successor Assessment — RA-TAX:2 Readiness

```text
RA-TAX:2 — READY TO CHARTER

Additional historical recovery required: NONE
```

Basis:

1. **Input set closed.** Per R-7 (AD-WS1-CORPUS-REVIEW-01 AD-2), the corpus
   review is Authoritative Input Set v1 for subsequent tranches; further deep
   recovery is not expected unless materially contradictory evidence emerges.
   No such evidence surfaced during WS-2/WS-3 or this review.
2. **Charter provenance improves to TIER-1.** Unlike RA-CORE:1 (which opened
   on a TIER-2 documentary substitute because no predecessor tranche existed),
   RA-TAX:2 can be chartered from this tranche's ratified outputs and DECOR —
   a TIER-1 successor charter with recorded lineage.
3. **Mandate material is staged.** RA-TAX:2's commission-relevant inputs:
   registry-core-v1 C-1/C-3/C-5/C-6 (the surface it classifies; the
   Registry/Register vocabulary it extends); registry-object-v1 §2.3/§4
   (category vocabularies as Implementation-class raw material); corpus
   review RD-8 (families keep meaning and authority local — the governing
   recovered decision for family definition), §6 T-7/T-10 (vocabulary and
   naming divergences), §8 G-7/G-8/G-10 (cross-family references, family
   advertisement class, family dual sense); ACX-2 (families expected
   first-class; "type = highest classification" rejected — the tranche must
   not assume the current RegistryHub organisation); CC-6 (families defined,
   justified, related, ratified; allocation rules exist).
4. **No tranche-blocking dependency in reverse.** Nothing RA-TAX:2 needs is
   held by an open RA-CORE:1 item; the open items with taxonomy destinations
   (T-7, T-10, G-7, G-8, G-10) are inputs *to* RA-TAX:2, not debts *of*
   RA-CORE:1.

---

## 5. Open Concerns

Recorded for the Authority's determination; none is recommended as a closure
blocker.

| # | Concern | Class | Destination / disposition |
|---|---|---|---|
| OC-1 | Q-8 only PARTIALLY SATISFIED (federation/convergence reserved) | By design | RA-FED:5; confirmed by AD-WS2-REGISTRY-CORE-01 §4 |
| OC-2 | Provenance durability mechanism unresolved (T-4) | Open space, requirement stated | Later tranche / ADR; registry-object-v1 §6 states the requirement only |
| OC-3 | ED-30 addressability boundary ownership unrecorded | Open space | Later authority / RA-FED:5; registry-identity-v1 §7 |
| OC-4 | Identity retirement un-evidenced; issuance mechanics unratified | Open space | Later tranche / successor authority (G-4, I-10) |
| OC-5 | Compatibility model interaction unresolved (T-8) | Open space | RA-TAX:2 / RA-API:4 |
| OC-6 | ADR status drift (T-1) and reconciliation gap (G-13) | ROUTED | FCQR / GOV-DEBT-1 — outside programme scope by determination |
| OC-7 | Dangling normative locators in ADR-0010..0040 (T-13) | Governance integrity | Routed with T-1/G-13 class; programme observes only (B9 additive) |
| OC-8 | Results directory empty — no test outputs | Observation | Commission defines no test obligation for this architecture-specification tranche; deliverables are documents accepted on review. Noted for closure-record completeness. |
| OC-9 | Deliverables reside as tranche records; promotion to protected areas not yet performed | Governance step, post-closure | B7 approval-gated promotion is a later governance step (DECOR Opportunities), not a closure precondition |
| OC-10 | Relay-graded citations in the corpus review (only ten load-bearing citations personally verified) | Verification posture | Accepted with the input set (CC-1); §9 of the corpus review flags which citations warrant spot-checks if promoted to load-bearing by future work |

---

## 6. Closure Recommendation

```text
RECOMMENDATION: READY FOR CLOSURE
```

Basis:

1. All four deliverables (D-1..D-4) are produced and ACCEPTED by recorded
   authority acts.
2. All seven acceptance criteria (AC-1..AC-7) are satisfied with evidence
   (§3); the tranche mission questions and Q-1..Q-8 are answered — Q-1..Q-7
   SATISFIED, Q-8 PARTIALLY SATISFIED by designed reservation confirmed by
   the Authority.
3. All tranche rulings (R-1..R-8) were observed in execution and no
   non-goal (R-2) was breached: no code, no RegistryHub modification, no
   federation/API/taxonomy definition.
4. No unresolved issue prevents closure (RQ-6): every open item is
   authority-routed, structurally reserved, or recorded open space with a
   destination.
5. The tranche success condition (commission §12) is met: the Registry is
   definable without reference to Python, Go, Lattice, or RegistryHub
   implementation details (RQ-2), on a conceptual architecture the Authority
   has confirmed as a governing principle (WF-6..WF-8).

**Reservations stated explicitly (commission §9):** this is a recommendation.
The determination — RA-CORE:1 COMPLETE, closure, and any conditions — belongs
to the Authority under AD-RA-CORE-1-REVIEW-01. If the Authority determines
FURTHER WORK REQUIRED instead, the most plausible candidates visible from
this review are OC-2 (durability requirement could be deepened before
closure) and OC-8 (if the Authority requires artefact-level verification
evidence in the results directory for closure); neither is recommended as
necessary by this review.

---

## 7. Expected Post-Closure Position (if closure is determined)

- RA-CORE:1 closes with 4 of 12 programme artefacts ratified (CC-2 PARTIAL —
  4/12; CC-3 FOUNDATION ESTABLISHED; CC-1 SATISFIED).
- RA-TAX:2 becomes charterable under TIER-1 provenance (§4), per the
  programme map tranche sequence.
- Promotion of ratified deliverables to protected areas (`docs/architecture/`
  / `docs/design/`) proceeds as the B7 approval-gated governance step
  (OC-9), if the Authority directs it.
- Registry INDEX row transitions with the closure transition per the
  lifecycle rules; no write is required from this review.

---

```text
END OF ARTEFACT

RA-CORE-1-REVIEW.md
Commissioned by RA-CORE-1-REVIEW-01 §5 — SUBMITTED
Next authority event: AD-RA-CORE-1-REVIEW-01 (closure determination)
```
