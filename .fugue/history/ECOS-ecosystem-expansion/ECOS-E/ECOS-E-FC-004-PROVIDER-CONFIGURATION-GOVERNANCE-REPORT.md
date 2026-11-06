# ECOS-E-FC-004 — Provider Configuration Governance Report

Directive:
ECOS-E-FC-004 — Provider Configuration Governance (COMMISSIONED)

Tranche:
ECOS-E

Authority:
figurativelycthulhu

Date:
2026-11-05

Status:
EXECUTED — AWAITING AUTHORITY DISPOSITION

Classification:
Governance · Documentation · Validation Guidance

No architecture was modified. No ADR was modified. No Chord grammar, scenario, manifest schema, trust model, secret channel, or typed configuration schema was introduced. FC-001, FC-003A, and FC-003B decisions were not re-opened.

---

## 1. Consumed Inputs

All mandatory inputs consumed:

- FC-001 findings (configuration location; C2/C6 supported patterns; ownership model)
- FC-003A Provider Configuration Consumption Model v1 (Requirements → Values → Admission → Hydration → Runtime Consumption → Observation; ownership boundaries)
- FC-003B Implementation Report (G-1/G-2/I-1 evidence; findings F-1/F-2)
- FC-003B Validation Review Report (live V-1…V-4 evidence; carried-vs-consumed mapping)
- Provider Object Models (AI: six declaration slots; Memory: seven declaration slots)
- Contract Evolution Ledger (CED-21; PR-2)
- Repo documentation landscape (surveyed, §5)

## 2. Governing Evidence Base

FC-004 findings rest on recorded, live-validated evidence:

| Evidence | Finding | Source |
| --- | --- | --- |
| E-1 | Configuration path declared → admitted → hydrated → consumed → observed, both families | FC-003B (unit suite + live validation) |
| E-2 | Consumed keys alter behaviour live (`max_tokens` → wire truncation; `top_k` → retrieval cardinality) | FC-003B V-1/V-2 |
| E-3 | Carried-only keys exist and are live-observable (`mirostat` reached the provider, no behavioural effect) | FC-003B V-4 |
| E-4 | Admission already rejects missing required values and warns (X7402/X7A02) on undeclared supplied values — without rejection | FC-003B G-1 (live negative/positive demos) |
| E-5 | Registry entries already carry machine-readable `configuration_requirements` + redacted `configuration_admission` | FC-003B (G-1 domain, `redacted: True`) |
| E-6 | Consumption vocabulary is provider-backend contract surface, evolving per family (no platform-wide key set exists) | F-2 / CED-21 / PR-2 |
| E-7 | Declaration inertness is a recorded governance hazard (undisclosed inert declarations create ambiguity) | PR-2 (ECOS-E:6, live-demonstrated) |
| E-8 | `db_path` pattern: construction-channel + admission-validated; declaration channel reaches operation | FC-003B V-2/V-4 |
| E-9 | Secrets are never recorded as values anywhere on the path (key names only) | FC-003B I-1; CR-005 reserved |

## 3. Workstream O-1 — Consumed Configuration Documentation

### DQ-O1-1 — Shall providers disclose Consumed / Carried / Required / Optional? — YES (evidence-based)

E-3 (carried-only `mirostat`) and E-7 (PR-2 declaration-inertness hazard) jointly demonstrate that an operator who cannot distinguish consumed from carried configuration is exposed to exactly the inertness ambiguity PR-2 recorded. E-1/E-5 show the four states (required, optional, consumed, carried/ignored) are mechanically distinguishable today. Disclosure is therefore warranted — as declaration content (machine-readable, E-5) and as operator documentation (human-readable, §5).

### DQ-O1-2 — Minimum documentation structure

The minimum operator-visible record for each configuration key is eight fields — each maps to a live-observed, distinguishable state:

| Field | Justifying evidence |
| --- | --- |
| Configuration Key | E-1 (declared keys flow the path) |
| Required / Optional | E-4 (admission enforces required; optional declared) |
| Consumed / Filtered / Ignored | E-2 / E-3 (all states live-observed; Filtered reserved — §4) |
| Default Value | E-2 (default 512 overridden by declared 77 — defaults are observable behaviour) |
| Behavioural Effect | E-2 (3 vs 60 words; 1 vs 3 entries — effects are demonstrable, not speculative) |

