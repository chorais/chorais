# ADR-0093 Amendment Review — Registry / Capability Registry / Registry Ownership

| Field | Value |
|---|---|
| **Status** | ACCEPTED — amendment ruled accepted by tech lead, 2026-10-01; ADR-0093 RATIFIED by tech-lead ruling, 2026-10-01 |
| **Date** | 2026-10-01 |
| **Tranche** | HITL-3 / Batch M — ADR-0093 surgical amendment directive (registry ownership) |
| **Authority** | Calum (figurativelycthulhu, tech lead) — surgical amendment directive 2026-10-01 |
| **Executor** | Zed (GC) |
| **Amended artefacts** | `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` · `docs/adr/ADR-0093-supporting-evidence.md` |
| **Companion ADR** | [ADR-0093: Engine Boundary Architecture and Protocol](./ADR-0093-engine-boundary-architecture-and-protocol.md) |
| **Mode** | Architecture authoring only. Documentation-only surgical amendment; no production code changes, no test changes, no behavioural changes, no implementation work. |

> **Path convention.** Package-relative paths as used by the governing M.4 documents
> (`chorais/runtime/persona_executor.py` denotes `chorais/chorais/runtime/persona_executor.py`;
> `cognition/...` is repo-root resident). All code anchors re-verified 2026-10-01.

---

## 1. Directive Summary

ADR-0093 established **Host owns authority / Boundary owns translation / Engine owns
capability**. The directive observed that registry ownership — local and distributed
registry, reference ownership, entity lookup and discovery, entity precedence,
capability registry, capability discovery, capability admission — is already present
in the Chorais architecture and the M.4 evidence **by implication but not by explicit
statement**, and ordered a surgical amendment to make it explicit as a **Host-owned
authority concern**, integrated into existing ADR structure.

The directive fixed three hard constraints:

1. Registry ownership belongs to **Host**, not Boundary and not Engine.
2. No structural escapes: no addendum, no appendix, no ECOS section, no future-work
   section, no registry-ADR placeholder. A reader must encounter registry ownership
   naturally while reading ADR-0093.
3. The outcome must **not** be four architecture layers. If the amendment produced
   Host / Boundary / Engine / Registry as four layers, the outcome is rejected.

## 2. Constraint Check — STOP condition

**The STOP condition was not triggered.** The layer model of ADR-0093 §1 is unchanged:
three layers (Host / Boundary / Engine), three ownership domains, one crossing per
engine family. Registry is integrated as an additional **row in the Host authority
table** (§2), a bullet in the why-outside-engines derivation (§2), a line in the §1
model diagram, a paragraph in §4, a row in the §4 forbidden-ownership table, an
amended M6 property (§5), a mandatory property (§6), an anti-pattern (§7), amended
onboarding steps (§8), and an ECOS-validation paragraph (§11). The §1 layer table
still reads: Host owns Authority (§2) · Boundary owns Translation (§3) · Engine owns
Capability (§4). Registry appears nowhere as a fourth layer.

No addendum, appendix, ECOS section, future-work section, or registry-ADR placeholder
was created. Every amendment lives inside the existing section it belongs to.

## 3. Exact Sections Modified (inventory)

Fourteen amendments to the ADR, grouped by section; two to the supporting evidence
report. All are in-place integrations.

