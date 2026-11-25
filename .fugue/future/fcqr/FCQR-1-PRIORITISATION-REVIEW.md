# FCQR-1 — Prioritisation Review

**Register:** Future Concerns & Open Questions Register (FCQR)
**Cycle:** FCQR-1
**Commission:** FCQR-1-PRIORITISATION-REVIEW-01
**Prepared by:** ZED (executor, FM-M7)
**Review basis:**
- AD-FCQR-OPEN-01 (verbatim: `AUTHORITY-AD-FCQR-OPEN-01.md`) and `INDEX.md`
- AD-ALPHA-DEMO-PROGRAMME-REVIEW-01 · ALPHA-DEMO-PROGRAMME-REVIEW.md §7
- AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 · DEMO-ALIGNMENT-PROGRAMME-REVIEW.md §3.3/§7/§8
- AD-AL5-WP1-REVIEW-01 · AD-AL5-WP2-REVIEW-01 · AL5-WP1-RISK-REGISTER.md
- `.fugue/history/DEMO-ALIGNMENT/programme-debt-register.md` §A/§B
- DX future-concern records `.fugue/future/dx/DX-FC-CHAOS-01-*.md`, `DX-FC-STRESS-01-*.md`
**Status:** SUBMITTED — READY FOR AUTHORITY REVIEW
**Purpose:** prioritisation, not disposition (commission §Context). No item is
dispositioned here; every recommendation awaits an authority act.

---

# 1. Review Questions

## Q-1 — Which concerns require authority action in the next execution cycle?

```text
DA-FC-17  (XM8 re-freeze)            — P0
DA-FC-14  (runtime recursion defect) — P1
DA-FC-13  (OP-10/US-04 confirmation) — P1, no-cost bundled ruling
```

DA-FC-17 is the sole item where the required act **is** the authority action
itself (B5 freeze discipline: pinned changes "break loudly"; the re-freeze is
the recorded Expected Freeze Event deferred since ALPHA-DEMO §A4/E3 and
re-confirmed by ALPHA-DEMO:4 F-5). Every execution cycle that touches pinned
files while it stands raises collision risk.

## Q-2 — Which concerns are suitable for future scheduling?

```text
DA-FC-03  Distributed sutarti.cluster commission
DA-FC-04  MeshPropagation authority decision
AD-FC-01  Chaos recovery exploration
AD-FC-02  Stress recovery exploration
DA-FC-18  CAND-0146 ADR promotion
R-11 / R-12 / DA-FC-15  Networked demonstration package
FC-1  Lattice evolution; FC-3 Presence expansion; FC-4 DX maturation
A2 / A3  Inherited architecture items
```

Each has a coherent successor initiative available (§5 Consolidation); none
is executable today without a commissioning act.

## Q-3 — Which concerns are monitoring-only?

```text
DA-FC-16  Narrative/citation drift monitoring
§B-1..9   Standing constraints (binding; monitored, not "worked")
DA-FC-05  Presence stability-route recovery (dormant routes; no pull)
DA-FC-06  Telemetry engine wiring (surface recovered AL:4; engine-side wiring has no current consumer)
DA-FC-07  Node-detail producer (no current consumer)
```

DA-FC-05/06/07 are **latent** rather than actively monitored: value exists
only if a successor initiative (distributed runtime, telemetry deepening)
creates a consumer. Monitor at review cadence; schedule only on demand.

## Q-4 — Which concerns require external authority action?

```text
DA-FC-17  XM8 Authority          — re-freeze event
DA-FC-18  Architecture Authority — CAND-0146 promotion
FC-5      ECOS Authority         — reactivation planning (no DORMANT→ACTIVE edge)
§B-1..9   Independent authority acts per constraint (B1, B2, B5, B8 explicitly)
DA-FC-13  Governance Decision Board — closure confirmation ruling
Stream C  Governance Decision Board — GV-04, SP-03/SP-04, F-1, DS-01 rulings
```

## Q-5 — Can concerns be grouped into coherent successor programmes?

**Yes — seven groupings, each evidence-checked** (§5). None is assumed
valid; each carries its supporting record and its boundary conditions.

---

# 2. Stream-by-Stream Review

## Stream A — Platform & Runtime

