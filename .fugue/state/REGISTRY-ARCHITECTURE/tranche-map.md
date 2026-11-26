# REGISTRY-ARCHITECTURE — Tranche Map

> Working State (Governance Core §8). Operational artefact created by
> `programme-open` Phase 9 on 2026-11-25. Derived from
> `.fugue/history/REGISTRY-ARCHITECTURE/programme-map.md`. May evolve during
> programme execution; not a completion artefact.

> **Regeneration note (A3, RA-FED:5 Opening Sequence, 2026-11-25):** this
> map was regenerated under the Authority's A3 determination — the
> previous version carried stale rows (RA-TAX:2 OPENED; RA-REL:3 and
> RA-API:4 NOT OPENED) reflecting working-state updates missed at three
> tranche transitions. The Authority determined this a Working-State
> Drift and approved regeneration under No Silent Correction — Preserve
> Evidence / Record Drift / Record Correction Point. Every corrected entry
> carries the annotation "Working-state update missed at transition;
> corrected during RA-FED:5 opening." Drift record:
> `tranche-open-report.md` (this state domain).

---

## Topology

Designators per AD-REGISTRY-ARCHITECTURE-A1 (TRANCHE DESIGNATORS):
architecture-centric identifiers, sequentially compatible. They supersede
the determination's generic `RA:1..RA:5` labels; scope and sequence
unchanged.

| Tranche | Name | Outputs | Acceptance focus | Status | Opening act |
|---|---|---|---|---|---|
| RA-CORE:1 | Registry Core | `registry-core-v1.md` · `registry-object-v1.md` · `registry-identity-v1.md` · `registry-architecture-corpus-review-v1.md` | Registry exists independent of any implementation | CLOSED | OPENED 2026-11-25 (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1`; opening act RA-1-COMMISSION-01); CLOSED 2026-11-25 (closure authority AD-RA-CORE-1-REVIEW-01 §7 — COMPLETE / closure approved; closure record: `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/closure-record.md`; state evidence preserved: `RA-CORE-1/state/`) |
| RA-TAX:2 | Registry Taxonomy | `registry-taxonomy-v1.md` · `registry-family-v1.md` · `registry-type-v1.md` | Registry families, types and allocation rules fully defined | CLOSED | OPENED 2026-11-25 (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2`; opening act RA-TAX-2-COMMISSION-01 + Phase 3 interview grants A1/A2/A3 — interview: `programme-history/AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`; records: `RA-TAX-2/`); CLOSED 2026-11-25 (closure authority AD-RA-TAX-2-CLOSURE-01 — FM-7/TY-8 established). Working-state update missed at transition; corrected during RA-FED:5 opening |
| RA-REL:3 | Registry Relationships | `registry-relationships-v1.md` (programme-map estimate; actual commissioned deliverables D-8/D-9/D-10 recorded in `RA-REL-3/`) | Relationship model stable and internally coherent | CLOSED | OPENED 2026-11-25 (opening basis: TRANCHE COMMISSION RA-REL:3 — direct commission, no separate opening-interview cycle); CLOSED 2026-11-25 (closure authority AD-RA-REL-3-CLOSURE-01 — RL-M/RF-2/AD-1 established; records: `RA-REL-3/`). Working-state update missed at transition; corrected during RA-FED:5 opening |
| RA-API:4 | Registry APIs | `registry-api-v1.md` (programme-map estimate; actual commissioned deliverables D-11/D-12/D-13 recorded in `RA-API-4/`) | Implementation-neutral contract established | CLOSED | OPENED 2026-11-25 (opening basis: TRANCHE COMMISSION RA-API:4 — direct commission, no separate opening-interview cycle); CLOSED 2026-11-25 (closure authority AD-RA-API-4-CLOSURE-01 — AP-M/CAP-1/CMP-2/INV-2/INV-4 established; records: `RA-API-4/`). Working-state update missed at transition; corrected during RA-FED:5 opening |
| RA-FED:5 | Registry Federation | `registry-federation-model-v1.md` (D-14) · `registry-discovery-model-v1.md` (D-15) · `registry-convergence-model-v1.md` (D-16) — per RA-FED-5-COMMISSION-01 §11; supersedes the programme-map outputs estimate (`registry-federation-v1.md` etc.), difference recorded, not silently overwritten; plus `registry-trust-model-v1.md` (D-17 — ACCEPTED AS COMMISSION EXTENSION, AD-RA-FED-5-SUBMISSION-01 WF-TR1) | One Logical Registry Surface · Across Many Nodes · Across Many Implementations | CLOSED | OPENED 2026-11-25 (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-FED-5`; opening basis: TRANCHE COMMISSION RA-FED:5 §14 COMMENCED — direct commission, no separate opening-interview cycle; opening parameters + A3 drift correction approved 2026-11-25; records: `RA-FED-5/`); CLOSED 2026-11-25 (closure authority AD-RA-FED-5-CLOSURE-01 §17 — FED-1/FED-2/FED-4/DIS-5/CON-2/TR-2/FR-CAN-1/TR-LAYER-1 ADOPTED; REGISTRY FEDERATION ESTABLISHED; submission review AD-RA-FED-5-SUBMISSION-01; reconciliation RA-FED:5-RF-1-RF-2-RECONCILIATION-01 resolved RF-1/RF-2; closure record: `RA-FED-5/session-log.md` §7/§8; programme state: POST-PROGRAMME) |
| RA-ADR:1 | Registry Adoption ADR Discovery | `adr-catalogue-01.md` (D-ADR-1 — ADR inventory, scope, dependencies, ownership, sequencing, readiness) | Complete adoption map for the Registry Architecture; which ADRs are required before what they contain | OPENED | OPENED 2026-11-25 (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-ADR-1`; opening basis: TRANCHE COMMISSION RA-ADR:1 §13 "Architecture Adoption COMMENCED" — direct commission, no separate opening-interview cycle; first tranche of the Architecture Adoption phase per AD-PRR-01-01 §7; predecessor event: post-programme PRR-01 ruling, not a tranche closure; opening record: `RA-ADR-1/session-log.md` §1; commission: `programme-history/AUTHORITY-RA-ADR-1-COMMISSION-01.md`); CLOSED 2026-11-25 (submission review AD-RA-ADR-1-SUBMISSION-01 — D-ADR-1 ACCEPTED, inventory/sequencing/ownership ADOPTED, ADR-RES-02 CONFIRMED WAVE 1; closure authority AD-RA-ADR-1-CLOSURE-01 §7 — COMPLETE; ADR Catalogue ESTABLISHED; closure record: `RA-ADR-1/session-log.md` §2/§3) |

