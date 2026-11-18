# Canonical Contract Register

Status: Derived artefact — initiated by the Register Reconciliation Act 2026-11 (Architecture Completion Phase Reconciliation), 2026-11-13
Authority: ADR-0140 Canonical Lattice Object Schema (sole contract authority)
Obligation origin: ADR-0140 Follow-On F-4 — post-ratification production of one contract per inventory class, with fields derived mechanically from the ratified responsibility tables
Subordination: This Register has no authority beyond the contracts; a divergence between Register and record resolves to the record (ADR-0140 Determination discipline)

Scope note: This initiation records the class-level contract entries
established by the ratified distributed-fabric records (ADR-0142, ADR-0143)
with the metadata required by the Register Reconciliation Act 2026-11
(WP-06). Field-level contract production — the mechanical derivation of
per-class fields, types, references and enumerations per ADR-0140
Determinations 2–7 — remains the outstanding Follow-On F-4 obligation and
requires its own production pass; nothing on this page substitutes for it.

---

## Contract Class Entries

### FF-A — Fabric Identity

```text
Identifier:        FF-A
Title:             Fabric Identity
Source Authority:  ADR-0142 (Determination 8)
Status:            Ratified
Class:             Identity construct set — no stored record class
Authority:         ADR-0140
Lineage:           Ratified 2026-11-12 with ADR-0142 (Stage 4);
                   consumed by FF-B, by the FF-C Membership Record
                   and by ADR-0130 exchange records
```

### FF-B — Capability Advertisement Record

```text
Identifier:        FF-B
Title:             Capability Advertisement Record
Source Authority:  ADR-0142 (Determination 8)
Status:            Ratified
Class:             Contract Grade
Authority:         ADR-0140
State set:         Active / Withdrawn — the complete ratified
                   advertisement state set per ADR-0142 as aligned
                   by the DF-B remediation (MF-1) and recorded by
                   the DF-B disposition act; never empty
Lineage:           Ratified 2026-11-12 with ADR-0142 (Stage 4);
                   consumed unchanged by ADR-0143; the advertisement
                   lifecycle mechanics are membership doctrine
                   (ADR-0143); consumed unchanged by ADR-0144 as a
                   placement input at whole-MCD granularity
```

### FF-C — Membership Record

```text
Identifier:        FF-C
Title:             Membership Record
Source Authority:  ADR-0143 (Determination 9)
Status:            Ratified
Class:             Contract Grade
Authority:         ADR-0140
Lineage:           Ratified 2026-11-13 with ADR-0143 (Stage 5);
                   one new record class; consumed by ADR-0144 as a
                   placement input (membership standing,
                   participation and availability)
```

---

## Integrity Verification (WP-08, Register Reconciliation Act 2026-11)

```text
FF-A  present — reconciles against ADR-0142 D-8            PASS
FF-B  present — reconciles against ADR-0142 D-8 and
      ADR-0143 (consumed unchanged)                        PASS
FF-C  present — reconciles against ADR-0143 D-9            PASS
FF-D  does not exist — ADR-0144 AF-10 records that
      FF-D is not required, no new contract class exists,
      no locality class exists and no budget class exists  PASS
```

ADR-0140 remains the sole contract authority. No additional contract
class is created or recorded by this Register. The class inventory is
closed by derivation under ADR-0140's ratified admission rule; any
future class requires a ratified ADR granting artefact or record status
with a derivable structure, plus formal amendment discipline.

---

## Register Maintenance

This Register is derived, mechanically subordinated and post-ratification.
Entries are added or amended only when a ratified ADR creates or amends a
contract class, and recording occurs at the then-current Register
Reconciliation Act. Last reconciliation: 2026-11-13 (Register
Reconciliation Act 2026-11).
