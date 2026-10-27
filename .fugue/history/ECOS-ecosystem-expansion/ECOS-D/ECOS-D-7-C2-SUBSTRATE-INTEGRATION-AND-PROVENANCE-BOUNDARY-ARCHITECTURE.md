# ECOS-D:7 — C-2 Substrate Integration & Provenance-Boundary Architecture

```text
Work unit:      ECOS-D:7 (canonical identifier, FM-M2)
Friendly name:  C-2 Substrate Integration & Provenance-Boundary Architecture
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** **D-R4 RE-SCOPE** — the C-2 remainder enters as a substrate concern: architecture, formalisation, ownership determination, dependency modelling, plugin substrate integration, provenance-boundary definition; **not** feature implementation, provider delivery, service integrations, or cloud-specific execution behaviour. The unified strip implementation is **specified but not performed** (§5 P-4): it would change provenance-enforcement behaviour at three envelope exits with golden-corpus blast radius, and the architecture is validated by real-wired characterisation rather than by executing the change (1st-Pass posture: architecture primary, implementation subordinate; P-S7 no speculative implementation). **P-S5** honored — the characterisation is real-wired through the actual effective builders, not mocks. **P-S6** no commits. ADR-0005/0010/0011 consumed as Proposed baselines, not re-litigated. K.5-Q3 test binding consumed; the K.5 suite is untouched and passing.

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §12 row 1 (C-2 provenance remainder routed to ECOS-D as substrate concern); approved under AD-ECOS-D-CHARTER-01. |
| **DECOR** | `DECOR.md` — anchor DECOR-ECOS.4; unit frame row ECOS-D:7; ruling **D-R4** (C-2 adoption decision — RE-SCOPE, verbatim rationale recorded); routed DECOR items row 2. |
| **Work unit** | This record. C-2 basis: `ECOS-B/SUCCESSOR_INPUTS.md` L15; `ECOS-B/ECOS-B-3-…md` L66–67; `ECOS-B/ECOS-B-5-…md` §7.2 (L159–163), E-6.3 (L95). FM-M2 canonical ID `ECOS-D:7`. |
| **Evidence** | §4 (estate census), §5 (architecture), §7 (real-wired characterisation). Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-7-provenance-boundary-characterisation.{log,xml}`. |
| **Reconciliation** | **PENDING.** |

## 1. Purpose of This Work Unit

ECOS-D:7 disposes the re-scoped C-2 remainder: the provenance-boundary architecture for envelope exits. C-2's recorded state (ECOS-B): provenance-tag **carriage** is delivered across the chord IR, and persona exits already enforce injected-strip — but the **assembly, cluster, and scena envelope exits receive provenance tags without stripping them** ("their unification/enforcement is ECOS-scoped, K.5-Q3"). This unit formalises the boundary architecture, determines ownership, integrates the boundary with the plugin substrate (ECOS-D:1/:4 intake), specifies the unification design, and evidences the gap for real. It implements no runtime change.

## 2. Method — Survey Performed (with locators)

1. **Tag-machinery census:** `chord/ir/types.py` — `is_injected` (L215–217), `tag_derived`/`tag_derived_mapping` (L220–233), `strip_injected_values` (L236–244, docstring states the ECOS-scoped gap verbatim).
2. **Enforcement-site census:** persona exits — `build_effective_persona` strip call (`chord/ir/effective_builder.py` L2253), `_strip_envelope_injected` (L2180–2202), `raise_persona_to_chord` (`chord/ir/raising.py` L106–118), `RuntimeHydrationLayer` (`runtime/hydration.py` L781–794). Envelope exits — assembly envelope construction (`effective_builder.py` L2419–2426), cluster (L2315–2317 region), scena (`build_scena_effective_ir` L3204–3206). **Repo-wide grep: no `strip_injected_values`/`_strip_envelope_injected` caller exists on any assembly/cluster/scena path** (verified this session).
3. **Runtime-provenance census:** scena provenance-chain propagation (`runtime/scena_executor.py` L1844–1848); hub provenance hosting (`execution/hub.py` L2625–2629, L2642–2646); orchestrator replay gate reading provenance hashes (`orchestrator/runtime.py` L445–450).
4. **Test-binding census:** `tests/unit/test_persona_provenance_k5.py` (K.5-Q1/Q2/Q3 contract; enforcement tests L379–507); **no envelope-exit-strip test existed** for assembly/cluster/scena before this unit.
5. **ADR-baseline census:** `docs/adr/0005-*.md` (6-chain immutable provenance, deterministic hashing), `0010-*.md` (canonical provenance contract), `0011-*.md` (25 provenance invariants) — all Status: Proposed.
6. **Real-wired characterisation:** new test module (§7) executed against the live effective builders; evidence captured to `tests/results/ECOS/ECOS-D/`.