| ID | Strategic value | Operational value | Dependencies / notes |
|---|---|---|---|
| DA-FC-03 Distributed cluster commission | MEDIUM-HIGH — the distributed-sutarti story is the largest undemonstrated strategic surface; AL:4 deliberately deferred it | MEDIUM — estate exists; activation governed by §B2 (post-closure cluster execution/activation requires separate recorded authority) | Depends on nothing; pulls DA-FC-04 if scheduled |
| DA-FC-04 MeshPropagation decision | MEDIUM — determines the authoritative future of `sutarti/mesh/clustering.py` (RETAIN posture; wire/archive/retire options; DELETE prohibited) | LOW today — estate dormant | **Child of DA-FC-03 scheduling**: the decision is only meaningful in the context of distributed-runtime work |
| DA-FC-05 Presence stability-route recovery | LOW | LOW — routes dormant since AD-AL4-WP2-REVIEW-01 R-8; no consumer | None; monitor |
| DA-FC-06 Telemetry engine wiring | LOW-MEDIUM — surface recovered in AL:4 (AL4-WP-1); engine-side wiring is a depth option | LOW — current consumers satisfied | Ties to FC-3 (Presence expansion) only weakly; monitor |
| DA-FC-07 Node-detail producer | LOW | LOW — no current consumer | Monitor |

## Stream B — Demonstration & Validation

| ID | Demonstration importance | Validation benefit | Readiness impact |
|---|---|---|---|
| DA-FC-15 Networked demo scenario | HIGH for the *external* story — the current validated demo is single-node hermetic (127.0.0.1:18099); a networked scenario would materially widen what can be shown | MEDIUM — new journeys require new evidence bundles | None today (ALPHA READINESS = READY stands on the hermetic estate); becomes gating if an external networked demo is commissioned |
| R-11 Browser-level E2E validation | MEDIUM — browser E2E closes the last unvalidated layer of the presentation surface | HIGH — replaces the residual gap recorded at AL:5 (validation was CLI/journey-level) | Companion to DA-FC-15 |
| R-12 External Ollama dependency validation | MEDIUM — removes reliance on the local model runtime assumption | MEDIUM | Companion to DA-FC-15 |
| AD-FC-01 Chaos recovery | MEDIUM — resilience narrative value | LOW — demonstration value only if recovered | **High cost risk recorded**: DX-FC-CHAOS-01 records the executor advisory (AL:4 session-log §12) that recovery requires substantial redesign, not straightforward recovery |
| AD-FC-02 Stress recovery | MEDIUM — same rationale | LOW | Same redesign caveat (DX-FC-STRESS-01) |

**Dependency note:** DA-FC-15 + R-11 + R-12 form one package (Networked
Demonstration Package, per their recorded destination); Chaos/Stress are
independent and expensive — schedule deliberately, never opportunistically.

## Stream C — Governance Questions

| ID | Still relevant? | Implicitly resolved? | Requires ruling? |
|---|---|---|---|
| DA-FC-09 GV-04 mock-backend acceptability | YES — the beat remains held at SHOW; the mock-backend question has never been ruled | NO | YES — explicit ruling; destination never discharged ("AL:3/AL:4 readiness review" lapsed with closure) |
| DA-FC-10 SP-03/SP-04 dispositions | YES — REMOVE sub-option still open; docs presumably aligned but routing never recorded | PARTIALLY — verify current doc state before ruling | YES (or a recorded cancellation) |
| DA-FC-11 Default-value recalibration (F-1) | YES — defaults were corrected in AL:3 truthfulness work; whether F-1 recalibration remains necessary is unverified | Possibly — recommend evidence check first, then rule | YES, after a re-verification pass |
| DA-FC-12 DS-01 defining-message re-mapping | YES — intake admission never recorded as executed (AL:2 closure §3 → AL:4 admission gap) | NO | YES — execute-or-cancel ruling |
| DA-FC-13 OP-10/US-04 tagline confirmation | Largely historical — **addressed in substance** by AL5-WP2 R-06 live verification (AD-AL5-WP2-REVIEW-01 AC-7) | **YES, on citation** — the only Stream C item with existing closure evidence | YES — but as a zero-cost confirmation ruling; recommend bundling with the next authority event |

## Stream D — Technical Debt

| ID | Risk profile | Operational exposure | Corrective urgency |
|---|---|---|---|
| DA-FC-14 `_error_payload` recursion (`sutarti/cli/client.py:35`) | MEDIUM — infinite-recursion defect on an error path of the CLI client | LOW-MEDIUM — demonstrated non-blocking (AD-AL5-WP2-REVIEW-01 §6: not exercised, corrected shutdown avoids it) but any future error-path work re-arms it | MEDIUM — bounded fix + proving test fits a small corrective cycle; **standing rule until then: never trigger, never fix without authority** |
| DA-FC-08 DV-07 removal (`lib/security/{certification,envelope}.ts`) | LOW — dead REMOVE-pending estate | LOW | LOW — batch with governance housekeeping |
| DA-FC-16 Narrative/citation drift monitoring | LOW — standing reconciliation risk, not a defect | LOW (monitoring backstop) | NONE — monitoring-only |

