# D-REAL-CHO-15 — Conformance Position (PC-3, Discovery-To-Admission Relabel)

Commission: REAL-CHO-03 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Self-assessment against AC-RCHO3-1..AC-RCHO3-9

---

## 1. Acceptance-criteria self-assessment

| AC | Criterion | Position | Evidence |
|---|---|---|---|
| AC-RCHO3-1 | Discovery-ingestion surfaces reclassified | **Conformant** | All 17 admission-class surfaces (A1–A17) and 10 test-file surfaces (T-A1–T-A8 + in-place edits) relabelled: module moves (`execution/discovery.py` → `execution/admission.py`; `discovery_security_gate.py` → `admission_security_gate.py`), symbol/class/function renames, boundary label `discovery_ingestion` → `admission_ingestion`, record-field and payload-key renames. Inventory D-11 §2; implementation D-13 §2–§4. |
| AC-RCHO3-2 | Admission terminology applied consistently | **Conformant** | Post-relabel residual audit returns **0 matches** for the full compound-token set across all `.py` under `chorais/ chord/ tests/ scripts/` (D-14 §5). Remaining `discovery` occurrences are exactly the deliberate keeps (T1 trust values, fixture IDs, provenance comments, G1–G15 genuine-discovery surfaces). Generator-owned docs regenerated and byte-pinned to renamed generators (D-14 §3 R1–R6). |
| AC-RCHO3-3 | No runtime behaviour changed | **Conformant** | Zero logic/control-flow edits — renames only (D-13 §1). All baselines matched exactly: unit **9022 passed / 12 skipped** (identical), golden **307 passed / 19 deselected** (identical), `registry inspect` exit 0, full-pipeline pair **10 passed** (D-14 §1). Golden diff review bounded to renamed tokens (D-14 §3); every governance policy doc byte-identical except one renamed line; snapshot values identical except renamed keys. |
| AC-RCHO3-4 | No discovery capability introduced | **Conformant** | No new modules, classes, functions, or scan/locate/query behaviour; only renames of existing admission surfaces (D-13). Genuine-discovery surfaces G1–G15 left unchanged — no discovery semantics were added anywhere, and none of the relabelled surfaces gained non-admission behaviour. |
| AC-RCHO3-5 | No trust behaviour modified | **Conformant** | Trust-gate **input value sets untouched** (T1): `source_type="discovery"` remains an accepted gate value, so trust classification for any caller is unchanged (D-11 §5, D-13 §4 keeps). Gate module/class/field *names* relabelled only. X.7.4 gate unit/integration/golden tests pass (228-targeted battery, D-14 §1); trust classification outcomes unchanged across X.7.4/X.8.4.1 suites. |
| AC-RCHO3-6 | No identity behaviour modified | **Conformant** | PC-2 (closed and frozen) surfaces untouched: no identity module, resolver, or identity-value edited; the only PC-2-adjacent change is import-path following (`execution.admission`) and payload-key relabels in gate payloads. Identity-bearing golden outputs unchanged except renamed keys (R1). Hard exclusion honoured. |
| AC-RCHO3-7 | Golden and decision records properly regenerated | **Conformant** | Full justification ledger in D-14 §3 (R1–R7): every regenerated diff traced to a D-12 §2 token or the recorded §5 addendum (`discovered_names` → `admitted_names`); nothing regenerated beyond necessity (5 generator-pinned docs, 2 golden expected blocks, 2 derived-hash pins); no historical records (`tests/results/**`, `archive/**`, `.fugue/history/**`) touched. Decision-log position per D-12 §4: no repository-resident decision-log store exists to regenerate; runtime decision log is outside the repo; frozen `.fugue/history/` untouched. |
| AC-RCHO3-8 | Operational validation completed | **Conformant** | D-14 §1 battery all green: unit (9022/12), golden (307/19), `registry inspect` (exit 0, 21 entries), full-pipeline pair (10 passed), XM8 lockdown (3 passed / 403 subtests after re-freeze), targeted admission/gate battery (228 passed). Lockdown manifest re-frozen with loud ledger entry, membership unchanged 397 → 397 (D-13 §7, D-14 §4). |
| AC-RCHO3-9 | PC-3 complete | **Conformant** | The recorded naming divergence (C-7: loader-ingestion surfaces labelled `discovery_ingestion`) is removed estate-wide ahead of any real discovery layer: no executable surface, test surface, or generator-owned doc surface inherits the wrong label (AC-RCHO3-1/2 evidence). Scope exclusions honoured (§2 below). No doctrinal ambiguity remains open that blocks closure — three questions routed per D-11 §5 (§3 below) are conservative-leave dispositions requiring no code change. |