## Sequencing Notes

- Tranches proceed sequentially (RA-CORE:1 → RA-FED:5). RA-CORE:1's corpus
  review (`registry-architecture-corpus-review-v1.md`) is the single
  authoritative input set for the remainder of the programme
  (AD-REGISTRY-ARCHITECTURE-OPEN-01 §9A; CC-1).
- No tranche opening is authorised by programme-open. Each tranche requires
  its own authority commission. RA-CORE:1 was opened 2026-11-25 under
  RA-1-COMMISSION-01 (Phase 3A-confirmed) and CLOSED the same day under
  AD-RA-CORE-1-REVIEW-01 §7 (closure transition executed by
  `fugue-tranche-closure` v1.1 after `fugue-reconcile` v1.3: 12 RECORDED /
  15 DEFERRED routed / 0 unresolved).
- RA-TAX:2 was opened and closed 2026-11-25 (FM-7/TY-8 established;
  AD-RA-TAX-2-CLOSURE-01). RA-REL:3 was opened and closed 2026-11-25 by
  direct commission (RL-M/RF-2/AD-1 established; AD-RA-REL-3-CLOSURE-01).
  RA-API:4 was opened and closed 2026-11-25 by direct commission
  (AP-M/CAP-1/CMP-2/INV-2/INV-4 established; AD-RA-API-4-CLOSURE-01).
- Pre-commission federation groundwork filed 2026-11-25 and binding on
  RA-FED:5: OC-01/OC-01A/OC-01B (opening constraints), PRE-1/PRE-2/PRE-3
  (framing papers), RA-FED-5-AGENDA-01 (planning guidance),
  RA-FED-5-CRI-1-RULING-01 (FR-CRI-1 locality ruling). All recorded at
  `programme-history/` and in `prior-tranche.md`
  §Post-Closure Authority Activity.
