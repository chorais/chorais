# M5-D3 — Authority Determination

## FM-M5 / M5-T1 — Programme Dormancy, Reactivation and State Queryability

```text
Programme:     FM-M5
Tranche:       M5-T1
Deliverable:   M5-D3 — Authority Determination (mandatory)
Action Type:   Authority Determination
Status:        DETERMINED
Outcome:       PARTIALLY ADOPT (AO-02) — exactly one outcome rendered (R4)
Date:          2026-11-03
Authority:     Programme authority (authority determination issued 2026-11-03)
```

---

# 1. Authority Summary

The programme authority has rendered the M5-D3 determination: **PARTIALLY ADOPT (AO-02)** — the minimal lifecycle extension proposed by M5-D2 is adopted in principle, with one provision (DP-4, closure-time generation) explicitly not adopted. The determination accepts M5-D1's central finding that a genuine lifecycle gap exists between OPEN · INTER-TRANCHE and Programme Retirement for programmes that remain valid, restartable, governance-retaining, question-retaining, concern-retaining, deferred-territory-retaining, yet have no active work and no planned tranche. The authority confirms that the primary problem FM-M5 addresses is **state queryability**, not governance, ownership or portfolio management.

This record captures the authority determination. It is a record of the act — the determination itself was made by the authority, not by this record or by any agent deliverable (R4; IC-5).

# 2. Authority Basis and Inputs

The determination was rendered against:

- **M5-D1** — `M5-D1-programme-dormancy-evidence-assessment.md` (confidence 88 HIGH): the established evidence population (E1–E14; classification register K-1…K-15), including the gap demonstration on the ADR-GOV test case (§4), the necessity proof (§5), the state-vs-transition and dormant-vs-retired resolutions (§6, §7), and the minimal extension shape (§9).
- **M5-D2** — `M5-D2-lifecycle-extension-draft.md` (DRAFT — NOT ADOPTED; confidence 85 HIGH): the lifecycle-extension proposal, including the specification (§3), templates (§3.4), skill-consumption specification (§5), severable closure-time provision (§6), queryability validation (§7), and the determination points DP-1…DP-6 (§9).

Consumed by reference: FM-M5-T1 Opening Commission (authority basis); rulings R1–R5; IC-1…IC-5; authority guidance AG-M5-1…7 and AG-M5-D2-1…6.

# 3. The Determination (verbatim capture)

The authority determination, issued 2026-11-03 with Status: DETERMINED:

> Exactly one outcome is rendered:
>
> **AO-02 — PARTIALLY ADOPT**
>
> This determination is rendered against the evidence established by M5-D1 and the lifecycle-extension proposal contained in M5-D2-lifecycle-extension-draft.md.
>
> The determination adopts the minimal lifecycle-extension capability supported by evidence while preserving the principle that lifecycle extensions are not programme governance.
>
> The authority accepts the central M5-D1 finding that a genuine lifecycle gap exists between OPEN · INTER-TRANCHE and Programme Retirement for programmes that: remain valid, remain restartable, retain governance, retain questions, retain concerns, retain deferred territory, have no active work, and have no planned tranche — as reflected in the evidence population assessed during M5-D1 and formalised in M5-D2.
>
> The authority further accepts that the primary problem identified by FM-M5 is **state queryability** rather than governance, ownership or portfolio management.

## 3.1 Determination-point dispositions

| DP | Subject | Disposition | Authority reasoning (captured) |
|----|---------|-------------|-------------------------------|
| DP-1 | Adoption outcome | **PARTIALLY ADOPT** | The lifecycle extension is adopted in principle. Application remains separate successor work under established ratification and application discipline. Adoption of concept does not itself modify any programme. |
| DP-2 | Combined marker + record (M5-D2 §3.4.1) | **ADOPTED** | One Read → One Answer directly satisfies the queryability objective and avoids recreating the reconstruction burden FM-M5 exists to address. |
| DP-3 | Restart destination | **ADOPTED AS DRAFTED** — DORMANT → INTER-TRANCHE, not DORMANT → ACTIVE | The corpus contains no observed bypass of the tranche-opening sequence. The adopted model preserves existing opening machinery and avoids introducing an unobserved shortcut. |
| DP-4 | Closure-time generation provision (M5-D2 §6 / S-5) | **NOT ADOPTED at this time** | Classified as useful, non-essential, and severable from the core dormancy capability. Dormancy remains an explicit authority act. The authority does not currently wish closure activities to produce dormant-state artefacts automatically or semi-automatically. May be reconsidered in future application work. |
| DP-5 | Dormancy prohibition D-1 (DORMANT ≠ RETIRED) | **ADOPTED** | A programme carrying a completion determination shall follow the existing retirement pathway and shall not enter dormancy. Considered foundational to the lifecycle extension. |
| DP-6 | Application sequencing | **ADOPTED** | Application remains successor work. This determination creates capability; it does not modify skills, modify ADR-GOV, transition existing programmes, apply templates, or change operational behaviour. Implementation follows established ratification/application practice. |

