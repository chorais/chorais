# TD8 — Historical Doctrine Reconciliation Report

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP2 (Historical Doctrine Review)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11
Evidence basis: full corpus sweep of chorais (ECOS-F estate, platform-decisions, docs/adr) — see investigation record; every substantive occurrence classified per the commission's required scheme.

## 1. Existing Senses of Tension (Finding)

The programme uses "tension" in **four coexisting senses**, of which one is
formally reconciled and three are informal:

| Sense | Where ratified | Domain |
|---|---|---|
| **S-1 Protected concept `concept:tension`** | ECOS-F-12-0-d4 §2.2 (terminology reconciliation, carried as Annex D TD-2) | Knowledge-semantics; Level-2 derived-semantic-construct working position; Level 3 deferred; interview closed unresolved (TR-8: criteria A–D candidate-necessary, criterion E unresolved, joint sufficiency unestablished, all four provenance-backed counterexamples Missing) |
| **S-2 Architectural tension** | F:12 commission classification class T-6 (D-1 §1); used throughout ADR-0146/0150 | Commission analysis classification |
| **S-3 Programme tension** | F:12 D-5 tension register preamble ("open design pressures, evidence gaps, unproven hypotheses and governance exposures that do not take the contradiction form") | Programme-review artefacts |
| **S-4 Runtime disclosure sense** | `cmd/lrv/provider_llm.go:173` ("disclose the tension in EXPLANATION — never reconcile it away") + synaptic trace language ("claims in tension", trace.go:242) | Informal — connected to no ratified record |

The usage rule "bare word = programme sense in tranche records;
`concept:tension` for the protected concept" (D-4 §2.2) exists but is
recorded as *proposed, not self-effectuating* (TMR-4, Analysis/Recommendation
grade).

**TR-8 posture (must be honoured):** DORMANT-BY-RECORD; no request opened or
approved; execution gate closed; reopening only on materially new evidence;
the future-capability observation (runtime identification/derivation of
tension) is *preserved*, and TEN-03's review route has "no recorded
recipient", TEN-02 records no Tension-specific semantic authority identified.

## 2. Occurrence Classification (required output)

Every substantive occurrence classified per the commission's scheme
(design / semantic / relationship / governance / other). Headline counts:

| Classification | Representative occurrences |
|---|---|
| **Design Pressure** | knowledge-foundations C-R8 (IA-06 vs IA-07/08 evidence-chain tension, "accepted design risk"); PSU-006 L1028 & PSU-007 L864 (degradation postures vs fail-closed doctrine); registry-families T-3/T-4 + L806 (flattened-mirror mesh posture vs ratified doctrine); ADR-0150 (evidence-chain design tension d5 CX-1 → F:13 obligation FE-2(k); primary tension T-4; secondary tension T-6); ADR-0146 (T-6 design-space tension, ANSWERED; residual TR-10); ADR-0149 (TR-10 architectural component determined, tension REMAINS OPEN routed to GOV; TR-2 content boundary RESOLVED); ADR-0153 (AF-09 tension resolved by layering) |
| **Semantic Pressure** | registry-identity-addressability L200/L208/L412 (query alias & shorthand locator vs Registry Owns Meaning honesty); external-concepts ED-31 vs PSU-008 maturity wording; ADR-0132 (five-outcome taxonomy vs re-eval pipeline documentary tension) |
| **Governance Pressure** | registry-families T-1 (identity issuance unratified, F10-OQ1/F10-FC8); ADR-0146 L968 (TR-10 owned by :12:5/:12:7, positive attribution owned by GOV); ADR-0136 L1404 (two-record tension — governance records exempt from knowledge lifecycle but subject to governance-act disposal) |
| **Relationship Pressure** | S-4 runtime disclosure sense (provider EXPLANATION tension between perspective truth models; synaptic "claims in tension") — the closest ancestor of the operational primitive |
| **Other** | negative assertion registry-families T-2 ("a point of alignment, not tension"); file-name citations of `ECOS-F-12-*-d5-contradiction-and-tension-disposition.md`; systemic "ex**tension**" substring pollution (overcounts any automated sweep — noted as an audit hazard, not reconciled per-occurrence) |

## 3. Do Multiple Meanings Exist? (Yes — and they do not conflict in substance)

- The F:12 senses (S-1..S-3) are already reconciled *among themselves* by
  D-4 §2.2's three-senses table. The register's own preamble confirms the
  boundary: contradictions are pairs of recorded positions that cannot both
  be canonical; tensions are the non-contradiction-form pressures.
- **S-4 is unreconciled** — it lives in prose only.
- **The operational primitive defined by this act is a fifth, new sense**
  (S-5) — deliberate, separately commissioned, and defined in TD1.

One boundary instability is recorded: ADR-0150 shows the
contradiction/tension boundary is *authority-movable* (contradiction entry
C-12 was CLOSED-BY-RECLASSIFICATION as "a lifecycle-adjacent tension rather
than a flat contradiction"). The boundary is real but re-drawable by
Authority act. The primitive's definition (TD1 §4) is stated so that such
re-classifications remain governance acts on *records*, never changes to the
derivation posture.

## 4. Normalisation Recommendations (required output)

**NR-1 — S-5 (the operational primitive) is defined and named.** Unqualified
**Tension** in runtime and WS-G records means the TD1 definition. This usage
rule is proposed for ratification with the ADR-TENSION-001 acceptance.

**NR-2 — S-1..S-3 remain untouched.** F:12 records are historical; the
D-4 §2.2 usage rule continues to govern tranche-history documents. No F:12
record is reinterpreted, reopened or rewritten. TR-8 remains DORMANT-BY-RECORD.

**NR-3 — TR-8 linkage, explicitly recorded (not silent).** The operational
primitive *realises the future-capability observation preserved in TR-8*
(runtime identification/derivation of tension) under this separately
commissioned definition act. This act does **not** reopen the TR-8 Level-3
gate, does not resolve criterion E, and does not constitute the
"materially new evidence" trigger for TR-8 reopening — it is an
independently commissioned capability track. TEN-03's unrecorded review
route: this act is recorded as the recipient of record for the
definition-side review concern.

**NR-4 — S-4 is subsumed on implementation.** The provider disclosure
obligation and the "claims in tension" trace language become realisations of
the primitive's Understanding and Relationship axes. Until implementation,
S-4 prose remains valid as-is (no retroactive re-reading of accepted
evidence).

**NR-5 — Disambiguation markers of record.** For documents produced after
this act: `Tension` (capitalised, unqualified) = S-5 operational primitive;
`concept:tension` = S-1 protected dormant concept; "architectural tension /
design tension (T-6)" = S-2; "programme tension" = S-3. Bare lowercase
"tension" in prose remains ordinary English where context makes the sense
unambiguous.

**NR-6 — Substring-pollution hazard recorded** for any future automated
sweeps (word-boundary matching required; "extension" false positives).

## 5. Determination

Multiple meanings of tension exist (four historical senses + the new
operational primitive). They are reconciled without conflict by the usage
rules NR-1..NR-5. No historical record is invalidated. The F:12 tension
register remains the authoritative home of S-3; this act becomes the
authoritative home of S-5 (pending Authority ratification of ADR-TENSION-001).

AC-T1/A underpinnings satisfied; normalisation recommendations produced as
required by TD-WP2.
