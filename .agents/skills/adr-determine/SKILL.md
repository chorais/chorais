---
name: adr-determine
description: Produce an advisory ADR readiness recommendation from quality (and optional DECOR) assessments, implementing dual-path behaviour where missing DECOR is not a failure. Authority remains external.
---

# ADR-Determine

**Version: 1.0**

## Purpose

Produce a readiness recommendation for a candidate ADR.

ADR-DETERMINE is Layer 6 of the ADR capability suite. It consolidates the review outcomes — quality, and DECOR where present — into a single readiness recommendation with rationale.

The determination is **advisory**. Authority remains external. ADR-DETERMINE does not approve, reject, promote or dispose of anything.

## Inputs

| Input | Required | Source |
|---|---|---|
| ADR Quality Assessment | **Mandatory** | `CAND-<NNNN>-<slug>-quality-review.md` or `adr-quality` output |
| DECOR Assessment | **Optional** | `CAND-<NNNN>-<slug>-decor-assessment.md` or `adr-decor` output |
| Candidate ADR | Mandatory (review target) | `.fugue/work/adr-candidates/` |

## Dual-Path Behaviour (D3A O-1 Resolution)

Two review paths are valid:

**Path A** — quality only:

```
DISCOVER → ANALYSE → DRAFT → QUALITY → DETERMINE
```

**Path B** — quality plus DECOR:

```
DISCOVER → ANALYSE → DRAFT → QUALITY + DECOR → DETERMINE
```

### Missing DECOR ≠ Failure

When no DECOR Assessment is present (Path A), ADR-DETERMINE **records**:

> "No DECOR Assessment Present."

…and **continues** on the quality assessment alone. Absence of DECOR is never treated as a gap, error, or reason to block determination. DECOR is optional by design (P-01); the determination must state which path was used.

## Behaviour

1. **Verify inputs.** A Quality Assessment is mandatory — if absent, direct the requester to `adr-quality` and stop. A DECOR Assessment is optional; if absent, record "No DECOR Assessment Present." and proceed (Path A). If present, record that Path B applies.
2. **Consider the quality result**: total score, determination band (PASS / PASS WITH CONCERNS / REQUIRES REVISION / UNSUITABLE).
3. **Consider quality risks**: the risk assessment and evidence assessment from the quality review — particularly anything a score alone understates.
4. **Consider anti-pattern severity**: any detected AP-01…AP-10, weighted by severity. A FAIL on DR-01 is a major concern regardless of score.
5. **Consider the reproducibility result**: DR-01 PASS / PARTIAL / FAIL.
6. **Consider DECOR findings (if present)**: strategic risks, architectural misalignment, future-debt exposure. DECOR findings inform the rationale; they do not override the quality band and are not required for any determination.
7. **Render exactly one readiness recommendation** with rationale. Multiple recommendations must never be returned for a single determination.
8. **Write the readiness-determination sidecar** beside the candidate: `CAND-<NNNN>-<slug>-readiness-determination.md` (CM-3 / DN-3).

## Recommendation Mapping

General Rule: Where multiple recommendations could reasonably apply, ADR-DETERMINE shall prefer the more conservative outcome unless a clear justification exists to do otherwise.

The recommendation is derived from the review outcomes, with recorded reasoning — it is a judgement consolidating inputs, not an arithmetic transform. Guidance:

| Situation | Typical Recommendation |
|---|---|
| Quality PASS (40–50); DR-01 PASS; no severe anti-patterns; DECOR absent or PASS | **READY** |
| Quality PASS or PASS WITH CONCERNS; minor gaps fixable without re-analysis | **REQUIRES REVISION** (with specific revisions listed) |
| Quality PASS WITH CONCERNS or higher, where the gaps are evidence gaps rather than writing gaps | **REQUIRES ADDITIONAL EVIDENCE** (with the specific evidence identified) |
| Quality REQUIRES REVISION or UNSUITABLE; DR-01 FAIL; severe anti-patterns; DECOR CONCERNS IDENTIFIED / STRATEGIC REVIEW REQUIRED | **NOT READY** |

Every recommendation must explain: **why** this recommendation, **what is missing** (if not ready), and **what must change** to reach READY.

## Output Contract

Produce a **Readiness Determination** containing:

| Field | Content |
|---|---|
| Candidate | `CAND-<NNNN>-<slug>` identifier |
| Path Used | A or B |
| DECOR Status | "No DECOR Assessment Present." (Path A) — or the DECOR determination (Path B) |
| Inputs Consumed | Quality assessment (and DECOR assessment, if present) — by reference |
| Quality Result | Band, total score, DR-01 result, anti-patterns of note |
| Readiness Recommendation | Exactly one of: READY / REQUIRES REVISION / REQUIRES ADDITIONAL EVIDENCE / NOT READY |
| Rationale | Why; what is missing; what must change |

## Constraints

ADR-DETERMINE may:

- Recommend readiness

ADR-DETERMINE may **not**:

- Approve
- Reject
- Promote
- Dispose
- Modify candidate state — including the candidate, the quality sidecar, or any DECOR artefact
- Create governance decisions

**Authority remains external.** ACCEPTED / DEFERRED / REJECTED / SUPERSEDED dispositions are recorded only by external authority acts (AC-06 / T2-R6 / CR-05). A READY recommendation is not an acceptance; a NOT READY recommendation is not a rejection.

**Write boundary:** the only permitted write is the readiness-determination sidecar in `.fugue/work/adr-candidates/`.

## Failure Modes

- **Assessment Conflict**: quality says PASS while DECOR identifies strategic concerns. Do not average the two — record both, weigh the conflict explicitly in the rationale, and if the conflict cannot be resolved by reasoning, recommend the more conservative readiness outcome.
- **Insufficient Evidence**: the quality assessment flags evidence gaps driving REQUIRES ADDITIONAL EVIDENCE. Identify precisely which evidence is missing — never a general "more evidence needed".
- **Quality Failure**: quality is UNSUITABLE. The recommendation is NOT READY; list what must change and route re-drafting to `adr-draft` (after `adr-analyse` if the analysis itself was deficient).
- **Strategic Concerns**: DECOR findings indicate architectural misalignment beyond ADR quality. Record that strategic review is advised; note that the determination remains advisory and that DECOR is not required for ADR validity.

## Governance Independence

The readiness determination must be readable without Fugue: it is an architectural readiness judgement over an ADR, not a governance outcome. Fugue artefacts may be referenced by reference only.

## Relationship To The Suite

ADR-Determine is consumed by:

- **External authority** (accepts, defers, rejects — the authority act)
- **ADR-Lifecycle** (tracks readiness outcomes as lifecycle guidance)

ADR-Determine consumes:

- **ADR-Quality** (mandatory)
- **ADR-Decor** (optional — Path B)

Promotion of an accepted candidate into `docs/adr/` is an external authority act (AS-T1-D4 §6 Stages 5–6) and is never performed by this skill.
