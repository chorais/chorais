# ECOS-F:8:8 — D-3 Understanding Implementation Assessment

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
> positions are consumed by citation, never reinterpreted. Any
> constitutional ambiguity encountered is routed, not resolved.
> This assessment evaluates — against verified repository ground
> truth — whether the Understanding Artefact exists as realised
> capability within the certified estate (commission §5 D-3). It
> catalogues unrealised capability (commission AC-8-8-3 support) but
> assigns no ownership (AC-8-8-4 belongs to D-4 of the commission,
> outside this review's four-file mandate).

---

## 1. Verdict

**NO — the Understanding Artefact does not exist as realised
capability within the certified estate.** The estate is
specification-complete (D-1) and sits over a certified, realised
Registry Architecture substrate, but no runtime capability
instantiates the Understanding Artefact anywhere in the certified
estate. Every element of the Understanding pipeline is Specified
only. Evidence follows.

## 2. Repository-truth basis

Verified read-only 2026-11-27 against the Lattice repository at
`/Users/calum.shaw-mackay/dev/lattice`:

- HEAD = `68f3ae6` — "Preserve accepted REGISTRY-ARCHITECTURE
  realisation state (Lattice, PL-1..PL-5)" — the preservation commit
  from REGISTRY-ARCHITECTURE closure; working tree clean.
- ECOS-F:8 amended zero code files
  (AUTHORITY-ECOS-F-8-CONSUMPTION-WAVE-REVIEW-01 RF-8; :8:6 review
  §5). Lattice therefore remains byte-for-byte the certified estate
  ECOS-F:8's specifications designate as their consumption surface.
- Register baseline: `contracts/register.yaml` revision 14; generated
  contract layer `internal/contract/gen/latticecontracts_gen.go`
  header: "generated … from the Canonical Contract Register revision
  14 (2026-11-26)".

## 3. What exists in the certified estate (substrate, not Understanding capability)

| Certified machinery | Location | Relevance to Understanding |
|---|---|---|
| Registry Seam (resolve/arbitrate, revision reporting) | `internal/registryseam/seam.go` (`Seam.Resolve`, `Seam.Arbitrate`, `Revision()`) | Realised resolution substrate (:8:7 D-1 designates it); never invoked for an `ecos/understanding` target |
| Admission pipeline | `internal/store/admission/admission.go` | Realised admission substrate (:8:3 D-1 maps onto it); no understanding-class admission has occurred |
| Provenance chains (PR-1..PR-6 per ADR-0157, cited in generated-contract header) | `internal/provenance/chain.go` | Realised carriage substrate (:8:4 D-2 specifies onto it); no Understanding Artefact carries a chain |
| Trust gate | `internal/authoritytrust/gate.go` | Realised Layer-B consumption substrate (:8:7 D-2 specifies onto it); never exercised against an Understanding Artefact |
| Discovery (candidate sets; visibility gate per candidate) | `internal/discovery/` (`discovery.go` builds `candidates []store.RecordRef`) | Realised candidate-set producer (:8:2 specifies consumption of its output shape); produces no Understanding Events |
| Contract/validator estate (Register Revision 14, 42 classes) | `internal/contract/gen/latticecontracts_gen.go`; `internal/certify/` | Realised schema/certification substrate; contains no Understanding Artefact class |

## 4. What does not exist (verified absences)

1. **`ecos/understanding` namespace — absent.** Zero occurrences in
   any Go source file (grep verified). The Understanding Artefact's
   fixed namespace (SP-2; :8:1 D-1 §4) has no code referent.
2. **UnderstandingArtefact type — absent.** No type, constructor,
   validator path or store binding instantiates the :8:1 D-1
   record-class specification.
3. **Understanding Event production — absent.** Nothing in the
   certified estate produces an Understanding Event output record
   (SP-1). No Understanding production machinery exists anywhere.
4. **Understanding-Artefact persistence — absent.** No store
   provider path persists a record of the specified class.
5. **Understanding replay — absent.** No replay machinery for
   Understanding Events exists; the token "replay" appears in Go
   source only as an incidental comment in the generated-contract
   file. The :8:5 replay model is specification only.
6. **Engram-side understanding capability — absent.** No Engram-side
   consumption of Understanding output exists. The only
   Understanding-adjacent code in lattice is *boundary language*:
   `internal/behaviour/collection.go` records that "Understanding
   Events and other Collections are never members" and rejects them
   as member classes (ADR-0125) — an enforced exclusion, not a
   capability.

## 5. The one Understanding-adjacent surface — and why it is not ECOS realisation

The certified estate does contain `FA-UNDERSTANDING-EVENT`:
generated contract type, validator paths and test fixtures
(`internal/contract/gen/latticecontracts_gen.go` lines ~205–231,
~989–990; `tests/operational_validation_test.go` `buildUnderstandingEvent`;
`tests/fixtures/generated/fa-understanding-event-*.yaml`), derived
from the `contracts/families/fa-knowledge.yaml` / post-ratification-fabric
register families. For precision:

- It is a **post-ratification-fabric class of the demonstration
  estate** (fabric-era register families; introduced at commit
  `8cbf76a`, "Up to tranche ECOS-F:6:4"), exercised only as schema
  fixtures in validator and layering tests.
- The register family notes themselves record Understanding as a
  **standing pause / deferred surface** (TA-01 D-7 exclusion: "the
  Understanding surface is a standing pause"; "deferred —
  Perspectives are exercised through Understanding Events").
- It is **not** the ECOS-F:8 Understanding Artefact: different class,
  different identity space (no `ecos/understanding` namespace), no
  admission path, no provenance carriage, no seam resolution, no
  replay, no Engram-boundary posture. ALPHA-DEMO / DEMO-ALIGNMENT are
  HISTORICAL (MISSION ACHIEVED) demonstration programmes —
  demonstration capability, not certified ECOS realisation.
- Enum values such as "Understanding Review" and advertised capability
  "Understanding" in the fabric governance records are demonstration
  vocabulary, not execution paths for the ECOS-F:8 estate.

Conclusion: no code surface in the certified estate instantiates,
exercises or could be mistaken for the accepted ECOS-F:8
Understanding capability.

## 6. Q3 — can the Understanding Artefact be instantiated?

| Commission Q3 operation | Answer | Basis |
|---|---|---|
| Create artefacts | **NO** | No production machinery exists (§4.3); SP-1 record class has no code referent |
| Persist artefacts | **NO** | No store path for the specified class (§4.4) |
| Admit artefacts | **NO (specified, unexercised)** | Admission substrate realised, but the :8:3 D-1 §5 path for `ecos/understanding/<name>@<version>` has never been executed; executing it is realisation work this review performs not |
| Inspect artefacts | **NO** | No instance exists to inspect; no inspection surface specified-executed |
| Replay artefacts | **NO (specified, unexercised)** | No replay machinery for Understanding Events (§4.5); replay-input carriage shape routed under CR-3 for demonstration-stage evaluation |
| Consume artefacts | **NO (specified, unexercised)** | Candidate-set consumption (CS-1..CS-10) and Engram-side hand-off (IP-1..IP-6) are specified contracts over realised producers, with no Understanding consumer runtime |

## 7. Unrealised Understanding capability — catalogue (AC-8-8-3 support)

Definitive catalogue of Unrealised Understanding Capability (the
realisation gap between D-1's complete specification estate and the
verified ground truth):

1. Understanding Event production (SP-1 class instantiation).
2. Understanding Artefact persistence and store binding.
3. Admission-path exercise: first `ecos/understanding/<name>@<version>`
   admission through the realised pipeline (V-1..V-9, CR-9 live
   classification).
4. Typed-reference live issuance and Registry-Seam live resolution for
   the understanding namespace (FF-4 posture exercised).
5. Provenance carriage exercise: first PR-1..PR-6 chain carried on an
   Understanding Artefact under CR-5 monotonicity and FF-9.
6. Layer-B trust consumption exercise at use-time for an Understanding
   Artefact (never cached/propagated/persisted).
7. Discovery candidate-set consumption exercise (CS-1..CS-10 live).
8. Deterministic replay execution (RP-1..RP-6) with E-1..E-5 evidence
   capture; demonstration-stage resolution of the CR-3-routed
   replay-input carriage-shape item.
9. Engram-boundary demonstration (IP-1..IP-6 permitted space, IX-1..IX-8
   prohibited space, BV-1..BV-12 catalogue) with EB-1..EB-8 evidence
   capture; disposition of RC-8-6-1 labelling divergence before/during
   demonstration (routed; not resolved here).
10. Invariant execution: INV-8-1..INV-8-29 evaluated against live
    Understanding Artefact instances.
11. Certification assembly: M6-4/5/6/8 final attainment from accepted
    preparatory evidence; M6-10 both halves (E-1..E-5 + EB-1..EB-8)
    certified; CP4-C1..CP4-C8 floor re-demonstration; three-provider
    equivalence (M6-9) preserved.

Ownership of this catalogue (ECOS-F:8 vs ECOS-F:9 vs another
Authority-directed stream) is commission AC-8-8-4 / D-4 territory and
is expressly not determined by this deliverable.

## 8. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-2 (support) — realisation state ground-truthed | SUPPORTED | §3 substrate inventory, §4 verified absences, §5 FA-UNDERSTANDING-EVENT characterisation, §6 Q3 table |
| AC-8-8-3 (support) — implementation obligations catalogued | SUPPORTED | §7 catalogue of Unrealised Understanding Capability (11 items), evidence-cited |
| C-2 — No accepted determination altered | SATISFIED | Repository inspected read-only; routed concerns (CR-3 carriage item; RC-8-6-1) cited as routed, not resolved |
| C-6 — No implementation work performed | SATISFIED | Zero writes outside the four commissioned deliverables; zero lattice writes; no runtime machinery constructed |

*End of D-3.*
