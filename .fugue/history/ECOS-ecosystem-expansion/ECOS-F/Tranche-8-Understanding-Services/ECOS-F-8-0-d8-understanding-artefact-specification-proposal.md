# ECOS-F:8:0 — D-8 Understanding Artefact Specification Proposal

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Authority-ready proposal comprising the artefact
> definition, lifecycle, identity posture, admission posture, provenance
> posture, trust posture, replay posture and certification posture
> (commission §5 D-8).
>
> **PROPOSAL — NOT A DETERMINATION.** Everything below is a recommendation
> to the Authority. No class is granted, no work unit is opened, no
> implementation is authorised. Schema and field structure remain
> work-unit concerns (DI-C); this proposal fixes the **class boundary and
> governing behaviour** only (charter approval §6).

---

## 1. Artefact definition

**The Understanding Artefact** is the durable, descriptive output record
of an Understanding Event — the persisted realisation of the ACA-09 D-1
output layer (Understanding Results / Candidates / Signals). Full
definition, exclusions and DI-C property mapping: **D-1 §2–§2.2**.

One class. It may describe, characterise, organise and synthesise within
authorised boundaries; it shall never decide, govern, authorise, grant,
or determine admission, trust, identity or resolution (Understanding
Boundary Clause; charter approval §7; any ambiguity → D-CON-1 CR-3).

## 2. Lifecycle posture

Production (deterministic, execution-scoped) → Admission (named
pipeline) → Durable record → Use (seam-resolved, Layer-B trust at use) →
optional consumption by Engram Construction as a separate governance-
gated stage. Rules L-1..L-5 (no self-promotion; CR-5 monotonicity;
version = identity event; no self-owned evolution/maturity machinery;
retirement ≠ identity event): **D-1 §5**; boundary interaction:
**D-6 §2**.

## 3. Identity posture

- Identity per **ADR-0151**: `{namespace, name, version}`, canonically
  `namespace/name@version` (D-1); version change = new identity; the old
  version persists and is never rewritten (D-3); lineage
  `supersedes`/`derived_from` on identity-constituting events; loud
  typed failure at use; no proactive reference repair (D-4).
- **Authority decision item (proposed DI-N): namespace selection** for
  the class — namespace delegation is an authority act (ADR-0152 D-G).
  Executor recommends the class be registered within the ECOS-governed
  namespace family consistent with Register Revision 12 (R-1), with the
  concrete namespace string fixed by authority.
- Addressability per ADR-0152: reference layers L1–L4; category never
  enters identity; resolution exclusively via the Registry Seam (M6-7);
  Resolution Ambiguity / Version Not Found fail closed.

## 4. Admission posture

Enters exclusively through the named pipeline **Construct → Ingest →
Validate → Arbitrate → Coerce** as mapped by ECOS-CON-ADM-01 (BC-1);
certified pipeline machinery consumed, not a seam extension; every
admission delta classified through CR-9 (M6-5); fail-closed at every
stage; denials persist nothing; Arbitrate conformant-by-absence for this
class. Full path: **D-5 §1**.

## 5. Provenance posture

- **PR-1..PR-6** carriage floor on every artefact (ADR-0157 D-4):
  PR-1 Authority Origin · PR-2 Authority Domain · PR-3 Lineage ·
  PR-4 Evidence · PR-5 Delegation · PR-6 Integrity Context.
- Chains extend only, never rewrite (**CR-5**; ADR-0157 D-6) — M6-4.
- Trust verdicts, grants, interpretations and acceptance decisions never
  travel as provenance; carried provenance ≠ trusted provenance
  (ADR-0157 D-5 clarification).
- Unanswerable required provenance element → **FF-9 fail closed**; the
  historical "partial lineage is valid" principle never lowers the
  carriage floor (D-2 #17).

## 6. Trust posture

- **Layer-B consumption only** (ECOS-CON-TRUST-01 §5; BC-3; M6-8):
  evaluated at use, never cached, never propagated; local and sovereign;
  INV-2-owned use posture.
- Layer A remains admission-side and absent from the class surface
  (conformant-by-absence, ECOS-CON-TRUST-01 §3).
- No stored trust metadata of any kind on the artefact (supersedes
  historical Engram trust-metadata concept, D-2 #19); favourable
  provenance never writes a trust outcome (ADR-0157 D-6).

## 7. Replay posture

Deterministic replay of understanding production (R-1): same pinned
inputs → same artefact; inputs pinned via provenance/canonical digests
(R-2); provider-independent (R-3, M6-9); replay is an Understanding
concern — Engram outcome taxonomy out of scope (R-4); round-trip
byte-identity (R-5); fail-closed on unanswerable inputs (R-6). Evidence
model: canonical digest + persisted run evidence + trace corpus,
re-realised at certified grade from demo patterns (AP-6). Full model:
**D-7**.

## 8. Certification posture

- **DI-A shape**: CP-4 Certified Estate + Understanding Capability
  Extension = ECOS-F:8 Certification Target; CP4-C1..CP4-C8 remain the
  floor; **no new certification family or boundary**.
- **DI-C class properties** (deterministic, provenance-carried,
  grant-free, admission-governed, seam-resolved, certification-traceable)
  are the certification claims; M6-1..M6-10 are the milestone evidence
  set (DI-B, verbatim).
- **Record-class grant**: recommended to follow the ACA-09 D-3..D-6
  pattern — an authority determination granting canonical record-class
  status, with schema governance via the ADR-0140 contract family and
  the class's granting determination recorded as provenance (D-1 §4;
  D-9/A4). The open instrument-form question (ACA-09 D2-5, EXEC L119–129)
  is routed, not assumed away.
- **Engram Boundary + Deterministic Replay are closure-critical**
  (CA-4; IS-6/IS-7; :8:5/:8:6 closure-critical dependencies).

## 9. Explicit proposal boundaries

This proposal does **not** fix: concrete schema or field structure
(DI-C — work-unit scope); namespace string (authority item, §3); the
class's serialisation format (no format adopted corpus-wide — ADR-0157
D-11; historical F.12 open); any implementation. It does **not** open
ECOS-F:8:1 (commission §6).

*End of D-8.*
