# WSG-SYN-GAP1 — The Evidence-Dereference Gap

**Stewardship Service:** Synthesis
**Realisation:** AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03
**Status:** EXECUTOR GAP STATEMENT — ACCEPTED AS EVIDENCE OF RECORD (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01 §5, §9, §13)
**Classification:** Pre-Commission Gap Analysis · Executor-originated · Determined: CF-SYN-1 created — CRITICAL, Architecture, Design-Level (Disposition §9); routed to AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Disposition §10, §16)
**Evidence basis:** All digests in this document are verbatim from executed runs against live estates in this session (estates under `/tmp/syn-estate*`, `/tmp/authority-q/*`; lattice binary `/tmp/syn-lattice`).

---

## 1. Formal Statement of the Gap

The understanding formation chain (RS-3..RS-15) constructs its provider request exclusively from:

1. **Declared inputs** — the reasoning question, corpus *identifiers*, confidence basis, perspective/lens identifiers;
2. **Code-pinned postures** — the operational strategy declaration and its output-contract vocabularies;
3. **Digest pins and effects** — lineage digests, selection dispositions, lens conditioning projections.

**No channel dereferences estate knowledge content into the request.** Assertion statements, relationship participation, record lineage fields and record metadata behind declared corpus references are never resolved, projected or expanded — at any stage (CLI ingestion, working-set formation, provider execution, candidate construction).

The formal consequence:

> The Synthesis Service forms understanding over the **identity structure** of declared knowledge, not over knowledge itself. The prompt-of-record for any live provider contains **no knowledge content**. A provider that reasons is un-commissionable under the current request structure; the deterministic echo provider (`generation-echo v1`) is not a placeholder awaiting an LLM — it is the only provider the current request admits, because the request contains nothing to reason over.

**Gap name of record:** the **Evidence-Dereference Gap** (working designation; Authority may renumber).

**The single missing channel:** applying to assertions and relationships the dereference-and-project treatment the lens chain already receives. The gap is neither architectural nor conceptual — the runtime already possesses both required patterns:

- *Dereference-and-project* — proven by the lens conditioning carriage (estate record content → bounded, fail-closed, digest-pinned projection);
- *Expand-into-prompt* — proven by the strategy vocabularies (code-pinned posture → full output contract).

---

## 2. Grounding — the Walkthrough Evidence

### 2.1 Walkthrough W1 — U1/U2: identical understanding over materially different knowledge (Fixture B)

Two live estates, identical identifiers everywhere, differing in exactly one field — the Statement of `asrt-bob-001`:

```text
diff /tmp/syn-estate/records/FA-ASSERTION/asrt-bob-001.yaml /tmp/syn-estate-red/...
5c5
<   Statement: Bob's favourite colour is Blue.
---
>   Statement: Bob's favourite colour is Red.
```

Runs 01 (Blue) and 10 (Red) — identical question, identical declared inputs:

```text
result digest (both):        a8611f906f04d07b3ec975039e5e71a7be4fcd06652ee84838b5377e220ff0d6
understanding event (both):  fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea
engram candidate (both):     f62b16047f15245f8e64c44e674de4a5d1f968fde4b344696ca362705883381c
working set digest (both):   cae2541724ab792afb8bdbdb81d1fd1b09d5df4bb9e41dae983ce8b94da1c743
```

**The finding:** U1 ≡ U2 byte-identically. The one field that should change the answer to "What is known about Bob and Alice?" — the SVO content of the assertion — is the one field never consumed. The understanding of record is insensitive to whether Bob's favourite colour is Blue, Red, or undefined. (Pinned by package test `TestFixtureBSourceContentMutation`, `internal/synthesis/synthesis_test.go` L418 — PASS.)

### 2.2 Walkthrough W2 — the U1 prompt-of-record contains zero knowledge content

Rendering the exact `ProviderRequest` of record (`generation.ProviderRequest{Goal, Strategy, WorkingSet, Conditioning}`) as the prompt a live LLM would receive:

| Prompt section | Content | Origin | Knowledge content |
|---|---|---|---|
| Reasoning goal / question | "What is known about Bob and Alice?" | Declared CLI input (`Aim: s.ReasoningGoal`, goal.go L135–139 — carried verbatim through the invocation, dereferenced from nothing) | No — declared, not resolved |
| Output contract | Finding/proposal/status/relationship vocabularies | Fixed in-code posture (`operationalStrategyDeclaration()`, synthesis.go L63–75) | No — governance contract, not knowledge |
| Working set | `FA-ASSERTION/asrt-bob-001`, `FA-ASSERTION/asrt-alice-001` + dispositions | Declared identifiers; "The stage performs no store access of any kind" (workingset.go L300–301) | **No — identifiers only** |
| Evidence content | *empty* | No dereference channel exists | — |
| Conditioning | PI-5 absent (disclosed), lens chain empty | Declared | No |

The prompt is a well-formed governance envelope with the knowledge missing. A live LLM receiving it could only echo the identifiers — exactly what `generation-echo v1` does. The echo posture is honest precisely because there is nothing else to be.

### 2.3 Walkthrough W3 — phantom references: no fail-closed on broken provenance

Declared corpus reference `asrt-does-not-exist-999` against a live estate containing no such record:

```text
exit: 0
result digest: 8c22de48d675d71d8b4cd533ead2cb1b0a2494a0891861f5714c4d86f108b834
understanding event: fa-understanding-event-syn-b76d10b9027e261585cadd915d818b04
trace: PI-4 evidence prioritisation: 1 admitted references in declared order
engram candidate: f28d5265451311b0229cc958067bffa44cfbb7bb9abdac774a8e1734bfe49bef
```

A fully valid formation — event, Engram Candidate, governance handoff — over evidence that does not exist. **ENG-N2 (Broken Provenance → Fail Closed) is undetectable at this surface**, because provenance is never dereferenced and therefore cannot be recognised as broken. The runtime's tampered-digest refusals (RAT-RS14-F1) protect candidate artefacts, but formation cannot know its evidence refers to nothing.

### 2.4 Walkthrough W4 — the lens chain: the working precedent for dereference-and-project

Two live estates, identical identifiers, differing only in the content of lens record `fa-lens-001` (`Vocabulary: [preservation, continuity]` vs `Vocabulary: []`):

```text
Estate A (declared vocabulary):
  result digest:              f2d4058a644e53f4d92032b5cd269127bec7cf6b50f5840966c0436993267066
  lens conditioning digest:   0264971f6ba4dac7910eed1d499cebcb32690ed867b183068eedf8bcd3a72a98
  understanding event:        fa-understanding-event-syn-c273c6b622d47f38eceb2e3f39d0be98
  engram candidate:           8e22c1ce1ad4e28f3fdfd1d4aa23e18d9540c918baca94c44a0c5160c18f6976

Estate B (Vocabulary: []):
  result digest:              610051de0720524e7466f4e3c751e4d2f4278fe98b738b686ab6a5ff224c13eb
  lens conditioning digest:   absent (disclosed)
  understanding event:        fa-understanding-event-syn-86efab72b37150fca477d67420058e80
  engram candidate:           036bda7a0f6bf347808488e193943eac763561341cb4b888c096ce3a1f3f990b
```

Estate record content **enters formation** through the lens conditioning projection (`lens/conditioning.go` L61–81: declared Purpose verbatim, Scope keys, Governance-Rules keys, vocabulary terms — bounded, fail-closed, order-pinned, digest-pinned). This is the pattern the gap leaves unapplied to assertions and relationships.

### 2.5 Walkthrough W5 — the perspective: dereferenced by effect, invisible as text

Two live estates, identical identifiers, differing only in `Configuration.note` of `fa-perspective-001`:

```text
Estate A: result a8611f90…ff0d6 · event fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea
Estate B: result b7da5aeada421455c10280ab5d70b9b1511f4ea6e804d8f53f1a68ff2564c8b2
          event fa-understanding-event-syn-de668ce676c022d9b36b769c60755bdb
          candidate 5afef77aa3b2ef1746e16cc91180752a1096f8b29475e22706c33caddaa3666b
```

Perspective content demonstrably enters formation (digest divergence) — but as **computed effect** (selection rules → dispositions) and digest pins, never as prompt text. An LLM would see the perspective's ID and what it *did* to the corpus, never what it *says*.

### 2.6 The dereference/expansion map of record

| Component | Expanded into prompt? | Content origin | Estate-dereferenced? |
|---|---|---|---|
| Reasoning Goal (Aim) | Yes — the instruction | Declared CLI question | No |
| Strategy + vocabularies | Yes — the output contract | Fixed in-code declaration | No |
| Working set | Identifiers + dispositions | Declared references | **Never** |
| Perspective | ID + effects only | Estate record | Yes — by effect, never as text |
| Lens chain | Yes when declared — conditioning projection | Estate record | Yes — bounded projection |
| Corpus (assertions, relationships) | Nothing | — | **Never** |

