# ECOS-F-12-4-d5 — Contradiction and Tension Disposition

**Work Unit:** ECOS-F:12:4 — Registry Architecture Review
**Record class:** Disposition record (review-ready; ineffective until AUTHORITY-ECOS-F-12-4-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline: no contradiction is closed by this record alone, only by a subsequent Authority act).
**Consumes:** C-4, C-5, C-9 (contradiction register, :12:0-d1 §C-4/§C-5/§C-9; mandatory inherited obligations per commission §7), TR-3 (tension register, :12:0-d5 §TR-3), TR-5 (tension register, :12:0-d5 §TR-5 — evidence-recovery obligation), AC-4 (open-assumption register, AUTHORITY-ECOS-F-12-1-REVIEW-01 §9), F12-RFC-REG-01 (deferred concern DC-1, ECOS-F-12-A-d1), ADR-0158 (ratified; D-1, D-5, D-6), ADR-0159 (ratified; D-2, D-3), nested-lattice analysis W-6 and Conditions 2a/2b, RA-01/RA-02/RA-03 (pre-concern analyses), PSU-001, PSU-006, REG-1..REG-18 (d1..d4).
**Closure discipline (AD-12-0-R2):** dispositions recorded here are RECOMMENDATIONS. The contradiction register entries remain active until an Authority act closes, reclassifies, defers or accepts them as tensions. Nothing is silently removed.

---

## 1. Disposition Method

Each inherited contradiction and tension receives a formal disposition from the commission's closed set — RESOLVED, RESOLVED-BY-*, RECLASSIFIED, DEFERRED, or ACCEPTED-AS-TENSION — with the resolution instrument named and the residual (if any) routed. The classification set from :12:0 (T-1..T-8) is used to state what kind of non-contradiction an entry turns out to be, where applicable.

Additionally, two non-mandatory subjects are dispositioned here because they sit squarely in this work unit's ownership perimeter:

- **F12-RFC-REG-01** (RG-12-4-F) — the anchor deferred concern of the F:12 review domain.
- **AC-4** (assumption register, AUTHORITY-ECOS-F-12-1-REVIEW-01 §9) — "Registry architecture aligns cleanly with authority topology", routed UNPROVEN to :12:4.

---

## 2. C-4 — Registry Taxonomy Ownership (AC-12-4-6)

```text
DISPOSITION (recommended):  RECLASSIFIED
Instrument:                 Record-class dissolution at the registry
                            plane + ADR-0158 D-5/D-6 supersession + REG-8
                            / REG-16 ownership model.
Classification confirmation: Primary T-3; secondary T-7; T-1 residual —
                            the residual is GENUINE and survives as a
                            distinct review subject.
Residual routing:           Cross-estate taxonomy-class assignment
                            (Lattice ↔ Chorais class ownership) →
                            :12:5 Collaboration Boundary Determination.
```

**Basis.**

a. The flat contradiction dissolves on record-class grounds, as anticipated by :12:0-d1: PSU-006 is a ratified platform decision; RA-02 is a pre-concern analysis. A candidate record does not counter a ratified decision.

b. At the registry plane, the question is now answered by ratified doctrine: ADR-0158 D-5 — families own nothing; D-6 — TM-1 delegated definition authority only, never-transfer triad. Combined with REG-8 (domain-owned default; one owning registry per category — nested-lattice Condition 2a) and REG-16 (taxonomy ownership follows authority; single-ownership default), the intra-Lattice ownership model is determined and internally consistent.

c. What survives is the T-1 residual identified by :12:0-d1: **who owns taxonomy classes across the Lattice ↔ Chorais boundary**. PSU-006's authority is self-declared inside its single-instance boundary and does not speak with full force at a fenced cross-estate edge. This is a genuine, undetermined, cross-boundary AUTHORITY question — per AD-12-C-4 it cannot be settled by vocabulary, and per commission §13 restrictions it is not determinable inside :12:4 (collaboration boundaries are owned by :12:5).

**Effect.** The contradiction register entry ceases to be an intra-registry-plane conflict and becomes a routed cross-estate review subject. The registry-plane component is discharged by REG-8/REG-16 and the ratified ADR-0158 doctrine; the cross-estate component is RECLASSIFIED out of the contradiction register and into :12:5's review estate (carried alongside VD-1..VD-3 and AD-12-2-R10 already routed there).

