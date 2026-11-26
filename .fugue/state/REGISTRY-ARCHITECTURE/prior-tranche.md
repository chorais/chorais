# Prior Tranche — REGISTRY-ARCHITECTURE

> Authoritative inter-tranche reference (fugue-tranche-closure v1.1
> Phase 13 pattern). Regenerated 2026-11-25 upon RA-FED:5 closure — the
> final tranche of the programme. The programme is now **POST-PROGRAMME**;
> this reference now serves the **Programme Reconciliation Review** (the
> next authority event) rather than a successor tranche opening.
>
> Lineage note: the previous version of this file recorded RA-API:4 and
> served as the inter-tranche reference (and TIER-2 charter substitute)
> consumed at RA-FED:5 opening. This version records RA-FED:5 and notes
> all predecessors. Prior version content is preserved in session and
> authority records; never silently discarded (B9 — additive baseline
> discipline; historical records never edited).

## Identifier

```text
RA-FED:5
```

## Name

```text
Registry Federation
```

## Closure Date

```text
2026-11-25
```

## Closure Authority

```text
AD-RA-FED-5-CLOSURE-01 (EFFECTUAL UPON ISSUE, 2026-11-25) — §17: "The
Registry Federation tranche is hereby closed." §18: RA-FED:5 COMPLETE;
REGISTRY FEDERATION ESTABLISHED. §19: five tranches CLOSED, five
architectural layers Established; PROGRAMME STATE: POST-PROGRAMME.
Verbatim record:
.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-RA-FED-5-CLOSURE-01.md
Submission review (preceding act): AD-RA-FED-5-SUBMISSION-01, filed at
programme-history/AUTHORITY-AD-RA-FED-5-SUBMISSION-01.md
Reconciliation memorandum (between review and closure):
RA-FED:5-RF-1-RF-2-RECONCILIATION-01, filed at
programme-history/AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md
```

## Closure Record Location

```text
.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/session-log.md
(§6 deliverable record; §7 submission review + reconciliation record;
§8 closure determination)
Precedent note: closure executed on the RA-TAX:2/RA-REL:3/RA-API:4
precedent — session log + authority record + this reference standing in
for the successor-input function. The full fugue-tranche-closure v1.1
package (reconciliation-report, ratification-record, capability
assessment, closure-record.md, successor charter) was not produced for
tranches 2–5; the deviation is recorded in session-log §8, not silent.
```

## Deliverables (all ACCEPTED at closure)

```text
.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-federation-model-v1.md   (D-14)
.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-discovery-model-v1.md    (D-15)
.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-convergence-model-v1.md  (D-16)
.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-trust-model-v1.md        (D-17 — ACCEPTED AS COMMISSION EXTENSION)
```

Note: D-17 was an Authority-supplied extension beyond commission §11's
D-14/D-15/D-16 set, accepted as a valid tranche deliverable addressing a
material architectural gap (AD-RA-FED-5-SUBMISSION-01 WF-TR1).

## Standing Pauses

Carried in force, none lifted by this closure (A1 at opening:
"No Pause Required"):

- B1 — ADR-RX-01 no-implementation pause (in force unlifted)
- B3 — O-R10 consensus-before-arbitration
- B5 — XM8 freeze discipline
- B6 — HITL-3 reference corpus sentinels
- B7 — protected areas approval-gated; `archive/` always protected
- B8 — thirteen ECOS-F standing pauses; Lattice DF-B/DF-C uncommissioned
- B9 — additive baseline discipline; historical records never edited
- B2, B4 — recorded in force and adjacent

## Adopted Doctrine (this closure; binds all future Authority action)

