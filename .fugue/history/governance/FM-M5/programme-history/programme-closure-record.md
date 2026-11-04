# FM-M5-PROGRAMME-CLOSE-01 — Programme Closure Record

## Programme Dormancy, Reactivation and State Queryability

> Record type: programme closure record (programme-history).
> Act: FM-M5-PROGRAMME-CLOSE-01 — Type: Programme Closure Act — Status: **Authorised** (Tech Lead, 2026-11-03).
> This act closes FM-M5. It does not modify ADR-GOV. It does not modify the adopted capability.

---

## 1. Programme

| Field | Value |
|---|---|
| Programme | FM-M5 |
| Name | Programme Dormancy, Reactivation and State Queryability |
| Type | Framework Lifecycle Extension |
| Execution model | Single tranche — M5-T1 (Lifecycle Extension Evaluation), CLOSED 2026-11-03 |
| Duration | 2026-11-03 → 2026-11-03 |
| Pre-closure state | OPEN · INTER-TRANCHE |
| Post-closure state | **CLOSED · RETIRED** |

## 2. Closure Date

2026-11-03.

## 3. Determination Result

Exactly one determination is rendered by this act:

**FM-M5 — COMPLETE**

Basis chain (each stage evidence-backed):

| Stage | Record | Outcome |
|---|---|---|
| Discovery | M5-D1 Programme Dormancy Evidence Assessment | Genuine lifecycle gap identified (evidence register E1–E14) |
| Design | M5-D2 Lifecycle Extension Draft | Minimal extension: one state, two transitions, two records (DP-1…DP-6) |
| Adoption | M5-D3 Authority Determination | **AO-02 PARTIALLY ADOPT** (exactly one outcome) |
| Application | FM-M5-APPLICATION-01, FM-M5-APPLICATION-02 | Determinations APPLIED; AC-1…AC-7 PASS both |
| Consumption | ADR-GOV-DORMANCY-01 | First live consumer; ADR-GOV → OPEN · DORMANT; C1–C4 + D-1 verified |
| Validation | FM-M5-EVIDENCE-REVIEW-01 | **CAPABILITY VALIDATED** (§9); §8: evidence-supported across all five stages — "may close as COMPLETE" |

No successor tranche is required. No unresolved programme objective remains. No unresolved programme authority question remains. No additional evidence is required for FM-M5 itself.

## 4. Completion Authority

FM-M5-PROGRAMME-CLOSE-01 — Type: Programme Closure Act, Status: Authorised, granted by the programme authority (Tech Lead), 2026-11-03. Programme Close did not act as the completing authority; the determination record (FM-M5-EVIDENCE-REVIEW-01) and this authorised act together supply PC-1 and PC-2.

## 5. Programme Findings

| Finding | Recorded result |
|---|---|
| PF-01 Objective achieved | The capability **DORMANT / PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01 / INTER-TRANCHE → DORMANT / DORMANT → INTER-TRANCHE / D-1 (Dormancy ≠ Retirement)** was identified, designed, adopted (AO-02), applied (APPLICATION-01/02) and consumed successfully (ADR-GOV-DORMANCY-01) |
| PF-02 Queryability objective achieved | The founding question — "What were we doing?" without replaying programme history — is resolved: dormant programmes expose reason, governance position, questions, concerns, deferred territory, restart conditions and last decision through a single authoritative surface (verified live: FM-M5-EVIDENCE-REVIEW-01 §3, all six answers present, zero template drift) |
| PF-03 Discovery objective achieved | `.fugue/programmes/INDEX.md` provides programme discovery, operational navigation, authority attribution and state visibility while state domains remain authoritative (FM-M5-EVIDENCE-REVIEW-01 §4) |
| PF-04 Capability validation achieved | The capability is no longer merely designed or applied — it has been **consumed** through ADR-GOV-DORMANCY-01, which transitioned ADR-GOV OPEN · INTER-TRANCHE → OPEN · DORMANT without governance mutation, retirement or closure |

## 6. Disposition of Evidence Review Findings (UF-1 … UF-5)

Dispositioned exactly as directed by the act; recorded here as the authoritative disposition record:

| Finding | Disposition | Routing / note |
|---|---|---|
| UF-1 Registry seed-derivation observation | **ACCEPTED** | Registry generation remains an operational concern of future registry maintenance; a row-derivation check ("verify each row against the programme's programme-open record, not entry/readiness evidence") is lesson-carried for that work. No further FM-M5 work required |
| UF-2 Dual-marker coexistence observation | **ACCEPTED** | Recorded as implementation guidance for future dormancy acts: a dormancy marker may note the supersession relationship to a co-resident CLOSED `active-tranche.md` explicitly in its preamble/reason. No lifecycle change |
| UF-3 Stale working-state prose | **ACCEPTED AND CLOSED** | Administrative maintenance item, not a programme concern. Mooted by closure: FM-M5's own stale "next expected consumer" note is superseded by the dated closure addendum to `active-tranche.md`; the pattern-lesson (markers age slower than prose — reinforces DP-2) stands recorded |
| UF-4 Placement-note requirement | **ACCEPTED** | To be maintained through future template evolution: registry discipline should require noting non-standard programme-state placement (ECOS precedent). No additional authority action |
| UF-5 Zero template drift | **ACCEPTED AS VALIDATION EVIDENCE** | Finding closed; no routing required. Constitutes positive evidence that the verbatim-template discipline survived its first live consumer |