**Authority statement (axis test):** where authority does not live — in families, registries, taxonomy classes or classification structures as such. Where authority does live — in the owning Authority Domain, exercising definition authority delegated under TM-1 through recorded governance (REG-7, REG-10, REG-16). What is exercised — taxonomy-class admission and canonical-meaning arbitration at the owning registry. What is prohibited — family ownership; family authority creation; cross-boundary ownership by implication; any intra-Lattice answer to the cross-estate residual.

---

## 3. C-5 — Contract Registry Ownership: Core-Owned vs Family-Owned (AC-12-4-7)

```text
DISPOSITION (recommended):  RESOLVED-BY-LAYERED-OWNERSHIP-MODEL
Instrument:                 REG-8 (domain-owned default; deviations only
                            by explicit governance declaration —
                            nested-lattice Condition 2b) + ADR-0158 D-6
                            (family membership never changes ownership).
Classification confirmation: T-3 — two layers of one ownership question
                            previously undetermined across the boundary;
                            now determined at the intra-Lattice layer.
Residual:                   None at the registry plane. Any future
                            cross-estate contract-registry posture is a
                            :12:5 subject by the same routing as C-4.
```

**Basis.**

a. PSU-001's Core-ownership claim and nested-lattice W-6's family-owned position were never contradictory inside their own scopes — PSU-001 speaks inside the single-instance boundary the PSU estate itself fences (F10-OQ1/FC8, F11-FC12 lineage); W-6 is candidate analysis of the multi-family posture F:12 exists to determine.

