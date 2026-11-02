# Behaviour Stability Review

## 1. Pass identity and stability standard

Burn Batch 06, Pass 3; [shared evidence discipline](README.md).
Stability is assessed separately from constitutional rank and readiness.
Current repetition, agreement with a stored golden, immutable carrier shape,
unchanged source and multi-environment execution are different evidence.

No elapsed-duration criterion or release threshold is invented. One Linux
Python 3.12.3 run cannot establish multi-version, temporal or foreign-runtime
behavioural stability. Revision metadata is attribution, not a behavioural
certificate.

## 2. Stability Register

| ID | Surface | Observed posture | Evidence | Basis | Stability boundary |
|---|---|---|---|---|---|
| S-01 | Ratified obligations and retained source authority | Constitutionally anchored | Supported | E-01; conditioned ADR-0078 and retirement map | Fixed law is not proof every retained consumer obeys it. |
| S-02 | CIR fixed-fixture bytes/hash | Locally repeatable and golden-aligned | Supported | E-04/13; R-34 | Finite corpus/current environment; not all scalar or version inputs. |
| S-03 | Supplied-sequence state projection | Locally repeatable | Supported | E-05; R-10 | Pure projection, not complete mutable execution and effects. |
| S-04 | ASCII provider binding | Locally repeatable | Supported | E-06/13; R-33 | Lexical version selection is not newest-semver or Unicode policy. |
| S-05 | Replay primitive/schema encoding | Locally repeatable within technical profile | Supported | E-07/13; R-36 | Normalization can erase differences; full provenance/result scope remains distinct. |
| S-06 | Plan entry/predicate construction | Tested portions plus concrete boundary discrepancy | Supported | E-03/18; R-03/05 | Selected tests pass while a constructed `never` becomes `always`. |
| S-07 | Replay/evaluator output fixtures | Locally golden-aligned, lifetime-sensitive | Supported | E-09/10/13; R-14/39 | Same implementation/fixtures; raw history/time must be fixed separately. |
| S-08 | API surface | Explicitly beta-labelled compatibility surface | Supported | E-12 | `1.0.0-beta` and failed selected collection do not establish stable RC reference readiness. |
| S-09 | Retained state/CIR derivation | Recorded revision history | Supported | E-17 | Last recorded change is not temporal behaviour coverage or proof of an evolving semantic defect. |
| S-10 | Numeric/regex/UUID seed details | Implementation-dependent | Supported | E-13/15; R-30/31/38 | Deterministic Python convenience is not constitutional byte/scalar adoption. |
| S-11 | Hash/identity/approval composition | Interpretation-dependent | Supported | E-01/08/13; R-44/45/46 | Locally fixed rules cannot settle all cross-domain equality. |
| S-12 | Trust findings, policy and fresh observations | Input/lifetime-dependent | Supported | E-01/08/10/14; R-20/22/23 | Different live policy or observations need not reproduce frozen prior judgements. |
| S-13 | Complete temporal and multi-environment readiness | Unestablished complete claim | Unsupported | E-04/12/17 | No such executed evidence population established by this review. |
| S-14 | Complete independent-reference stability | Unestablished complete target/demonstration | Unsupported | E-01/08/14; R-47/48/49/50 | Constitutional groundwork and repeated local fixtures are insufficient. |

## 3. Bounded revision evidence

Per-file `git log -1 --date=short` observations at the stated baseline:

| Retained source | Latest recorded revision | Recorded date | Interpretation |
|---|---|---|---|
| [State transition](../../../chorais/runtime/state_transition.py) | `91636a6` | 2026-10-21 | Recorded revision; actual semantic extent and subsequent stability not inferred from the date. |
| [Provider binding](../../../chorais/runtime/provider_binding_v1.py) | `01e6b23` | 2026-05-31 | Older recorded source is not proof of production or constitutional stability. |
| [Replay contract](../../../chorais/runtime/replay_contract.py) | `433e8d6` | 2026-08-27 | Recorded revision, not an independent replay-validation history. |
| [CIR serialization](../../../chorais/scena/canonicalisation/serialisation.py) | `91636a6` | 2026-10-21 | Revision metadata does not replace field/byte compatibility evidence. |

**Supported:** The following SHA-256 fingerprints identify inspected current
source bytes, not canonical runtime identities or semantic hashes:

| File | Source SHA-256 |
|---|---|
| [State transition](../../../chorais/runtime/state_transition.py) | `2c0622b12632038329605dea6816b494c20b4bcda120e773c672ac4c33a7ab33` |
| [Provider binding](../../../chorais/runtime/provider_binding_v1.py) | `f5f49b3ab0a0ebcccdd6e0c0090b5e533f049cb617717eec88c7dbedb15d4230` |
| [Replay contract](../../../chorais/runtime/replay_contract.py) | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` |
| [Replay harness](../../../chorais/runtime/replay_harness.py) | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` |
| [Admissibility](../../../chorais/runtime/admissibility.py) | `ed242a1325051dbeed22d37a2dbd4aa446726814d6b644e8dc3f3145dde17aee` |
| [CIR serializer](../../../chorais/scena/canonicalisation/serialisation.py) | `cee52e541d24357382cf618a0a341fa141584927eaaa4c06afa7478b573da57b` |
| [Plan builder](../../../chorais/runtime/executable_plan.py) | `54d3257b5b77c18e79f5688294d24acd068aa5667773020fd401aecb86915337` |

Source preservation is checked again in the
[master validation](REFERENCE-IMPLEMENTATION-READINESS-CATALOGUE.md#8-validation-and-preservation).
These fingerprints do not establish unchanged whole environment, dependency
state, provider state or runtime behaviour.

## 4. Labelled matrix versus executed matrix

**Supported:** The
[cross-platform and Python-matrix methods](../../../tests/scena/canonicalisation/test_canonicalisation_regression_x5370.py:318)
parameterize `target_platform` over linux/darwin/win32 and `py_minor` over
10/11/12. Neither parameter switches the runtime or alters the tested fixture
computation. All selected instances ran on the same configured environment.
Their comments correctly state an intention for execution on CI runners.

The [environment assertion](../../../tests/scena/canonicalisation/test_canonicalisation_regression_x5370.py:337)
checks a nonempty platform name and Python major 3; it does not fix a complete
reference environment fingerprint. No CI run history or foreign runtime was
validated here. No mock OS or alternate interpreter was executed.

**Unsupported:** Passing the labelled cases demonstrates actual execution on
three operating systems or Python 3.10/3.11/3.12. That stronger evidence
population remains outside the performed run.

## 5. Stability determination

**Supported:** Several local comparison kernels appear repeatable within their
tested scope. Beta compatibility labels, implementation-dependent primitives,
input/lifetime-sensitive governance and a current plan discrepancy prevent
equating local repeatability with constitutionally sufficient reference
stability.

**Inferred:** Stability for a claimed comparison requires identifying what is
held fixed and what is allowed to vary. This is an evidential premise, not a
new release gate, deadline or implementation mandate.

**Unsupported:** A complete stable Python RC reference substrate is established
by the inspected revision metadata, golden fixtures or this one test run.