- RA-FED:5 was opened 2026-11-25 under TRANCHE COMMISSION RA-FED:5 §14
  (COMMENCED) with Authority-approved opening parameters (TIER-2 charter
  provenance; A1 "No Pause Required"; DECOR anchor
  `DECOR-REGISTRY-ARCHITECTURE.RA-FED-5`; A3 working-state drift
  correction). All four deliverables (D-14/D-15/D-16 + extension D-17)
  were filed SUBMITTED 2026-11-25, accepted at Submission Review
  (AD-RA-FED-5-SUBMISSION-01; D-17 as commission extension), the two
  routed reconciliation items were resolved by
  RA-FED:5-RF-1-RF-2-RECONCILIATION-01 (FR-CAN-1 canonical failure
  registry; TR-LAYER-1 layered trust), and the tranche was CLOSED by
  AD-RA-FED-5-CLOSURE-01 §17. **The programme is now
  POST-PROGRAMME** — five tranches CLOSED, five architectural layers
  Established. The next authority event is the **Programme
  Reconciliation Review**; CRI-1 and CRI-2 remain RECORDED, DEFERRED
  and were not dispositioned by the closure (§15).
- CRI-1 (Registry Locality & Resolution) and CRI-2 (Lattice Validation)
  remain RECORDED, DEFERRED; RA-FED:5 may analyse locality but may not
  disposition CRI-1 (FR-CRI-1).
- **Update 2026-11-25 (PRR-01 executed and ruled — AD-PRR-01-01):**
  the Programme Reconciliation Review was executed (findings:
  `.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md`;
  execution record: `PRR-01/prr-01-execution-record.md`; agenda filed
  verbatim as `programme-history/AUTHORITY-PRR-01.md`) and ruled:
  **CRI-1 RESOLVED** (authority local; authoritative declared state
  authoritative at source; visibility federates; resolution consults
  authority; trust local; residuals routed to ADR scope) — this
  supersedes the DEFERRED status recorded above, which is preserved as
  history; **CRI-2 PARTIALLY VALIDATED** (architecture level; full
  validation = CRI-LT-1 execution); **ED-29 SUBSTANTIALLY EXPLAINED**
  and **ED-30 PARTIALLY RESOLVED**, future-concern status retired with
  residue to ADR scope (future-concern-register updated per its change
  rules); single logical surface **ARCHITECTURALLY ACHIEVABLE**
  (empirical validation deferred to CRI-LT-1). Architecture Discovery
  is COMPLETE; the programme enters **ARCHITECTURE ADOPTION**.
  ADR sequencing per ARM-01 — Wave 1: ADR-ID-01 (Identity),
  ADR-ADDR-01 (Addressability), ADR-RES-01 (Resolution); Wave 2:
  ADR-FED-01 (Federation), ADR-DISC-01 (Discovery), ADR-TRUST-01
  (Trust); Wave 3: ADR-FAM-01 (Family Governance), ADR-FAM-02 (Family
  Federation); Mesh Participation PARTIAL/P3 and IA-09 Re-Evaluation
  PREMATURE. The **AP-M/INV-2** precedence-overlay reconciliation is
  commissioned as an explicit authority activity — no silent migration
  permitted (registered as ED-33 in the future-concern register). The
  **CRI-LT-1 Validation Plan** (Stages 1–5) is recorded in
  AD-PRR-01-01. Next authority event: Wave 1 ADR authoring
  (ADR-ID-01/ADR-ADDR-01/ADR-RES-01).
- **Update 2026-11-25 (RA-ADR:1 opened):** TRANCHE COMMISSION
  RA-ADR:1 (APPROVED TO COMMENCE, §13) opened the first tranche of
  the **Architecture Adoption** phase. RA-ADR:1 converts adopted
  doctrine into a governed ADR inventory — deliverable D-ADR-1
  `adr-catalogue-01.md` — answering "which ADRs are required?"
  before "what should they contain?". Non-purpose binding: no
  implementations, no runtime designs, no doctrine rewrite, no
  reopened tranches, no CRI-LT-1 resolution except dependency
  identification. The catalogue shall evaluate eight mandatory
  domains and thirteen §9 inventory proposals, classify every ADR
  READY/PARTIAL/PREMATURE with traceable doctrine, and account for
  every PRR-01 routed item (ED-29 residuals, ED-30 residuals,
  ED-33). Opening was a clean direct-commission transition — no
  working-state drift (unlike the A3 correction at RA-FED:5
  opening). Next authority event: **RA-ADR:1 Submission Review**.