| # | ADR section | Amendment |
|---|---|---|
| 1 | §1 Engine Boundary Model | Mermaid Host node now enumerates `…, policy, registry` among the host-owned authorities |
| 2 | §2 Host authority table | New **Registry** row inserted after the Policy row (meaning / M.4 realisation / evidence) |
| 3 | §2 "Why these remain outside engines" | New *Registry* bullet deriving why engines must not own lookup/discovery/precedence/admissibility (ADR-0001 defect; R5; S7) |
| 4 | §4 Engine Responsibilities | New **"Registry versus resolution"** paragraph inserted before "What engines SHOULD NOT own", resolving the Registry/Resolution distinction with code evidence |
| 5 | §4 Forbidden-ownership table | New row: *Registry ownership (entity/capability lookup, discovery, precedence, admissibility, admission authority)* |
| 6 | §5 Protocol M6 | "Policy-gated admission" → **"Policy-gated, registry-informed admission"**; statement extended to registry admissibility; evidence adds R5 and `persona_executor.py:723-733` |
| 7 | §6 Mandatory Properties | New row: **Single registry owner — REQUIRED** |
| 8 | §7 Anti-Patterns | New **P10 — Duplicate or shadow registries** (parallel lookup paths, engine-local capability ownership, engine-owned admission authority) |
| 9 | §8 Onboarding step 1 | "Engine capability identified" → "identified **and registered**"; parenthetical adds host-registry registration so discovery, precedence and admissibility are answered host-side |
| 10 | §8 Onboarding step 7 | "Runtime admitted" (former step 7's resolution mention) restructured as **"Registry admission and resolution admitted"** — host registry answers discovery/admissibility; the family resolver is activated through the host's routing (the runtime hub) with no parallel registry path |
| 11 | §11 ECOS suitability | New paragraph: **"Capability discovery scales within the Host-owned registry architecture"** — the ECOS validation test answered YES, no fourth layer |
| 12 | What EBA-P Guarantees (item 2) | Host authority singularity now enumerates "… governance **and registry** each have exactly one owner" |
| 13 | References — Governing | Added ADR-0001 (host registry-hub architecture anchor) and ADR-0068 (capability catalogue as documentation layer) |
| 14 | References — Code anchors | Added `chorais/execution/hub.py:190-245` (`RuntimeRegistryHub` facade); resolve.py anchors expanded to `:159-175, 230-273, 289-295, 36-41` coverage |

Supporting evidence report amendments: header **Amendment** row recording this
directive and pointing at this review; §1.1 inventory adds ADR-0001 + the registry
ADR series (0002…0052) and ADR-0068; §2 derivation map adds the registry row (rule →
R5/ADR-0001/ADR-0068 → code anchors → verified); §3 assumptions adds **A7** (hub
category model + `extra_registries` covers future routing needs; falsification path
stated).

## 4. Rationale

**Why a row, not a new section.** The M.4 evidence already treats the registry as a
host authority in operation: R5 ruled that the bridge resolves through the
host-supplied runtime hub with *"no parallel registry-resolution path shall be
introduced"*; `cognition/registry/resolve.py::_resolve_from_runtime_hub` consults
`get_registry("personas"/"clusters")` on the hub and returns nothing of its own
authority; S7 retired fabricated registry output as a duplicate-authority defect; and
the Final Acceptance §6.2 verified "one registry path" as an acceptance criterion.
The amendment therefore *surfaces* an authority the architecture already exercises —
it does not create one. A separate section would have implied new architecture;
a table row states existing architecture.

**Label decision: "Registry", not "Registry and Capability Discovery".** The directive
offered both labels. `Registry` was chosen. The `RuntimeRegistryHub` is **one
authority surface**: an immutable, unified facade over category registries
(`chorais/execution/hub.py:190-245`, categories providers…scenas plus an
`extra_registries` extension point). Capability discovery is answered *by that same
registry architecture* — hub categories for runtime capability surfaces, and the
ADR-0068 provider/capability catalogue as documentation-layer metadata over the same
reference discipline. Splitting the label would imply two owners where the evidence
shows one; it would also read as if "capability discovery" were a second mechanism
bolted onto registry, which is precisely the shadow-registry shape P10 prohibits.

**Why Host, not Boundary or Engine.** The boundary owns translation between
representations; it must not answer "what exists" — it transports references, it does
not adjudicate them (D-2: the boundary carries the actor reference verbatim and never
expands its definition). Engines must not own the registry because engine-owned
lookup/discovery/precedence/admissibility is the defect ADR-0001 was written to
eliminate: two incompatible provider registry surfaces forced every consumer to
re-encode compatibility branches. M.4 enforced the inverse pattern end to end (R5;
S7 retirement; Final Acceptance §6.2).

## 5. Before / After Ownership Model

| | Before amendment | After amendment |
|---|---|---|
| **Layer model** | Host / Boundary / Engine (three layers) | **Unchanged** — three layers |
| **Host authorities enumerated** | Identity · Governance · Orchestration · Persistence · Replay storage · Audit · Transport initiation · Policy | + **Registry** (reference ownership, entity lookup and discovery, precedence, version compatibility, admissibility, routing, distributed registry participation) |
| **Engine-side registry-like activity** | Ambiguous by implication (§4 mentioned engine "resolution" without distinguishing it from registry ownership) | Explicitly scoped: **resolution** is engine capability; **registry ownership** is forbidden to engines (§4 table row; P10) |
| **Boundary relationship to references** | Carries references (D-2) | Unchanged, now stated against the Registry/Resolution split: the boundary transports references, never adjudicates them |
| **Mandatory properties** | 9 | 10 (+ Single registry owner) |
| **Anti-patterns** | P1–P9 | P1–P10 (+ duplicate/shadow registries) |
| **Guarantee 2 (authority singularity)** | Eight enumerated authorities | Nine enumerated authorities (registry added) |

The ownership model is *more accurate*, not broader: every post-amendment statement is
traceable to pre-existing ratified rulings and verified code.

## 6. Registry versus Resolution — Consistency Evaluation

The directive proposed: *Registry answers what exists / where is it / is it
admissible / how is it referenced; Resolution turns an admissible reference into
executable capability.* **Evaluated: consistent with the M.4 evidence — integrated
as written (§4 paragraph).**

The verified code exhibits exactly this split:

- `cognition/registry/resolve.py::resolve_reference` (`:289-295`) — the engine-side
  *resolution* capability. It consults the host-supplied hub first
  (`_resolve_from_runtime_hub`, `:159-175`) via `get_registry(...)` and materialises
  the entity into an engine-native model.
- The hub (`chorais/execution/hub.py:190-245`) — the host-side *registry* that answers
  what exists and where; the engine never answers existence or admissibility on its
  own authority.
- Loud failure at the split (`InvalidReferenceError` / `ArtifactNotFoundError`,
  `resolve.py:36-41`) — the engine refuses to fabricate an answer when the host
  registry does not supply one.

D-2 alignment: the delegation contract carries the actor reference verbatim; the
boundary never expands or redefines it. Under the amended §4, that reference is
adjudicated host-side (registry) and *executed* engine-side (resolution) — the same
line M.4 already ran. No code change accompanies this codification; the resolver was
already behaving this way when activated at S3/S7.

## 7. Capability Registry — Special Case, Not a Fourth Layer

**Assessed: the capability registry is a special case of Host-owned registry
ownership, not a new architectural layer.** Three independent evidence lines converge:

1. **Runtime proof.** The hub already routes capability surfaces as category
   registries — providers, memory, safety, ingress, governors, personas, clusters,
   pipes, pipe_chains, workspace, scenas — under one immutable facade, with
   `extra_registries` as the sanctioned extension point (`hub.py:190-245`, `:236`).
   A "capability registry" is a category in this model, not a parallel structure.
2. **Documentation layer.** ADR-0068 establishes capability metadata as
   *"documentation-only and not a runtime registry"* — capability discovery rides the
   same host-owned reference discipline rather than forming a separate runtime layer.
3. **Ruling lineage.** R5 makes the hub the sole bridge resolution source; S7 retired
   fabricated registry output; ADR-0001's founding purpose was eliminating duplicated
   registry surfaces. A fourth layer would re-create the exact defect this lineage
   removed.

## 8. Engine Onboarding Model — Omission Analysis

**A genuine omission existed and was repaired; the workflow was not rewritten.** The
original §8 workflow moved from "engine capability identified" directly to "contract
boundary defined", then through transport/identity/validation/policy to "runtime
admitted" — with registry registration and registry admission implicit at best. Under
the amended architecture, an engine whose references are never registered with the
host registry could not be discovered, precedence-checked, or admitted, and a family
resolver activated outside the host's routing would itself constitute a P10/P8
violation.

Amendments (steps only; order and step count preserved):

- **Step 1** — capability is *identified and registered*: registration with the host
  registry now precedes contract definition, so discovery, precedence and
  admissibility are answered host-side from the outset.
- **Step 7** — *Registry admission and resolution admitted*: the host registry answers
  discovery and admissibility for the family's references; the family's authoritative
  resolver is activated through the host's routing (the runtime hub) with no parallel
  registry path. Runtime admission follows.

The M.4 stage sequence remains the proven instance of the workflow (evidence report
§2, onboarding row): cognition's capability was registered in the host's authority
model (ADR-0092), and its resolver (`resolve.py`) was activated *through* the hub
(R5) — i.e. steps 1 and 7 were performed in practice even though the original text
did not say so.

## 9. ECOS Alignment — Validation Test

**Question: can future capability discovery be expressed entirely within Host-owned
registry architecture without adding a fourth EBA-P layer? Answer: YES** — stated
explicitly in §11 ("Capability discovery scales within the Host-owned registry
architecture").

The scaling argument: ecosystem-scale catalogues are registries over references;
the hub's category model plus its `extra_registries` extension point admits new
categories without new authority; precedence, provenance, compatibility, security and
federation models already exist in the registry ADR series (0002…0052); ADR-0068
provides the documentation-layer catalogue pattern. ECOS is used **strictly as a
validation test** of the architecture — ECOS itself remains unauthorised and
undesigned, and nothing in this amendment creates an ECOS section, workstream, or
commitment.

## 10. Anti-Pattern Assessment — P10

**Amended: P10 added.** The directive asked whether explicit guidance was warranted
for duplicate registries, shadow capability registries, engine-local capability
ownership, and engine-owned admission authority. Evidence supports all four as one
anti-pattern family — they are each "a second answer to what exists and what is
admissible":

| Guided pattern | Evidence |
|---|---|
| Duplicate registries | ADR-0001: two incompatible provider registry surfaces; every consumer re-encoded compatibility branches |
| Parallel lookup paths | R5: *"no parallel registry-resolution path shall be introduced"*; P8 (fabricated registry paths) already covers the resolution-side defect; P10 covers the ownership-side defect |
| Engine-local capability ownership | S7: engine-owned CLI surfaces fabricated registry output the host already owned |
| Engine-owned admission authority | R4/DR-S3: admission is policy-gated host-side; a registry that also admits would be a second policy owner |

P10 is phrased to complement, not duplicate, P8: P8 prohibits fabricated *paths*
(parallel resolution); P10 prohibits duplicate or shadow *registries* (parallel
ownership, including engine-local capability ownership and engine-owned admission).

## 11. Evidence References

- **Ruling lineage:** R5 (hub pass-through; no parallel registry-resolution path); R4
  + DR-S3 (sole policy owner; host-side admission); R2/R3 (provider authority);
  M.4.2 ownership review (friction extends the authoritative owner).
- **Architecture precedent:** ADR-0001 (runtime registry hub; founding
  duplicate-registry elimination); registry ADR series 0002…0052 (precedence,
  provenance, compatibility, security, federation); ADR-0068 (capability catalogue —
  documentation-only, not a runtime registry).
- **Code anchors (re-verified 2026-10-01):** `chorais/execution/hub.py:190-245`
  (immutable facade, category registries, `extra_registries` at `:236`);
  `cognition/registry/resolve.py:36-41` (loud errors), `:159-175`
  (`_resolve_from_runtime_hub`), `:230-273` (stdlib fallback), `:289-295`
  (`resolve_reference`); `chorais/runtime/persona_executor.py:723-733` (bridge
  receives the hub from the host).
- **M.4 record:** S3 (registry-resolution activation), S7 (fabricated registry output
  retired), Final Acceptance §6.2 (one registry path verified).

## 12. Verification Performed

- All 14 ADR amendments read back in place at their target sections (§1 diagram, §2
  table + bullet, §4 paragraph + table row, §5 M6, §6 property, §7 P10, §8 steps 1/7,
  §11 paragraph, guarantees item 2, references).
- Layer-model invariance check: §1 still defines exactly three layers; the word
  "Registry" appears only as a host authority / forbidden-engine ownership / property /
  anti-pattern / onboarding step — never as a layer.
- Evidence anchors re-verified against the current tree (hub, resolver, seam call
  site) before being cited.
- Constraint sweep: no addendum/appendix/ECOS-section/future-work-section/registry-ADR
  placeholder exists in the amended ADR.
- Supporting evidence report updated in place (header, inventory, derivation map,
  assumptions); no new evidence classes created.

---

## Conclusion

The amendment makes ADR-0093 more accurate without making it broader: registry
ownership is now an explicit Host authority, the Registry/Resolution distinction is
codified with code evidence, the capability registry is placed as a special case of
the Host-owned registry rather than a fourth layer, the onboarding workflow gained the
two steps it was silently missing, and P10 makes the duplicate-registry family an
enforceable prohibition. **ADR-0093 (as amended) is RATIFIED (tech-lead ruling, 2026-10-01).**

**Ratification record (2026-10-01).** Tech-lead ruling: ADR-0093 Registry Amendment
ACCEPTED — Registry = Host-owned authority; capability registry, capability discovery,
capability admission, entity lookup and entity precedence are registry concerns; no
fourth architecture layer created; EBA-P host/boundary/engine model preserved. The
ruling disposes of the amendment. **Full ratification (2026-10-01):** the tech lead
confirmed that the amendment acceptance constitutes full ADR-0093 ratification; the
ADR status is now Ratified.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — HITL-3 / Batch M
**Scope:** ADR-0093 surgical amendment review — registry ownership (documentation only)