## Stream E — External Dependencies

| ID | Authority ownership | Readiness impact | Scheduling posture |
|---|---|---|---|
| DA-FC-17 XM8 re-freeze | XM8 Authority — six drifted files; remediation deferred at ALPHA-DEMO closure; ALPHA-DEMO:4 F-5 re-confirmed; B5 makes it loud if ignored | HIGH (governance hygiene, not runtime) — every pinned-file touch risks a loud break | **P0 — request the re-freeze event at the next authority sitting** |
| DA-FC-18 CAND-0146 promotion | Architecture Authority — promotion is the recorded authority-reserved act (AD-DA-01 discharged execution, not promotion) | MEDIUM — unblocks ADR-level legitimacy of the consolidation | P1-P2; **sequencing note:** ideally after DA-FC-17 re-freeze so promotion lands on a frozen baseline |
| A2 Cross-node stub disposition | Successor Architecture Review — stub estate: `join_mesh` records peers without HTTP (`sutarti/runtime/core.py:346–357`); `/api/registry/merge` canned (`sutarti/web/api.py:226–236`); `MeshPropagation.merge_peer_snapshot` stub (debt-register §A1) | MEDIUM — these stubs are the ground truth a distributed-runtime programme must first confront | Group under Distributed Runtime (§5.1); do not disposition in isolation |
| A3 Suite-green destination activity | Verification-suite authority / Batch-M legacy — 18,929 tests not green at HITL-3 exit; R2/R3 residuals ratified as recorded drift | LOW-MEDIUM — suite hygiene, no demo impact | P2-3; keep the recorded drift ratification unless a successor programme needs green |
| §B-1..9 Standing constraints | Each lifted only by its own authority act (B1 ADR-RX-01 pause; B2 cluster activation; B5 freeze; B8 13 ECOS-F pauses; etc.) | Binding, not blocking | Monitoring-only; **B5 is the one constraint whose discharge is already queued (DA-FC-17)** |

## Stream F — ALPHA-DEMO Successor Concerns

| ID | Class | Assessment |
|---|---|---|
| FC-1 Lattice evolution | Programme candidate — strategic; Lattice is a root project with no governing programme; B8 records DF-B/DF-C uncommissioned (ADR-0142 AD-05) | Strongest FC candidate for a future opening act |
| FC-2 External delivery pathway | Roadmap candidate — product strategy; not executable without product authority | Monitor / product-strategy intake |
| FC-3 Presence expansion | Roadmap candidate — pairs loosely with DA-FC-05/06 | Roadmap |
| FC-4 DX maturation | Programme candidate — DX has standing records (`.fugue/future/dx/`) and now two FC items (chaos/stress) parked at its door | Natural host if Chaos/Stress are ever scheduled |
| FC-5 ECOS reactivation planning | Governance candidate — ECOS is OPEN · DORMANT; reactivation only by act consuming the dormancy record (no DORMANT → ACTIVE edge) | Authority-planning item only |
| FC-6 / FC-7 Deferred debt streams | Review candidates — contents need re-inventory at next prioritisation cycle | P3 |
| FC-8 / FC-9 OI-2/OI-3 hygiene | Governance review candidates — small, batchable | Batch with Stream C housekeeping |

---

# 3. Priority Matrix

## Priority 0 — Immediate Authority Action

| Item | Action requested |
|---|---|
| **DA-FC-17** | XM8 re-freeze authority event — the six-file drift has stood through two programme closures; B5 discipline makes this the single highest-hygiene act available. *Request:* schedule the re-freeze determination. |

## Priority 1 — Next Execution Cycle

| Item | Rationale |
|---|---|
| **DA-FC-14** | Bounded `_error_payload` correction + proving test (Runtime Hardening destination). Small, known, evidenced; removal eliminates the standing never-trigger rule before any new CLI work re-arms it. |
| **DA-FC-15 + R-11 + R-12** | Networked Demonstration Package — the only P1 item that grows the demonstrable estate; aligns with the closed programme's trajectory (hermetic → networked). Commission-dependent. |
| **DA-FC-13** | Zero-cost closure confirmation ruling (OP-10/US-04 on AL5-WP2 R-06 citation) — bundle with any next authority sitting. |
| **DA-FC-18** | CAND-0146 promotion request to the Architecture Authority — *sequenced after DA-FC-17 lands*. |

## Priority 2 — Planned Future Work