b. The determination REG-8 supplies the layered model the residual asked for: **registries are domain-owned by default** (the "Core-owned" reading is thereby correct for the single-Core single-instance case — the Core domain owns its registries); **deviation from domain-ownership requires explicit governance declaration** (Condition 2b), never structural implication; **family membership never changes ownership** (ADR-0158 D-6 — a registry held within a family's declared scope remains owned by its domain).

c. The RA-02 "family-owned" reading is therefore NOT ADOPTED (as recorded at REG-8). It remains a superseded candidate position, consistent with the PRR-01 A-3 lineage discipline for pre-concern analyses.

**Effect.** No architectural choice remains open at the registry plane. The layered-ownership model answers both the Core-owned framing (true inside the Core's single-instance boundary) and the family-owned framing (adopted nowhere; family ownership is structurally impossible under ADR-0158 D-5/D-6).

**Authority statement (axis test):** where authority does not live — in the Core as a structure, in families, in the Contract Registry as a registry. Where authority does live — in the owning Authority Domain (in the current single-instance posture, the Core domain), exercising admission and conformance authority through recorded governance. What is exercised — declaration admission, canonical contract arbitration, revision gating. What is prohibited — ownership transfer to families; Core-wide authority claims outside the Core's domain boundary; implicit ownership delegation.

---

## 4. C-9 — Flattened-Mirror Assumption vs Fenced RegistryHub Posture (AC-12-4-8)

```text
DISPOSITION (recommended):  RESOLVED-BY-RETIREMENT
Instrument:                 Formal retirement of the flattened-mirror
                            planning assumption; confirmation by
                            ADR-0159 D-3 and the RegistryHub analysis
                            verdict; REG-5 posture.
Classification confirmation: FALSE contradiction (T-7 primary, T-2
                            secondary) — confirmed.
Residual:                   None.
```

**Basis.**

a. :12:0-d1 classified this as a false contradiction — an abandoned provisional planning assumption against current doctrine — with formal retirement as the correct disposition, since AD-12-C-7 prohibits silent removal.

b. The retirement is now REINFORCED by ratified doctrine recorded since the analysis estate was prepared: **ADR-0159 D-3** — no flattening mechanism exists (a family is neither a lattice nor a sub-lattice in the authority sense; there is nothing to flatten into), and **D-2** — layer-consistency with :12:2's TD-7R posture. The RegistryHub pre-concern analysis verdict (entrypoint role architectural; hub component implementation — REG-5) independently confirms that the hub fails the node test and carries no topology standing.

c. The stale assumption is hereby FORMALLY RETIRED by this record, subject to Authority acceptance. Upon acceptance, any future record invoking a flattened registry mirror contradicts the ratified corpus and requires explicit Authority re-opening of the question.

**Effect.** Bookkeeping completed. The contradiction register entry is discharged with no architectural residue.

**Authority statement (axis test):** no authority content in this disposition. Where authority does not live — in the RegistryHub entrypoint, in any mirror or aggregation view, in the retired assumption's posture. Where authority does live — unchanged, in Authority Domains (REG-10). What is exercised — nothing beyond record retirement discipline. What is prohibited — re-introduction of flattening semantics without an Authority act.

---

## 5. TR-3 — Registry Architecture: Alignment, Not Derivation (AC-12-4-9)

```text
DISPOSITION (recommended):  ADOPTED — converted from OPEN standing
                            discipline to BINDING CONSTRAINT.
Instrument:                 REG-8 (domain-ownership alignment), REG-10
                            (no new authority surface; authority follows
                            the owning domain), REG-16 (taxonomy
                            ownership follows authority), REG-18
                            (federation-independence) — the :12:4
                            estate demonstrates alignment concretely
                            rather than merely asserting it.
Classification:             Architectural tension → governing
                            constraint. Not a contradiction; no
                            register closure semantics apply.
Residual:                   None. The tension is discharged by
                            conversion.
```

**Basis.**

a. TR-3 as registered (:12:0-d5): "registry architecture is downstream of topology" is retained only as ALIGNMENT (registry posture must align with the topology determination), not DERIVATION (registry design does not follow from topology alone). Evidence: RM-5; RA-06 — the registry carries meaning and authority locally, which topology does not determine.

b. The :12:4 estate now supplies the concrete demonstration :12:0 could not: REG-8 and REG-16 show registry ownership and taxonomy ownership FOLLOWING authority-boundary structure (alignment), while REG-14/REG-15 show the meaning plane's content (ontology, taxonomy, canonical meaning) is topology-independent (non-derivation). REG-18 shows registry architecture exists and is complete as a determination without federation — the meaning plane does not wait on topology's periphery.

c. The tension is accordingly ADOPTED as a standing binding constraint on all remaining F:12 work and all F:13 conformance work: **registry posture aligns with (never derives from) the authority-boundary topology DT-1/DT-2/DT-6; meaning-plane content is topology-independent.**

**Authority statement (axis test):** satisfied by REG-10's consolidated statement (d3 §1). No change to where authority lives or does not live.

---

## 6. F12-RFC-REG-01 Disposition (RG-12-4-F; AC-12-4 supplementary)

```text
DISPOSITION (recommended):  PARTIALLY DISCHARGED — RECLASSIFIED.
                            Concern remains IDENTIFIED · DEFERRED ·
                            NON-BLOCKING; NOT closed by this work unit.
                            Closure remains an Authority act (AD-CLOSE-1
                            / SD-CLOSE-2 lineage).
Instrument:                 Ratified ADR-0158/ADR-0159 doctrine +
                            :12:1..:12:4 determination estate.
Residual routing:           Live capability areas → :12:5, :12:6,
                            :12:7, :12:8, F:13 (itemised below).
```

**Capability-area accounting.** F12-RFC-REG-01 records seven missing capability areas. Their postures after :12:1..:12:4:

| # | Capability area | Posture after :12:4 |
|---|---|---|
| 1 | Registry Federation | **Determination estate prepared** — registry architecture determined as federation-independent (REG-18); clean input estate enumerated for :12:6; ADR-0159 D-7/D-8/D-9 ratified constraints available. Federation itself remains undetermined — :12:6. |
| 2 | Registry Families | **Determined** — families EXIST as governance constructs (REG-6); authority model determined (REG-7); ADR-0158 ratified. |
| 3 | Taxonomy Architecture | **Determined at the intra-Lattice plane** — layering (REG-14), canonical admission (REG-15), ownership model (REG-16). Cross-estate class assignment → :12:5. Scheme enumeration deferred to F:13 (REG-17). |
| 4 | Cross-Registry Discovery | **Framed, undetermined** — DM-10 posture (cross-fabric discovery only via Knowledge Exchange) and REG-4 provide the architectural frame; discovery protocols remain :12:6. |
| 5 | Cross-Estate Registry Relationships | **Routed** — :12:5 (collaboration boundary layer) with federation-layer aspects to :12:6. Undetermined. |
| 6 | Registry Authority Delegation | **Narrowed, residual open** — REG-10/REG-11 establish the exercise-point model and authority/trust separation; mandate-declaration mechanics remain TR-10 residual → :12:5/:12:7/GOV. |
| 7 | Lattice ↔ Chorais Registry Interoperability | **Undetermined** — routed to :12:5 (boundary layer) and F:13 (interoperability realisation); outside intra-Lattice registry architecture. |

**Recommended posture.** The concern is no longer an undifferentiated "federation" bundle: areas 2 and 3 are determined, area 1 is prepared with a ratified constraint estate, and areas 4–7 carry explicit named routes. The Authority is invited to RECLASSIFY F12-RFC-REG-01 from "deferred concern routed to the F:12 review domain" to "partially discharged; residual routed" in a subsequent act — or to hold the concern open until :12:5/:12:6/:12:7 conclude and close it once at :12:8. Both postures are consistent with this record; the latter avoids interim register churn and is the commission's preferred recommendation.

**Restriction compliance:** no closure of the concern occurs here; no pause is lifted; the deferred-concern record is not mutated.

---

## 7. AC-4 Disposition — Registry Architecture Aligns Cleanly with Authority Topology

```text
DISPOSITION (recommended):  DISCHARGED.
Instrument:                 REG-8, REG-10, REG-16 + TR-3 adoption
                            (§5 above).
```

**Basis.** AC-4 (AUTHORITY-ECOS-F-12-1-REVIEW-01 §9) recorded "Registry architecture aligns cleanly with authority topology" as UNPROVEN, routed to :12:4. The :12:4 estate discharges it: ownership alignment is proven structurally (REG-8 domain-ownership default; REG-16 taxonomy ownership follows authority); authority alignment is proven by the axis test (REG-10 — the registry is an exercise point, never an authority surface); alignment-not-derivation is adopted as the governing constraint (§5). No downstream work unit may treat AC-4 as unproven; none may treat it as licence for registry-plane authority creation (REG-10 prohibitions stand).

**Note:** AC-1 (TR-1 remainder) and AC-5 (positive authority attribution without reintroducing C-3) remain OPEN and route onward (:12:7; :12:5/:12:7) — unchanged by :12:4 except for REG-12's material narrowing of TR-10 at the registry layer.

---

## 8. TR-5 Evidence Recovery Note (obligation from :12:0-d5)

```text
TR-5 posture after :12:4:  Evidence recovery PERFORMED; doctrine
                           discharged; records-hygiene flag REMAINS.
```

TR-5 recorded that the family-ownership inventory had the weakest evidence trail in the estate (unrecorded act statement; "flag, don't adopt silently"). :12:4's response:

a. **Doctrine discharge (complete).** ADR-0158 (ratified 2026-11-26) now carries the family doctrine on a ratified footing: D-1 two-sense reconciliation, D-5 families own nothing, D-6 TM-1 delegated definition authority only. The ownership determinations of this work unit (REG-8) rest on the ratified ADR, not on the unrecorded statement.

b. **Unrecorded act statement (flag remains).** The historical contract-register ownership assertion referenced by AUTH-01 still lacks a recorded authority basis. This is a GOV records-hygiene matter, not an architectural one. **Flag recorded for Authority attention: the pre-F:12 family-ownership act statement should be either located-and-registered or formally superseded by ADR-0158's doctrine in a GOV records action.** No F:12 record adopts the unrecorded statement.

c. TR-5 itself remains an open tension register entry until an Authority act dispositions it; this record provides the evidence basis for that act.

---

## 9. Consolidated Disposition Table (AC-12-4-6..9)

| Item | Recommended disposition | Classification confirmation | Residual route | Closure instrument |
|---|---|---|---|---|
| C-4 | RECLASSIFIED | T-3 primary confirmed; T-1 residual genuine | Cross-estate taxonomy assignment → :12:5 | Authority act accepting this record |
| C-5 | RESOLVED-BY-LAYERED-OWNERSHIP-MODEL | T-3 | None (registry plane) | Authority act accepting this record |
| C-9 | RESOLVED-BY-RETIREMENT | FALSE contradiction (T-7/T-2) confirmed | None | Authority act accepting this record |
| TR-3 | ADOPTED as binding constraint | Tension → constraint | None | Authority act recording adoption |
| F12-RFC-REG-01 | PARTIALLY DISCHARGED / RECLASSIFIED | Deferred concern | :12:5, :12:6, :12:7, :12:8, F:13 | Authority act (held or interim) |
| AC-4 | DISCHARGED | Assumption | None | Recorded in Authority review |
| TR-5 | Doctrine discharged; flag remains | Tension (evidence) | GOV records action | Authority act |

---

## 10. Restriction Compliance

No federation determination (federation input estate enumerated at REG-18 for :12:6; ADR-0159 content consumed as ratified input only), no mesh determination (:12:7), no implementation, no collaboration-boundary determination (C-4 residual and F12-RFC-REG-01 areas 5/7 routed, not determined), no pause lifted, no Register mutation, no contradiction silently removed (all dispositions are recommendations pending Authority acts per AD-12-0-R2), DT-1/DT-2/DT-6 unviolated.
