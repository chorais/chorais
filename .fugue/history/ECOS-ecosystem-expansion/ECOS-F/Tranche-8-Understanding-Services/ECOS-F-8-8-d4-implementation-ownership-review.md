# ECOS-F:8:8 — D-4 Implementation Ownership Review

> Work unit: **ECOS-F:8:8** — Specification Sufficiency & Realisation
> Readiness Review (review commission). Commission:
> **AUTHORITY-ECOS-F-8-8-COMMISSION-01** (verbatim at this directory:
> `ECOS-F-8-8-commission-authority-act.md`). Date: 2026-11-27.
>
> **REVIEW COMMISSION — REVIEW ONLY.** This deliverable performs
> assessment only: it implements no runtime machinery and no
> Understanding capability; it alters no replay, trust or provenance
> doctrine, no Registry Architecture, no accepted ECOS-F:8 output, no
> ADR and no D-CON register (commission §6). Settled authority
> positions are consumed by citation, never reinterpreted. It scopes
> nothing implicitly: ownership transfers and pathway selections are
> recommendations for Authority determination only.
> **D-4-specific disclaimer:** every ownership attribution below is a
> citation-grounded recommendation, never an assignment; no work
> package is opened, no charter is amended, and no obligation is
> transferred by this deliverable. Where an obligation has no recorded
> owner, that fact is surfaced for Authority disposition, not resolved
> here.

---

## 1. Commission question answered