```text
DA-FC-03  Distributed Runtime commission (grouping G-1, §5.1)
DA-FC-04  MeshPropagation decision — triggered by G-1 scheduling
AD-FC-01  Chaos recovery (grouping G-6) — substantial-redesign caveat applies
AD-FC-02  Stress recovery (grouping G-6) — same caveat
DA-FC-09  GV-04 ruling (grouping G-3 governance batch)
DA-FC-10  SP-03/SP-04 ruling (G-3)
DA-FC-11  F-1 recalibration — evidence-check first, then rule (G-3)
DA-FC-12  DS-01 execute-or-cancel ruling (G-3)
DA-FC-08  DV-07 removal execution (G-3 housekeeping batch)
A2        Cross-node stub disposition — inside G-1, not standalone
FC-1      Lattice evolution (G-5) — strongest future-programme candidate
FC-4      DX maturation (G-6 host)
A3        Suite-green activity (P2–P3 boundary)
```

## Priority 3 — Monitor And Review

```text
DA-FC-05  Presence stability routes   (latent; no consumer)
DA-FC-06  Telemetry engine wiring     (latent; no consumer)
DA-FC-07  Node-detail producer        (latent; no consumer)
DA-FC-16  Narrative/citation drift    (standing backstop)
FC-2      External delivery pathway   (product-strategy intake)
FC-3      Presence expansion          (roadmap)
FC-5      ECOS reactivation planning  (authority planning only)
FC-6/7    Deferred debt streams       (re-inventory next cycle)
FC-8/9    OI hygiene items            (batchable; P2–P3 boundary)
§B-1..9   Standing constraints        (binding; monitored)
```

---

# 4. Concern Rankings

Ranked by (authority urgency, execution value, cost-of-delay):

| Rank | Item | One-line justification |
|---|---|---|
| 1 | DA-FC-17 | The only item that *is* an authority act; delays compound via B5 loud-break risk |
| 2 | DA-FC-14 | Known bounded defect; cheap to close; standing operational caveat until closed |
| 3 | DA-FC-15 package | Grows the demonstrated estate; only P1 item with strategic upside |
| 4 | DA-FC-13 | Closure evidence already exists — cheapest ruling on the board |
| 5 | DA-FC-18 | Unblocks ADR legitimacy; sequenced after rank 1 |
| 6 | DA-FC-03 | Largest strategic surface; needs a commissioning act before value materialises |
| 7 | DA-FC-04 | Real decision, but only meaningful once rank 6 is scheduled |
| 8 | DA-FC-09…DA-FC-12 | Genuine authority calls; individually small; batchable |
| 9 | AD-FC-01 / AD-FC-02 | Real value, recorded high cost — deliberate scheduling only |
| 10 | FC-1 | Strongest long-horizon programme candidate |
| 11–19 | Remaining | Latent, monitoring, or roadmap — see matrix |

---

# 5. Required Consolidation — Successor Groupings

Each grouping is assessed against evidence; none is treated as pre-valid.

## G-1 Distributed Runtime — **VALID (conditional)**

```text
Items:   DA-FC-03 (commission) + DA-FC-04 (MeshPropagation decision) + A2 (stub disposition)
Evidence: shared estate — sutarti/runtime/core.py join_mesh stub, /api/registry/merge
         canned response, MeshPropagation.merge_peer_snapshot stub, sutarti/mesh/
         clustering.py (RETAIN); AL:4 deliberately deferred distributed work;
         §B2 already names the required activation authority act
Boundary: opening requires a programme/commission act discharging §B2; A2 dispositions
         inside this initiative, never standalone; DA-FC-04 is a scheduled decision,
         not a pre-condition
```

## G-2 Demonstration Evolution — **VALID**

```text
Items:   DA-FC-15 + R-11 + R-12 (Networked Demonstration Package — recorded destination already shared)
Evidence: all three originate in AL5-WP1 and were carried together through
         AD-AL5-WP2-REVIEW-01 §6 as bounded, non-blocking; single package rationale recorded
Boundary: host = a demonstration/alpha-demo successor authority; does NOT reopen DEMO-ALIGNMENT
```

## G-3 Governance Debt — **VALID**

```text
Items:   Stream C OQs (DA-FC-09…13) + DA-FC-08 + DA-FC-16 + FC-8 + FC-9
Evidence: nine small authority/housekeeping items sharing one natural forum
         (Governance Decision Board); DA-FC-13 already carries its closure citation
Boundary: one batched decision board session can rule on all; monitoring (DA-FC-16)
         stays standing afterwards
```

## G-4 Architecture Debt — **VALID (bounded)**

