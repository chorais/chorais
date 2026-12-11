# TD5 — Derivation Model Assessment

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP6 (Derivation Model)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

Assess every candidate derivation input for the Tension primitive and
determine which are legitimate, which are not, and which are conditional —
with reasons grounded in the definition (TD1 §3) and in recorded programme
evidence.

## 2. Governing Rule

A derivation input is legitimate only if it contributes to satisfying
N-1..N-5 (TD1 §3): ≥ 2 meaning-bearing elements, opposing directional
influence, shared scope, unresolved adjudication, deterministic derivability.
Any input that can "create" tension without opposition is invalid — it
describes uncertainty, incompleteness or mere state, not tension.

## 3. Derivation Matrix

| Input | Verdict | Reason |
|---|---|---|
| **Relationship contradiction** (declared supports vs contradicts) | **Valid** | The canonical opposition form. Contradiction is the specialised, declared case of tension (TD1 §4); the contradiction pair is an opposing element set with shared participants. Evidence: I05 battery CE legs; `NegationOf` / `NegationPairs` classification. |
| **Support/opposition ratio** | **Valid** | Quantifies directional influence across a scope (N-2). The sub-conflict form SYN-TP1 identified: pressure below or beside the contradiction threshold. |
| **Understanding divergence** (digest divergence-of-record, MPV posture disagreement, candidate divergence) | **Valid** | Two understanding outcomes exert opposing influence over the same reasoning goal (N-1..N-3). Already live as disclosure obligation (provider_llm.go:173) and replay posture (TD-SYN-7 "divergence of record — reported, never repaired"). |
| **Governance churn** (repeated review / repeated escalation of the same claim) | **Valid** | Repeated unresolved review is opposing-influence-over-time on one governance question (N-4 unresolved). Forms the Governance axis (TD3 §3.5). |
| **Confidence reversal** | **Valid (conditional)** | Valid when the reversal is *across sources or revisions over the same scope* (0.92 → 0.12, I05 CE-3 — the delta is the opposition). Invalid as "low confidence": a single low-confidence element is uncertainty, not tension. The `ReversalDelta` posture is the natural threshold form. |
| **Provenance divergence** | **Valid (conditional)** | Valid when competing provenance chains attach to the *same claim* (CE-7 posture — chains retained, no collapse). Invalid when provenance merely differs across unrelated artefacts (no shared scope, N-3 fails). |
| **Strength** | **Conditional** | Never sufficient alone; legitimate only as one side of an opposing pair (strength asymmetry between supports and contradicts elements). Contributes to magnitude, not to existence. |
| **Temporal instability** | **Conditional** | Valid only for *overlapping* declared windows on the same participants. Disjoint windows are TemporalDistinct by ratified I05 classification (CE-4) — a distinction, not an opposition. Temporal instability contributes to relationship/assertion tension magnitude only where the temporal forms conflict. |
| **Revision chains** | **Conditional** | Valid when revision history shows directional reversal on the same claim (the record contradicts its own past). Invalid as "revisions exist": revision is normal lifecycle, not opposition. |
| **Absence / missing data** | **Invalid** | Incompleteness (TD1 §4). Missing elements cannot oppose; N-1 requires ≥ 2 present elements. |
| **Low confidence alone** | **Invalid** | Uncertainty (TD1 §4). No opposition exists. |
| **Multiple valid interpretations without recorded opposition** | **Invalid** | Ambiguity (TD1 §4). Interpretive plurality without opposing records of record fails N-2. |
| **Adjudicated opposition** | **Invalid** | N-4: governance-adjudicated opposition is *resolved* tension. Derivation functions must classify resolved opposition as resolved (magnitude 0 / status resolved), never as active tension. |
| **Undeclared/phantom references** | **Invalid** | Fail-closed doctrine (I05 / IMPLEMENTATION-04): phantom inputs are refused, never derived over. |

## 4. Derivation Function Discipline

Regardless of axis, every derivation function shall:

1. be a **pure function** of declared record state — same inputs, same
   magnitude, byte-stable;
2. carry the **derivation function identity + revision** in the tension
   provenance, so historical magnitudes remain explainable (TD4 §5 R1);
3. classify **resolved opposition as resolved** — never emit active tension
   from adjudicated state;
4. **fail closed** on phantom, stale, drifted or visibility-restricted
   inputs (the IMPLEMENTATION-04 negative-validation posture applies to
   derivation inputs);
5. derive **within declared scope only** — no corpus widening (the I05/IN04
   boundary applies to tension derivation exactly as it applies to
   understanding formation).

## 5. Determination

The valid input set is: relationship contradiction, support/opposition ratio,
understanding divergence, governance churn, plus the conditional set
(confidence reversal across sources, provenance divergence over one claim,
strength-as-pair-member, overlapping temporal conflict, directional revision
reversal). Everything else is invalid or resolved-state.

AC-T6 prerequisite inputs established: SATISFIED.