```text
FED-1     Federation Unit — Authority Domains are the federation
          participants; federation is an interaction between authority
          domains, not between runtimes, nodes, processes or transports
FED-2     Visibility ≠ Propagation
FED-4     Authority Boundary = Federation Boundary
DIS-5     Authority Visibility Model — federation may expose visibility
          without transferring authority or authoritative state
Visibility chain (foundational discovery chain):
          Advertise → Visible → Discover → Resolve → Validate → Invoke
WF-DIS2   Visibility ≠ Discoverability; Discoverability ≠ Resolution
CON-2     Federation convergence = Equivalent Understanding of
          authoritative declared state — equivalence of Interpretation /
          Resolution / Validation / Failure Outcomes, but not of Storage
          / Runtime / Representation / Encoding (Replica Equality
          REJECTED as governing convergence model — WF-CON1)
CON-3     Authority Agreement — required component of convergence,
          not a complete definition
TR-1      Trust Requires Provenance
TR-2      Authority Provenance Model — Authority Origin + Authority
          Domain + Lineage + Evidence + Delegation (PR-1..PR-6 minimum
          provenance requirements; Integrity Requirement specified,
          not Integrity Mechanism)
TR-3      Trust is Local; Provenance is Federated
WF-TR3    Provenance ≠ Trust
FR-CAN-1  Canonical Failure Registry (RF-1 RESOLVED) — semantic meaning
          of a failure class is authoritative; ordinals secondary.
          Canonical numbering: FF-1 Advertisement, FF-2 Discovery,
          FF-3 Authority, FF-4 Resolution, FF-5 Convergence,
          FF-6 Compatibility, FF-7 Policy, FF-8 Governance,
          FF-9 Provenance, FF-10 Trust. D-16 and D-17 are interpreted
          against this registry
TR-LAYER-1 Trust Is Layered (RF-2 RESOLVED) — Trust Layer A (Authority
          Trust: "may this authority be accepted?", established through
          TR-1..TR-4) is distinct from Trust Layer B (Use Trust: "may
          this capability be used?", established through INV-2);
          local policy remains sovereign; equivalent understanding
          requires equivalent Authority Trust evaluation but not
          equivalent Use decisions
Integrated federation flow (extends INV-2, does not replace it):
          Advertise → Visible → Discover → Resolve → Verify Provenance →
          Authority Trust → Type Match → Capability → Compatibility →
          Use Trust → Access → Invoke
```

Federation constraints remain standing doctrine: OC-01 (FC-NEUTRAL-1,
FFP-1..FFP-8, FED-Q1, CL-1..CL-8, MESH-1, CRI-LT-1), OC-01A (FR-1,
FR-2, CFR-1..CFR-6, CFR-T1), OC-01B (FG-1..FG-4, FFT-1..FFT-3), with
CL-9..CL-11 (D-17) extending the conformance framework and FR-CRI-1
(locality interaction rule) satisfied and retired with the tranche.

Inherited standing doctrine (unchanged): TM-1, FM-7, TY-8, RL-M, RF-2,
AD-1, AP-M, CAP-1, CMP-2, INV-2, INV-4, TP-1..TP-10, registry-core-v1
C-1..C-7 / O-1..O-6 / RP / OP / P-series, registry-identity-v1 I-1..I-11.

## Carried Matters (all un-dispositioned; route to Programme Reconciliation Review)

- **CRI-1 (Registry Locality & Resolution)** — RECORDED, DEFERRED;
  NOT dispositioned by this closure (§15). RA-FED:5 recorded (never
  dispositioned) locality/visibility/resolution/authority interactions
  in D-14 §14, D-15 §16, D-16 §17, D-17 §16, routed per FR-CRI-1 to
  CRI-1 Reconciliation. The recorded interactions are the reconciliation
  inputs.
- **CRI-2 (Lattice Validation)** — RECORDED, DEFERRED; NOT dispositioned
  (§15).
- **CRI-LT-1 (Chorais/Lattice litmus test)** — standing future
  evaluation per OC-01 §10; the adopted equivalent-understanding
  convergence model and cross-language conformance framework are the
  evaluation criteria.
- ED-30 (addressing/discovery boundary ownership) — open
  (registry-identity-v1 §7); destination later authority.
- T-10 residual naming; Type↔Contract co-extensivity; per-Family type
  catalogues — carried from RA-TAX:2 §9, routed as recorded there.
