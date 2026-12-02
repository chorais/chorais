# ECOS-F-13-1-d1-conformance-matrix

## Conformance Matrix · ECOS-F:13:1

Tranche: ECOS-F:13 — Integration, Hardening and Certification

Commission: AUTHORITY-ECOS-F-13-1-COMMISSION-01

Status: **REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-1-REVIEW-01.**

Assessment posture: F:12 Determines. F:13 Conforms. This matrix evaluates the
realised estate against the ratified convergence doctrine (ADR-0145..ADR-0150).
No architecture is determined, modified or reopened here.

Evidence base:

- Lattice repository HEAD `56e053637956bdec57cf385d76710d8fadd25383`
  ("ECOS-F-11 repository capability realisation"), clean tree, assessed read-only.
- Gate runs of 2026-12-02: Regeneration Gate PASS (empty diff), Behavioural
  Corpus Gate PASS (empty diff, 0 orphans), test corpus
  `go test ./tests/ -count=1` → ok. Logs:
  `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/`.
- ADR-CONVERGENCE-CROSSWALK-01 and ADR-CONVERGENCE-HYGIENE-REPORT-01.
- The complete F:12 determination estate (:12:0..:12:8) and accepted review acts.

Classification values: **Implemented** · **Partially Implemented** ·
**Not Implemented — by determined exclusion (conformant absence)** ·
**Not Implemented — gap**.

Determination-ID citations always carry their originating ADR: the N-1..N-7,
FE-1..FE-4 and DM-1 identifiers are reused across convergence ADRs with
different meanings (node determinations vs never-transfer set; exchange vs
F:13 entry estate; discovery chain vs deferred-concern mapping). All citations
below are therefore ADR-qualified.

---

## 1. Plane-by-Plane Conformance

### 1.1 Topology — ADR-0145 — IMPLEMENTED BY STRUCTURAL POSTURE

| Element | Doctrine (ADR-0145) | Realised estate | Classification |
|---|---|---|---|
| DT-1 Topology = Authority-Boundary Structure | Promoted verbatim | The estate is a single-authority-domain codebase; the authority boundary is realised as a structural admission gate (`internal/authoritytrust`, Layer A), not as a runtime topology object | Implemented (structural posture) |
| DT-2 Node = Authority Domain; node test (N-2) | Promoted verbatim | The estate is one node under the node test; no multi-node construct exists anywhere in the code | Implemented (vacuously satisfied) |
| DT-6 Sub-Lattice Reduction (sub-lattices DO NOT EXIST) | Promoted verbatim | No sub-lattice construct, namespace, or partition exists in code; no package admits sub-lattice vocabulary | Implemented (by absence) |
| N-1/N-5 structural determinations, TD-7R | Promoted verbatim | Consistent; no contradicting construct | Implemented |
| SL-1/SL-2 sub-lattice posture; AC-2 negative | Promoted verbatim | Consistent; negative posture only | Implemented |

Conformance evidence: absence is verified by corpus survey (no sub-lattice /
multi-node vocabulary in any package); Layer A admission gate is the sole
authority-boundary realisation, conformant with DT-1's reduction of topology to
authority-boundary structure.

Gap recorded: **no recorded demonstration of the node test or of the
single-authority-domain posture exists as a machine-checkable or documentary
artefact.** The posture holds vacuously; a demonstration artefact is a
hardening requirement (HR-2), not an architectural divergence.

Authority axis (topology):

- Where authority does not live: in topology structure itself; no code
  constructs authority from graph, package or process structure.
- Where authority does live: in the single Authority Domain the estate
  constitutes; its boundary is realised by the Layer A admission gate.
- What authority is exercised: local admission authority over construct
  crossing into the estate (ADR-0157 D-2 posture).
- What authority is prohibited: any multi-node or sub-lattice authority
  surface; none exists and none may be created within Lattice 1.0 (LD-2).

### 1.2 Addressability and Discovery — ADR-0146 — PARTIALLY IMPLEMENTED

| Element | Doctrine (ADR-0146) | Realised estate | Classification |
|---|---|---|---|
| AM-1..AM-8 four-layer addressability model | Promoted verbatim | Addressability realised via `internal/registryseam` designation resolution and discovery/query surfaces (`tests/addressability_test.go`); realised grade predates F:12 final doctrine | Partially Implemented — realised surfaces are pre-convergence grade; post-F:12 conformance not yet verified element-by-element |
| VG-1..VG-5 Governance→Visibility→Discovery chain, fail-closed | Promoted verbatim | Discovery is fail-closed at the visibility seam (B-8/B-9 surfaces); full chain-vs-doctrine verification not yet performed | Partially Implemented |
| DM-1..DM-10 six-step discovery chain (ADR-0146 senses) | Promoted verbatim | Discovery pipeline realised (F:6/F:7 grade); six-step ordering and visibility-first sequencing not yet conformance-verified | Partially Implemented |
| AA-1..AA-6 Addressability ≠ Authority | Promoted verbatim | Designation resolution grants nothing; `internal/registryseam` and admission pipeline preserve authority separation | Implemented |
| AKS-1..AKS-6 + E-1..E-3 Addressable Knowledge Space, non-elevation | Promoted verbatim | AKS is not elevated; no AKS runtime construct exists — consistent with the non-elevation doctrine | Implemented (by non-elevation) |