## 3. Recorded Baseline Expectations (verbatim basis)

> C-2 (ECOS-B successor input): envelope exits (assembly/cluster/scena) **receive provenance tags but are NOT stripped**; persona exits already enforced and tested; "their unification/enforcement is ECOS-scoped, K.5-Q3." Carriage is delivered; the gap is the enforcement surface.

> `strip_injected_values` docstring (`chord/ir/types.py` L239–243): "Applied only at the persona exits (`build_effective_persona`, `raise_persona_to_chord` and `RuntimeHydrationLayer`). Assembly, cluster and scena envelopes receive tags but are NOT stripped here (their unification/enforcement is ECOS-scoped, K.5-Q3)."

> D-R4 (verbatim): "ECOS-D is authorised to implement minimum viable foundational substrate where architectural validation requires executable proof… The objective is to establish the architectural framework through which future plugin, provider, and ecosystem capabilities will operate. The objective is not to deliver those capabilities themselves."

## 4. Evidence

### 4.1 Carriage is delivered (KNOWN)

The provenance-tag machinery is complete and operational: `ValueIR.provenance` (compile-time, in-memory; `compare=False`/`repr=False` — serialization-safe, K.5-Q2); `tag_derived` deep-copies at merge points; `is_injected`/`strip_injected_values` provide the enforcement instrument (`chord/ir/types.py` L215–244). Lowering never produces `INJECTED` — it is reserved for genuine system-side overlays (org/tenant/env/gating), so enforcement is defensive (K.5-Q1).

### 4.2 The persona enforcement surface is complete and tested (KNOWN)

Three persona exits strip: the effective-persona builder (strip call at `effective_builder.py` L2253 via `_strip_envelope_injected` L2180–2202), the raising exit (`raising.py` L106–118), and runtime hydration (`hydration.py` L781–794). The K.5 suite binds all three (`tests/unit/test_persona_provenance_k5.py`, enforcement tests L379–507) — 25 tests, passing on the current tree (§7).

### 4.3 The envelope exits are attach-only (KNOWN — the C-2 gap)

Assembly (`build_effective_assembly`, envelope at L2419–2426), cluster (`build_effective_cluster`, L2315–2317), and scena (`build_scena_effective_ir`, L3204–3206) attach governance envelopes with `compatibility_metadata=copy.deepcopy(…)`-style carriage — **no strip caller exists on any of the three paths** (grep-verified this session; the helper docstring records the same). Provenance-tagged values that reach an assembly/cluster/scena envelope therefore **survive to the effective IR**.

### 4.4 Runtime provenance propagation is intact and unrelated to the gap (KNOWN)

The scena runtime provenance chain propagates (`scena_executor.py` L1844–1848), the hub hosts provenance chains (`hub.py` L2625–2629, L2642–2646), and the orchestrator replay gate reads provenance hashes (`orchestrator/runtime.py` L445–450). These are *chain-of-custody* surfaces — distinct from the *envelope-exit injection policy* that C-2 scopes; the gap does not impair them, and they do not close it.

### 4.5 The gap is real, executable, and one-sided (KNOWN — real-wired)

§7: the same `INJECTED`-tagged envelope value survives the **assembly** exit verbatim while being stripped at the **persona** exit. The asymmetry is not theoretical.

## 5. Formalisation — The Provenance-Boundary Architecture (ASSESSED)

**P-1 — Boundary model.** Provenance tags travel with values (carriage — delivered); enforcement is an **exit-declared policy**, not a carriage property. Each exit surface declares one of two policies: **enforcing** (strip `INJECTED` before emission — the three persona exits) or **non-enforcing** (attach and pass through — the assembly/cluster/scena envelope exits). C-2's finding, formalised: the estate holds **two exit policies where the domain model implies one** — the boundary is un-unified precisely at the composition surfaces.

**P-2 — Ownership determination.** *Tag machinery ownership:* the chord IR contract layer (`chord/ir/types.py` — the single home of `is_injected`/`tag_derived`/`strip_injected_values`). *Enforcement ownership:* the exit builders (`effective_builder.py`, `raising.py`, `hydration.py`) — each exit owns its policy declaration. *Architectural authority:* the provenance ADR family (ADR-0005/0010/0011, Proposed) with the K.5-Q3 test binding as the behavioural contract. No new owner is created; AC4 holds (no new first-class system).