```text
Items:   DA-FC-18 (CAND-0146 promotion) + A3 (suite-green destination) + DA-FC-17 (re-freeze, external)
Evidence: all three are authority-architecture events over the same estate family
         (ADR/freeze/suite); re-freeze (DA-FC-17) is the natural first act and
         arguably unblocks the other two
Boundary: DA-FC-17 remains an external XM8 act; this grouping only sequences it
```

## G-5 Lattice Evolution — **PLAUSIBLE (unproven demand)**

```text
Items:   FC-1 (+ B8 context: DF-B/DF-C uncommissioned per ADR-0142 AD-05)
Evidence: Lattice is a root project with no governing programme; two standing
         design commissions unexecuted
Boundary: demand evidence is strategic, not operational — no current consumer pulls it;
         open only on product authority
```

## G-6 DX Evolution — **VALID (as host)**

```text
Items:   FC-4 (DX maturation) hosting AD-FC-01 + AD-FC-02; adjacent DX-FC-ABYSS-001
Evidence: DX already owns two detailed FC records (DX-FC-CHAOS-01/STRESS-01) with
         recorded substantial-redesign advisories; chaos/stress were originally
         routed to DX concerns at AL:4 close
Boundary: scheduling Chaos/Stress requires the redesign cost to be explicitly
         accepted in the commissioning act — the advisories are binding context
```

## G-7 ECOS Reactivation — **NOT VALID AS A WORK GROUPING**

```text
Items:   FC-5 (planning) + B1/B8 constraints (13 ECOS-F standing pauses)
Evidence: FC-5 is explicitly a planning/authority item; ECOS is OPEN · DORMANT
         with no DORMANT → ACTIVE edge; the standing pauses are independent
         constraints, each with its own lifting act
Boundary: keep as governance planning intake only; do not group execution work
         under it
```

**Recommendation summary:** G-1…G-4 and G-6 are coherent successor
initiatives; G-5 is a roadmap candidate; G-7 must remain planning-only.

---

# 6. Immediate Authority Recommendations

1. **Schedule the XM8 re-freeze determination (DA-FC-17)** — P0, sole
   item where the authority act itself is the work.
2. **Bundle a zero-cost ruling set with the next authority sitting:**
   DA-FC-13 (OP-10/US-04 closure on citation) — and optionally open the
   G-3 governance batch (DA-FC-09…12, DA-FC-08).
3. **Commission the DA-FC-14 corrective micro-cycle** (bounded
   `_error_payload` fix + proving test, Runtime Hardening destination)
   when a small corrective slot next opens.
4. **Request CAND-0146 promotion (DA-FC-18)** after the re-freeze lands.
5. **Treat G-2 (Networked Demonstration Package) as the default next
   demonstration-value initiative** if Alpha demonstration activity
   wants to widen beyond the hermetic estate.

# 7. Roadmap Recommendations

- **Near horizon:** G-2 networked demo · DA-FC-14 · governance batch (G-3).
- **Mid horizon:** G-1 Distributed Runtime (commission + MeshPropagation
  decision + A2 disposition) · DA-FC-18 promotion · FC-3/FC-4 roadmaps.
- **Long horizon:** G-5 Lattice Evolution opening (on product authority) ·
  G-6 Chaos/Stress (only with redesign cost accepted) · FC-5 ECOS
  reactivation planning.
- **Standing:** §B-1..9 constraints; DA-FC-16 monitoring; latent items
  (DA-FC-05/06/07) re-assessed at each FCQR cycle.

---

# Provenance

```text
Register           .fugue/future/fcqr/INDEX.md (+ AUTHORITY-AD-FCQR-OPEN-01.md)
AL:5 risk lineage  tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/ (risk register,
                   evidence) · AL5-WP2 rulings (filed verbatim)
Programme reviews  .fugue/history/DEMO-ALIGNMENT/DEMO-ALIGNMENT-PROGRAMME-REVIEW.md
                   .fugue/history/ALPHA-DEMO/ALPHA-DEMO-PROGRAMME-REVIEW.md
Debt register      .fugue/history/DEMO-ALIGNMENT/programme-debt-register.md §A/§B
DX records         .fugue/future/dx/DX-FC-CHAOS-01-*.md, DX-FC-STRESS-01-*.md
Registry           .fugue/programmes/INDEX.md (refresh 46; both predecessors HISTORICAL)
Commits            5568c979 (closure boundary) · 96f65d97 (register opening)
```

**NEXT AUTHORITY EVENT:** AD-FCQR-1-REVIEW-01

---
END OF REVIEW
