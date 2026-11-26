# ADR Context Package — Resolution Overlay Reconciliation
## CAND-0154 Discovery Package (Deliverable D-RES2-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-RES-02 — Resolution Overlay Reconciliation
**Artefact:** CAND-0154-resolution-overlay-reconciliation-discovery-package.md
**Commission Deliverable:** D-RES2-1 (`adr-res-02-discovery.md`) per ADR-RES-02-COMMISSION-01 §6
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0154 (reserved at discovery time; highest existing number across `docs/adr/` — ADR-0153 — and the candidate corpus — CAND-0153, with CAND-0151–CAND-0153's candidates consumed by promotion and only their packages retained — is 0153, so next free is 0154, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-RES-02-COMMISSION-01
- Source Refs: ADR-RES-02-COMMISSION-01; AD-ADR-RES-01-SUBMISSION-01; ADR-0151; ADR-0152; ADR-0153; AD-PRR-01-01 (§8); ED-33 (future-concern-register); PRR-01 findings §5 A-4 / §9 Stream E; ADR-0097; ARM-01; adr-catalogue-01
- Disposition Authority: external

**Evidence classes used in this package:**

```text
E-1   Implementation observation (Chorais code) —
      conformance evidence only, never architecture evidence
E-2   Ratified ADR doctrine (docs/adr/)
E-3   Reconciliation / ECOS-F record (historical; consumed
      by reference, not authority)
E-4   Adopted REGISTRY-ARCHITECTURE programme doctrine
E-5   Authority instrument (commission, determination, ruling)
```

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-RES-02-COMMISSION-01 §11:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Resolution Overlay
Reconciliation, containing the discovery outputs required by commission
§6:

```text
ED-33 Review
Overlay Evidence Matrix
AP-M Review
Overlay Behaviour Inventory
```

plus the observed INV-2 and CMP-2 interaction surfaces that feed
commission mandatory questions R2Q-4 and R2Q-6 (evaluated, not answered,
in this package).

This package is read-only with respect to architecture. The governing
question — *can AP-M overlay mechanics remain consistent with Identity,
Addressability and Resolution doctrine, and if not what must be amended,
decommissioned or routed* — is an analysis and Authority question. No
behaviour in the Overlay Behaviour Inventory receives a disposition here.
Commission §8 binding constraints:

```text
The ADR SHALL NOT redefine Identity
The ADR SHALL NOT redefine Addressability
The ADR SHALL NOT redefine Resolution
The ADR SHALL NOT authorise implementation
The ADR SHALL NOT preserve overlay behaviour
  without explicit determination
```

Classification follows the discovery discipline: Known claims carry
path + locator citations; Unknown is preferred over invention; Assumed
claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened. All are binding inputs per commission §4.

## Fixed Programme Doctrine (E-4 / E-5)

```text
ADR-0151  Identity = { namespace, name, version };
          canonical form namespace/name@version;
          identity preserved across federation boundaries
ADR-0152  Four-layer addressability (Identity / Reference /
          Locator / Discovery Expression); authority designation
          is the canonical locator anchor; identity-first URI
          resolution; locator failures FF-classified through
          FR-CAN-1, typed, fail-closed; Discovery Expression ≠ Locator
ADR-0153  Resolution = Authority Consultation under canonical
          regimes RG-1..RG-5; Resolution Layer owns resolution;
          authority domains / discovery / entrypoints / selection
          contribute only; resolution context = authority
          designation + regime rule reference + declared policy
          inputs; RC-04 RESOLVED; RC-05 RESOLVED — silent fallback
          ELIMINATED (loud, typed, FF-classified, fail-closed);
          Failure Ownership precedence: Discovery → Resolution →
          Trust → Compatibility, earliest applicable layer, single
          classification; no new failure classes
```

## RA-API:4 Canon (E-4; adopted by AD-RA-API-4-SUBMISSION-01 / CLOSURE-01)

```text
AP-M   Declaration Contract Model, Shape C — declarations are
       exercised; the Registry's role is declarative/evaluative;
       execution is implementation (INV-1)
INV-2  Seven-gate chain: Participation → Resolution → Type Match
       → Capability Declaration → Compatibility → Trust At Use →
       Access; invocation permitted exactly when all gates pass at
       that moment of use; failures are conditions, not records;
       fail-closed; degradation availability-only
INV-4  Discover → Bind → Resolve → Validate → Invoke;
       boundary = the validated reference
CMP-2  Declared-policy compatibility model; evaluation act is
       use-time, reference-context; policy precedence P-1..P-3
       (absence → UNKNOWN, fails closed); typed outcomes
       COMPATIBLE / INCOMPATIBLE / UNKNOWN
```

## Failure Doctrine (E-4)

```text
FR-CAN-1  Canonical Failure Registry FF-1..FF-10
OC-01B    Fail-closed operation class
```

---

# 3. ED-33 Review

**ED-33 — Registry Precedence-Overlay Reconciliation (AP-M / INV-2)**
(`.fugue/future/future-concern-register.md` L884–908)

```text
Recorded conflict
    RegistryHub precedence-overlay chain:
    runtime_hub > workspace_overlay > scena_overlay >
    plugin_override > loader_discovery > stdlib_default
    — a governed coercion funnel terminating in hub
    construction — unreconciled against AP-M
    (declarations are exercised) and INV-2 (seven-gate
    chain; conditions not records; fail-closed)

Commissioning instrument
    AD-PRR-01-01 §8: reconciliation requires an explicit
    authority act; no silent migration permitted

Consumption stage
    Before any RegistryHub migration that realigns
    resolution mechanics toward AP-M / INV-2
    (PRR-01 Stream E condition)
```

### 3.1 Register Corroboration

The register entry is corroborated on all four of its verifiable
surfaces:

```text
Chain declaration            K-1  (code — exact match)
Coercion funnel              K-2  (code — exact match)
Stream E friction framing    K-3  (PRR-01 record)
No-disposition posture       K-4  (PRR-01 record)
```

### 3.2 Register Correction Recorded (Terminology Only)

The register description says the chain is "terminating in hub
construction". Observed code shows two distinct phases that this
description compresses:

```text
Phase A — construction-time layer stamping
    layers are assigned as metadata during hub
    construction by the builder (K-6)

Phase B — accessor-time enforcement
    at entry return the hub validates the stamped
    precedence policy (K-7) — it neither reorders
    nor selects
```

This is an observed refinement of the recorded description, not a
contradiction: both phases belong to the same funnel and both terminate
in hub construction/access. No register change is proposed by this
package; the distinction is carried forward into analysis (D-RES2-2).

### 3.3 ED-33 Disposition Status

ED-33 is **dispositioned by ADR-RES-02, not by this package**. Per
commission AC-RES2-9, the candidate ADR (D-RES2-3) must carry the ED-33
disposition recommendation; the Authority disposes. This package
establishes only that the recorded conflict is real, located, and
correctly scoped for reconciliation.

---

# 4. Overlay Evidence Matrix

Evidence class legend: E-1 code, E-2 ADR, E-3 reconciliation record,
E-4 programme doctrine, E-5 authority instrument.

## Known

```text
K-1   Canonical six-layer precedence hierarchy declared in code
      E-1  chorais/execution/registry_precedence_overlay_contract.py
           L17–25 (RegistryPrecedenceLayer enum: RUNTIME_HUB,
           WORKSPACE_OVERLAY, SCENA_OVERLAY, PLUGIN_OVERRIDE,
           LOADER_DISCOVERY, STDLIB_DEFAULT — "highest to lowest")
           L47–74 (RegistryPrecedenceRule: fixed layer_order,
           deterministic=True, immutable_after_resolution=True)
      Matches the ED-33 / PRR-01 A-4 chain verbatim.

K-2   Governed coercion funnel: coerce_runtime_registry_hub
      E-1  chorais/execution/compat/provider_registry_shim.py
           L279–411 — shim entry construction with precedence
           metadata (L296–304), loader security gate (L351–365),
           PrecedenceArbitrationEngine arbitration blocking on any
           non-DOMINANT terminal state (L366–411), governance
           projection (L413+). Matches ED-33 "governed coercion
           funnel terminating in hub construction".

K-3   PRR-01 §5 A-4 records the conflict as the single material
      Stream E reconciliation item
      E-3  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
           prr-01-findings-v1.md L420–439 ("The One Recorded
           Migration Conflict"; "No disposition is adopted")

K-4   Stream E migration readiness is conditional; friction points
      enumerated
      E-3  prr-01-findings-v1.md L637–674 — MIGRATION PATH EXISTS;
      friction point 1 = precedence-overlay machinery vs AP-M/INV-2;
      friction point 3 = Chord stdlib governed-handoff exception
      (loader_discovery / stdlib_default layers) requires an
      explicit doctrine-compatible reading

K-5   Contract-layer precedence rule (second, distinct ordering)
      E-1  chorais/execution/canonical_registry_contract.py
           L453–457 — PrecedenceRule.layer_order default
           ("stdlib", "plugins", "workspace", "scena") with
           invariant "later layers override earlier layers";
           L522–524 PrecedenceError; L643–653 PrecedenceResolver
           protocol (raises PrecedenceError if ambiguous); L693–697
           INV-8 precedence-transitivity invariant

K-6   Construction-time layer stamping by the builder
      E-1  chorais/execution/discovery.py L2115–2156 — discover()
          assigns precedence metadata per source: statically declared
          providers/memory/safety stamped layer="runtime_registry_hub",
          dynamically discovered stamped layer="loader_discovery",
          dynamic pipes stamped layer="plugin_override";
          L1267–1293 — stdlib pipe manifest stamped layer=
          "stdlib_default", workspace pipe manifest stamped
          layer="workspace_overlay"; L1488–1492 — pipe chain
          manifests carry "no_override_protected_core": True

K-7   Accessor-time precedence enforcement is policy-validation
      only — no selection, no reordering
      E-1  chorais/execution/hub.py L507–517 —
          _enforce_entry_precedence: absent precedence contract →
          admissible (G3-R1 compatibility comment); present contract
          with policy ≠ "authoritative" → PermissionError.
          L446–450 — enforcement hook order: governance →
          protected_core → precedence → lifecycle → federation;
          L451–454 — pipes additionally: governance → security →
          compatibility

K-8   Overlay/override governance semantics in code
      E-1  registry_precedence_overlay_contract.py L297–343 —
          validate_precedence_contract: duplicate overlay targets →
          "overlay conflicts detected" (L327–329); explicit override
          requires approver (L332–333); every override requires
          security_validated, compatibility_validated,
          provenance_attributed, governance_validated (L334–341);
          L149–215 — typed error classes (PrecedenceConflictError,
          OverlayConflictError, GovernanceOverrideViolationError,
          ProvenanceOverrideViolationError, SecurityOverrideViolation-
          Error, CompatibilityOverrideViolationError)

K-9   Test contract encodes the X.6.4 precedence/overlay invariants
      E-1  tests/unit/test_registry_precedence_overlay_contract_x64.py
           L32–105 — canonical hierarchy, overlay conflict detection,
           approver requirement, four-flag override validation,
           deterministic hashes. (PRR-01 Stream E's "bodies unread"
           inference is now superseded for this test: body read.)

K-10  ADR-0097 records RegistryHub's role baseline relevant to the
      overlay
      E-2  docs/adr/ADR-0097-registryhub-architectural-role.md —
           H6 "precedence participation — six-layer contract enforced
           at entry return" (key locators: hub.py L516–526 [now
           L507–517, drifted], registry_precedence_overlay_contract.py
           L17–63 [now L17–74], precedence_engine.py L159–169);
           Decision 2 — the hub is not a selector, ranker, arbitrator
           or registration host (F1–F9); Decision 3 — authority
           location preserved: resolution, trust, precedence and
           identity authority reside in contracts, evaluators,
           registration guards and freeze domains, not at the hub

K-11  Workspace overlay ingestion into hub construction
      E-1  discovery.py L2006–2039 — with_workspace_assets /
          with_workspace_overlays (alias) stamp precedence metadata
          layer="workspace_overlay", overlay_depth=4; CLI wiring:
          chorais/cli/cognition_integration.py L127–139,
          chorais/cli/registry_loader.py L185–189,
          chorais/cli/main.py L1134–1135

K-12  Scoped governance defaults per source scope
      E-1  chorais/cli/governance_utils.py L191–226 —
          GovernanceDefaults: distinct STDLIB_DEFAULTS
          (protected/immutable/governance-contract-required) vs
          WORKSPACE_DEFAULTS / PLUGIN_DEFAULTS posture sets

K-13  ADR corpus carries a dedicated historical precedence/overlay
      lineage
      E-2  docs/adr/0004-registry-precedence-model.md;
          0023-canonical-precedence-model.md;
          0024-canonical-overlay-model.md; 0025-override-semantics.md;
          0026-precedence-governance-semantics.md;
          0027-precedence-invariants.md (bodies not read in this
          discovery pass — see U-2)
```

## Unknown

```text
U-1   Whether the contract-layer ordering (K-5: stdlib→plugins→
      workspace→scena, later-overrides-earlier) and the X.6.4 chain
      (K-1: runtime_hub highest, first-element-highest) are
      intentionally dual or a live inconsistency. Both exist in
      code; the reconciliation between them was not found in any
      read surface. — Analysis item for D-RES2-2.

U-2   Content of ADR-0004/0023–0027 not read in this pass; their
      normative status relative to ADR-0153 is unevaluated. —
      Required before the candidate ADR claims consistency with the
      historical precedence lineage.

U-3   Whether scena_overlay (chain position 3) has a live
      construction-time stamping site comparable to K-6; no scena
      overlay stamping site was observed in discovery.py in this
      pass. Tests exist for scena overlay application/expansion
      (tests/scena/expansion/test_overlay_application_x5201.py;
      tests/scena/validation/test_overlay_expansion_prevalidation_
      x5104.py) but were not read; their relation to the registry
      precedence chain is Unknown.

U-4   Whether any consumer reorders or re-selects entries by the
      stamped precedence layer after construction (i.e., whether
      layer metadata influences resolution outcomes anywhere beyond
      the K-7 policy-validation gate and the K-2 arbitration funnel).
      The precedence_engine body was not read in this pass.

U-5   Exact current normative reading of "governed handoff" for the
      Chord stdlib domain (Stream E friction point 3) — referenced
      by PRR-01 as requiring a doctrine-compatible reading; the
      handoff surface (chord/stdlib/loader.py, per ADR-0097 entry-
      surface context) was not read in this pass.
```

## Assumed

```text
A-1   That RegistryHub precedence/overlay surfaces are the complete
      population of "overlay mechanics" within scope of AD-PRR-01-01
      §8 — i.e., that no second overlay mechanism exists outside the
      RegistryHub estate. Provenance: inference from the ED-33 record
      scope and the A-4 census; not exhaustively verified.
```

---

# 5. AP-M Review

Commission §6 requires the discovery package to carry an AP-M review.
This records the doctrine surface and the observed estate surfaces it
must be reconciled against — not the reconciliation itself.

## 5.1 Doctrine Surface (E-4)

```text
AP-M (Declaration Contract Model, Shape C, RA-API:4)
    Declarations are exercised.
    The Registry's role is declarative and evaluative.
    Execution is implementation (INV-1).
    The Registry does not execute; it evaluates
    declarations at exercise time.
```

## 5.2 Observed Estate Surfaces Bearing On AP-M

```text
S-1   The precedence chain is a resolution-time authority
      ordering: source layers (workspace, scena, plugin, loader,
      stdlib) compete to determine which declared entry governs
      an identity. (K-1, K-5, K-6)

S-2   The funnel is coercion-shaped: coerce_runtime_registry_hub
      normalises legacy/provider-only registries into the hub
      under a shim lifecycle (deprecated stage) with arbitration
      blocking on conflict. (K-2)

S-3   Entry-return enforcement validates precedence policy
      declared on the entry; it does not exercise anything.
      (K-7)

S-4   ADR-0097 Decision 3 already locates precedence authority in
      contracts and evaluators, not at the hub — consistent in
      placement with AP-M's declarative posture. (K-10)
```

## 5.3 Observed Tension Surface (Recording Only)

PRR-01 A-4 records the tension between S-1/S-2 and AP-M/INV-2 as real
and unreconciled (K-3). What specifically conflicts — authority-source
selection vs declaration exercise; coercion vs evaluation; layer
override vs gate evaluation — is the analysis question for D-RES2-2
(R2Q-1, R2Q-2, R2Q-3). No position is taken here.

---

# 6. Observed INV-2 And CMP-2 Interaction Surfaces

Recorded as evidence for R2Q-4 and R2Q-6; no evaluation performed.

```text
I-1   The hub entry-return enforcement chain (K-7) runs
      governance → protected_core → precedence → lifecycle →
      federation gates at accessor time, before any invocation;
      pipes additionally run governance → security → compatibility
      (L451–454). The chain's position relative to INV-2's
      seven gates (which evaluate at the moment of use) is an
      analysis question.

I-2   Override acceptance in the X.6.4 contract requires
      compatibility_validated as a precondition flag (K-8,
      L336–337) — a construction-time validation record, distinct
      from CMP-2's use-time reference-context evaluation. Whether
      the flag pre-empts, consumes, or merely coexists with the
      CMP-2 gate is an analysis question (R2Q-6).

I-3   Precedence arbitration failure in the coercion funnel
      terminates in a RuntimeError with diagnostic details (K-2,
      L406–411) — loud, but its mapping into FR-CAN-1 FF-classes
      is unevaluated (R2Q-5).

I-4   The X.6.4 typed error taxonomy (K-8) includes
      CompatibilityOverrideViolationError — a compatibility-named
      failure class raised in the overlay domain. Whether this
      constitutes a new failure class relative to ADR-0153's
      no-new-classes determination, or an FF-6-classified
      projection, is an analysis question (R2Q-5).
```

---

# 7. Overlay Behaviour Inventory

The commission §5 R2Q-7 requires each identified overlay behaviour to
be retained, amended, retired or routed with **no silent preservation**.
This inventory is the complete population of observed overlay
behaviours (subject to A-1) and is the backbone for AC-RES2-8. The
Disposition column is deliberately empty: dispositions are recommended
in D-RES2-2 and determined by the Authority in the submission review.

| ID | Behaviour | Evidence | Layer / Stage |
|---|---|---|---|
| OB-1 | Canonical six-layer precedence hierarchy declared as contract (fixed layer_order, deterministic, immutable-after-resolution) | K-1 | Contract declaration |
| OB-2 | Dual precedence orderings: X.6.4 chain (runtime_hub highest) vs contract-layer chain (stdlib→plugins→workspace→scena, later-overrides-earlier, INV-8 transitivity) | K-1, K-5, U-1 | Contract declaration |
| OB-3 | Overlay conflict detection (duplicate target → contract violation; typed OverlayConflictError) | K-8 | Contract validation |
| OB-4 | Governance-gated overrides (approver required for explicit; four validation flags required; typed violation classes) | K-8 | Contract validation |
| OB-5 | Construction-time layer stamping (builder assigns precedence metadata per source; static→runtime_registry_hub, dynamic→loader_discovery/plugin_override; no_override_protected_core on pipe chains) | K-6, K-11 | Hub construction |
| OB-6 | Workspace/scena/stdlib overlay ingestion into hub construction (with_workspace_overlays alias chain; scoped governance defaults per source scope) | K-11, K-12 | Hub construction |
| OB-7 | Governed coercion funnel (coerce_runtime_registry_hub: shim lifecycle + security gate + arbitration blocking non-DOMINANT + governance projection) | K-2 | Hub construction (boundary) |
| OB-8 | Precedence arbitration engine participation (X.8.6.5 evaluator; EvaluatorSignal / PrecedenceResultState) | K-2, K-10 | Evaluation pipeline |
| OB-9 | Accessor-time precedence policy enforcement (authoritative-policy-only; ungoverned artefacts admissible) | K-7 | Entry return |
| OB-10 | Hub non-selection posture (hub does not select, rank, arbitrate, register; precedence authority resides in contracts/evaluators per ADR-0097) | K-10 | Role baseline |

---

# 8. Sources Examined

```text
Code (E-1)
  chorais/execution/registry_precedence_overlay_contract.py  (full read)
  chorais/execution/hub.py                                   L440–560
  chorais/execution/discovery.py                             (grep surface:
      L107–120, L478–483, L597–638, L1267–1293, L1488–1492,
      L1575–1639, L1861–1866, L2006–2039, L2079–2156)
  chorais/execution/compat/provider_registry_shim.py         L230–430
  chorais/execution/canonical_registry_contract.py           (grep surface:
      L47–51, L158–162, L386–434, L447–457, L522–524, L643–697)
  chorais/cli/cognition_integration.py                       (grep surface)
  chorais/cli/registry_loader.py                             (grep surface)
  chorais/cli/governance_utils.py                            (grep surface)
  chorais/cli/main.py                                        (grep surface)
  tests/unit/test_registry_precedence_overlay_contract_x64.py (full read)

Doctrine (E-2)
  docs/adr/ADR-0097-registryhub-architectural-role.md        (full read)
  docs/adr/README.md                                          (index)

Programme records (E-3 / E-4 / E-5)
  .fugue/future/future-concern-register.md                    L884–908 (ED-33)
  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
      prr-01-findings-v1.md                                   L402–439, L620–700
  ADR-RES-02-COMMISSION-01 (filed programme-history record)
  ADR-0151 / ADR-0152 / ADR-0153 (docs/adr/, adopted)
```

---

# 9. Authority Observation

No position is adopted in this package.

The discovery establishes that the ED-33 conflict is real, exactly
located, and correctly scoped; that the overlay estate comprises ten
distinct observable behaviours; and that the estate already records a
role baseline (ADR-0097) placing precedence authority in contracts and
evaluators rather than at the hub.

Whether those behaviours can stand within Identity, Addressability and
Resolution doctrine — and which must be retained, amended, retired or
routed — is reserved to the analysis package (D-RES2-2) and the
Authority's disposition of ADR-RES-02.

```text
No position is adopted.
```