**P-3 — Plugin substrate integration.** The boundary is plugin-relevant by construction: plugin-injected substrate (ECOS-D:1 P-2 intake; ECOS-D:4 fallback synthesis) and system-side overlays surface through envelope exits when compositions execute. With non-enforcing envelope exits, a plugin-injected or system-side value is **not filtered** at exactly the surfaces where composition occurs — the porous boundary is a plugin-substrate property, not merely a provenance nicety. The `INJECTED` tag is the designated instrument for the plugin/system distinction; the un-unified exits leave that instrument without effect at three of the estate's composition surfaces.

**P-4 — Unification design (specified; not implemented — successor obligation).** The minimal foundational change that closes C-2: apply the existing `strip_injected_values` helper at the three envelope-exit sites (assembly `build_effective_assembly`, cluster `build_effective_cluster`, scena `build_scena_effective_ir` — the same helper already proven at the persona exits), so that all envelope exits declare the **enforcing** policy. Regression bar: the K.5 suite (unchanged), the golden corpus (envelope compatibility content may change where injected values were present), and this unit's characterisation test flipped to the unified expectation. Blast radius is bounded and the design is mechanical — but it changes effective-IR behaviour at three exits, so it is recorded as a **directed foundational implementation** for authority disposition (executable within ECOS-D on authority direction, or as the lead substrate item of the ECOS-I 2nd Pass). This record neither performs it nor presumes its timing.

## 6. Contract-Gap Register (PB-1…PB-3)

| # | Gap | Evidence |
|---|---|---|
| PB-1 | **Un-unified exit enforcement** — the C-2 gap itself: persona exits enforce; assembly/cluster/scena exits do not. Executably characterised. | §4.3, §7 |
| PB-2 | **Contract lives in a docstring, not ratified architecture.** The exit-policy contract is recorded only in `strip_injected_values`' docstring and the K.5 test header; ADR-0005/0010/0011 are Status: Proposed and do not state the exit-policy model. | §2.5; `types.py` L236–244 |
| PB-3 | **No envelope-exit-strip test binding existed.** The K.5 suite binds persona enforcement; no test bound (or even characterised) the assembly/cluster/scena posture before this unit. | §2.4 |

## 7. Real-Wired Characterisation (P-S5)

**Artefact:** `tests/unit/test_ecosd7_provenance_boundary_characterisation.py` — parses real chord source, tags the parsed compatibility values as `INJECTED` (constructing the system-side overlay directly, per K.5-Q1's defensive posture), and drives the **live** effective builders:

- `test_assembly_exit_does_not_strip_injected_envelope_values` — the injected value **survives** `build_effective_assembly` into `governance_envelope.compatibility`, still `INJECTED`-tagged (PB-1 characterised as executable fact).
- `test_persona_exit_strips_injected_envelope_values` — the same value is **stripped** at the persona exit (envelope + mirror), evidencing the one-sided asymmetry against the live persona path.

**Result: 27 passed, 0 failed** (2 characterisation + the full K.5 suite of 25, undisturbed). Python 3.12.13, `.venv`. Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-7-provenance-boundary-characterisation.{log,xml}`.

## 8. Disposition (recommendation only — the unification act belongs to authority)

The C-2 remainder is **architecturally dispositioned** by this record: boundary model (P-1), ownership (P-2), substrate integration (P-3), and the unification design with regression bar (P-4). The remaining act — performing the P-4 change — is recorded as a directed foundational implementation requiring an authority decision on timing (ECOS-D continuation vs ECOS-I 2nd Pass), consistent with D-R4's substrate scope and the 1st-Pass posture. Nothing is silently carried: the design, the regression bar, and the characterisation that must flip are all recorded here.

## 9. Exit-Expectation Contribution

- Feeds *Capability Success*: the C-2 substrate concern closes as a recorded provenance-boundary architecture (this record) with executable evidence; the successor obligation is precisely specified (P-4), enabling an honest closure claim at the truth scale (AC7).
- Feeds the plugin-architecture ADR: the boundary model and the plugin-substrate integration property (P-3) are direct inputs.
- AC4 posture: no new system created; existing machinery (tag layer, strip helper, exit builders) formalised; ownership unchanged.

## 10. Reconciliation

**PENDING** — to be dispositioned at ECOS-D tranche reconciliation with the evidence listed in §0/§7.

---

*Filed: ECOS-D:7 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Status COMPLETE as an architecture/formalisation record; the §5 architecture is ASSESSED (not ratified); the P-4 unification implementation is a recorded directed act, not performed.*