- Plugin positions remain OPEN in the corpus; plugins stay
  implementation-class vocabulary — no plugin doctrine (G-11 allocated;
  ADR-0102 deprecation semantics stand).
- Concrete compatibility policy schema/vocabulary; concrete
  discovery-expression syntax — implementation estate (D-12 §10; G-9).
- Identity retirement; issuance mechanics — open (registry-identity-v1
  §7), later authority.
- Programme-level retirement items: tranche-local working-state
  artefacts (active-tranche.md, initial-decor.md, startup-report.md,
  tranche-decor.md, tranche-open-report.md) remain in the state domain,
  un-deleted — state retirement was outside this closure's granted
  authority and is deferred to the Programme Reconciliation Review
  (recorded in RA-FED-5 session-log §8).

## Capability Summary

Five ratified, implementation-neutral specification layers now exist:

```text
Registry Core              — what participates        (RA-CORE:1)
Registry Taxonomy          — how participation is organised (RA-TAX:2)
Registry Relationships     — how participation connects     (RA-REL:3)
Registry API Architecture  — how participation is exercised (RA-API:4)
Registry Federation        — how participation crosses authority
                             boundaries                     (RA-FED:5)
```

RA-FED:5 delivered: the federation unit (Authority Domains), the
federation payload posture (Authoritative Declared State expressed
through Visibility/Discovery/Resolution relationships), the visibility
chain and its separations (visibility ≠ discoverability ≠ resolvability),
the convergence model (Equivalent Understanding, Replica Equality
rejected), the trust/provenance architecture (provenance federated,
trust local, provenance ≠ trust, layered trust), the canonical failure
registry (FF-1..FF-10) and the integrated federation flow extending
INV-2. All findings language-, runtime-, platform- and
transport-neutral (OC-01 gates FED-Q1/CL-1..CL-8/MESH-1 satisfied;
CRI-LT-1 standing). Nothing Operational or Production Proven — no
implementation exists by design (B1 unlifted). The programme-wide
object-carried-meaning pattern (Identity, Authority, Evidence, Lineage,
Type, Relationship, Capability, Compatibility all carried by Registry
Objects) extended through federation: meaning lives on objects, authority
lives in domains, declarations carry meaning.

## Final Disposition

```text
RA-FED:5 — COMPLETE · CLOSED (2026-11-25)

Programme REGISTRY-ARCHITECTURE — POST-PROGRAMME.

Five established layers (all CLOSED 2026-11-25):
  Registry Core              (RA-CORE:1)
  Registry Taxonomy          (RA-TAX:2)
  Registry Relationships     (RA-REL:3)
  Registry API Architecture  (RA-API:4)
  Registry Federation        (RA-FED:5)

FIVE-LAYER REGISTRY ARCHITECTURE ESTABLISHED.

Next authority event: Programme Reconciliation Review (per
AD-RA-FED-5-CLOSURE-01 closing marker). No successor tranche exists;
carried matters route to that review, not to a successor opening.
```

## Post-Closure Authority Activity (inter-tranche, historical)

Recorded in the previous version of this reference and preserved in
programme history: the pre-commission RA-FED:5 corpus (OC-01/OC-01A/
OC-01B opening constraints, PRE-1/PRE-2/PRE-3 framing papers,
RA-FED-5-AGENDA-01 planning guidance, RA-FED-5-CRI-1-RULING-01 locality
ruling) filed at `programme-history/` 2026-11-25 and binding on the
tranche. All consumed and satisfied; see
`RA-FED-5/session-log.md` §2 (R-FED-1..R-FED-8) and the authority
records. The programme charter provenance gap for RA-FED:5 (TIER-2 — no
successor charter from RA-API:4) remains a preserved historical
condition per the A3 determination.

---

```text
END OF PRIOR TRANCHE REFERENCE

prior-tranche.md — authoritative inter-tranche reference;
now serving the Programme Reconciliation Review (programme
POST-PROGRAMME)
```
