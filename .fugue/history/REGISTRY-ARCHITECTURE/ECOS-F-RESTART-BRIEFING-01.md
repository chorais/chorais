# ECOS-F Restart Briefing — REGISTRY-ARCHITECTURE Programme Record

**Record ID:** ECOS-F-RESTART-BRIEFING-01
**Filed:** 2026-11-26
**Filed by:** Executor (ZED) — recording act under the REGISTRY-ARCHITECTURE programme record
**Programme:** REGISTRY-ARCHITECTURE (FORMALLY CLOSED by AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01)
**Purpose:** Onboarding briefing for a separate engineering/governance chat resuming
ECOS-lineage work. ECOS-F is CLOSED (ECOS-F:7, CP-4/M-5 achieved and validated) and
the ECOS programme is DORMANT (PROGRAMME-DORMANCY-ECOS-01, 2026-11-22); this briefing
therefore acts as the restart briefing for programme restart — an authority-gated
reactivation or successor opening, not a continuation of an in-flight programme.
**Classification:** Executor recording act. Creates no governance, resolves no
questions, opens no work, supersedes nothing. The briefing body is an executor
synthesis of filed programme records, not an authority determination; every factual
position below is sourced from the records named in it. Authority-verbatim sources
consume by reference:

- `programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md`
- `programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01.md`
- `programme-history/AUTHORITY-REAL-LAT-FINAL-REVIEW-01.md`
- `programme-history/AUTHORITY-REAL-CHO-FINAL-REVIEW-01.md`
- `docs/adr/ADR-0151..ADR-0159` (adopted corpus)
- `REGISTRY-ARCHITECTURE-CORPUS-SUMMARY.md`
- `.fugue/state/ecos/programme-dormancy.md` (ECOS dormancy; ECOS-F:7 closure posture)
- ECOS-F authority brief (interpretive guidance, superseded in part):
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ECOS-F-authority-brief-remaining-programme-interpretation.md`

---

# 1. Executive Status

**REGISTRY-ARCHITECTURE is FORMALLY CLOSED** (closure determination
`AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01`, effectual upon issue, 2026-11-26).

- **Track A (Lattice)** — COMPLETE, CLOSED, FINAL REVIEWED, PRESERVED.
- **Track B (Chorais)** — COMPLETE, CLOSED, FINAL REVIEWED, PRESERVED.
- **Authoritative preserved commits:**
  - Chorais: `c588f9b7f21243fb3e15dc7464d3b52accf715db` (main, `/Users/calum.shaw-mackay/dev/chorais`)
  - Lattice: `68f3ae61f70977a72ae80aa5e1a515fb2a293db3` (main, `/Users/calum.shaw-mackay/dev/lattice`)

These commits are not checkpoints — they are the **accepted realised architecture**.
The Authority reviewed every deliverable through commission → submission review →
operational validation → closure, then directed formal source-control preservation as
the closure act. The committed state is the authoritative realised output of the
programme; no subsequent work has modified the accepted surfaces. Before these
commits, both trees were deliberately uncommitted for the entire programme as a
governance discipline; the commits exist solely to freeze what was accepted.

**Repos in play:**

- **Lattice** — Go estate: register generation, behavioural corpus, contract layer,
  authority trust, provenance, registry seam, admission store.
- **Chorais** — Python estate: registry identity, admission pipeline,
  addressability/designation surfaces, loader/runtime, web frontend.

**Accepted validation baselines** (do not re-derive; re-run only if you change the
estate): Lattice `go test ./...` exit 0 (26 packages), registergen/behaviourgen
`-verify` PASS. Chorais unit, golden, pipeline, registry-inspection and XM8 suites
all PASS with all behavioural deltas traced to authorised changes.

**Corpus:** adopted doctrine ADR-0151..ADR-0159 in `docs/adr/` (Chorais). The
conformance-critical five are ADR-0151 (Identity), ADR-0152 (Addressability),
ADR-0154 (Admission Governance), ADR-0156 (Discovery), ADR-0157 (Trust &
Provenance). Conformance models: D-CON-1 (Registry Conformance Model), D-CON-2
(Lattice Pathway), D-CON-3 (Chorais Pathway).

**One landscape fact that changes how you read everything else:** the ECOS programme
(which contains ECOS-F) is **DORMANT** since 2026-11-22
(`PROGRAMME-DORMANCY-ECOS-01`). ECOS-F itself was **CLOSED at ECOS-F:7** (Knowledge
Execution & Determinations) with **CP-4 certification and milestone M-5 achieved and
independently validated**. The formerly-projected ECOS-F:8..F:13 sequence was never
opened and its stale projections were superseded as derivative artefacts. The dormant
successor topology is **ECOS-G (data & flow provider expansion), ECOS-H (identity &
trust provider expansion), ECOS-I (second-pass plugin formalisation)** — none opened.
ALPHA-DEMO (the Alpha demonstration programme built from that baseline) was also
closed 2026-11-23 with SUCCESS and no successor required. So "resuming ECOS-F" means
**restarting from a closed, certified baseline under authority control** — not
picking up an in-flight programme.

---

# 2. What Was Delivered

## Lattice (Track A — PL-1..PL-5)

| Capability | What now exists | Ambiguity removed |
|---|---|---|
| **Canonical identity** | Identity implemented through canonical, version-specific identity surfaces in the register/contract layer | No more informal or implied identity; identity is a first-class, generated, contract-backed construct |
| **Fail-closed versioning** | Version-specific identity; missing or ambiguous versions are refused, never defaulted | Removed the class of bugs where a missing version silently resolves to something plausible |
| **Addressability layers** | locator / designation / reference tiers structurally separated from identity, governed by declared resolution rules | Addressability concerns can no longer masquerade as identity or mutate it |
| **Named admission pipeline** | Explicit stages: **Construct → Ingest → Validate → Arbitrate → Coerce**, single-sourced (previously duplicated admission projections were consolidated). Realised as the implementation expression of ADR-0154. Note: the legacy fused path performs validation before envelope construction and **that order is preserved deliberately** — behaviour preservation outranks aesthetic alignment where ADR-0154 doesn't require the change (accepted finding F-1) | Admission behaviour was implicit and duplicated; now it is named, inspectable, and exists in exactly one implementation |
| **Trust Layer A** | Authority Trust as a distinct admission concern (`internal/authoritytrust/`), separate from use-evaluation | Trust-as-admission and trust-as-use were conceptually entangled; now they are separate runtime surfaces |
| **Layer B use-posture evaluation** | Use-posture evaluation remains a distinct surface; Layer A neither consumes nor produces Layer B outcomes | Eliminated the risk of admission trust leaking into or being satisfied by use-time posture |
| **Provenance chain PR-1..PR-6** | Authority Origin, Authority Domain, Lineage, Evidence, Delegation, Integrity Context — implemented through the register, generated contracts and the mechanical resolver (`internal/provenance/`); persists and retrieves correctly | Provenance was undefined; now it is a validated chain that travels with records without becoming trust |
| **Registry Seam** | Dedicated runtime resolution surface (`internal/registryseam/`) owning registry-mode resolution, arbitration, typed failure surfaces, fail-closed behaviour — no longer a registry-surface stub | Runtime resolution was ad hoc; failures were ad hoc refusal strings; now failures are typed and resolution is governed |
| **Registry-mode resolution** | Activated with authorised behavioural deltas (exact designation resolution, typed miss/no-authority failures), each documented, validated and accepted | Previously-ambiguous and previously-silent fallback resolutions became explicit governed verdicts |

## Chorais (Track B — PC-0..PC-4)

| Capability | What now exists | Ambiguity removed |
|---|---|---|
| **Identity fail-closed** | Silent version defaults removed; absent versions fail closed (`RegistryIdentityNamespaceError` at former fallback coercion sites); identity triple canonical; `canonical_hash` aligned with `compute_identity_hash` | The loader/estate could invent plausible identities; it no longer can |
| **Silent fabrication removed** | Identity fabrication through discovery, overlay loading and live loader operations removed; retained behaviours explicitly classified as Execution Context / Implementation Metadata / Declared Built-In Behaviour (A2 workspace namespace, A3-B built-in packs) | No code path silently mints canonical registry identity anymore; everything retained is classified and governed |
| **Admission terminology reconciliation** | Discovery-ingestion surfaces renamed to admission terminology (APIs, diagnostics, events, docs, decision logs, goldens) with zero runtime behaviour change | Surfaces no longer claim to be "discovery" while doing admission; the naming lies are gone |
| **Addressability layer** | ADR-0152 tiers implemented as executable runtime surfaces (`chorais/addressability.py`); conformance with ADR-0152 demonstrated | Addressability was implicit runtime vocabulary; now a declared model |
| **Designation model** | Governed designation classification and declaration structures (`chorais/designation.py`); multiple designations fail closed; composed references decompose; case-fold divergence is recorded behaviour | Designations were an implicit vocabulary; designation-gating was a legacy allowlist — reconciled by declaration, not behaviour change |
| **Discovery separation** | No registry discovery runtime, no candidate knowledge construction, no visibility substrate, no discovery expressions — intentionally unrealised and separated from identity/admission/addressability | Prevents accidental coupling of registry admission machinery to future discovery capability |
| **Trust-preserving allowlist reconciliation** | Legacy trusted-authority allowlist reconciled through declaration; trust, admission and identity semantics untouched throughout (verified per commission) | The allowlist no longer lives outside the declared model, but its behaviour is identical |

---

# 3. Decisions Considered Settled

## DO NOT REOPEN WITHOUT NEW AUTHORITY

Every item below is settled doctrine backed by an adopted ADR, an accepted
determination, or both. "Settled" means: an executor chat must not change,
reinterpret, or design around it. Only a recorded Authority act can amend these.

| # | Decision | Rationale | Implementation surface |
|---|---|---|---|
| 1 | **Canonical identity triple** (`namespace/name@version`) | Identity must be unambiguous and mechanically verifiable (ADR-0151); ambiguities caused alias-ghost behaviour and hash divergence | Chorais identity surfaces + hash alignment; Lattice register contract layer; identity invariance validated operationally |
| 2 | **Fail-closed version handling** | A missing version is information, not an opportunity to guess; silent defaulting created non-reproducible resolution | Fail-closed returns/errors at all version-coercion sites; validation suites assert the refusal |
| 3 | **Silent defaults removed** (identity fabrication) | ADR-0151: identity must not be fabricated through silent defaulting, implicit version invention, or ungoverned aliasing | Discovery, overlay-load and live-loader fabrication paths removed; retained behaviours explicitly codified as Execution Context / Implementation Metadata / Declared Built-In Behaviour |
| 4 | **Semver aliasing removed** | One identity represents one version; aliases made cache, hash and equivalence reasoning unsound | Alias-ghost behaviour deleted; identity uniqueness enforced |
| 5 | **Discovery and admission are distinct concerns** | ADR-0154 vs ADR-0156; conflating them let ingestion present itself as discovery | Chorais surfaces renamed to admission terminology (PC-3); discovery capability deliberately not built |
| 6 | **Designation grants nothing** (ADR-0152) | A designation references a thing; it does not become the thing and confers no authority, trust, admission outcome or capability | `chorais/designation.py`; designation classification fail-closed; multiple designations fail closed |
| 7 | **Trust remains local** | Remote trust evaluation shall never satisfy local trust evaluation; provenance may travel, trust does not | `internal/authoritytrust/`; no implementation path lets remote verdicts satisfy local evaluation (validated) |
| 8 | **Declared Trust Context ≠ Trust Decision** | Preventing trust inference from declared context is what keeps Layer A an admission concern rather than an authorisation system | Structurally separated in the Lattice estate (finding F-LAT-PL4-4) |
| 9 | **Provenance may travel; trust does not** | Provenance is evidence about origin; trust is a local verdict. Conflating them creates trust propagation by side effect | PR-1..PR-6 in `internal/provenance/` — travel with records, never become trust |
| 10 | **Registry Seam owns runtime resolution** | Resolution, arbitration and failure classification must be governed, not scattered | `internal/registryseam/`; typed failures; fail-closed resolution; all behavioural deltas authorised |
| 11 | **Discovery runtime intentionally unrealised** | Registry discovery layer (candidate knowledge, visibility substrate, discovery expressions) has no accepted design; building it uncommissioned would create ungoverned semantics | No discovery runtime exists in either estate; the separation is itself validated |
| 12 | **Federation runtime intentionally unrealised** | Federation/cross-domain exchange was excluded from every commission; trust propagation risk | No federation runtime, no family constructs, no cross-domain resolution |
| 13 | **No implicit equivalence** | Implicit equivalence between surfaces (designation↔identity, provenance↔trust) is exactly the failure mode the programme existed to remove | Fail-closed handling everywhere equivalence would have been inferred |
| 14 | **No silent widening** | Silent designation expansion or runtime widening of declared sets is non-conformant unless explicitly authorised | Designation vocabulary is the six Authority Class seed values, subject to C1..C5 constraints; extension requires Authority acts (A-D-6) |
| 15 | **No fallback classification** | Fallback classification hides decisions from governance | Former fallback sites fail closed; invalid declarations **degrade and do not coerce** |

Additional settled behaviours worth knowing: workspace namespace default =
**Execution Context**, not identity creation (A2); estate built-in packs may carry
declared version behaviour (A3-B); behaviour preservation outranks architectural
aesthetics wherever ADR-0154 doesn't require otherwise; the named pipeline preserves
legacy execution order deliberately.

---

# 4. Open Governance Streams

These survived closure because the Authority explicitly classified each as *future*
work, scoped outside the completed pathway boundary. None blocked closure — that
determination is explicit in the closure chain. **None is active work. Each requires
a separate authority commission before anyone touches it.**

| Stream | Content | Why it survived | Status |
|---|---|---|---|
| **F3** | Entry-point version carrier gap — removing fabricated versions exposed that some external distribution paths have **no version carrier at all** | The Authority determined absence of a carrier ≠ identity failure; the implemented fail-closed behaviour is correct; the carrier design is a separate architecture/realisation question | RECORDED — future architecture or realisation concern |
| **A1** | Scena run-ID versionless keys — run identifiers aren't registry identities, but consumption semantics are unresolved | Classified as Operational Identity Consumption, not Canonical Registry Identity — outside PC-2 scope | ROUTED FORWARD — future resolution/consultation work |
| **A4** | Versionless Scena invocation targets | Classified as Resolution Semantics, not Identity Semantics | ROUTED FORWARD — future resolution/consultation work |
| **Q1** | Loader/discovery security-gate doctrine naming | Implementation observation only; would need a doctrine act to rename | RECORDED — optional future doctrine act |
| **RQ-D-3** | XM8 pinning of new modules | Operational hardening option, not a conformance gap | RECORDED — optional follow-up |

Related dormant successor material (also not active): the retired **ECOS concern
rows ED-29/ED-30** residue routes to **Families ADR scope (ADR-FAM-01 Family
Governance, ADR-FAM-02 Family Federation)** — Wave 3, not commissioned; and the
dormant **ECOS-G/H/I** successor topology.

---

# 5. Guidance For ECOS-F

## What ECOS-F Should Assume

**Architecture realisation is complete.** The registry architecture questions
ECOS-lineage work previously had to leave open — identity semantics, versioning,
addressability, admission, trust, provenance, resolution — are now answered,
implemented and certified in the preserved commits.

- **Use the committed architecture.** Both repos are the system of record. Check out
  the preserved commits and build against them.
- **Do not redesign it.** If a design you're drafting implies a different identity
  model, trust model, resolution path, or admission shape, the design is wrong, not
  the architecture. The settled-positions table in §3 is the test.
- **Integration work is expected.** The natural shape of remaining ECOS-lineage work
  is *consuming* these surfaces — connecting capabilities, providers, runtimes and
  platform concerns to the certified identity/admission/trust/provenance/seam
  machinery — not re-deriving them.
- **New behaviour should consume existing implementations:** identity via the
  canonical triple and fail-closed handling; admission via the named pipeline
  (Construct → Ingest → Validate → Arbitrate → Coerce); trust via Layer A / Layer B
  as they exist; evidence via provenance PR-1..PR-6; runtime resolution via the
  Registry Seam. Do not fork parallel mechanisms.
- **Any new architecture proposal must justify why existing surfaces are
  insufficient**, in that order: name the existing surface, name its documented
  limitation, and route the proposal to the Authority. A proposal that can't
  complete step one is a redesign in disguise.
- **Process posture:** this is an authority-gated governance system. ECOS is
  dormant; ECOS-F is closed; opening successor work requires an authority act that
  names the scope. Executor chats implement commissioned work and record
  transitions; they never self-authorise doctrine, programmes or tranches.

---

# 6. Immediate Restart Questions

Checklist for the next chat — resolve these **before writing code**:

**Governance basis**

- [ ] Which authority act opens the restart? (ECOS-G/H/I successor opening, ECOS
  reactivation, or a new scoped commission — all require a recorded Authority act;
  there is no "resume where we left off" state)
- [ ] Is the dormant ECOS posture (`PROGRAMME-DORMANCY-ECOS-01`) reaffirmed or
  lifted by that act?
- [ ] Which standing pauses and freezes carry into the new work? (thirteen ECOS-F
  standing pauses, ADR-RX-01, XM8 freeze discipline, O-R10 binding, DP-7 claim
  boundary, B1–B9, PWA-6)

**Objectives**

- [ ] What ECOS-F objectives remain incomplete? (Per the record: ECOS-F closed at
  F:7 with CP-4/M-5 validated; the F:8–F:13 areas from the 2026-11-20 interpretive
  brief — understanding services, runtime & lifecycle, platform surfaces, repository
  operations, deferred capability, integration & certification — were **never
  opened**; determine with the Authority which are absorbed, parked as ECOS-G/H/I,
  or cancelled)
- [ ] Which of those are **integration tasks** (consume existing Lattice/Chorais
  surfaces) vs **new capability** (requires commissioning)?
- [ ] Which depend on **Lattice runtime behaviour** (register generation, contract
  layer, seam resolution, trust/provenance internals)?
- [ ] Which depend on **Chorais runtime behaviour** (identity fail-closed, admission
  pipeline, addressability/designation, loader)?
- [ ] Which remain **blocked** — by standing pauses, by the frozen corpus, by
  unopened successor tranches, or by missing authority grants?
- [ ] Which belong to **successor governance streams** rather than ECOS-F proper:
  F3 (version carriers), A1/A4 (resolution/consultation semantics), Q1 (doctrine
  naming), RQ-D-3 (XM8 pinning), Families ADR scope (ADR-FAM-01/02 residue)?

**Baseline verification**

- [ ] Confirm working state matches the preserved commits (Chorais `c588f9b7…`,
  Lattice `68f3ae61…`) before any change.
- [ ] Re-run the accepted validation gates on the untouched estate first, so any
  later delta is attributable to your work and nothing else.

---

# 7. Red Flags

Any of the following is a **governance review trigger, not an implementation
decision**. Stop and route to the Authority.

- Reintroducing **silent defaults** — any code path that invents a version,
  namespace or identity when one is absent
- Reintroducing **semver aliases** or any identity equivalence mapping
- **Creating identity aliases** by any mechanism (cache keys, run-IDs treated as
  identities, invocation targets resolving to "closest match")
- Treating **designations as authority grants** — letting a label influence trust,
  admission or capability
- **Cross-domain trust propagation** — remote trust verdicts satisfying local
  evaluation; provenance records being consumed as trust
- **Discovery capability expansion** — building candidate knowledge construction,
  visibility substrates or discovery expressions without commission
- **Federation runtime introduction** — cross-domain resolution, family constructs,
  registry seams across estates
- **Runtime widening of declared designation sets** — adding vocabulary values,
  accepting unknown classes, or softening multiple-designation failures
- **Registry-authority expansion** — surfaces granting themselves admission,
  resolution or trust powers the doctrine doesn't assign them
- Bypassing the **named admission pipeline** (parallel ingestion paths, re-fused
  admission logic)
- Softening **typed seam failures** back to ad hoc refusal strings or fallback
  resolution
- "Fail-open for convenience" reasoning anywhere in identity, admission, trust or
  resolution
- Editing historical governance records (additive discipline only), or committing
  excluded ephemera into the preserved estate
- Treating a dormant/closed programme's stale projections (e.g. ECOS-F:8..F:13
  roadmaps) as live work items

---

# 8. Recommended Starting Point

**Resume from the preserved architecture, not the pre-programme state.** Concretely:

1. **Orient on records, not memory.** Read, in order: the five conformance ADRs
   (`docs/adr/ADR-0151`, `-0152`, `-0154`, `-0156`, `-0157`), D-CON-1/2/3,
   `REGISTRY-ARCHITECTURE-CORPUS-SUMMARY.md`, the closure determination, and the
   ECOS dormancy marker. Everything in §2–§4 of this brief is sourced from those
   records.
2. **Establish the baseline.** Check out Chorais `c588f9b7…` and Lattice
   `68f3ae61…`; run the accepted validation gates; confirm clean.
3. **Treat the certified stack as fixed:** ECOS-F:7 baseline (CP-4, M-5) +
   REGISTRY-ARCHITECTURE realisation = the foundation. All remaining work is
   integration, platformisation, or successor capability — layered on top, never
   forked alongside.
4. **Do not open work without an authority act.** The single highest-value first
   move in the restart chat is drafting the restart question checklist (§6) and
   taking it to the Authority for a scoping determination that names the programme,
   tranche and boundaries.
5. **Keep the doctrine boundary sharp.** The corpus is frozen. Integration consumes
   doctrine; it doesn't amend it. When a real limitation in an existing surface is
   found, record it as a routed concern (like F3 was) rather than patching around it.

**The short version: the hard architectural questions are answered and certified —
restart work is about operationalising what exists, under authority scope, on top
of the preserved commits.**

---

END OF BRIEFING REPORT