Plus one provider-level field: **Consumption Surface** — the enumerated set of keys the provider's backend actually consumes (E-6). This is the disclosure that makes carried-only keys governable.

### DQ-O1-3 — Publication surfaces

Evaluated against evidence:

| Surface | Disposition | Rationale |
| --- | --- | --- |
| **Provider Documentation** | **ADOPTED** | `docs/providers/` is the established operator-facing provider documentation home (`capabilities.md`, `provider_binding_v1.md`). A provider configuration reference belongs beside them. Detailed placement below. |
| **Validation Reports** | **ADOPTED (per work unit)** | The FC-003B V-4 carried-vs-consumed table is the working precedent: each validation work unit records what was demonstrated consumed/carried for the providers it exercised. |
| **Manifest / registry metadata** | **ADOPTED (machine-readable)** | Already implemented and live-validated (E-5): `configuration_requirements` (declaration) + redacted `configuration_admission` (outcome). No manifest schema change was or is needed — registry `metadata_extensions` already carry it. |
| Provider Certification | NOT ADOPTED | ADR-0068 (provider capability catalogue) was determined **SUPERSEDED** at ECOS-E:6 with "no replacement catalogue authorised"; the certification engine is a trust surface, not a documentation surface. Routing configuration documentation through it would contradict that recorded determination. |

**Recommended repo placement (operator documentation):**

- **`docs/providers/configuration.md`** — new operator-facing reference: per-provider-family configuration tables in the DQ-O1-2 structure, plus the platform-wide consumption/governance model (postures, precedence, provenance). Audience: **operators and deployment authors** — anyone writing chord `providers { … }` maps or supplying deployment configuration values. `docs/providers/` is the established provider-facing section; `docs/guides/configuration.md` covers *platform* configuration (a different concern) and should link to it.
- **Registry entry metadata** (`configuration_requirements`, `configuration_admission`) — already the machine-readable source of truth; the engine and validation work (ECOS-E:8) consume it directly. Audience: runtime, validators, and future tooling.
- **Per work-unit validation reports** (`.fugue/history/…/ECOS-E/`) — demonstrated consumed/carried evidence per provider, per work unit. Audience: programme governance and successor work units.

The documentation page itself is **not authored under FC-004** (the objective is governance, not implementation); its structure and location are the deliverable, and authoring is offered for authority approval.

### DQ-O1-4 — Equal obligations across families? — YES

E-1 shows one identical path for AI and memory providers; ECOS-E:7 independently confirmed the same declaration-consumption pattern in the memory family. Documentation obligations therefore attach at the **provider-family** level and apply equally to AI, Memory, and future families — any future family (ECOS-F…H) inherits the same declaration seam, admission domain, and documentation structure. Per-backend-instance divergence (e.g. which Ollama model flags are consumed) is recorded in the family's Consumption Surface, not as separate documentation regimes.

## 4. Workstream O-2 — Unknown Configuration Handling

### DQ-O2-1 — Posture evaluation (evidence per posture)

| Posture | Evidence for | Evidence against / bounds |
| --- | --- | --- |
| **Reject** (unknown keys block admission/execution) | None for unknown keys. | E-3: rejecting unknown keys would have rejected the live `mirostat` declaration that the validated path correctly carried. E-6: consumption surfaces evolve per family — a reject-all-unknown rule would force every family to pre-enumerate every key, contradicting the recorded evolution pattern and breaking the C2/C6 configuration patterns (deployment-supplied values for keys a family has not yet enumerated). **Reject is evidenced only for missing required values and malformed declarations (E-4, live).** |
| **Ignore** | E-3: current runtime behaviour; live-observed; zero complexity; nothing to implement. | E-7: silent inertness is the PR-2 hazard — operators cannot distinguish effective from inert configuration. Guarantee: unknown keys reach the provider and may be silently unused. |
| **Warn** | **E-4: already implemented and live-validated at admission** (X7402/X7A02 — undeclared supplied values produce warnings without rejection). Zero new machinery. | Runtime-layer (post-admission) warning for consumed-path keys does not exist; but the admission hop already surfaces the signal where the declaration is available. |
| **Filtered** | Distinctness established (DQ-O2-4 below). Guarantees: unknown keys never reach the provider; clean debuggability (removed keys are enumerable); safety adjacency for secret-adjacent keys (CR-005). | E-6: Filter requires the provider's recognised consumption surface to be machine-readable *at the enforcement point*. Today that surface exists only as human documentation (proposed, DQ-O1-2). Making it machine-readable at runtime edges toward typed configuration schemas (explicit non-goal) or new runtime machinery between hydration and provider execution (provider runtime changes — non-goal). **Adoption is therefore reserved, not recommended now.** |

