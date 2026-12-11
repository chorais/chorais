# PFR2-D7 — Alternative Explanations Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

CFPFR2-AC3: alternative causes for every observed behavioural change must be excluded before the determination is issued. This deliverable reviews every candidate alternative explanation for the two observable phenomena of the battery: (a) the absence of discovery differentials, and (b) the single cross-estate understanding divergence (leg 01 vs leg 03).

## 2. Alternative-explanation register

| # | Alternative explanation | Evidence brought to bear | Verdict |
|---|---|---|---|
| AE-1 | *The differential harness cannot detect differences* (insensitive instrument) | Leg 06 vs 07: evidence-set membership change produces a 22-content-line understanding difference; harness classifications are computed from executed arms, not asserted | **EXCLUDED** — instrument sensitivity demonstrated |
| AE-2 | *The observed cross-estate divergence was caused by discovery* | Leg 03 candidate digests byte-match leg 01 (`9f3ae5b3…`); divergence enters through materialised evidence, not candidates (leg 13: manifest 1→7 relationship blocks over identical declared corpus) | **EXCLUDED** — discovery exonerated before attribution |
| AE-3 | *Tension caused the divergence* (discovery or formation consumed tension) | Leg 11: static grep over `internal/discovery`, `internal/addressing`, `internal/pathfinder` — no matches, with positive control (fires on standalone `tension`/`TENSION`) and negative control (does not fire on `extension`, `tensionful`, `tensionless`, `detensioned`); legs 08/09: formation byte-identical after TENSION CONTEXT strip | **EXCLUDED** — structurally absent from the chain; advisory-only at formation |
| AE-4 | *Governance behaviour differed across estates* | Legs 01/03: governance filter admitted 4 of 4 in both estates; leg 12: B-7 denial parity under fail-closed conditions, criterion-identical arms | **EXCLUDED** |
| AE-5 | *Synaptic relationship records legitimately caused the divergence* (not an alternative to exclude but the actual cause) | Leg 13: DP-2 dereference-by-effect disclosure lines name each projected FA-RELATIONSHIP and its derivation; IMPLEMENTATION-04 Relationship Influence is the pre-existing, separately proven channel | **ATTRIBUTED** — sole cause, consistent with ratified doctrine |
| AE-6 | *Estate nondeterminism caused the divergence* (build timestamps) | Within-run discipline enforced throughout; replay legs 04/05 byte-identical over same-build copies; cross-build comparison never performed | **EXCLUDED** as an explanation of any within-run delta |
| AE-7 | *Ordering/metadata/quantity differences masked or mimicked influence* (NE-1..NE-3) | Candidate digests are canonical-sorted SHA-256 over Class/ID lines and are byte-identical wherever reported; stage counts disclosed verbatim and never counted as evidence | **EXCLUDED** — no claim rests on non-evidence classes |
| AE-8 | *Discovery consumed tension, so tension-independence is circular* (NE-4) | Leg 11 structural absence; TIT-15..TIT-23 advisory-integrity battery from TENSION-IMPLEMENTATION-01 | **EXCLUDED** — integration of tension into discovery does not exist at any level |
| AE-9 | *The tension-estate delta is an unfair comparison* (estates differ in more than tension) | Build counts: tension estate differs from base in FA-RELATIONSHIP count (1→7) and one FB-GOVERNANCE-RECORDS, with **FA-ASSERTION unchanged**; leg 13 attributes the delta specifically to the relationship records, not to the governance record | **EXCLUDED** — the delta is precisely accounted for, record-by-record |

## 3. Leg 11 verbatim (the structural tension-exclusion evidence)

```text
=== 11-grep-tension.txt (verbatim) ===
=== grep -rinE "(^|[^a-zA-Z])tension([^a-zA-Z]|$)" internal/discovery internal/addressing internal/pathfinder ===
(no matches — structurally clean; the boundary character class excludes substrings such as "extension")
exit=0
--- pattern self-test (positive control on a scratch file):
1:extension tension ex-tension TENSION tensionful
--- pattern self-test (negative control: no standalone tension token):
(no matches — negative control holds: substring/affixed forms excluded)
```

## 4. Estate-write accounting (no hidden state effects)

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== estate-write accounting (differential, before) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
=== estate-write accounting (differential, after) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
  FD-DISCOVERY-RESULT-RECORDS: 1
=== estate-write accounting (understand, before) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
=== estate-write accounting (understand, after) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
```

The differential writes exactly one discovery-result record (its governed evidence of record); understanding writes nothing. No hidden estate mutation could have manufactured or masked a differential.

## 5. Residual scope limits

- The evidence covers the realised Pathfinder behaviour of record over the EX-SUN-heritage estate conditions (base, tension-enriched, denial boundary) and the sanctioned differential harness. It does not prove the non-existence of discovery influence under runtime conditions outside the tested estate space (e.g., future discovery semantics introduced by unissued commissions).
- The structural criterion-identity finding (PFR2-D3 §3) means the *current* code construction cannot produce a candidate differential except through fail-closed events; leg 12 demonstrates parity holds even there.

## 6. Verdict

All alternative explanations are excluded or attributed. The single behavioural divergence of the battery has a complete, evidence-backed causal account (DP-2 relationship projection); no observed or absent behaviour requires discovery influence to explain.