Gap recorded: **conformance of the realised discovery estate against the
post-F:12 doctrine (six-step chain, visibility-first sequencing, DM-9
access-control alignment) is explicitly routed to F:13** by the F:12 estate
itself; the realised grade is F:6/F:7. This is the principal verification
obligation of the tranche (HR-3, HR-4), not an architectural divergence.

Authority axis (addressability/discovery):

- Where authority does not live: in addresses, designations, discovery
  results or visibility state.
- Where authority does live: in the Authority Domain's admission and
  arbitration decisions behind the registry seam.
- What authority is exercised: admission, arbitration and visibility-drawing
  authority at the seams.
- What authority is prohibited: designation-as-grant; discovery-as-authority;
  any capability conferred by being findable (AA-1..AA-6 posture).

### 1.3 Registry Architecture — ADR-0147 — IMPLEMENTED (SINGLE-DOMAIN REGISTRY)

| Element | Doctrine (ADR-0147) | Realised estate | Classification |
|---|---|---|---|
| REG-1..REG-5 registry definition and canonical meaning | Promoted verbatim | `contracts/register.yaml` revision 14; Regeneration Gate PASS (empty diff) proves register is generator-canonical | Implemented |
| Registry = Exercise Point, never Authority Source (AD-12-4-R3) | Promoted verbatim | Admission pipeline Construct→Ingest→Validate→Arbitrate→Coerce (ADR-0154 D-2 posture) exercises authority; register records it | Implemented |
| REG-14 layering; REG-15 governed admission, fail-closed; admission precedes discovery | Promoted verbatim | Layer A admission gate precedes visibility/discovery surfaces; failure posture is refusal | Implemented |
| Registry Mode RM-1..RM-12 | Promoted verbatim | `internal/repository/layer.go` realises Registry Mode with the RM-1/RM-2 gate, under AUTHORITY-ECOS-F-11-3-COMMISSION-01; OP-1..OP-5 (supersession, tombstone, enumeration, index, pagination) realised as the additive `internal/repository` layer, deliberately excluded from the certified store surface | Implemented |
| REG-6..REG-8 registry families as governance constructs | Promoted verbatim | Declared, not realised — conformant: families are governance-plane constructs; nine family YAMLs exist as record-class declarations, not runtime federation | Implemented (declared posture) |
| REG-17 scheme enumeration | Promoted verbatim | Enumeration surfaces exist (enumerate CLI); full scheme-enumeration conformance against REG-17 not yet demonstrated | Partially Implemented — verification gap (HR-6) |
| F12-RFC-REG-01 seven-area accounting | Closed architecturally | Realisation residuals route per the D-2/D-3 mapping (see d5) | Consistent |

Note: the B/X/I/O record-class taxonomy is **not realised**; the estate uses
FA-/FB-/FC-/FD-/FE-/FF-/ECOS-* family classes, and EV-9-B/X/C are
evidence-corpus labels. No doctrine in ADR-0147 requires the B/X/I/O taxonomy
to be a runtime construct; this is recorded to prevent retrieval confusion.

Authority axis (registry):

- Where authority does not live: in the register, the registry seam, registry
  families or any registry entry.
- Where authority does live: in the Authority Domain exercising admission,
  arbitration and coercion through the pipeline.
- What authority is exercised: governed admission (REG-15), canonical
  arbitration, coercion, supersession and tombstone acts (OP-1..OP-5).
- What authority is prohibited: registry-as-source; discovery-before-admission;
  any unadmitted construct reaching visibility.

### 1.4 Collaboration — ADR-0148 (CB/AB/XE components) — NOT IMPLEMENTED — BY DETERMINED EXCLUSION (CONFORMANT ABSENCE)