# 4. Adopted Capability

The following lifecycle capability is adopted (M5-D2 §3 specification, as dispositioned):

```text
ONE NEW STATE            DORMANT
                         (entered only from OPEN · INTER-TRANCHE, under
                         entry conditions C1–C4, M5-D2 §3.1.1)

TWO AUTHORITY TRANSITIONS
                         INTER-TRANCHE → DORMANT   (dormancy act)
                         DORMANT → INTER-TRANCHE   (restart act;
                         no DORMANT → ACTIVE edge, DP-3)

TWO LIFECYCLE RECORDS    PROGRAMME-DORMANCY-01   (combined live marker +
                         queryability record, DP-2; field set per
                         M5-D1 §8.1 / M5-D2 §3.3.1)
                         PROGRAMME-RESTART-01    (restart-act record,
                         M5-D2 §3.3.2)

RECOGNISED CONSTRUCTS    REACTIVATED = transition + authority act +
                         record (NOT a state)

ADOPTED RULE             D-1 Dormancy Prohibition: DORMANT ≠ RETIRED —
                         a programme carrying a completion determination
                         takes the existing retirement path and shall
                         not enter dormancy (DP-5)
```

**Severance recorded (DP-4):** the closure-time generation provision (M5-D2 §6, skill-consumption item S-5's optional offer) is **excluded from the adopted capability**. fugue-tranche-closure behaviour is unchanged: closure activities shall not generate dormant-state artefacts. Dormancy is entered only by an explicit, separate dormancy authority act.

# 5. Explicit Non-Adoptions

The authority explicitly declines to create:

- Programme governance
- Portfolio governance
- Ownership structures
- Funding structures
- Programme prioritisation
- Cross-programme coordination
- Direct DORMANT → ACTIVE transition
- Retirement replacement mechanisms

All remain outside FM-M5 scope (IC-3).

# 6. Governance Effect

```text
This determination:      ADOPTS LIFECYCLE CAPABILITY
It does NOT:             APPLY CAPABILITY

No programme state changes.
No active programme is transitioned.
No governance corpus is modified.
No question population is modified.
No concern population is modified.
ADR-GOV remains evidence only and unchanged.
```

Per DP-6 and IC-5: the determination creates capability only. Skill amendments, template promotion into skill documentation, and any future dormancy transition of any programme (including ADR-GOV) are successor ratification/application work consuming this adopted capability — separate authority acts, not part of M5-T1 tranche execution.

# 7. Consequences for M5-T1

- **M5-D4 (Implementation Guidance) is now authorised** — its condition ("only authorised if adoption or partial adoption is rendered") is satisfied by this determination. Scope: guidance for programmes, agent skills, state queries and the evidence population, consistent with the adopted capability as dispositioned here (excluding DP-4).
- The adopted-capability reference for M5-D4 and all successor work is **M5-D2 §3 as dispositioned by this determination** — specifically: §3.1 (state + entry conditions C1–C4), §3.1.2 (D-1 prohibition, DP-5), §3.2 (two transitions, DP-3 destination), §3.3–§3.5 (records, combined marker design DP-2, domain layout), §5 items S-1…S-4 and S-6 (S-5's optional provision excluded per DP-4).
- M5-D1's determination candidate (PARTIALLY ADOPT, AO-02) is confirmed by the authority. M5-D1 and M5-D2 therefore stand as the evidentiary and design basis of the adopted capability.

# 8. Result

```text
FM-M5 M5-D3:  PARTIALLY ADOPT (AO-02)

Adopt:        DORMANT
              PROGRAMME-DORMANCY-01
              PROGRAMME-RESTART-01
              DORMANT → INTER-TRANCHE
              Dormancy Prohibition (D-1)

Do Not Adopt: Closure-Time Generation Provision (DP-4)

Implementation: Successor Ratification/Application Work (DP-6)
```

The authority finds that FM-M5 has successfully demonstrated a lifecycle gap and established the minimum lifecycle extension required to preserve programme state, restartability and queryability without expanding into programme governance.

```text
Confidence Score: 92
Confidence Level: HIGH
```

Basis: this record is a verbatim-fidelity capture of the authority determination issued 2026-11-03 — the determination text is quoted without reinterpretation; the DP dispositions are mapped one-to-one to M5-D2 §9's determination points with the authority's stated reasoning preserved; the adopted-capability section restates M5-D2's already-verified specification with only the authority's dispositions applied; no construct, condition or boundary has been altered by this record. Residual uncertainty: none material — the only interpretive content (§7 consequence mapping) is a mechanical reading of the determination against the M5-D2 section structure, with the DP-4 severance stated explicitly to prevent silent drift.

---

*End of M5-D3 — Authority Determination*