# D6 — Interpolator Consumption Design

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D6 (§13) — WS3-C: interpolators and typed transformations
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input. Gates WS3-G5. No implementation authorised; no new interpolator syntax authorised before the WS-3 design determination (commission §6).

## 1. Verified basis

- The documented interpolation model already carries a **filter-chain construct**: `${ref | filter(args)}`, deterministic left-to-right, chain carried in IR (`InterpolationIR.filters`), with compile-time helpers — `docs/design/chord/interpolation.md`; companion `docs/design/chord/filters.md` [A]. `${ref:format}` is the deprecated form (`DEP-INTERP-001`, `builder.py:3022-3024`) [A].
- Filter **carriage** is compile-time; there is one interpolation-resolution context and it is **assembly-scoped only** — it never runs on the scena execution pathway (`effective_builder.py:3167-3362`) [A §1; D1 §1].
- The three brace surfaces are distinct and currently ambiguous to authors (GAP-A4): reference markers `${…}`/`{{…}}` (same IR construct), prompt-template `{field}` (silent empty-string rendering, `stage_executor.py:1671-1674`), and Python `{{…}}` escaping [A].
- Type-flattening/wrapping points are fixed: `canonical_payload` / `_normalize_output` wrap non-mappings as `{"value": …}` (B-G-7; D2 R7).

## 2. Design: interpolators are consumers and producers of the one binding model

Per R1 (D2), filters consume the same resolution contract as tools and memory — no second value-resolution path is created.

**Evaluation order (the contract's core):**

1. The reference inside the chain resolves first, through the D4 contract: loud on unknown root / missing path, typed on success.
2. Filters then apply to the **resolved typed value**, left-to-right, per the documented deterministic order.
3. A chain over a **literal** (no reference markers) applies to the literal string — the documented compile-time behaviour for the assembly surface; unchanged.
4. A marker-bearing string whose reference fails resolution **never** falls through to a literal-input filter (D4 §2.3/§2.5): the failure is loud, before any filter runs.

**Timing determination (design input, requires Authority ratification with the implementation commission):** on the scena pathway, filter evaluation is bound to **runtime resolution timing** — filters evaluate at invocation-argument assembly, immediately after the underlying reference resolves (D4 §2.2). Rationale: resolution on the scena path is runtime-side, so a compile-time evaluation point does not exist there without inventing one; binding evaluation to the resolution point keeps one timing rule per surface. The assembly-scope compile-time helper path remains exactly as documented and unchanged. This is a two-surface timing statement, and GAP-A4's closure (each brace surface gets its own documented contract — D4 §2.5(4)) is what makes that statement auditable.

## 3. Contracts (commission §6 requirements)

| Contract | Determination |
|---|---|
| Input contract | A filter receives the resolved typed value of its underlying reference (or a literal under §2.3). A filter must not receive an unresolved reference without an explicit contract permitting literal input — the D4 marker-bearing-strings-are-references rule supplies exactly that boundary |
| Output contract | The filter's return value replaces the chain's value at that point in the argument assembly; the final chain value is what the invocation receives |
| Type conversion | Filters operate on the pinned runtime shapes (R7: `value`-wrapped scalars, canonical mappings). A conversion failure is a loud, attributed failure at the evaluation point (INT-04) — never a silent coercion |
| Transformation order | Deterministic left-to-right, as documented (`interpolation.md`); no re-ordering, no short-circuit unless a filter contract declares it |
| Failure handling | Three distinct loud outcomes, all attributable before the dependent invocation executes: underlying reference failure (D4 §2.3), invalid input type (INT-04), filter-internal failure (INT-06). Diagnostic family extends D4 §3 (e.g. `binding.filter.invalid_input`, `binding.filter.failed` — naming follows existing conventions; exact codes are an implementation-commission detail) |
| Provenance | The D4 §4 binding-provenance record is extended with the applied chain identity (filter names + argument literals, in order) so replay can reconstruct the exact transformation (INT-07, INT-08) |
| Composition | Chaining is the existing `|` construct; composition semantics are the documented left-to-right pipeline |
| Reuse | Filters are declared compile-time helpers per the documented model; new filters or new chain syntax require separate Authority approval (this commission authorises none) |

## 4. Acceptance mapping (INT-01..08)

| Test | Contract element |
|---|---|
| INT-01 string transformation | §2 order; literal and resolved-string chains |
| INT-02 structured input transformation | §3 input contract over canonical mappings (R7 shapes) |
| INT-03 chained transformations | §2/§3 left-to-right composition |
| INT-04 invalid input type | §3 loud conversion failure at evaluation point |
| INT-05 missing reference | §2(4) + D4 §2.3: loud before any filter runs |
| INT-06 transformation failure | §3 attributed filter failure |
| INT-07 provenance preservation | §3 chain identity in the D4 §4 record |
| INT-08 deterministic replay | §3 order + provenance; latency-style non-determinism excluded per D8 evidence conventions |

## 5. Boundary

- No new interpolator language syntax is authorised by this commission (§6); the documented `${ref | filter(args)}` chain and existing filters are the entire surface.
- `${ref:format}` remains deprecated (`DEP-INTERP-001`); the D4 loudness rule applies to it identically.
- Prompt-template `{field}` is not an interpolator surface; its disposition is the D4 §2.5(4) contract (missing field = missing reference → loud, or explicitly optional).
- Gate WS3-G5 (interpolators consume the same binding model) is satisfiable by construction here: filters sit strictly downstream of reference resolution in one contract (R1).

## 6. Authority decisions required from this deliverable

1. Ratify the scena-pathway filter timing (§2): evaluate-at-resolution, assembly compile-time path unchanged.
2. Confirm no new filters/chain syntax in WS-3 implementation; new filter vocabulary is a separate commission.
3. Confirm the diagnostic family extension rides the D4 §3 conventions.