| Element | Doctrine (ADR-0148) | Realised estate | Classification |
|---|---|---|---|
| CB-1..CB-7 collaboration = governed crossing of the Authority Boundary via instruments I-1..I-8 | Promoted verbatim | **Zero collaboration-instrument hits** in the code corpus; no crossing, no instrument, no counterparty | Not Implemented — by determined exclusion, conformant |
| AB-1..AB-3 local authority inventory, reference inventory, never-transfer set (N-* senses of ADR-0148) | Promoted verbatim | Never-transfer set is enforced structurally: Layer A never grants capability, federation or trust (ADR-0157 D-2 posture); Engram Boundary (`boundary.go`) bans engram-keyed trust fields | Implemented as negative guard |
| XE-1..XE-5 cross-estate exchange posture | Promoted verbatim | No cross-estate exchange exists | Not Implemented — by determined exclusion, conformant |

Conformance reasoning: the estate is single-estate and single-node
(LD-1, ADR-0150). No authority boundary exists **within** the estate. Under
AD-12-6-R1 (federation applies only when an Authority Boundary is crossed) and
CB-1 (collaboration is governed crossing between independently governed
Authority Domains), collaboration doctrine has no applicability condition
inside Lattice 1.0. Absence is therefore the conformant state, and its
observability is a hardening obligation (HR-1, per LD-3.1 structural-absence
observability).

Authority axis (collaboration):

- Where authority does not live: in any crossing, instrument or counterparty —
  none exists within the estate.
- Where authority does live: solely in the single local Authority Domain.
- What authority is exercised: local admission and arbitration only.
- What authority is prohibited: instrument-based capability grant; the
  never-transfer set (ADR-0148 AB-3 senses) is structurally ungrantable.

### 1.5 Federation — ADR-0148 (FD/FP/FE/FT components) — NOT IMPLEMENTED — BY DETERMINED EXCLUSION (CONFORMANT ABSENCE)

| Element | Doctrine (ADR-0148) | Realised estate | Classification |
|---|---|---|---|
| FD-1..FD-4 federation = governed interaction across an authority boundary via recorded instruments; FED-4 admission test | Promoted verbatim | No federation mechanism, participant, gate or ledger exists. Negative guard PKG-9 (no-federation) present in the corpus | Not Implemented — by determined exclusion, conformant |
| FP-1..FP-5 participation gates, fail-closed | Promoted verbatim | No participation surface exists; nothing can join | Not Implemented — by determined exclusion, conformant |
| FE-1..FE-4 exchange posture; registry federation as composed behaviour, not mechanism (AD-12-6-R2) | Promoted verbatim | No exchange mechanism family exists | Not Implemented — by determined exclusion, conformant |
| FT-1..FT-4 trust-object mapping, M-1..M-4 discipline | Promoted verbatim | Trust-object separation preserved: `internal/authoritytrust` (Layer A) and the Engram Boundary ban engram-keyed trust fields; no merged trust vocabulary exists | Implemented as negative guard |

Conformance reasoning: identical to §1.4 — no authority boundary is crossed
within the single estate, so FD-3/AD-12-6-R1 renders federation doctrine
inapplicable. Realised federation is an LD-2 determined exclusion of Lattice
1.0 (ADR-0150). D-3 future-programme candidacy of registry-federation
realisation is preserved untouched (see d5).

Authority axis (federation):

- Where authority does not live: in any federation mechanism, gate, ledger or
  exchange — none exists.
- Where authority does live: solely in the single local Authority Domain.
- What authority is exercised: none at any federation plane.
- What authority is prohibited: authority, ownership or trust transfer of any
  kind; the never-transfer set is structurally ungrantable at the admission gate.

### 1.6 Mesh — ADR-0149 — NOT IMPLEMENTED — BY DETERMINED EXCLUSION (CONFORMANT ABSENCE)

| Element | Doctrine (ADR-0149) | Realised estate | Classification |
|---|---|---|---|
| MD-1..MD-5 mesh = operational coordination context of a single logical fabric instance, below authority and trust boundaries, exercising no authority | Promoted verbatim | `internal/fabric` realises the DOT fabric plane as a single logical fabric instance; no mesh propagation, no coordination vocabulary beyond the determined plane | Implemented (single-instance posture) |
| Mesh authority posture: nil authority, four-part axis (MA-1..MA-4) | Promoted verbatim | Fabric plane grants nothing; lifecycle admission refuses mesh-classified assertions; discovery tests refuse mesh-classified content | Implemented as negative guard |
| MF-1..MF-4 seam (no boundary crossed → mesh doctrine; crossed → federation doctrine) | Promoted verbatim | No boundary exists within the estate; seam doctrine has no applicability condition — consistent | Implemented (vacuously) |
| MT-1..MT-4 trust posture; C-3 plane separation; TR-1 negative; TR-2 content boundary | Promoted verbatim | Plane separation preserved in code: state/responsibility/authority planes are distinct layers; no plane-merging construct | Implemented |

Authority axis (mesh):

- Where authority does not live: in the mesh/fabric plane — it exercises no
  authority by determination (MD-1..MD-5).
