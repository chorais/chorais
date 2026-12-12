# IPD-D2 — Archival Trigger Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

When does archival occur (IPD-2)? What is the authoritative trigger set of record, and how are simultaneous triggers resolved (ATP-1..ATP-6 precedence, IPT-2, IPT-3)?

## 2. Authoritative trigger set

| Trigger | Maps to | Fires when | Acts upon |
|---|---|---|---|
| **T1 Manual Preservation Act** | ATP-1 (highest) | An Authority or Programme preservation act is issued | Any class; overrides all automatic conditions |
| **T2 Governance Preservation Instruction** | ATP-2 | Review Required, Preserve For Audit, Legal Hold, Evidence Retention instruction is recorded | Classes D/E primarily; any class by instruction |
| **T3 Retirement** | ATP-3 | A record chain is retired (terminal, DEL-3; tombstone binds chain identity, DEL-4) | Class D chains |
| **T4 Supersession** | ATP-4 | A successor revision replaces a record; a replacement determination or ADR supersedes its predecessor | Class D records; Class A/B/C instruments |
| **T5 Closure** | ATP-5 | Commission, workstream, tranche or programme closes | Class E evidence; Class A/B/C instruments entering history |
| **T6 Policy Retention** | ATP-6 (lowest) | Age threshold or retention window expiry under a defined policy | Class F primarily; Class E post-obligation |

**Trigger completeness (IPT-2):** every candidate trigger named by the commission (Supersession, Retirement, Closure, Replacement, Version Advancement, Governance Action) is assigned: Replacement and Version Advancement are *forms* of T4 Supersession (a successor revision is a version advancement; a replacement determination is a supersession at instrument level); Governance Action decomposes into T1/T2. No trigger is unassigned.

## 3. Precedence rule

Where multiple triggers apply to the same artefact, **higher precedence wins**:

```
T1 > T2 > T3 > T4 > T5 > T6
```

A single artefact holds exactly one effective preservation instruction at any moment — the highest-precedence active trigger's. Lower-precedence triggers do not accumulate as conflicting instructions; they are *recorded* in the preservation catalogue as history but do not govern.

## 4. Override rules

- **T1 overrides everything.** A preservation act may direct any artefact into any preservation posture, including Preserve Forever for a Class F artefact. The act itself becomes Class A and is itself preserved forever.
- **T2 overrides automatic triggers but not T1.** A governance hold suspends policy retention (T6) and prevents closure-driven archival (T5) for held artefacts.
- **T3/T4 are structural, not discretionary.** They arise from the realised lifecycle (retire/supersede) and cannot be *prevented* by T5/T6; conversely T3/T4 cannot override T1/T2 — a retired chain under governance hold archivally persists **and** remains under hold: the hold governs access, retirement governs lifecycle posture. These triggers compose rather than conflict (see §5).
- **T5 cannot act on an artefact under T2.** Closure archives what is free to be archived.
- **T6 never acts on Class A/B/C.** Policy retention cannot expire an Authority act, an ADR, or an accepted determination. This is the taxonomy's permanent floor.

## 5. Conflict handling

Triggers compose into a *deterministic resolution order* (IPT-3):

1. Compute the set of active triggers for the artefact.
2. Sort by precedence; the highest governs the preservation posture.
3. T1/T2 additionally govern **access** posture independently of the lifecycle triggers T3/T4 (a held retired chain is: lifecycle-archived, access-restricted).
4. Exactly one effective posture results. If the resolution cannot yield exactly one posture (an ill-formed instruction, e.g. a T1 act that contradicts its own terms), the system **fails closed**: no archival action is taken, the conflict is disclosed as an explicit preservation failure, and no silent fallback occurs (SP-5 posture carried into preservation).

## 6. Preservation escalation rules

- Any trigger may **escalate** preservation (temporarily → conditioned → forever) without restriction.
- De-escalation (reducing preservation) is only lawful via:
  - expiry of the governing T2 instruction, or
  - a new T1 act explicitly superseding the prior preservation instruction (which itself must be recorded and preserved as Class A).
- Retirement (T3) is terminal in lifecycle but does **not** cap preservation: a retired chain escalates to permanent closed-chain preservation; it can never be de-escalated to Not Preserved. Deletion is not a preservation posture of Iceberg.

## 7. Determination

The authoritative trigger set of record is **T1..T6 with precedence T1 > T2 > T3 > T4 > T5 > T6**; override, conflict (deterministic resolution with fail-closed on ill-formed resolution) and escalation rules are defined as above. IPT-2 and IPT-3 satisfied; AC-IPD-2 and AC-IPD-11 satisfied.