None of UF-1…UF-5 is FM-M5-owned debt (debt register §2 remains empty); all are informational carry-forwards owned by future maintenance/template work, not by any successor programme.

## 7. Carry-Forward Record

| ID | Item | Status at closure | Destination |
|---|---|---|---|
| CF-01 | ADR-GOV | **OPEN · DORMANT** — unchanged by this act | Continues under ADR-GOV authority. Restart only via PROGRAMME-RESTART-01 on satisfied R1 (materially new evidence) or R2 (authority-directed reopening), per `.fugue/state/adr-gov/programme-dormancy.md` |
| CF-02 | Global skill promotion | Pending separate authority decision | Project-local applied skill set (fugue-governance v1.7, fugue-startup v1.3, fugue-tranche-open v1.8, fugue-reconcile v1.2) stands; promotion is a separate authority act, no ownership transfer from FM-M5 |
| CF-03 | Future dormancy/restart consumers | Capability available | Programme-specific authority acts (e.g. a future PROGRAMME-DORMANCY-01 or PROGRAMME-RESTART-01); the capability exists independently of FM-M5 |

## 8. Debt State

Final classification: **Resolved** (none routed, none deferred, none abandoned, none unknown). The debt register was empty at opening (substantive finding) and no FM-M5-owned debt arose during execution; UF-1…UF-5 are informational, dispositioned above, and owned by future maintenance/template work rather than constituting programme debt.

## 9. Archive Verification

| Archive location | Contents | Verification |
|---|---|---|
| `.fugue/history/governance/FM-M5/programme-state/` | Frozen operational state (7 byte-copies), programme-summary.md, snapshot copies of programme-close-checklist.md and programme-close-report.md | Created and populated under this act; frozen copies pre-date the retirement addendum (frozen `active-tranche.md` preserves pre-retirement operational text exactly — see close report §2) |
| `.fugue/history/governance/FM-M5/programme-history/` | This closure record | Created under this act |
| History Root (pre-existing, referenced) | programme-charter.md, programme-completion-model.md, programme-debt-register.md, programme-map.md, FM-M5-EVIDENCE-REVIEW-01.md, M5-T1/, APPLICATION-01/, APPLICATION-02/ | Verified present; no relocation, no rewriting |
| `.fugue/state/fm-m5/` (retired, held in place) | Original operational artefacts + retirement addendum to active-tranche.md + close checklist + close report | HITL-3 precedent: preserved in place, nothing deleted |

Successor programmes can discover FM-M5's full history from the History Root without any active-state artefact.

## 10. Governance Effect

- **Capability status: ADOPTED · APPLIED · VALIDATED — unchanged.** Closure of FM-M5 does not affect the adopted dormancy capability, the registry capability, or any consumer of them. Capability provenance attributions (e.g. `.fugue/FUGUE_ARCHITECTURE_V1.md` §4) are historical attribution and remain accurate post-closure.
- **No governance created. No governance modified. No question resolved. No concern reclassified. No ownership transferred.**
- ADR-GOV remains OPEN · DORMANT with 0101…0105 ACCEPTED GOVERNANCE, 39 ACTIVE questions, IC-A…IC-E, ADR-GOV-0106 at REQUIRE ADDITIONAL EVIDENCE — all unchanged by reference. ECOS remains OPEN · INTER-TRANCHE — unchanged.

## 11. Programme-State Transition

```text
FM-M5
  OPEN · INTER-TRANCHE
        ↓  FM-M5-PROGRAMME-CLOSE-01 (Programme Closure Act, Authorised)
  CLOSED · RETIRED
```

Registry updated by this act per R-2: FM-M5 row moved from OPEN · INTER-TRANCHE to CLOSED · RETIRED (refresh 3). D-1 consistency: FM-M5 carries a completion determination and therefore retires — it does not enter dormancy (FM-M5's own adopted rule, applied to FM-M5 itself).

## 12. Closure Conclusion

FM-M5 successfully identified a lifecycle gap, established a minimal lifecycle capability, achieved AO-02 PARTIALLY ADOPT, applied the capability to the methodology, established programme registry discovery, validated the capability through real-world consumption (ADR-GOV-DORMANCY-01), and left Fugue with a durable mechanism for programme dormancy, restartability and discovery.

The programme is therefore concluded.

**FM-M5 — STATUS = CLOSED · OUTCOME = COMPLETE**

Capability: ACTIVE · VALIDATED. Registry: ACTIVE. ADR-GOV: OPEN · DORMANT.

---

End of FM-M5-PROGRAMME-CLOSE-01 Programme Closure Record