---

## 3. Prompt-Content Analysis — What Should Meaningfully Be Provided

The Authority asked: *analyse everything that should meaningfully be provided to the LLM to create the most relevant answer.* The analysis below is tiered. For the U1 question — "What is known about Bob and Alice?" over corpus `{asrt-bob-001, asrt-alice-001}` — the following is what a provider needs to produce the **most relevant answer**. Requirement identifiers PCG-1..n are executor-proposed for Authority consideration and renumbering at commission time.

### Tier A — Dereferenced corpus content (the declared evidence, as knowledge)

**PCG-1 · Statement text (essential).** The SVO content of every declared corpus assertion — `"Bob's favourite colour is Blue."` This is the knowledge itself. Without it there is nothing to understand; W1 proves its absence makes understanding content-blind. *This is the irreducible core of the gap.*

**PCG-2 · Epistemic posture per record (essential).** Canonical Confidence (0.86) and Fact Status (Evidenced) — how strongly each statement is held and under what posture. An answer that weighs "Bob's favourite colour is Blue (0.86, Evidenced)" differently from a low-confidence or unevidenced claim is more relevant than one that treats all identifiers equally.

**PCG-3 · Lineage fields (essential).** `Derived From` and `Supersedes` per record. A statement that supersedes another must be discounted or flagged; formation currently cannot distinguish current knowledge from superseded knowledge. Grounded: the fixture carries `Supersedes: []`, but the channel must exist for estates where it does not.

**PCG-4 · Declared contradictions (essential).** The `Contradictions` field of each corpus record. The PC-02 conditioned posture already discloses "no contradiction is silently reconciled" — but formation cannot see contradictions to avoid reconciling. Conflict-aware understanding is exactly the differential that PF-RI (Relationship Influence = DEMONSTRATED) proved changes outcomes.

**PCG-5 · Provenance and evidence chain (scoped).** `Provenance` (Declared) and `Evidence` references. Provided at one hop by default (the direct evidence references); deeper chain resolution is a depth-scoped commission option, not required for relevance at this corpus size.

**PCG-6 · Currency (essential).** Record revision and the Knowledge State of record (`register-baseline-18`). The LLM must be able to distinguish current from stale knowledge; a content-resolving provider that reads the estate must pin *which revision* it read.

**PCG-7 · Visibility classification (essential).** The `Visibility Classification` field (Standard in the fixture) — the disclosure posture rides with the record so conditioning and refusal semantics remain honest at the provider boundary.

### Tier B — Relationship context, scoped to the corpus

**PCG-8 · Relationships between corpus members (essential).** Relationships whose participants are both declared corpus members — Type (`Supports`), acceptance state (`Accepted`), direction. The U1 estate *contains* `fa-relationship-901: Supports(asrt-bob-001 → asrt-alice-001)`, state Accepted — and formation cannot see it. Grounding: the ratified Pathfinder determination **RELATIONSHIP INFLUENCE = DEMONSTRATED** — relationship awareness materially changes candidate sets and understanding (AUTHORITY-…-02-DISPOSITION-01 §5). Providing corpus-scoped relationship context is therefore evidence-backed, not speculative.

**PCG-9 · No corpus widening (boundary).** Relationships pointing outside the declared corpus are **not** provided. Pulling in non-referenced records is discovery — Pathfinder's stewardship, not Synthesis's. The content-resolving provider dereferences declared references and corpus-internal relationship context only; it never discovers.

### Tier C — Conditioning content (channels already existing)

**PCG-10 · PI-5 perspective explanation (channel exists).** The declared explanation of what the perspective holds, expanded when declared, disclosed as absent when not (current U1 posture). No new mechanism required — completion of an existing channel.

**PCG-11 · Lens vocabulary + conditioning projection (working precedent).** Carried as today (W4). No change required.

**PCG-12 · Perspective selection effects (exists).** Selection dispositions and rule explanations on working-set items, as today. No change required.

### Tier D — Instruction side (exists, unchanged)

**PCG-13 · Question/Aim, strategy vocabularies, output contract, lineage pins, attribution, fail-closed instructions.** Carried as today. The prompt's governance envelope is sound; the gap is exclusively in the evidence-content sections.