- Where authority does live: in the Authority Domain alone.
- What authority is exercised: none at the mesh plane.
- What authority is prohibited: any mesh-sourced capability; mesh-classified
  assertions are refused at lifecycle admission and discovery, verified by test.

### 1.7 Lattice 1.0 Definition — ADR-0150 — IMPLEMENTED AT STRUCTURAL-POSTURE LEVEL

| Element | Doctrine (ADR-0150) | Realised estate | Classification |
|---|---|---|---|
| LD-1 single-estate, single-node, authority-bounded knowledge system; properties (a)-(i) | Promoted verbatim | Estate is one repository, one node, one authority domain, admission-bounded; restart chain (28 functions, restartcheck 18 phases) proves whole-system regeneration | Implemented (structural posture) |
| LD-2 determined exclusions (distributed execution, multi-estate, realised federation, delegation architecture, cross-boundary capability, agent coordination/workflow orchestration) | Promoted verbatim | Each exclusion is enforced by negative guard: PKG-9 (no federation), Layer A (no capability grant), mesh bans (no propagation), Engram bans (no trust-by-association) | Implemented (negative guards) |
| LD-3.1 structural-absence observability | Promoted verbatim | **Not yet demonstrated as artefacts** — absence is real but not observably instrumented | Not Implemented — gap (HR-1) |
| LD-3.2 F12-C non-foundational posture; terminology estate | Promoted verbatim | Consistent; terminology estate carried in register Rev 14 | Implemented |
| LD-3.3 evidence-chain design obligation (C-12 reclassified: stimulus-delivery IA-06 ↔ evidence-derived maturity IA-08 fidelity contract) | Promoted verbatim | **Not specified** — the fidelity contract required at realisation grade has not been written or realised | Not Implemented — gap (HR-5; D-2 obligation) |
| CA-1..CA-3 architectural completeness ≠ realisation completeness | Promoted verbatim | This assessment is the first formal realisation-posture measurement against the doctrine | Consistent |

Authority axis (Lattice 1.0):

- Where authority does not live: in the 1.0 definition, its exclusions or its
  boundary statement.
- Where authority does live: in the single Authority Domain the 1.0 estate
  constitutes.
- What authority is exercised: local admission, arbitration, registry and
  certification authority, all within the boundary.
- What authority is prohibited: everything in the LD-2 exclusion set; the
  negative-guard layer makes each exclusion structurally ungrantable rather
  than merely undocumented.

---

## 2. Consolidated Conformance Matrix

| Convergence ADR | Plane | Classification | Principal evidence |
|---|---|---|---|
| ADR-0145 | Topology | Implemented by structural posture | Single-authority-domain estate; Layer A gate; corpus absence of sub-lattice/multi-node constructs; DT-6 reduction holds |
| ADR-0146 | Addressability & Discovery | Partially Implemented | Realised F:6/F:7-grade surfaces; post-F:12 doctrine conformance not yet verified (six-step chain, visibility-first, DM-9) |
| ADR-0147 | Registry | Implemented (single-domain registry) | Rev 14 register; Regeneration Gate PASS; admission pipeline; Registry Mode RM-1..RM-12; OP-1..OP-5 additive layer; REG-17 verification gap |
| ADR-0148 | Collaboration & Federation | Not Implemented — by determined exclusion, conformant absence | Zero instrument/federation constructs; PKG-9, Layer A, mesh bans; single estate ⇒ doctrine inapplicable (AD-12-6-R1) |
| ADR-0149 | Mesh | Not Implemented — by determined exclusion, conformant absence | Fabric plane is single-instance, nil-authority; mesh bans verified in code and tests |
| ADR-0150 | Lattice 1.0 | Implemented at structural-posture level | LD-1 properties hold; LD-2 exclusions enforced as negative guards; LD-3.1 observability and LD-3.3 C-12 fidelity contract outstanding |

## 3. Conformance Posture Statement

1. **Zero architectural divergences were found.** No realised construct
   contradicts any promoted determination of ADR-0145..ADR-0150.
2. The estate's conformity is primarily **structural-posture conformity**:
   the single-authority-domain shape required by the doctrine is realised,
   and every determined exclusion is enforced by a negative guard.
3. The open items are **verification and specification obligations**, not
   architecture: discovery-chain conformance verification (ADR-0146),
   REG-17 enumeration demonstration (ADR-0147), structural-absence
   observability (ADR-0150 LD-3.1) and the C-12 evidence-chain fidelity
   contract (ADR-0150 LD-3.3).
4. Conformant absence (collaboration, federation, and the crossing half of
   the mesh seam) is itself a doctrine state that must become **observable**
   before certification (LD-3.1).
5. Every gap is routed in ECOS-F-13-1-d4-gap-register.md; none is resolved
   here.