### DQ-O2-2 — Platform expectation: Consumed or Rejected? — Consumed-or-Disclosed, with bounded rejection

Evidence supports neither blanket Consumed nor blanket Rejected as the platform expectation:

- **Platform expectation: every declared configuration key must be either CONSUMED (alter behaviour, E-2) or DISCLOSED as not consumed** (warned at admission, E-4; documented in the family's Consumption Surface; visible in provenance). Silent-and-undisclosed is the only prohibited combination (E-7).
- **Justified exceptions requiring rejection (all already implemented and live-validated):** missing required values (E-4); malformed requirement declarations (E-4). Security/trust postures remain reserved (CR-005, ECOS-H) — outside FC-004.

### DQ-O2-3 — Enforcement ownership (no architecture change)

Evidence maps each enforcement act onto an existing hop:

| Enforcement act | Owner | Evidence |
| --- | --- | --- |
| Reject: missing required / malformed declarations | **Admission** (registry registration seam) | E-4 — implemented (G-1), live-validated |
| Warn: undeclared supplied values | **Admission** (diagnostics X7402/X7A02) | E-4 — implemented, live-validated |
| Carriage, precedence (request > declaration > context), provenance | **Provider Runtime** (platform) | E-1 — implemented (G-2/I-1), live-validated |
| Consumption (which keys alter behaviour) | **Provider Implementation** (backend contract surface) | E-2/E-3/E-6 — the `max_tokens`/`mirostat` difference is backend implementation, not platform |
| Disclosure (consumption surface documentation) | **Provider family** (declaration + documentation), surfaced by Admission metadata | E-5 + DQ-O1-2 |
| Filter (future posture, if adopted) | Enforcement point between **Hydration and Provider Runtime** | Recorded as the future seam; adoption not authorised under FC-004 (would require runtime machinery — non-goal) |

No enforcement act requires new architecture. The one future act (Filter) has a recorded home but is not commissioned.

### DQ-O2-4 — Is Filtered a distinct posture? — YES

Assessed against the seven criteria:

| Criterion | Ignore | Warn | Filtered |
| --- | --- | --- | --- |
| Operator transparency | Low — inert keys pass through silently (E-3, E-7) | Medium — admission warning exists (E-4) | High — removed keys are enumerable and provably absent downstream |
| Configuration safety | Low — unknown keys reach provider transports (adjacency concern for secret-adjacent keys, CR-005) | Low — same reach as Ignore | High — unknown keys provably never reach the provider |
| Runtime determinism | Deterministic | Deterministic | Deterministic (no differentiator) |
| Admission complexity | None (current) | None (implemented) | Requires machine-readable consumption surface at enforcement time (E-6) — not currently available |
| Provider simplicity | Highest — provider sees everything | Highest | Provider receives only its surface — simpler contract, but the surface must be published |
| Debuggability | Weakest — inertness is invisible without provenance inspection | Medium | Strong — removed-key list is direct evidence |
| Future provider families | Neutral | Neutral | Requires each family to publish its consumption surface — same obligation as DQ-O1-2, made machine-readable |

**Determination:** Filtered **is a distinct governance posture** — unlike Ignore and Warn it changes *what the provider receives*, not merely what the operator is told. It is not functionally indistinguishable from Ignore, and the postures shall not be equated. Its adoption, however, is **not recommended under FC-004**: it is contingent on a machine-readable consumption surface and a hydration→runtime enforcement seam, both of which exceed FC-004's authorised scope. Recorded as a **reserved posture with a named future enforcement point**.

## 5. Governance Findings (Success Criteria Answers)

**What configuration must be documented — and what type, for whom, where:**
Every configuration key a provider family declares or accepts must be documented with the eight-field structure (Key · Required/Optional · Consumed/Filtered/Ignored · Default · Behavioural Effect) plus the family's Consumption Surface. Two forms: (a) **operator documentation** — `docs/providers/configuration.md`, audience: operators and deployment authors; (b) **machine-readable declaration** — registry `configuration_requirements` + redacted `configuration_admission` (already implemented), audience: engine, validators, tooling. Per-work-unit validation reports record demonstrated consumed/carried evidence. Obligations are equal across AI, Memory, and future families (family-level, not per-instance).

**What configuration must be consumed:**
Declared required configuration (admission-validated, E-4) and every key the family documents as Consumed. The platform expectation is **consumed-or-disclosed** — silent-and-undisclosed inertness is the only prohibited state.

**What configuration may be ignored:**
Keys beyond a family's documented Consumption Surface (E-3: `mirostat`) — but only under the Warn posture at admission (implemented) and with the Ignored state disclosed in documentation. Ignoring a required key is impossible (admission rejects). Undisclosed ignoring is prohibited by the consumed-or-disclosed rule.

**What configuration may be filtered:**
Reserved. Filtered is a distinct, evidence-supported posture (DQ-O2-4) whose adoption is deferred pending (a) machine-readable consumption surfaces and (b) a hydration→runtime enforcement seam — neither authorised under FC-004. When adopted, unknown keys would be removed before provider execution; until then, Warn-at-admission plus documentation delivers the same operator transparency without new machinery.

**What configuration must be rejected:**
Missing required values and malformed configuration declarations (implemented, live-validated). Unknown keys are **not** rejected on current evidence (E-3/E-6). Security-sensitive rejection postures remain reserved (CR-005 / ECOS-H).

**Who is responsible for enforcement:**
Admission owns reject/warn for declaration conformance (implemented). Provider implementation owns consumption. Provider runtime (platform) owns carriage, precedence, and provenance (implemented). Provider families own disclosure. Filter, if ever adopted, would be enforced between hydration and provider runtime — recorded, not commissioned.

## 6. Governance Disposition (recommended, for authority)

| Posture | Recommendation |
| --- | --- |
| Reject | ADOPTED (implemented) — missing required / malformed only |
| Warn | ADOPTED (implemented) — baseline posture for unknown/undeclared keys, at admission |
| Ignore | PERMITTED — runtime carriage of keys beyond the consumption surface, conditional on disclosure (Warn + documentation) |
| Filtered | RESERVED — distinct posture recognised; adoption deferred with named preconditions and enforcement point |

**CED-21 note (proposal only):** with FC-003B implemented, validated, and now governance-bounded, CED-21's consumption-vocabulary pressure is characterised: it is provider-backend contract surface (E-6), governed by the consumed-or-disclosed rule — a candidate disposition of *Resolved Within Baseline (governance-bounded)* is proposed for authority consideration. PR-2 remains untouched (declaration inertness in model-profile matching is a distinct question owned by future validation work).

**CR-005 adjacency note:** secrets remain key-names-only across every surface; no secret documentation, channel, or handling is authorised or recommended. Trust ownership stays reserved.

## 7. Explicit Non-Goal Compliance

No provider architecture, Chord, scenario, secret channel, trust model, typed configuration schema, or ADR was modified. FC-001/FC-003A/FC-003B decisions were consumed, not re-opened. No documentation file was authored (recommendation only — authoring offered for authority approval). No implementation work was performed.

## 8. Closure Question

> How should provider configuration be documented and governed after successful configuration consumption?

**Answered through governance findings**: consumed-or-disclosed as the platform expectation; Reject for missing-required/malformed (implemented); Warn as the baseline unknown-key posture (implemented); Ignore permitted under disclosure; Filtered recognised as distinct and reserved with named preconditions; enforcement distributed across admission (conformance), provider implementation (consumption), provider runtime (carriage/provenance), and provider families (disclosure); documentation in two forms (operator-facing `docs/providers/configuration.md`, machine-readable registry metadata) with equal obligations across families.