- **Update 2026-11-25 (RA-ADR:1 submission review complete):**
  AD-RA-ADR-1-SUBMISSION-01 accepted D-ADR-1 (`adr-catalogue-01.md`
  — RA-ADR-1/), adopted the 10-ADR inventory and the Wave 1–3
  sequencing, CONFIRMED ADR-RES-02 in Wave 1 (catalogue
  recommendation accepted; the reconciliation outcome remains an
  explicit Authority decision — the ADR captures, analyses and
  documents it), adopted the ownership structure (doctrine=Authority;
  authoring=Architecture Adoption; implementation=future alignment
  and validation activities), found all eight acceptance criteria
  SATISFIED, and determined RA-ADR:1 SUCCESSFUL — **ADR Catalogue
  ESTABLISHED**. The catalogue is the governing inventory for
  subsequent ADR authoring: scope derives directly from it
  (commission §12). Architecture Adoption remains ACTIVE. Next
  authority event: **ADR-ID-01 Commission** (Wave 1 begins with the
  Registry Identity Model ADR).
- **Update 2026-11-25 (RA-ADR:1 CLOSED):** AD-RA-ADR-1-CLOSURE-01
  §7 closed the tranche — RA-ADR:1 COMPLETE, ADR Catalogue
  ESTABLISHED. Authority adopted ARM-01 and the Wave 1–3
  sequencing (ADR-RES-02 confirmed Wave 1). ADR Discovery is
  COMPLETE; **ADR Authoring COMMENCES** upon commissioning of
  the first Wave 1 ADR. Architecture Adoption remains ACTIVE.
  Same day, ADR-ID-01-COMMISSION-01 (APPROVED TO COMMENCE)
  authorised the Discover → Analyse → Draft sequence for the
  first Wave 1 ADR — **ADR-ID-01 Registry Identity Model**
  (deliverables D-ID-1/D-ID-2/D-ID-3; mandatory questions
  IQ-1..IQ-6; acceptance AC-ID-1..AC-ID-8). Next authority
  event: **ADR-ID-01 Submission Review**.

## Prior Tranche

RA-FED:5 — Registry Federation — CLOSED 2026-11-25
(AD-RA-FED-5-CLOSURE-01 §17). Authoritative reference:
`prior-tranche.md` (this state domain, regenerated at RA-FED:5 closure;
now serving the Programme Reconciliation Review). Deliverables
D-14/D-15/D-16 ACCEPTED, D-17 ACCEPTED AS COMMISSION EXTENSION
(`RA-FED-5/session-log.md` §6/§7/§8). Adopted doctrine FED-1/FED-2/
FED-4/DIS-5/CON-2/TR-1..TR-3/FR-CAN-1/TR-LAYER-1 binds all future
Authority action. CRI-1/CRI-2 remain RECORDED, DEFERRED.

(Predecessor reference: RA-API:4 — Registry API Architecture — CLOSED
2026-11-25, AD-RA-API-4-CLOSURE-01 §13; `prior-tranche.md` as
regenerated at that closure served as the inter-tranche reference and
TIER-2 charter substitute consumed at RA-FED:5 opening.)

*Tranche map updated 2026-11-25 at RA-FED:5 closure (`fugue-tranche-closure`
flow, RA-TAX:2-precedent shape — recorded in `RA-FED-5/session-log.md`
§8): RA-FED:5 row OPENED → CLOSED with closure authority and adopted
doctrine; programme marked POST-PROGRAMME. The A3 regeneration note
above (RA-TAX:2/RA-REL:3/RA-API:4 corrections) is preserved verbatim as
a correction record. Prior map content preserved in this file's
history; no authority record edited.*

*End of tranche map.*
