# AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01 — CS-DETERMINATION

- Authority: Calum Shaw-Mackay
- Executor: Zed
- Programme: Chorais MVP Execution Realisation · Tranche CHORAIS-MVP-ER-01 · Workstream WS-1
- Classification: Narrow Authority decision-preparation (read-only investigation; no production code modified)
- Status: **COMPLETE — DETERMINATION PROPOSED FOR AUTHORITY RATIFICATION**
- Final determination: **CS-B — BOUNDED CERTIFIED-SURFACE EXTENSION (narrow)**
- Repository baseline of record: `chorais` `main@5ddbb88c`; `tests/unit` 9687 green (unmodified by this commission)
- Investigation basis: dedicated read-only evidence sweep of the certified-surface authority estate, ECOS-D:5 record, ECOS-C DECOR, the thirteen-pause ledger, the XM8/freeze register and the proposed System Probe execution pathway against the current tree
- Predecessor instruments consumed (by reference): Consolidated Ratification §11 (NC-3 reservation); Preimplementation Decision Package (13-pause ledger `DECISION-PACKAGE.md:201–252`, pause #6 row `:212`); WS-1 Semantic Audit (EBC-1, D9/D10/D11)

---

## 1. The Question

Does the proposed System Probe implementation constitute certified provider-path or transport work requiring a bounded certified-surface authority grant — and if so, what precise authorisation is required?

## D1: Certified-Surface Inventory

The controlling certified-surface authority, its scope, and the surfaces the probe pathway contacts:

| # | Surface / authority | Nature | Status in this commission |
|---|---|---|---|
| CS-1 | **Certified-surface standing requirement** — "certified-surface authority requirement stands for any provider-path/transport-adjacent surface" (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-C/DECOR.md:82`; same text in `ECOS-C/state/tranche-decor.md:82–83`) | Standing authority condition, deliberately broader than any enumerated precedent list | **Binding.** The probe pathway is provider-path/transport-adjacent by construction (see D3). |
| CS-2 | **ECOS-D:5 §A1 drift vocabulary** — "subprocess transport" recorded as the confirmed structural gap class of the provider-path/transport estate (`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-D/ECOS-D-5-A1-EXECUTION-MODE-B-TRANSPORT-WIRING.md:99`, G-3: "No `provider_path`, no subprocess transport, no transport construction anywhere — §A1's gap is confirmed structural") | Programme-record drift vocabulary naming subprocess transport as a provider-path/transport surface | **Decisive.** The probe's centrepiece is precisely a subprocess-executing provider adapter. The estate's own vocabulary classifies this as provider-path/transport work. |
| CS-3 | **Precedent AD-ECOS-D-5-CS-01** (verbatim: `chorais/.fugue/history/governance/AD-ECOS-D-5-CS-01_ECOS-D_5_CERTIFIED_SURFACE_AUTHORITY_DISPOSITION.md`) | Bounded per-unit certified-surface exercise pattern | Applicable as the **pattern** for the proposed grant (see D2). |
| CS-4 | **XM8-pinned execution estate** — includes `chorais/execution/admission.py` (plugin version cross-validation in the extension tier, `admission.py:553–565`) and `chorais/execution/hub.py` | Freeze/pin discipline (Ratification §6: XM8 and frozen-API changes follow the authorised freeze/re-freeze process) | D9 implementation necessarily modifies `admission.py` → freeze-flagged surface (see D4). `hub.py` conditionally implicated (unknown U-2). |
| CS-5 | **Frozen API symbols** — `_TOOL_CAPABILITY_IDS` / `capability_for_tool_id` (D10: "existing frozen execution symbols remain subject to freeze discipline") | Frozen vocabulary API | **Untouched.** Extension prohibited by D10/ratification; excluded from the permitted surface list. |
| CS-6 | **Canonical admission machinery** — `admit_plugin` (`plugin_admission.py:323–365`), security gate, registry | Certified, consumed unchanged | **Consumption only.** The manifest loader feeds it; it is not modified. |
| CS-7 | **ProviderAdapter protocol** — `chorais/providers/adapter.py:48–54` | Canonical plugin/provider boundary contract | **Consumption only** (new adapter implements the protocol; the protocol itself is unmodified). |

## D2: Precedent Analysis — AD-ECOS-D-5-CS-01

The precedent establishes the governing pattern:

1. **Bounded, per-unit exercise.** The certified-surface grant was scoped to a single named work unit with enumerated permitted surfaces — not a general provider-path authorisation, and **not a pause lift** (pause #6 remains RETAIN under the ratified 13-pause posture; the grant operates *within* the pause's certified-surface requirement, it does not remove it).
2. **Explicit permitted-surface enumeration** with everything outside the enumeration prohibited by default (fail-closed scope).
3. **Regression and re-freeze obligations attached** to any pinned surface touched.
4. **Stop conditions** requiring return to Authority if scope is exceeded.

Application: the System Probe case is *materially within* this pattern but *broader than the precedent's enumerated items* — the ECOS-C standing requirement (`DECOR.md:82`) binds "any provider-path/transport-adjacent surface", and the ECOS-D:5 drift register itself names subprocess transport (`ECOS-D-5-A1…WIRING.md:99`) as the gap class. The probe does not fit the precedent's list; it fits the requirement. Therefore a new bounded exercise modelled on AD-ECOS-D-5-CS-01 is required, scoped per D6/D7.

The Executor records explicitly: **this determination does not lift pause #6 and does not amend any standing pause.** It proposes a bounded certified-surface exercise consistent with the precedent pattern.

## D3: System Probe Boundary Classification

Each boundary in the commissioned scope (Doc 3 §2), classified per the commission's three-way vocabulary:

| Boundary | Classification | Basis |
|---|---|---|
| Independent plugin distribution (`chorais-probe`) | **New implementation** (unpinned area) | New distribution; no certified surface contacted by its existence. Implements `ProviderAdapter` (`providers/adapter.py:48–54`) unchanged. |
| Canonical entry-point discovery | **Consumption** of existing mechanism | Uses the canonical `chorus.providers` entry-point group per ratified D11; no new discovery mechanism. |
| Manifest loading (minimal YAML loader) | **New implementation** (unpinned area) | New loader feeding existing admission; no loader exists to extend without touching pinned machinery (per D9/D11 rulings the loader is authorised under the WS-1 commission). |
| Plugin admission | **Consumption** | `admit_plugin` (`plugin_admission.py:323–365`) consumed unchanged; fail-closed behaviour preserved. |
| Capability registration / resolution | **Consumption** | Registry-mediated per ratified D10; no `_TOOL_CAPABILITY_IDS` / `capability_for_tool_id` extension (frozen, excluded). |
| Governed tool invocation | **Consumption** | Existing tool governance authoritative; no bypass proposed. |
| Python adapter invocation | **Consumption** (contract) + new adapter instance | The protocol is certified surface consumed unchanged; the probe adapter is a new implementation behind the canonical boundary. |
| **Independent shell subprocess execution** | **Extension of the provider-path/transport estate** | The decisive boundary. Subprocess transport is the estate's own named provider-path/transport gap class (`ECOS-D-5-A1…WIRING.md:99` G-3) and falls squarely under the standing requirement (`ECOS-C/DECOR.md:82`). This is what makes CS-A unavailable. |
| Result and failure propagation | **Consumption** (canonical result/failure contracts) | New probe-side result carriage only; no contract change. |
| Provenance and replay evidence | **Consumption** + probe-side provenance fields | Existing provenance/replay machinery consumed unchanged; probe contributes its identity per D9's validated-identity participation. |
| D9 version cross-validation in `admission.py` | **Extension of an XM8-pinned surface** (freeze-flagged) | Version validation lives in the extension tier of the pinned `admission.py:553–565`; implementing the ratified D9 carrier necessarily modifies it. Narrowest possible modification (see D4). |

**Summary:** 1 extension of the provider-path/transport estate (subprocess execution), 1 extension of an XM8-pinned surface (`admission.py`, D9 mechanism only), everything else consumption of existing certified surfaces or new implementation in unpinned areas.

## D4: Freeze and Regression Assessment

- **XM8-pinned files implicated:** `chorais/execution/admission.py` (D9 version-carrier mechanism only — version cross-validation wiring; no other behaviour change); `chorais/execution/hub.py` conditionally — **unknown U-2**: whether the probe invocation route requires hub contact. The Executor was unable to exclude `hub.py` from the evidence gathered; the determination therefore flags it **verify-before-touch**: if WS-1 implementation establishes that `hub.py` must change, that change requires its own freeze/re-freeze event before proceeding (stop condition ST-3).
- **Frozen API symbols:** none touched. `_TOOL_CAPABILITY_IDS` and `capability_for_tool_id` are excluded surfaces; extension would violate ratified D10.
- **Required re-freeze events:** one re-freeze cycle for `admission.py` after the D9 modification lands, under the authorised freeze/re-freeze process (Ratification §6 condition binding).
- **Required regression tests:** the existing `tests/unit` suite (9687 green at `5ddbb88c`) must remain green and unmodified except additive; admission-security regression tests must be exercised against the modified `admission.py` extension tier; deterministic-path byte-identity requirements remain binding for any deterministic execution path contacted.
- **Negative-path tests:** SP-08 (governance refusal before subprocess start, with **process-non-start evidence** — the prohibited process was demonstrably not started) and SP-09 (unknown capability → explicit failure) are real-wired requirements, not mocks.
- **Provenance requirements:** D9 validated identity (namespace+name+version, distribution-metadata cross-validated, exact-match) participates in provenance and replay.
- **Permitted-surface list, exclusions, gates and stop conditions:** see D7.

## D5: Determination Options

| Option | Assessment |
|---|---|
| **CS-A — Consumption Only** | **Unavailable.** Requires the proposition that no certified surface is modified or extended. Contradicted by two independent evidence lines: (1) the subprocess-executing adapter is, by the estate's own drift vocabulary, provider-path/transport work (`ECOS-D-5-A1…WIRING.md:99`; standing requirement `ECOS-C/DECOR.md:82`); (2) implementing the ratified D9 carrier necessarily modifies XM8-pinned `admission.py` (`:553–565`). Asserting CS-A would silently convert pinned-surface modification into unauthorised change. |
| **CS-B — Bounded Certified-Surface Extension** | **Supported.** Exactly two bounded extensions are required (subprocess adapter behind the canonical boundary; D9 carrier in `admission.py`), both susceptible to the AD-ECOS-D-5-CS-01 bounded per-unit exercise pattern with enumerated permitted surfaces, freeze obligations and stop conditions. Everything else is consumption or new unpinned implementation. |
| **CS-C — Wider Architectural Contact** | **Not warranted.** No excluded-class contact: no persona/cluster dispatch, no parallel scheduler, no MCP transport, no general provider redesign, no new runtime engine, no removal of fences, no frozen-API change, no pause lift. The required extensions stay inside the bounded authority model. Selecting CS-C would over-escalate and delay WS-1 without an architectural question that needs answering. |

The Authority's preferred posture (CS-B "where necessary, with the narrowest possible scope", Doc 3 §5) is satisfied: the Executor first tested for CS-A and found it evidentially unavailable.

## D6: Proposed Authority Determination (draft instrument for ratification)

> **PROPOSED DETERMINATION — BOUNDED CERTIFIED-SURFACE EXERCISE FOR WS-1 SYSTEM PROBE**
>
> The Authority determines that the proposed System Probe implementation constitutes certified provider-path/transport work (per the standing certified-surface requirement, `ECOS-C/DECOR.md:82`, and the ECOS-D:5 subprocess-transport drift vocabulary, `ECOS-D-5-A1…WIRING.md:99`) and grants a **bounded certified-surface exercise** on the AD-ECOS-D-5-CS-01 pattern, strictly limited to:
>
> 1. The **subprocess-executing provider adapter** implemented behind the canonical `ProviderAdapter` boundary (`chorais/providers/adapter.py:48–54`, consumed unchanged) within the new independent `chorais-probe` distribution, including its `plugin.yaml`, entry-point declaration per ratified D11, and probe-side provenance.
> 2. The **minimal YAML manifest loader** in an unpinned area, feeding `admit_plugin` (`plugin_admission.py:323–365`) unchanged.
> 3. The **D9 version-carrier mechanism in `chorais/execution/admission.py`** (extension tier, `:553–565`) — the narrowest modification that realises the ratified fail-closed version cross-validation — under one authorised freeze/re-freeze event.
> 4. **Conditionally `chorais/execution/hub.py`**: only if WS-1 implementation establishes hub contact is required; any modification requires its own freeze/re-freeze event before proceeding.
> 5. The **SP-01..SP-06, SP-08..SP-12 real-wired conformance test suite** (additive).
>
> **Not granted:** any touch of `provider_runtime.py`, `delegated_provider.py`, `cli/provider_transport.py`, `tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `providers/registry.py`, `provider/backend/interface.py`, `admission_security_gate.py` (all pinned, consumed unchanged); any extension of `_TOOL_CAPABILITY_IDS` / `capability_for_tool_id`; any change to core `pyproject.toml`; any persona/cluster dispatch; any pause lift; any change to governance enforcement.
>
> **Binding gates:** refusal before subprocess start with process-non-start evidence (SP-08 real-wired); deterministic-path byte-identity; version gates fail-closed; `tests/unit` 9687 green unmodified except additive; D9 validated identity participates in provenance and replay.
>
> This exercise does **not** lift pause #6 or any standing pause. Scope exceeded → stop and return to Authority.

This draft is a proposal for ratification. Ratification of this determination (or an amended form) satisfies Ratification condition C-2.

## D7: WS-1 Implementation Commission Inputs

For incorporation into the subsequent R-17-4 WS-1 implementation commission:

**Permitted surfaces**
1. New distribution `chorais-probe` — adapter implementing `ProviderAdapter` (`providers/adapter.py:48–54`), `plugin.yaml`, entry-point declaration per D11 (`chorus.providers` group; probe / 0.1.0), probe-side provenance carriage.
2. New minimal YAML manifest loader (unpinned area) → feeds `admit_plugin` (`plugin_admission.py:323–365`) unchanged.
3. `chorais/execution/admission.py` — D9 version-carrier mechanism ONLY (`:553–565` extension tier); freeze-flagged; one re-freeze event.
4. `chorais/execution/hub.py` — conditional only (see ST-3).
5. New additive test suite: SP-01..SP-06, SP-08..SP-12, real-wired (no mocks for refusal or failure paths).

**Exclusions (fail-closed)**
`provider_runtime.py` · `delegated_provider.py` · `cli/provider_transport.py` · `tool_invoker.py` · `tool_governance.py` · `provider_adapter.py` · `providers/registry.py` · `provider/backend/interface.py` · `admission_security_gate.py` — all pinned, consumed unchanged. No `_TOOL_CAPABILITY_IDS`/`capability_for_tool_id` extension (frozen). No core `pyproject.toml` change. No persona/cluster dispatch. No pause lift. No new tool identifier without a further ruling.

**Acceptance gates**
- SP-08: unauthorised invocation refused **before subprocess execution**, with evidence the prohibited process was not started.
- Deterministic-path byte-identity preserved wherever contacted.
- Version gates fail-closed per D9 (no default version, no aliasing, exact-match).
- `tests/unit` 9687 green, unmodified except additive.
- D9 validated identity present in provenance and replay evidence.
- EBC-1A/1B/1E/1F/1G/1I satisfied on the probe pathway (no silent semantic loss; invocation fidelity; governance carriage; failure typing; provenance; delegation discipline).

**Stop conditions**
- ST-1: Any required change outside the permitted-surface list → stop, record, return to Authority.
- ST-2: D9 carrier not constructible as specified through supported Python packaging → implementation pauses and requests a narrow amendment (per ratified D9's own clause).
- ST-3: `hub.py` contact established → freeze/re-freeze event required **before** modification; if hub modification would exceed bounded scope, stop.
- ST-4: Any indication that canonical admission, registry or governance machinery must change to admit the probe → stop (that is CS-C territory or a further ruling).
- ST-5: Deterministic-path byte-identity breakage not resolvable within the permitted surfaces → stop.

**Unknowns to close at/before commissioning (not by assumption)**
- U-1: **D9 version-carrier mechanism** — how a loaded entry point exposes its version (no record currently defines the mechanism; the D9 ruling fixes the requirements, not the realisation). Must be closed by a concrete packaging-mechanism demonstration as part of, or immediately before, the implementation commission.
- U-2: **`hub.py` contact** — whether the probe invocation route requires hub modification (verify-before-touch; ST-3).
- U-3: **SP-15 probe invocation route** — which entry points the parity claim covers for the probe (CLI/API/programmatic scope to be fixed in the commission text).

## Acceptance Criteria Trace

| AC | Status | Where |
|---|---|---|
| AC-01 controlling certified-surface authority identified | SATISFIED | D1 (CS-1, CS-2) |
| AC-02 precedent inspected and correctly applied | SATISFIED | D2 |
| AC-03 every System Probe execution boundary classified | SATISFIED | D3 (11 boundaries) |
| AC-04 existing certified surfaces distinguished from new implementation | SATISFIED | D3 classification column |
| AC-05 required Authority grant precisely scoped | SATISFIED | D6 (enumerated grants + fail-closed remainder) |
| AC-06 freeze-path requirements explicit | SATISFIED | D4, D7 (ST-3), D6 |
| AC-07 governance and refusal guarantees preserved | SATISFIED | D6/D7 gates; SP-08; admission/registry untouched |
| AC-08 no plugin or runtime bypass proposed | SATISFIED | D6 exclusions; canonical boundaries only |
| AC-09 recommended determination evidence-backed | SATISFIED | D3/D5 (two independent evidence lines against CS-A; no excluded-class contact for CS-C) |
| AC-10 ratifiable Authority instrument produced | SATISFIED | D6 |
| AC-11 WS-1 implementation commission inputs complete | SATISFIED | D7 |
| AC-12 no production code modified | SATISFIED | Read-only commission; baseline `5ddbb88c` unchanged; suite untouched |

## Final Determination

**CS-B — BOUNDED CERTIFIED-SURFACE EXTENSION (narrow).**

The System Probe implementation constitutes certified provider-path/transport work on two bounded points only — the subprocess-executing adapter behind the canonical provider boundary, and the D9 version-carrier mechanism in the pinned `admission.py` extension tier. A bounded certified-surface exercise on the AD-ECOS-D-5-CS-01 pattern, scoped as drafted in D6, is the precise authorisation required. No standing pause is lifted. CS-A is evidentially unavailable; CS-C is not warranted.

**Remaining conditions before WS-1 implementation commissioning:** Authority ratification of this determination (satisfying Ratification condition C-2); closure of unknowns U-1–U-3 at or before commissioning; and issuance of the WS-1 implementation commission under R-17-4 carrying the consolidated ratification's C-1..C-6, the three plugin rulings, the thirteen-pause posture, and the R-17-6 ledger by reference.

End of Determination — AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01.