## 2. Scope-exclusion conformance

| Exclusion | Honoured by |
|---|---|
| No discovery layer implementation | Zero added capability; renames only (AC-RCHO3-4 evidence) |
| No candidate knowledge construction / visibility substrate / discovery expressions | No such surfaces exist post-relabel; none created |
| No consultation rework | No consultation surface touched |
| No trust behaviour changes | T1 keeps; gate suites green |
| No federation changes | Federation surfaces untouched except the recorded semantics-tag label rename `"loader_discovery_contract_preserved"` → `"loader_admission_contract_preserved"` (a label, not behaviour; X.7.9 federation tests green) |
| No identity behaviour changes | PC-2 frozen surfaces untouched |
| No new doctrine | `docs/adr/`, `docs/spec/**`, `.fugue/history/**`, `.fugue/state/**` untouched; code docstrings relabelled only (implementation documentation alignment, not doctrine) |

## 3. Routed questions and conservative dispositions (carried from D-11 §5)

| # | Question | Disposition taken | Needs Authority action? |
|---|---|---|---|
| T1 | Trust-gate accepted value `"discovery"` | Kept as dormant legacy input value — renaming would alter trust classification (excluded) | No; recorded permanently in D-11 §5 / D-13 §4 |
| Q1 | Spec doctrine docs name the gate "Loader/Discovery Security Gate" (`docs/spec/security/X.8.4.1.loader-discovery-security-gate.md`, X.6.3 title) | Code docstrings relabelled to "Loader/Admission"; recorded spec docs untouched (renaming doctrine edges into the "no new doctrine" exclusion) | **Yes — optional follow-up doctrine-edit commission if Authority wants the spec corpus relabelled** |
| Q2 | `chorais/runtime/user_runtime/plugins/registry.py` ("Plugin discovery…") sits in the separate user-runtime subsystem outside the governed admission estate | Conservative leave | **Yes — if Authority classifies it as admission governance, relabel is mechanical follow-up** |
| Q3 | `chorais/runtime/operator_config.py` "Registry cache TTL for discovery results" caches post-admission reads, not ingestion | Conservative leave | No; noted for completeness |

## 4. Residual risk register (post-implementation)

| Risk | Status |
|---|---|
| Token bleed into genuine-discovery surfaces | Closed — enumerated-file-list pass + 0-match residual audit + G1–G15 spot verification |
| Trust classification drift | Closed — value sets untouched; gate suites green |
| Golden over-regeneration masking regression | Closed — per-record diff review (D-14 §3); every diff traced to a rename token |
| Hidden string-keyed consumers | Closed — patch-target audit, matrix runner path bindings (X.7.8 suite green), manifest re-freeze, import smoke |
| Derived conformance hash drift | Closed — hash is a content digest; new value pinned in all three consuming locations and X.7.8 authority assertions still pass |
| Filesystem-view lag during execution | Closed — pass re-run to 0-changed twice consecutively; all audits single-invocation; final tree is the audited state |

## 5. Position summary

PC-3 is **complete and conformant**: the discovery-to-admission relabel removed the recorded naming divergence across all executable, test, and generator-owned documentation surfaces with zero runtime behaviour change (exact baseline match on every commission validation command), fully justified and bounded record regeneration, a loud lockdown re-freeze, and no capability, trust, identity, federation, or doctrinal change. Three conservative-leave dispositions (T1/Q1/Q2/Q3) are recorded for Authority visibility; none blocks PC-3 completion.