### What must NOT be provided (boundary discipline)

- **Non-declared estate content** — no widening beyond declared references + corpus-internal relationships (PCG-9). Discovery remains Pathfinder's.
- **Governance decision surfaces** — Reviewed-By/Approved-By are never carried or fabricated (TD-SYN-4); the LLM receives no authority, and its output must never be treated as governance.
- **Content beyond commissioned dereference depth** — one-hop provenance by default; deeper chains only if the commission scopes them.
- **Unversioned content** — every provided item must carry its revision/knowledge-state pin (PCG-6); unstamped content is refused, not defaulted.

---

## 4. Consequences for Existing Gates and Contracts

Providing the Tier A/B content changes four gate postures, all currently honest absences of record:

| Gate / contract | Current posture | Posture with the dereference channel |
|---|---|---|
| **AC-SYN-17..19, 32** (divergence, source-mutation attribution, source-change influence) | NOT DEMONSTRATED (SYN-RES-1 echo posture) | Demonstrable: U1 vs U2 divergence becomes attributable to pinned content digests — *which assertion changed, and how it affected understanding* |
| **ENG-N2** (Broken Provenance → Fail Closed) | Undetectable (W3 — phantom references form successfully) | Exercisable: unknown references refuse; mutated-vs-pinned content digests refuse or flag |
| **Quotation-only evidence anchors** | Quotes are selection dispositions, never record text | Quotes become verbatim quotations of provided record content, traceable to pinned digests |
| **Replay contract (QFG-2 / TD-SYN-7)** | Deterministic re-derivation against declared-input pins | Redesign: the request (now including content digests) is witnessed against pins; the LLM response is witnessed evidence, not a re-derived artifact. Replay identity remains a deterministic function of declared inputs **plus dereferenced content digests** |

The replay consequence is the substantive engineering cost: replay can no longer re-derive a live-LLM result byte-identically. The request and its content pins become the replay object; the response becomes attributable evidence. This is the same instrument pattern CF-PFR-2 established: the differential instrument (here, content-pinned request vs response) is realised, replayable and repeatable even where the outcome is provider-dependent.

---

## 5. Executor Recommendation — Commission Shape

The executor recommends the Authority commission the closure of the Evidence-Dereference Gap as a **separate definition act followed by implementation**, on the CF-PFR-2 instrument pattern:

1. **Definition act** (e.g. `AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04`): ratify the dereference-and-project contract for assertions and relationships — which Tier A/B fields enter the request, the fail-closed semantics (phantom, drifted, superseded), the no-widening boundary, and the revised replay contract (witnessed-request model). The echo surface remains the structural reference; the content-resolving provider does not fork the chain structure (WS-D-UR-01 C5 posture — the hold is already disclosed in the runtime: *"the Real-LLM hold does not fork the structure"*).

2. **Implementation act** (e.g. `…-IMPLEMENTATION-04`): realise the content-resolving provider, the extended `ProviderRequest` carriages, fail-closed dereference validation (closing W3), content-pinned replay, and the divergence walkthroughs (U1≠U2 with attributable source-mutation explanation) as acceptance evidence. This would discharge SYN-RES-1 option 2 and convert AC-SYN-17..19/32 from NOT DEMONSTRATED to demonstrated.

The executor records that option 1 of SYN-RES-1 (accept the echo posture as boundary of record) remains available — but this analysis shows its cost: the platform would hold, as its understanding-formation posture of record, a surface that cannot represent knowledge content, cannot fail closed on broken evidence, and cannot accept a live reasoning provider without a further act in any case.

---

## 6. Disclosed Absences

- The prompt rendering in W2 is an executor construction from the verified `ProviderRequest` structures and run outputs; no live-LLM call was made (none is authorised at this surface).
- Tier A/B analysis is grounded in the ratified contract fields of the fixture records (`FA-ASSERTION`, `FA-RELATIONSHIP`, `FA-LENS`, `FA-PERSPECTIVE` positive conformance fixtures) and in accepted programme determinations (RELATIONSHIP INFLUENCE = DEMONSTRATED; PC-02 conflict posture). Fields outside the fixture corpus (e.g. `Perspective Confidence Profiles` populated estates) were not exercised and are classified by contract reading, not execution.
- This document is executor-originated. It determines nothing; it exposes the gap for Authority determination.