This deliverable answers commission §4 **Q4** ("What implementation
obligations remain outstanding? — Produce a definitive catalogue of
Unrealised Understanding Capability, if any exists") and **Q5** ("Where
does implementation ownership reside?"). It serves acceptance criteria
**AC-8-8-3** (Implementation obligations catalogued) and **AC-8-8-4**
(Implementation ownership determined), the formal criteria **C-4**
(Implementation ownership assessed explicitly) and **C-5** (No scope
aggregation performed implicitly), and success conditions **S-2**
(Any implementation gap is identified) and **S-3** (Implementation
ownership is explicit) (commission §7, §8).

## 2. The realisation baseline (verified, consumed by citation)

The evidence base for the realisation state is settled in the accepted
record and is restated here only as consumed posture, not re-derived:

- **ECOS-F:8 amended zero code files.** AUTHORITY-ECOS-F-8-CONSUMPTION-
  WAVE-REVIEW-01 RF-8 (L169–183): "ECOS-F:8 amended zero code files",
  Lattice remains at certified commit 68f3ae6, Registry Architecture
  byte-for-byte unchanged, ECOS-F:8 activity confined to governance
  artefacts and programme records — "consistent with the tranche's
  integration-first and specification-first posture."
- AUTHORITY-ECOS-F-8-6-REVIEW-01 §5 (L377): "No code implementation has
  been authorised or accepted under ECOS‑F:8."
- :8:5 execution record §4 (grade discipline): "All replay evidence is
  specification-grade; behavioural demonstration is recorded as
  :8:5(demonstration)/:8:6/:8:8/:8:V-01 obligations only."
- :8:7 review RF-9 (L185–192): the Authority accepted :8:7's explicit
  limitation "that behavioural demonstration of replay and boundary
  obligations remains future work."
- The certified Lattice estate is REGISTRY-ARCHITECTURE output:
  ADR-0151..ADR-0159, D-CON-1/2/3, contracts register Revision 14,
  Registry Seam `seam.go`. :8's deliverables specify *consumption* of
  that estate; they contain no implementation.

**Independent Lattice check (read-only, this review).** A grep of
`/Users/calum.shaw-mackay/dev/lattice` for "understanding"/"engram"
confirms the certified estate contains:

- `FA-UNDERSTANDING-EVENT` and `FA-ENGRAM` as **field-level implemented
  contract classes** of the Chorais-era FA knowledge family
  (`lattice/contracts/families/fa-knowledge.yaml`, `FA-UNDERSTANDING-EVENT`
  entry at L1064+; generated Go types in
  `lattice/internal/contract/gen/latticecontracts_gen.go` L218+, L975+;
  validator fixtures per `lattice/docs/contracts/generated/manifest.md`).
- **No understanding production machinery.** No code outside generated
  contract types exercises, produces, persists, replays or consumes
  Understanding Events; `lattice/internal/behaviour/collection.go`
  explicitly *excludes* Understanding Events from membership surfaces.
- **No `ecos/understanding` namespace** exists anywhere in the estate.
- The contract file itself records the exclusion posture:
  `fa-knowledge.yaml` header (L10–14) — "Relationships, Collections,
  Understanding are standing pauses"; Perspective deferral notes
  (L708–712, L843–859) — "Understanding surface is a standing pause
  (TA-01 D-7 exclusion); deferral is recorded, never silently lapsed."
- The "Understanding Provider" exists only as a `StructuredRecord`
  *field* on the event contract (`fa-knowledge.yaml` L1136+; ADR-0123
  D-6) — a provenance-grade identity slot, not a provider framework.

The historical FA classes are not the ECOS-F:8 Understanding Artefact
class (SP-1/SP-2: namespace `ecos/understanding`, artefact class per
AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01); their field-level contract
grade does not constitute realisation of any accepted ECOS-F:8
capability.

## 3. Q4 — Catalogue of Unrealised Understanding Capability

Five unrealised obligations exist. Each is stated with its record basis;
none is realised in the certified estate today.

| ID | Unrealised obligation | Record basis | Current state |
|---|---|---|---|
| **UUC-1** | **Understanding Artefact realisation** — realised capability to create, persist, admit, inspect, replay and consume Understanding Artefacts of the accepted class (commission Q3's six instantiation capabilities) | Wave review RF-8 (zero code files); :8:6 review §5 (no code authorised or accepted); lattice check §2 above (no machinery, no `ecos/understanding` namespace) | **Specified only.** The full specification estate (:8:0..:8:7, SP-1..SP-7, INV-8-1..8-29, B-1..B-5, R-1..R-6) describes the class, its admission, provenance, trust, replay and boundary behaviour; no instance of it can exist in the certified estate |
| **UUC-2** | **Behavioural evidence production** — the M6-10 replay corpus (**E-1..E-5**, adopted :8:5 review AD-7) and the M6-10 Engram-boundary corpus (**EB-1..EB-8**, adopted :8:6 review AD-6) | :8:5 D-7 §5 ("Replay evidence produced — **Obligation recorded** — behavioural demonstration grade"); :8:6 D-7 §6 (same for EB-1..EB-8); :8:5 review AB-3 (replay behaviour "remains a future demonstration obligation under :8:8 and :8:V-01") | **Defined, unproduced.** Both evidence halves are requirement-grade; no corpus exists |
| **UUC-3** | **Certified-grade re-realisation of demonstration machinery** (AP-6) — the demo digest/persist machinery and 159-trace corpus are patterns; the certified M6-10 corpus must be re-realised in :8:5/:8:6/:8:8 scope at certified grade under D-CON-1 stage discipline | :8:5 D-7 §4 item 1; :8:6 D-7 §5 item 1; :8:0 D-7 §2 (AP-6 caveat consumed by both) | **Obligation recorded.** No certified-grade machinery exists |
| **UUC-4** | **Certification-evidence assembly** — the original :8:8 activity (assembly of the CP4-C1..C8 floor re-demonstration + Understanding Capability Extension component, M6-9 three-provider equivalence preserved) | :8:6 review §6 successor direction (L395–417): :8:8 "shall consume E‑1..E‑5 replay evidence, EB‑1..EB‑8 boundary evidence, accepted … baselines"; :8:1 D-7 §4 ("no claim made by the matrix — :8:8 assembles, :8:V-01 validates") | **Not executed.** This commission re-scoped :8:8 as a review (commission §1, §5); the assembly activity "as such is therefore not yet executed" |
| **UUC-5** | **Understanding provider framework** (F9-FC6 / F6-FC1 / F6-FC2, ACA-11) — the supply-side architecture for understanding providers | ACA-11 O1 R-2: "Understanding layer is structure without supply — no standard strategies, no provider framework … **OUTSTANDING** — unchanged"; ACA-11 O6: "F6-FC1/FC2, F9-FC6 (Understanding supply side) … Architecture Authority via provider-architecture candidate commissioning"; ECOS-F:8 DECOR §5 risk row (L143–149): "Understanding provider ownership is unowned"; realignment report §2.4: "understanding provider framework unowned (F9-FC6) … **Confirmed still open**" | **Unowned and unrealised.** Recorded as an ED candidate; no owner; never explicitly assigned to any ECOS-F tranche |

**Boundary notes (catalogue exclusions).** RE-EVALUATE (BC-6) is *not*
an unrealised Understanding capability — it is routed to ECOS-F:9 by
name (work-package-definition §5; reformulation §3.2; completion path
§2) and belongs to :9's chartered scope, not this catalogue. The
thirteen standing pauses gate separate deferred capability (:12), not
Understanding Artefact realisation (GC-7/BC-8: no :8 work lifts pauses).
Serialisation format is deliberately *not* an obligation of the
accepted estate (semantic-only posture, RC-3; ADR-0157 D-11 — see D-5).

**F9-FC6 scope flag (Authority disposition required).** UUC-5 is
in scope of this catalogue to the extent that any realisation of the
Understanding Artefact class which exercises producing Understanding
Events encounters the provider-framework question (M6-9 three-provider
equivalence must be preserved in evidence, DP-5-5-e / E-5). The concern
is *recorded but never explicitly assigned* (PART-II-LATTICE-RECONSTRUCTION-01
§3 F:8 operational assumptions; :8 context review §5). This review does
not assign it; it flags that the Authority must disposition F9-FC6
before or during any realisation pathway (see D-6).

## 4. Q5 — Implementation ownership assessment

Ownership is assessed per obligation against the ratified tranche
ladder and charters of record. **Every attribution below is a
RECOMMENDATION for Authority determination (C-5; commission §9).**

| ID | Recommended owner | Basis in the record | Contradictory ownership considered |
|---|---|---|---|
| **UUC-1** (class realisation) | **ECOS-F:8** — via a further Authority-commissioned ECOS-F:8 work unit (:8:9+ realisation) or an Authority-amended successor scope | M-6 ("Understanding realised") is assigned to :8 by the ratified baseline (P-01 D-1/D-2 via PART-II-LATTICE-RECONSTRUCTION-01 §2); :8's revised closure criteria require the artefact class realised and "admitted through the mapped admission surface" with "M-6 achieved" and certification extended from CP-4 (TRANCHE-REFORMULATION-01 §3.1); commission §8 S-6 itself contemplates ":8:9+ realisation work"; D-CON-1 realisation activity is authority-commissioned (pattern: :8:0 D-5 RC-A — "New Realisation Activity under D-CON-1, authority-commissioned") | Transfer to :9 is *not* supported: :9's reformulated charter is RE-EVALUATE + lifecycle machinery **consuming** understanding outputs (reformulation §3.2; completion path §2 F:8→F:9 mandatory edge) — it presupposes the outputs exist. Runtime/lifecycle machinery is expressly barred from :8 (WPD §5 EX-2..EX-4), but artefact-class realisation is not runtime/lifecycle work — see the clarification flag below |
| **UUC-2** (evidence corpora) | **ECOS-F:8** — the evidence models name the production sites: ":8:5/:8:8 scope" and ":8:6/:8:8 scope" at certified grade (:8:5 D-7 §4; :8:6 D-7 §5); the dependency chains DP-5-1..DP-5-5 and DP-6-1..DP-6-5 are adopted as governing and binding on successor :8 work (:8:7 review AD-7, AD-8) | Same tranche-level basis as UUC-1: M6-10 is an :8 milestone; the M6 family is the tranche's certification extension of the CP4 floor | :9 has no M6-10 obligation and no adopted dependency chain for it |
| **UUC-3** (certified-grade machinery) | **ECOS-F:8** (same work units as UUC-2) | AP-6 consumption posture in both evidence models binds re-realisation to ":8:5/:8:6/:8:8 scope" | — |
| **UUC-4** (evidence assembly) | **ECOS-F:8** — as the originally anticipated :8:8 activity or a re-commissioned assembly work unit, whichever form the Authority selects | :8:6 review §6 and :8:7 review §5 both direct :8:8 Certification Evidence Assembly as the next stage after :8:5/:8:6; the assembly itself was displaced only by this review commission's re-scope | — |
| **UUC-5** (provider framework, F9-FC6) | **Unowned — requires explicit Authority disposition.** If realisation proceeds inside :8 (Path B, see D-6), the natural disposition is a provider-architecture candidate commissioning inside the realisation work unit's scope, per ACA-11 O6/Q5 ("commission as provider-architecture candidate when Understanding build begins"); provider *onboarding* remains excluded (GC-11/BC-5; :8 DECOR risk row distinguishes framework ownership from onboarding) | ACA-11 O1 R-2, §9, O6, Q5; PART-II §3 F:8 operational assumptions ("owned somewhere in ECOS-F (later found unowned — F9-FC6)"); :8 DECOR §5 risk; :8 context review §5 | Neither :8's charter nor :9's reformulated charter records ownership; leaving it unowned through realisation would leave M6-9 equivalence evidence (E-5/EB evidence provider-independence) without an owner of record |

**Authority clarification item (EX-2..EX-4 boundary).** :8's
non-objectives bar "runtime/lifecycle, platform-surface or
repository-operations work (EX-2..EX-4)" (WPD §5). Artefact-class
realisation is record-capability work (construction, admission,
carriage, replay of a governed record class), not runtime/lifecycle
machinery — but the boundary deserves an explicit Authority ruling in
any :8:9 commission, so that realisation cannot be read as implicit
scope aggregation of runtime work (C-5). This review expresses no
ruling; it flags the clarification as an implementation prerequisite
(catalogued in D-6 §7).

**BRIEF watch item (runtime scope-aggregation risk).** The reformulated
:9 scope records the BRIEF watch item — "explicit acceptance boundaries
recorded (BRIEF watch item — scope-aggregation risk)" (reformulation
§3.2; PART-II §3 F:9 operational assumptions: "runtime attracts adjacent
responsibilities; scope aggregation risk high"). Transferring
understanding realisation into :9 would exercise exactly this risk
surface; it is the strongest structural argument against Path C (D-6).

## 5. Summary determination (recommendation posture)

1. **Unrealised Understanding Capability exists** (UUC-1..UUC-4 as the
   realisation/evidence complex; UUC-5 as an unowned supply-side
   concern). "Specified and realised" does **not** hold for any accepted
   ECOS-F:8 capability (AC-8-8-3 input; the realisation matrix detail is
   D-2's subject under this commission).
2. **Ownership of UUC-1..UUC-4 resides with ECOS-F:8** by the ratified
   milestone assignment (M-6), the tranche's closure criteria, the
   evidence models' own production-site designations, and the adopted
   dependency chains — exercised as Authority-commissioned :8:9+
   realisation work (S-6 posture), never self-opened.
3. **UUC-5 (F9-FC6) has no owner of record** and requires an explicit
   Authority disposition before or during any realisation pathway.
4. Nothing in this deliverable transfers, opens or aggregates scope
   (C-5); all attributions are recommendations for Authority
   determination (commission §9).

## 6. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-3 Implementation obligations catalogued | **SATISFIED (recommendation-grade)** | §3 catalogue UUC-1..UUC-5, each with record basis and current state; boundary exclusions recorded |
| AC-8-8-4 Implementation ownership determined | **SATISFIED (recommendation-grade)** | §4 per-obligation ownership table with record basis and contrary ownership considered; §5 summary; all attributions marked RECOMMENDATION — AUTHORITY DETERMINES |
| C-4 Implementation ownership assessed explicitly | **SATISFIED** | §4 table — explicit per obligation, including the unowned case (UUC-5) |
| C-5 No scope aggregation performed implicitly | **SATISFIED** | §1, §4, §5 — no transfer executed; EX-2..EX-4 boundary flagged for explicit ruling rather than assumed; F9-FC6 flagged, not assigned |
| S-2 Any implementation gap is identified | **SATISFIED** | §3 (UUC-1..UUC-4 = the gap complex) |
| S-3 Implementation ownership is explicit | **SATISFIED** | §4–§5 |

*End of D-4.*
