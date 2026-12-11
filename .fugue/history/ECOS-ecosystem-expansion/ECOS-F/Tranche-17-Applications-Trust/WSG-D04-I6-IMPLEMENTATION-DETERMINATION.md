# D04-I6 — Implementation Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01, ADDENDUM-02) · Deliverable of §12 (D04-I6)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Determination

**EXECUTED — COMPLETE · RECOMMENDED (subject to Authority disposition).** Evidence-Aware Understanding Formation is realised per the ratified DESIGN-04 model: the runtime now dereferences and projects knowledge content into the provider request under DP-1/DP-2/DP-3, records what entered formation in a stamped manifest, preserves two-tier replay, and fails closed on every invalid path — with the preserved fixture corpus proving the Identity→Content transition without regeneration. `go test ./...` green; `go build ./... && go vet ./...` clean; no commits (G-11/G-12); `lrv` code untouched; zero estate writes from formation surfaces.

## 2. Acceptance criteria — act §9 + ADDENDUM-01 §9 + ADDENDUM-02 §12

| AC | Verdict | Evidence |
|---|---|---|
| AC-D04-I1 Materialised request generated | **SATISFIED** | D04-I1 §2, §4 |
| AC-D04-I2 Assertion projection operational | **SATISFIED** | FX-E 5 blocks, FX-B divergence (D04-I2) |
| AC-D04-I3 Relationship projection operational | **SATISFIED** | FX-E 5 blocks, FX-C (D04-I2) |
| AC-D04-I4 Dereference manifest operational | **SATISFIED** | D04-I3 (incl. MR-2 defect fixed) |
| AC-D04-I5 Replay preserves request identity | **SATISFIED** | D04-I4 §2–§3 |
| AC-D04-I6 Fail-closed validation operational | **SATISFIED** | D04-I5 NG matrix |
| AC-D04-I7 FX-A remains equivalent | **SATISFIED** | byte-identical (D04-I2 §2) |
| AC-D04-I8 FX-B diverges | **SATISFIED** | result digests differ (D04-I2 §3) |
| AC-D04-I9 FX-B divergence explained | **SATISFIED** | causal chain content→manifest→request→understanding (D04-I2 §3) |
| AC-D04-I10 FX-C influence | **SATISFIED** | D04-I2 §4 |
| AC-D04-I11 FX-D influence preserved | **SATISFIED** | D04-I2 §5 |
| AC-D04-I12 FX-E complete | **SATISFIED** | D04-I2 §6 |
| AC-D04-I13 No corpus widening | **SATISFIED** | FX-E exclusions + AB-3 gates (D04-I2 §7) |
| AC-D04-I14 Governance boundaries preserved | **SATISFIED** | SUN 72/72 `Governance Intakes: []`; RS-15 packages, decides nothing |
| AC-D04-I15 Engram ownership model preserved | **SATISFIED** | FA-ENGRAM never projected; candidate≠accepted engram unchanged |
| AC-D04-I16 Reviewer explains why understanding changed | **SATISFIED** | FX-B explanation chain (D04-I2 §3) |
| AC-D04-I17..I20 (SUN) | **SATISFIED** | D04-I7 §7 — dual-leg PASS |
| AC-D04-I21 No widening detected / I22 exclusions explained | **SATISFIED** | D04-I2 §7, D04-I3 §4 |
| AC-D04-I23 Every materialised request persisted | **SATISFIED** | evidence set + SUN journals/captures |
| AC-D04-I24 Human-readable request review possible | **SATISFIED** | MR-1 render + capture prompt.txt |
| AC-D04-I25 Live and echo both exercised | **SATISFIED** | LLM-A..E + SUN dual leg |
| AC-D04-I26 SUN regression passed | **SATISFIED** | D04-I7 |
| AC-D04-I27 FX-B divergence demonstrated | **SATISFIED** | echo + live (D04-I2 §3) |
| AC-D04-I28 Full expansion fixture completed | **SATISFIED** | FX-E≡FX-F (D04-I2 §6) |
| AC-D04-I29 Reviewer determines why every projected item entered | **SATISFIED** | MR-3 explanations + manifest exclusion reasons |

