# WS-B-1-D5 — Confidence Formalisation Report

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01 (PASS WITH CONDITIONS; WS-B-1 COMPLETE · ACCEPTED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: Authoritative Confidence Foundation deliverable (WS-B-1-D5) -->
<!-- Conditions: COND-B1-A (RA-C1..C5 active obligations), COND-B1-B (confidence class-owned), COND-B1-C (DP-UE-D sole Understanding Confidence path), COND-B1-D (F-1..F-11 traceable until dispositioned) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/ (candidate original preserved) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Synthesis of D1–D4; citations therein. SILENT stated as SILENT; proposals labelled RECOMMENDED.

---

## 1. What WS-B-1 has established

D1–D4 together deliver the confidence formalisation the WS-B commission requires: a computation model (D1), an evolution model (D2), a threshold model (D3), and a representation audit with a register-amendment list (D4). Their combined posture:

1. **Confidence is a family of per-class-owned epistemic states**, never one global quantity (ADR-0117 D7). All F:15 behaviour is defined per class; nothing assumes cross-class conversion.
2. **Computation, evolution and thresholds are bounded, not invented.** IA-07-O2 ("Confidence adjustment algorithms remain implementation-defined") is discharged by placing the implementation-defined space inside a ratified bounded model — the D1 admission boundary, the D2 five-channel candidate pipeline, the D3 five-class threshold taxonomy and the D1 DP-7=B behaviour categories. The openness IA-07-O2 preserved is now *governed*; no single formula is canonised where the corpus deliberately declined to.
3. **The binding rule is preserved end to end:** confidence participates, influences, proposes — never decides (D13 §10). Every channel in D2 ends in a candidate or a policy decision; every threshold in D3 selects, never modifies.
4. **The realised estate is string-typed and validation-thin.** D4 records eleven findings; the material ones are F-2 (validator admits any non-empty scalar), F-4 (verbatim persistence, no canonical form) and F-5 (silent `--confidence` discard). All remediation is register-level under Authority acts; the generated contract layer is never edited directly.

## 2. IA-07-O2 discharge posture

WS-B-1 discharges IA-07-O2 as follows:

- The obligation ("algorithms remain implementation-defined") is satisfied by *defining the framework in which such algorithms may exist*: admission validation rules (D1 §4), evolution channels with evidence/policy gates (D2 §3), threshold semantics (D3), behaviour categories (D1 §5).
- The obligation does **not** require WS-B-1 to select specific numeric algorithms; those remain policy parameters, reviewable like policies, chosen per behaviour category.
- WS-B implementation deliverables (D1's admission rules; D2's candidate pipeline; D3's threshold registry) give the Authority a reviewable surface instead of opaque code constants.

## 3. Exit-criteria check (commission §WS-B-1)

| Required output | Delivered |
|---|---|
| Confidence Computation Rules | D1 §4 (admission), §5 (categories) |
| Confidence Evolution Rules | D2 §2–§6 |
| Confidence Threshold Definitions | D3 §2–§3 |
| Confidence Decay Rules | D2 §4 — corpus SILENT on formula; signal-driven read-only posture recommended; no formula canonised |
| Confidence Formalisation Contract | This report + D1 §4 admission contract pending RA-C1 |
| Confidence Representation Audit | D4 (findings F-1..F-11; CONF-8 vacuously satisfied) |
| 0.0–1.0 canonical review across estate | D4 §2–§3 |
| Understanding Confidence Definition | D1 §3 (class table row 5); carrying structure routed to DG-03/WS-B-4 per D13 §7 |
| Perspective Confidence Profile Model | D1 §3 (row 2); timing routed to CAND-0122 reconciliation (F-8) |
| No unresolved confidence ambiguity | Five Authority items remain (§4) — none blocks WS-B implementation start; two block contract-level closure (RA-C1, RA-C4) |

## 4. Open items for Authority determination

1. **F-4/F-5 conversion disposition** — canonical-rendering vs strict-refuse at admission; and the `--confidence` silent-discard option. Both are CONF-10 disposition points, not implementation choices.
2. **F-6 fabric-plane scale ruling** — does the trust plane inherit CONF-7/9 continuity, or retain its distinct ordinal discipline (ADR-0134 D3 suggests it may be intentional)?
3. **RA-C1 register amendment** — ConfidenceValue range/form/canonical value_rule + regeneration.
4. **RA-C4 carrying structure** — Understanding Confidence attachment point (jointly with DG-03).
5. **IA-08-O3 posture** — D3 §5 recommendation ("thresholds nominate, evidence decides") awaits Authority adoption.

## 5. What WS-B-1 does not claim

- No confidence behaviour is implemented or realised (COND-CLOSE-3 discipline).
- No PCP semantics are defined (reserved to CAND-0122).
- No decay formula, promotion ladder or threshold defaults are canonised.
- No generated contract file has been modified.

*End of WS-B-1-D5.*
