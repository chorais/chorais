# D10 — Reassessment of the Original Fixture-Corpus Commission

**Binding terminal deliverable** per Commission §13 of
AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01.

**Subject:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
(original completion recommendation: PASS WITH RECORDED LIMITATIONS; commit `07f98492`).

## §13.1 Required questions

**1. Does the corpus remain complete within its accepted scope?**
Yes. All 95 files remain in place under their original names and locations;
coverage of WS-1 and WS-4 constructs is unchanged. The only corpus changes are
the two intent-restoring re-authorings recorded in D4/D9, both of which
*strengthen* the corpus (inert or missing markers became truthful and
enforced).

**2. Is the supported sanity invocation now unambiguous?**
Yes. `chord-sanity-all` is a registered entry point (pyproject) and a wrapper
script that delegates to the canonical implementation with the canonical
corpus as default. Invocation equivalence is byte-proven (D2). The prior
"invocation convention" ambiguity is closed.

**3. Are parser-negative expectations enforced?**
Yes — unchanged behaviour plus the new L3-01/L3-02/L3-12 conformance family.

**4. Are IR-negative expectations enforced?**
Yes. `@expect_ir_error` now requires parse success + `build_file_ir` failure,
with `UnexpectedSuccess` on absent failure and `WrongLayer` on parse failure
(D4, L3-03/04/07a).

**5. Are validation-negative expectations enforced?**
Yes. `@expect_validation_error` requires parse + lower success and
`IRValidator.validate_file` raising `IRValidationError`; unrelated exception
types never satisfy the expectation (D4, L3-05/06/07b-c).

**6. Are runtime-only negatives correctly separated?**
Yes. The L-2 boundary matrix (D3) assigns each runtime-negative family to its
executing suite (strategy refusal, scena/chorus validators) and the sanity
command claims only structural conformance. Two non-runtime gaps are recorded,
not hidden (D3, D9).

**7. Are legacy strategy fixtures accurately classified?**
Yes. `parallel_strategy.chord` is preserved byte-for-byte as structurally
valid; `fanout`/`race` are proven runtime-rejected at both strategy-parse and
executor layers by new attributed tests (D6). No silent fallback exists.

**8. Is Level-S strategy authorability formally deferred?**
Yes. RC-FCP-1, FCQR Stream G, with the full §7.4 record content
(origin, blast radius, reconsideration trigger, acceptance tests, owner)
(D5). It is dispositioned, not implemented.

**9. Are all remaining limitations owned and traceable?**
Yes: L-1/L-3/L-5 resolved with evidence; L-2 accepted with an explicit
boundary matrix; L-4 routed to RC-FCP-1. Two residual gaps (stale golden
`.json` outputs; expansions-invalid semantic owner) are recorded in D3/D9 and
surfaced to Authority in D11 — none is silent.

**10. Does the corpus remain suitable as the pre-WS-5 parser-regeneration baseline?**
Yes, and stronger than before: the sanity scan now distinguishes 85 positives,
8 parse negatives, 1 IR negative and 1 validation negative, all enforced —
so a future parser rebuild that accidentally accepts previously-rejected
syntax, or drops a lowering/validation failure, will be caught at fixture
level before regression suites run. Caveat: the corpus's two re-authored
fixtures currently drift from their XM8-pinned digests; until the Authority
re-pin, the lockdown suite is red on exactly those two entries (D8 §4).

## §13.2 What changed / what did not

**Changed:** sanity invocation (L-1); marker enforcement and its conformance
family (L-3); two re-authored fixtures; fanout/race refusal tests (L-5);
FCQR estate (+RC-FCP-1, Stream G 5 OPEN); marker taxonomy F-B-1/2/3.

**Unchanged:** all 8 protected digests; `chorais/**`; System Probe; grammar,
parser, AST, EffectiveIR; the other 93 fixtures byte-for-byte; original
commission's work-dir evidence (untouched); all prior Authority dispositions.

**Resolved:** L-1, L-3, L-5 (technically and formally).
**Dispositioned but technically unresolved:** L-4 (routed to RC-FCP-1); L-2's
two recorded gaps.

**Original acceptance conditions:** FC-01..FC-13 remain satisfied (95/95
discovered/evaluated/passed; no silent skips; negative separation now real
rather than declared). FC-14 (no grammar/parser/AST change) verified by
digest. FC-15 (runtime evidence linkage) satisfied by the D3/D6 matrices.
FC-16 (repeatability) proven by L3-11 and repeated runs. The corpus is *more*
conforming than at original acceptance.

## §13.3 Recommendation

**ACCEPT WITH CARRIED CONCERNS.**

The original commission's completion determination was correct in substance,
and the corrective commission has converted its five limitations from recorded
text into enforced behaviour, accepted boundaries, and formally routed
concerns. The recommendation is deliberately not a repeat of the original:
the corpus now provides *enforced* negative conformance and an unambiguous
invocation, which the original PASS WITH RECORDED LIMITATIONS state did not.

**Carried concerns (explicitly owned, non-blocking for corpus validity,
blocking only where stated):**

1. **XM8 re-pin of the two re-authored fixtures** — ST-09; the lockdown suite
   is red on exactly two entries until the Authority authorises the narrow
   two-entry re-pin. This is the single blocking item.
2. Stale XM8-matching golden `.json` outputs — recorded; Authority disposition
   requested (retain as historical record, or regenerate + re-pin).
3. RC-FCP-1 (Level-S strategy authorability) — OPEN, FCQR Stream G; no
   implementation authority conferred.
4. Expansions-invalid semantic test owner — recorded gap; non-blocking.

Final acceptance and closure remain reserved to the Authority. This
reassessment does not alter the original Authority disposition.
