# D3 — Binding Design Options and Decision Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D3 (§13) — the §3 mandatory comparison of at least three binding-model approaches
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input. No syntax authorised. New binding namespaces/precedence remain Authority-gated (ST-10).

## 1. Evaluation basis

Options are evaluated against: the D2 value/scope model; the verified runtime machinery (ten binding sources with implemented precedence, D1 GAP-A2); the commission's mandatory design questions (§3); the Authority's preferred direction (hybrid, §3 "Preferred direction"); authoring-ergonomics checklist; and language-change magnitude (class A/B/C from D1 §3).

## 2. The options

### Option A — Explicit qualified references only

Authors write qualified references inside existing value positions:

```
tool greet(value: "${inputs.operator_name}", provider_id: "probe@0.1.0")
```

with root vocabulary `inputs. / stages. / joins. / memory. / error.` (D2 §1). Resolution is runtime-side through the existing binding layer; `${...}`/`{{...}}` markers lower to binding specs; no grammar change (class A — markers already parse as arbitrary dotted paths, `builder.py:2970`).

- **Pros:** zero grammar change; precision (root always named — ambiguity impossible by construction, satisfies C8A-04); maps 1:1 onto verified runtime sources; resolvable incrementally (one producer site per root).
- **Cons:** verbose in compositions with repeated references; no readability aliasing; every reference re-states its full path, brittle under stage renaming (usability question 4) unless a rename-tolerant alias layer exists.

### Option B — Declared bindings only

Authors declare named bindings per stage; references use local names:

```
stage Greet : tool {
  bind operator_name = inputs.operator_name
  tool greet(value: "${operator_name}", provider_id: "probe@0.1.0")
}
```

- **Pros:** readable; rename-tolerant (one declaration point); matches the existing binding-config shape (`{"source", "path"}`) naturally; declared bindings are per-stage scope, aligning with R2.
- **Cons:** requires new statement syntax in stage bodies — **class B/C grammar change** (closed `scenaStageItem` vocabulary, `Chord.g4:518-523`; G8 in D1); declaration + reference is two mechanisms to learn before any value flows;XM8 cost includes grammar + parser + `scena/ast.py` (pinned).

### Option C — Hybrid (Authority-preferred direction)

Qualified references provide unambiguous access (Option A layer); declared bindings provide readable names (Option B layer). Sequenced: **Option A first** (class A, no grammar, immediate C-8a/C-8b closure), **Option B second** as an additive ergonomics layer once the resolution contract is proven.

- **Pros:** satisfies the Authority preference; each layer is independently gated; the A layer alone already closes C8A and C8B acceptance populations.
- **Cons:** two authoring forms eventually coexist (mitigated by R2: a declared binding maps to exactly one qualified source — no dual-resolution ambiguity).

## 3. Decision matrix

| Criterion | A: qualified refs | B: declared bindings | C: hybrid (A then B) |
|---|---|---|---|
| Grammar change required | **None (A)** | Additive rule (B/C) | None for phase 1; additive for phase 2 |
| Resolves C-8a (loud reference resolution) | Yes | Yes | Yes |
| Resolves C-8b (join-result access) | Yes | Yes | Yes |
| C8A-04 ambiguity (multiple possible bindings) | Impossible by construction (root named) | Impossible (one source per binding) | Impossible by construction |
| Authoring clarity (WS3-G2) | Moderate (verbose) | High (readable) | High (both available) |
| Stable under stage renaming | Weak (paths inline) | Strong (declare once) | Strong once B exists |
| Type preservation | Contract-pinned (D2 R7) | Same | Same |
| Provenance/replay | Per-reference attribution | Per-binding attribution | Both |
| Reuses existing runtime machinery | Fully (binding resolver sources) | Fully (binding config shape) | Fully |
| XM8 exposure | New lowering producer sites + diagnostic surfaces (some pinned) | Adds grammar/parser + `scena/ast.py` (pinned) | Phase 1 exposure only until phase 2 |
| WS-5 compatibility (one binding contract) | Yes — personas consume same model | Yes | Yes |
| Risk of scope expansion | Low | Medium (syntax design) | Controlled (staged gates) |

## 4. Recommendation

*(labelled recommendation)* **Adopt Option C with phased activation:** Phase 1 implements the qualified-reference layer (Option A) — it is grammar-free, closes both C-8a and C-8b acceptance populations, and requires no new binding *namespace* beyond the five author-facing roots proposed in D2 (an explicit Authority determination under ST-10). Phase 2 (separate commission) adds declared bindings as an additive grammar rule after Phase 1's resolution contract is accepted and proven at the System Probe boundary. This matches the Authority's preferred hybrid direction, keeps language evolution minimal (commission §17), and avoids blocking the mandatory C-8a/C-8b outcomes behind a syntax design.

**Reserved design decisions for the Authority** (not selected here):
1. The five-root vocabulary itself (ST-10 binding-namespace determination).
2. Phase-2 declaration syntax (statement form, keyword, scope).
3. Whether `with` (GAP-A8, parsed-and-refused) is repurposed for any binding-adjacent semantics — recommended **no**: its grammar-intended semantics are persona scoping (`Chord.g4:533-539`), and the Authority Q&A "data access in lieu of aggregate binding" claim has no code counterpart [A §5]; repurposing would overload one token with two unreconciled meanings.
4. Predicate-expression carriage (GAP-A7, class C) — separate from the binding model; Authority decision whether expressive predicates are commissioned at all (D11).

## 5. Boundary

No option above authorises grammar/parser changes, new interpolation syntax, or runtime modification. All three options assume the resolution contract in D4 and the join-result contract in D5 as their behavioural core; the option choice affects only *how authors name values*, not *how values resolve*.