## 3. Quantitative thresholds — act §10 + ADDENDUM-01 §12 + ADDENDUM-02 §13

TD-D04-I1 100% materialised requests (**met**); TD-D04-I2 100% stamped artefacts (**met**); TD-D04-I3 0 phantom admissions (**met**); TD-D04-I4 0 content-drift admissions (**met**); TD-D04-I5 0 corpus-widening events (**met**); TD-D04-I6 100% FX-B divergences explained (**met**); TD-D04-I7 100% FX-E classes validated (**met**); TD-D04-I8 100% fixture materialised requests (**met**); TD-D04-I9 100% projections explainable (**met**); TD-D04-I10 100% exclusions explainable (**met**); TD-D04-I11 100% live fixtures executed (**met** — LLM-A..E + SUN live); TD-D04-I12 0 silent regressions (**met**); TD-D04-I13 0 unattributed divergences (**met**).

## 4. Rollback gates — act §11

Replay identity, governance boundary, persistence boundary, preservation boundary, corpus widening, FX-A equivalence: **none triggered**. `lrv` provider-request site untouched (identity-only by design — disclosed); discovery was never performed by formation; undeclared links were never followed.

## 5. Execution checklist — act §11 (SYN-X1..X10)

Service identity realised (synthesis surfaces emit materialised evidence); runtime boundaries preserved; governance handoff explicit (RS-15 unchanged); understanding-event and candidate/engram-candidate visibility realised (SUN journals J-9..J-12); replay compatibility preserved (D04-I4); SDK compatibility preserved (facade parity fixed and AT-tested); lrv compatibility preserved semantically (code untouched, echo invariants re-verified); Makefile updated (`evidence-dereference` target; `scripts-d04/battery.sh`, `scripts-d04/live-battery.sh`).

## 6. Consolidated disclosures (all disclosed in body deliverables)

No `Direction` field (derived order); one-hop depth (D04-A2); MPV reference-based with RD-1 trace only; FX-E≡FX-F alias; visibility `Standard`-only with Mesh typed refusal (CAND-0118/ADR-0127 deferral); live provider without capture-dir on the D04 battery (materialised render is the witnessed request of record; SUN live leg captured transport verbatim); Relationship Confidence/Strength as declared strings; `lrv` identity-only by design; NG-2/3/5 in-suite coverage; **MR-2 manifest defect found & fixed**; **SDK facade dereference parity addition** (`RequestIdentityDigest`, `DereferenceCarriage`); **AB-3 test rename** (`Between`, not `Across` — forbidden-stem collision); closed-set model `gemma4:12b` (D04 battery) / `gemma4:26b` (SUN live, as accepted) at Authority-directed host `192.168.68.86:11434`; first `gemma4:e4b` FX-E attempt's typed PR-3 `"length"` refusal recorded as evidence; SUN run-shape evolution 6→36 (PC-02 Independent Runs) and bounded recovery posture (PR-5) disclosed in D04-I7.

## 7. CF-SYN-1 closure posture

The Evidence Dereference Gap is **closed at the implementation level**: FX-B's before-state (no divergence under identity-only formation) is preserved untouched, and this commission's after-state (divergent, explained, replay-valid) proves the transition from identity-based to content-aware understanding on the same fixture. Per Implementation-04 §14, with FX-A..FX-F and EX-SUN passed under both providers, CF-SYN-1 may be considered fully closed upon Authority disposition.

## 8. Posture

**IMPLEMENTATION-04 EXECUTED — COMPLETE · RECOMMENDED.** The Authority can now answer act §16 without ambiguity: understanding is formed by Synthesis over dereferenced knowledge content (what it understands is now observable in the manifest and render); governance evaluates; Lattice persists; Iceberg preserves. Deliverables D04-I1..I6 + SUN classification I7 constitute the evidence package; aggregate `WSG-D04-I-ALL_DELIVERABLES.md` is the byte-faithful concatenation.
