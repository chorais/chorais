Clarification:

For Item 10) Derived assertions are part of the engram model, I believe it should be possible to 'promote' a dervied assertion to a full assertion, but the idea is that the derived assertion comes from combining two or more of the knowledge artefacts together and is discovered during the understanding phase. A derived assertion without it's evidential trail should not be considered a canonical assertion (i.e. Assertion instance in it's own right) unless it is promoted into such



---
Question:
Lets dig into the visibility Identity and permissions areas now - does anything in the interview rounds and transcripts under lattice/design-concerns/candidates clarify anything in this space?

Answer:

The `lattice/design-concerns/candidates/` tree has several directly relevant candidates — including an `auth-01` directory that surfaced in the earlier trust research. Let me map what's there before reading.

`auth-01` is clearly the identity/auth candidate, and `AUTH-HOLD-01` suggests it was held under an authority condition. Let me read its core records.

`AUTH-01` is a governance-discovery interview about *ownership of semantic assets* — held open, all findings Draft. Now let me read the actual response and the topology interview (which covered identity/addressability) plus the candidate-level unresolved register.

AUTH-01 is now clear. Let me sweep the whole interview tree for visibility/identity/permission content to make sure nothing is missed.

Continuing the interview sweep — I'll read the topology session and the tension analysis, and run identity/addressability greps across the interview tree in parallel.

The greps already surface most of what I need. Let me read the two topology sections most relevant to identity/perspective-adjacent questions — TOP-06 (Topology↔Perspective/Lens endpoints) and TOP-02-C02 (provenance deferral).

I've now completed the sweep: topology session (TOP-02 provenance chain, TOP-06 endpoint pairs), the tension session files, the SIG/TOP registers, and `interview-planning-01`. Here is the synthesis.

# Do the interview rounds clarify visibility, identity, and permissions?

**Short answer: they clarify the *shape and boundaries* of the gap, and they confirm the gap is deliberate — but they fill none of it.** No interview track touches the visibility model at all. On identity and permissions, the interviews are valuable in an unexpected way: they demonstrate the corpus's identity/role separation discipline *in operation*, and they record explicit deferrals with named destinations.

Everything below is Draft/candidate interview testimony — non-authoritative by the corpus's own rules (AUTH-HOLD-01, interview-pack discipline).

## 1. Visibility: nothing added

**No knowledge found in the interview corpus on the visibility model.** The grep hits for "visibility/permission" in the tension and SIG sessions are all about *interview conduct*, not the visibility doctrine — e.g. TEN-R004 records that "permission for the comparison was declined" for a read-only attachment; TEN-R006 discusses "permission or acceptance alone does not establish Tension absence" as evidential logic. Neither ADR-0133's determination model nor any visibility-tier candidate is discussed, challenged, or extended by any interview track. The visibility model remains solely ADR-0133 territory; the interviews neither support nor extend it.

## 2. Identity: the interviews ratify the *discipline*, not any model

Three findings, in increasing interest:

**a) Role authority ≠ identity attribution is enforced everywhere, not just stated.** Every tension response (TEN-R001 through TEN-R006) opens with the same provenance line: *"Interview subject: current conversation participant; semantic authority role remains unestablished."* Every topology answer likewise records *"confirming authority/role Unresolved."* The interview methodology refuses to bind identity to role even for the person answering the questions — which is exactly the separation AUTH-EVIDENCE-SEARCH-01 found formally specified: the record schema covers *"role permission bindings, permission scope, bounded delegations and the separation between role authority and identity attribution"* (ES-01), with AR-2 leaving *which identity holds a role* to estate policy and AR-3 explicitly preventing Collection Owner from implying review authority. The interviews are a live demonstration of why that separation exists: you can have full testimony without ever establishing who holds authority.

**b) An implicit identity-granting criterion emerges from the Tension Level 2/3 analysis.** This is the most substantive find. In `tension-level-2-level-3-analysis.md`, the case against promoting Tension to a Level-3 dedicated capability rests partly on: *"No evidenced Tension-specific lifecycle/identity requirement"* (§1, and the comparison table row "Persistence/history"). The condition that would justify reconsidering Level 3 is:

> "an independently addressable, durably reviewed Tension assessment whose identity/history is necessary beyond existing artefact provenance." (§5, Conditions)

That is a genuine design principle for the identity model: **artefacts earn first-class identity only when independent addressability and durable history are necessary beyond what existing provenance provides.** It's not stated as a general rule — it's an assessment criterion for one concept — but it is consistent with the canonical schema's posture (ADR-0140: authoritative over *how* objects reference one another, subordinate to semantic meaning). If you later formalise the Knowledge Artefact identity model, this is the closest thing to ratified reasoning about *when* identity exists.

**c) SIG explicitly denies generic identity where carriage exists.** SIG-E05: the Signal/Evidence fields in the schema support a *"carriage distinction, not a complete generic Signal/Evidence semantic boundary"* — *"No generic Signal identity, required hierarchy, criterion or mutation rule is derived from this schema."* SIG-GQ1 (one concept vs family vs terminology-reuse) remains Unresolved. Again: structure in a schema is not identity.

## 3. Permissions/roles: AUTH-01 confirms the gap is real, bounded, and deliberately held

The AUTH-01 interview (Authority & Governance Ownership, 5 questions) is the only interview in this space, and it's on **Active Hold under AUTH-HOLD-01 (2026-11-30)** with all findings Draft. What it establishes:

- **Ratified:** the six-role vocabulary, the role/permission/delegation *record forms*, and the review/approval separation architecture (via ADR-0124, ADR-0140 D1, ADR-0141 D9 resolving F7-OQ3 at implementation-form grade).
- **Not ratified, and explicitly routed to estate policy:** which identity holds which role, actual reviewer appointments, delegation grants, escalation routes, approval limits. The AUTH-01 pack states the guard plainly: *"Architectural stewardship, accountable ownership, review, approval and the identity of a current role holder must not be conflated"* — and reviewing a proposed approval is not exercising approval.
- **The deferral destination is explicit.** AUTH's gap register routes all role/permission/delegation binding questions to AUTH, which is held. And `interview-planning-01/unresolved-questions.md` **PL-08** reinforces this from the planning side: *"Actual semantic review/approval/ownership appointments and policy bindings remain unresolved… Material governance evidence under AUTH's existing hold/commission rules, not informal interview agreement. AUTH separate and held; no assignment or resumption."* Even the planning programme refuses to assign reviewer identity: *"Reviewer/participant identity is not assigned by this plan"* (interview-pack §C).

So the interviews strengthen rather than weaken the earlier finding: **the permissions architecture is schema-complete and binding-empty, by design, pending an authority act under AUTH's commission rules.** Missing evidence here is recorded as *unresolved*, not as proof of absence — the interview packs repeat that rule too.

## 4. Topology's incidental contribution

TOP is not an identity interview, but two of its records illustrate the gap and one touches your perspective/lens model:

- **TOP-02-C02** defers formal provenance explicitly: *"Formal lexicon authority, Formal topology steward, Recorded authority act establishing Topology ownership, Architecture board or governance record assigning responsibility — deferred pending further evidence."* The only confirming role offered is a *working assumption* ("Project owner / semantic architecture authority"), which the session explicitly refuses to treat as established authority. This is a concrete example of a named-but-unbound role — exactly the estate-policy content AUTH-HOLD-01 is holding for.
- **TOP-06** confirms all nine Topology endpoint pairs — including **Topology ↔ Perspective** and **Topology ↔ Lens** — remain Unresolved, with `topology-relationship-evidence-report.md` (Lattice `55c9759…`, Chorais `e96ef5b…`) as the controlling record. No semantic edge may be promoted from candidate interpretation. For your lens/perspective framing this means Topology currently has *no ratified relationship* to either concept, so the "Understanding Topology" chain in F:4.17 (Perspective → Lens Chain → Understanding → Engram) remains the only perspective-model use of the term, not a cross-ADR doctrine.

## Bottom line

| Area | What interviews add |
|---|---|
| **Visibility** | Nothing. Solely ADR-0133. |
| **Identity** | Confirms role-authority/identity-attribution separation as enforced practice; surfaces an implicit *when-to-grant-identity* criterion from the Tension analysis (independent addressability + durable history beyond provenance); SIG denies identity-from-carriage. |
| **Permissions** | Confirms schema ratified / bindings deliberately empty; all appointment questions held under AUTH-HOLD-01, routed by PL-08; no informal filling permitted. |
| **Why deferred** | Pending "material governance evidence under AUTH's existing hold/commission rules" — an authority act, not interview consensus. Deferred at AUTH-HOLD-01 (2026-11-30) and TOP-02-C02 (2026-11-29). |

One observation for your design thinking: the Tension identity criterion ("independently addressable, durably reviewed, identity/history necessary beyond existing provenance") is a test you could reuse deliberately when deciding which Understanding or Knowledge Artefact classes get first-class identity versus provenance-by-reference — but if you elevate it to a principle, that elevation itself would need an authority act; today it exists only as assessment reasoning in a Draft analysis.

---

Question:
Ok I have some follw up questions:
1) Visibility - How do Perspectives/Lenses/Engrams
participate?
2) Identity - Understanding, Engram and Dervied Assertion IDentity - any thoughts on these? Do they need identity? How are they located, are they encapsulated (i.e. derived assertions only exist within the engram which has the inputs that allows the assertion to be derivable)

Answer:
Two good questions — both need me to go back to the primary ADRs rather than interview material. Let me pull ADR-0133 (visibility) and search the corpus for Derived Assertion treatment and identity/addressability language.

The Tranche-14 matrix is highly relevant — it gives the implementation-realised state of Derived Assertions and Understanding identity. Now let me read ADR-0133 in full and check identity/addressability doctrine in ADR-0140 and the engram/understanding ADRs.

Key finding already: the distributed-fabric model lists Assertions, Relationships, Engrams and Collections as independently addressable — **Understanding is not in that list**. Now let me read the ADR-0133 determinations that matter for both questions (D1 visibility identity, D3 evaluation, D5 derived-artefact visibility, D7 discovery participation), and check Derived-Assertion doctrine in ADR-0116/0118.

ADR-0133's D5 inventory notably does **not** list Perspectives, Lenses, Engrams, or Understandings among its derived-artefact classes. Let me check whether ADR-0121/0122 bring them under visibility, and read the Tranche-14 authority determination that fixes Engram and Understanding definitions (UD-1..3, AD-14-ENGRAM-1/2).

Now I need the Derived-Assertion promotion doctrine in ADR-0116/0118 — how a derived assertion relates to canonical assertions — to answer the encapsulation question properly.

Both answers are now fully grounded. Here they are.

# 1) Visibility — how Perspectives, Lenses and Engrams participate

## The governing rule: visibility bounds understanding from outside; it has no position inside it

ADR-0133 D1 is explicit that visibility is **"Not A Pipeline Stage"** — it *"occupies no discovery pipeline position and no understanding position (ADR-0126; ADR-0123)"*, and D3's load-bearing generalisation is that *"no access path exists outside visibility evaluation"*. The ordering doctrine is: **Governance Filter → Collection Filter → Discovery** (canonical, non-reorderable, ADR-0133 D7 / ADR-0126 D4), and collection visibility is *"a pre-understanding filter operating before Understanding, Discovery and Traversal"* (ADR-0125 D9; F:8.6). Understanding consumes discovery outputs (ADR-0123), so **understanding only ever sees what governance already admitted**.

This yields two clean participation directions:

**Inbound — what understanding may see.** Perspectives and Lenses execute *within* the admitted set. They can select, weight and threshold among visible artefacts; they can never widen visibility. Supporting doctrine: monotonic narrowing (nothing later widens, ADR-0133 D4/D7); *"discovery cannot self-authorise"* (D7); visibility is *"never a ranking input and never a goal type"* (D7, no-tenth-surface rule); and the implementation record confirms Lens Execution is deferred with *"discover offers no lens input surface"* (F:14:4 D-3, F14-D4-D11 Lens row).

**Outbound — what understanding produces.** The D5 discipline — every derived artefact *"classified, inherited or composed, fail-closed, and never wider than its sources"* — means an Engram produced under a Perspective can never be more visible than the assertions it was built from. Traversal *"cannot reach through a relationship into an excluded artefact"* (D3). Nothing generated inside understanding escapes the visibility envelope of its inputs.

## Per-artefact participation

| Artefact | Participation | Evidence |
|---|---|---|
| **Engram** | Full visibility subject. Governed artefact (AD-14-ENGRAM-1 ratifies Acceptance/Authority/Approval and Provenance as engram fields). Demonstrated fail-closed in Lattice 1.0: engram content **withheld on read (B-7)** and **content-free denial in discovery (G-7)** while the record itself remains enumerable. | F14-D4-D11 Engram row; ADR-0133 D2 (classification attaches at registration under the ADR-0124 instrument) |
| **Lens** | Two-sided. Lens **execution** is a consumer under visibility (no discovery input surface). Lens **records** are themselves visibility subjects — the implementation demonstrates *"same scope-set exclusion and B-7 withholding (G-1/G-7)"* on lens records in discovery. | F14-D4-D11 Lens row |
| **Perspective** | Consumer under visibility only. **No knowledge found in corpus** of perspective-specific visibility classification doctrine — ADR-0121 contains no visibility determination. A perspective record would fall under generic artefact-level governance visibility if classified, but no explicit disposition exists. | ADR-0121 (silent); ADR-0133 D2 general form |

## One honest corpus silence

ADR-0133 D5's derived-artefact inventory (Collections, Snapshots, Materialised Discovery, Analytics Records, Exchange Records, Re-Evaluation/Contradiction Records) **does not explicitly enumerate Engrams or Understanding artefacts**. Their coverage is by the general forms (static classification at registration; the inherited form for derived artefacts; D3's "no access path outside visibility evaluation"), not by named disposition. Given your earlier question about candidates for first-class visibility treatment — Engram and Understanding visibility inheritance is exactly the kind of item that a future tranche should disposition explicitly rather than leave to the general rule, and the natural venue is the F:15 interpretive-capability boundary (Engram Production / Understanding Services are already there, AD-14-UL-3).

# 2) Identity — Understanding, Engram, Derived Assertion

The corpus gives these three artefact classes **three different identity postures**, and they're instructive as a set.

## Engram — full first-class identity

- The distributed fabric model is explicit: *"Assertions, Relationships, Engrams and Collections remain independently addressable artefacts"* (F:10.4 / Artefact Independence Principle, `distributed-fabric-model.md`). Note **Understanding is absent from that list** — deliberate, see below.
- Implementation: `engram://<id>` **resolved and verified** through the addressing CLI in the DM-1 chain — the Engram row is the strongest identity result in the matrix (DEFINED/Stored/Addressable all IMPLEMENTED).
- Location is via the canonical addressing system; engrams reference Assertions, Relationships and prior Engrams (ADR-0122), and reconstructability classes (Full/Partial/Unavailable, ADR-0122) mean **identity persists independently of materialisation** — the engram's identity is not its storage.

## Understanding — deterministic content identity, no location identity yet

The ECOS-UNDERSTANDING artefact carries a **"deterministic identity + Canonical Production Digest carried and verified on retrieval"** — but *"not exercised through the general addressing CLI (resolve/verify)"* (F14-D4-D11 Understanding row). Record-path identity is explicitly unrealised and routed: the Tranche-14 closure DECOR lists **"Identity, Roles, Permissions, Attribution"** among the areas not substantially realised, alongside the ten interpretive capabilities (DECOR-ECOS.F-14; AD-14-UL-3 boundary).

So Understanding today has **verification identity** (same pinned inputs → same digest → replay-verifiable, RP-1..RP-6) but not **addressability identity**. This is consistent with the doctrine's shape: UD-1 says Understanding's persisted *output form is the Engram* (AUTHORITY-ECOS-F-14-4-DECISION-01 §4), and F:10.4 deliberately omits Understanding from the independently-addressable list — the Engram is the durable, locatable form; the Understanding artefact is the pinned execution record.

**My assessment (labelled as mine, not doctrine):** whether Understanding *needs* record-path identity reduces to whether replay history must be independently addressable apart from the engrams it produced. Applying the identity-granting criterion that surfaced in the Tension analysis — first-class identity only where independent addressability and durable history are necessary *beyond existing provenance* — the current posture looks defensible: the digest verifies, the engram persists, the provenance links them. But this is genuinely routed to F:15, not settled.

## Derived Assertions — encapsulated until promoted, and promotion is the only exit

Your encapsulation intuition is essentially doctrinally correct, with one important implementation wrinkle. There are **two states**:

**Unpromoted (encapsulated):**
- **No dedicated record class exists** in Register Revision 14; derived assertions are *"carried structurally as Understanding Results/Candidates in the ECOS-UNDERSTANDING artefact"* (`internal/understanding/admission.go:314-316`, per F14-D4-D11). No materialised derived-assertion record exists in any executed demonstration; not stored, not addressable, not discoverable.
- Doctrinally, AD-14-ENGRAM-1 places them **inside the Engram**: an Engram *"shall contain, where applicable: Source Assertions, Derived Assertions, Relationships, Perspectives, Lenses, Prior Engrams, Evidence References, Understanding Outputs, Provenance, Confidence"*. So yes — the derived assertion lives in the artefact that carries the inputs making it derivable, and derivability is preserved through Provenance and the engram lineage fields (Derived/Evolved/Expanded/Reconstructed From).
- **The wrinkle:** the implemented engram contract has a recorded coverage gap — *"no Derived Assertions, Lenses or Evidence References as engram fields"* (F14-D4-D11, AD-14-ENGRAM-1 gap note). Today they sit in the Understanding artefact, not the engram. The authority definition and the implementation diverge on *where* encapsulation happens; reconciliation belongs to F:15 Engram Production.

**Promoted (de-encapsulated):**
- ADR-0118 D-9 is unambiguous: where evolution justifies creating a new Assertion, *"the derived Assertion is created as a **Lattice** artefact — an Assertion like any other, **never a special class**"*. Promotion enters through the **Derived From** field (lineage: Assertions, Relationships, Engrams — the exact derivational inputs you described), admits at **Supposed** Fact Status regardless of the confidence that produced it, and thereafter the assertion has a global **Id** with *"independent addressability within the fabric"* (ADR-0116 D3).
- The pipeline crosses the Synaptic/Lattice stewardship boundary *"exactly once, through Derived From"* (ADR-0118 D-9 ¶5). Assertions never mutate in place (D-9 succession discipline) — so an encapsulated derived assertion doesn't "become" the canonical assertion; a **new canonical assertion is created** with lineage pointing back, and the engram/understanding context remains as provenance.

## The pattern across the three

| Artefact | Identity posture | Located via |
|---|---|---|
| Engram | First-class, independently addressable | `engram://<id>` addressing system |
| Understanding | Deterministic digest identity, verified on retrieval; record-path identity routed F:15 | Certification path, not general CLI |
| Derived Assertion (unpromoted) | **No independent identity** — encapsulated in Understanding artefact / (doctrinally) Engram | Only reachable through its container |
| Derived Assertion (promoted) | Full canonical Assertion identity — "never a special class" | Global `Id`, fabric addressing |

The corpus's implicit principle is: **identity follows the promotion boundary**. Encapsulation and derivability coexist because the container holds the inputs; the moment a derivation is durable enough to stand as knowledge in its own right, it stops being derived-in-place and becomes an ordinary assertion whose *lineage* (not its class) records where it came from. That's a coherent answer to "do they need identity": the engram does, the unpromoted derived assertion deliberately doesn't, and Understanding's answer is pending an F:15 authority act.

---

Question:
ok so looking at the interview and shared-understanding corpuses, it is my belief that Understanding is a process not an artefact, it has contributions from variious identifiable, locatable and addressable inputs (assertions, relationship, other engrams, and to some extent the provider used), it produces an understanding result which is then a primary input to engram creation, which is then stored, again with it's own ID. THus it is my view that Understanding is an engine or a process, but not necessarily an artefact, the only nuance is the potential to have more than 1 understanding engine (if confgurability is an option) such that the engram would have to know which understanding ENGIEN produced this as part of source-origin provenance.

Is my view point correct, or is "Understanding" on it's own an artefact that requires Ideneity

Answer:

Your view is close to the ratified doctrine but overcorrects on one point that the corpus settles explicitly. Let me verify the Understanding Event identity treatment in ADR-0123 and the F:6 model before answering.

Your viewpoint is **correct, and it is explicitly ratified doctrine** — ADR-0123 considered your exact question and settled it your way. But there is one precision to add: between the process and the engram, the corpus inserts a third construct that carries the identity you're attributing to the engine. Here's the evidence.

## The corpus ratifies "Understanding is a process, not an artefact"

- **Decision Driver DD-1, ADR-0123, verbatim:** *"Understanding is a process, not an artefact; the artefact form is the Engram (F:6.1, ontology summary)."*
- **OC-1 — Understanding As Artefact — was considered and rejected:** *"Understanding is the process that produces artefacts; the artefact already exists as the ratified Engram (ADR-0122). Modelling the process as an artefact would create a second understanding-bearing artefact class and dilute the ratified Engram identity."*
- **F:6.1:** *"Understanding is a governable reasoning process"*; the ontology summary states it flatly: *"Understanding = Process; Engram = Persistent understanding trace."*
- The Tranche-14 authority determination UD-1 ("Understanding can be persisted. Output form: Engram") is consistent, not contradictory — it ratifies that understanding's *persisted form* is the Engram, not that "Understanding" is a separate record class.

So: **Understanding does not require identity, because it isn't an artefact.** The identity lands on its output (Engram, own ID — ADR-0122) and on its executions (below).

## The one precision: the Understanding Event *does* have first-class identity

Your model has "understanding produces a result which is input to engram creation." The corpus makes that result a first-class construct:

- **ADR-0123 D1 / OC-3:** implicit events were rejected precisely because *"ADR-0122's version-recording obligations require an Understanding Event record on the Engram; without first-class event identity and traceability, replay becomes impossible and historical understanding unreconstructable."*
- The Understanding Event is an **execution artefact, not a Registry Artefact** (OC-2 rejected: *"events are singular executions of that behaviour; registering executions would conflate definition with occurrence"*).
- The Engram's version-recording obligations are to record: **the Understanding Event record, the lens chain and versions, the perspective version** (ADR-0122). So the engram's provenance chain runs through the event, which is where your "which engine produced this" question is already answered — not on the engram directly.

So the correct three-layer picture is:

```text
Understanding (process)        — no identity; not an artefact  (DD-1, OC-1 rejected)
   executes as
Understanding Event            — execution artefact, first-class event identity,
                                 singular occurrence            (OC-3 rejected implicit events)
   produces
Engram                         — persisted knowledge output, own identity (ADR-0122)
```

## Your multi-engine nuance is already doctrinally present, with a specific shape

The corpus anticipates plurality of engines and records it at two different grades:

| Construct | Grade | Identity? | Evidence |
|---|---|---|---|
| **Understanding Strategy** | Registry Artefact (4th class, with Perspective, Lens, Reasoning Goal) | Yes — standard Registry model, versioned, governed | F:6 §16; Strategy = How |
| **Understanding Provider** | Execution capability — *explicitly not a Registry Artefact* | No registry identity; carried as provenance on the event | F:6 §16; F:6 §9 |
| **Execution mechanism** | Plurality ratified: human, LLM, hybrid, future reasoning systems | Recorded per-event | UD-2, AUTHORITY-ECOS-F-14-4-DECISION-01 §4 |
| **Determinism** | A property of the **Understanding Event**, not the Engram | Per-execution | F:6 §12 determinism profiles |

Two details that directly support your provenance instinct:

- **F:6 §9:** *"Understanding determines what reasoning should occur; AI performs the reasoning"* — Understanding Providers are deliberately distinct from AI Providers. The distinction you're drawing (the engine as a configurable understanding capability vs. the underlying reasoning mechanism) is exactly the Strategy/Provider split.
- **Replay inputs include Strategy and Understanding Provider** (F:6 §13) — reproducibility doctrine already requires knowing which engine configuration executed, because re-running with a different provider may not reproduce the same understanding. The engram doesn't need to know the engine directly; the event it references does, and that satisfies your provenance requirement through the ratified chain.

## One thing to watch in the implementation

The Lattice 1.0 realisation persists an **ECOS-UNDERSTANDING artefact** with deterministic identity + Canonical Production Digest — that is *not* a violation of OC-1; it's the execution-record carrier (the event plus Results/Candidates, `internal/understanding/admission.go:314-316`), i.e., the OC-3 "first-class event identity" materialised as digest-verified record. Note the wrinkle from before: the FA-UNDERSTANDING-EVENT record class is contract-declared but never materialised in any demonstration — the event identity currently rides on the ECOS-UNDERSTANDING artefact instead. Reconciling those two is part of the F:15 Understanding Generation/Services boundary.

**Bottom line:** your view matches ratified doctrine on every point — process not artefact (DD-1), result feeds engram creation, engram stores with its own ID, engines are plural and configurable. The single refinement I'd offer: locate the producer provenance on the **Understanding Event** (which carries Strategy + Provider + determinism profile, and has first-class event identity) rather than introducing "understanding engine" as a new identity-bearing artefact. If you later want engines to be addressable first-class things, the corpus's own taxonomy already tells you where they'd sit — as Registry Artefacts like Understanding Strategy — and that extension would be a new determination, not a reading of existing doctrine.


---

Question:
Now given all this lets think about how the Understanding Runtime will operate:
I.e. 
How does Understanding execute?

I'll place some questions., along with my thoughts, then we can discuss

What invokes it? 
- My thought: Signals (i.e. events), Manual requests

How are lenses applied?
- My thought we apply lenses in two stages (deterministic modification stage - we know from the lens chain how to manage weights and produce the top N assertions from the input set), derivation stage (when passed to an LLM the goalsetc of the lens should be applied in sequence, when conflict arises between goals, the earlier goal wins, as that would in a series workflow exclude the downstream goals)

How are perspectives applied?
- Perepectives are applied as the primary discriminator, so affect the inputs, and may affect the wording, vocabulary of the understanding.

How are goals applied?
- THey must be applied via the LLM

How are understanding strategies applied?
- We should explore this, based on the interview, shared understading, implementation architecture and platform decisions corpus 

How does it interact with an LLM?
- A provider should be passed to understanding, we need to build a structured prompt including the understanding objective (the overarching question to understand) the inputs provided, the perspective and the lens chain and attempt to ensure a structured response comes back that allows us to extract the answer, and derived assertions, etc.

How does it emit results?
- THis is an understanding result object that contains the answer and any derived assertions from the LLM
How does it emit candidates?
- THis is a matter of policy and or confidence threshold - is it a cndidate or is it stronger than that
How does it emit derived assertions?
- Derived assertions are part of the engrams response from the LLM thay are encpsulated in the engram that is built as a result of the understanding process

Do you have any thouhgts on these?

Answer:
This is a rich design discussion — let me ground it properly first. I need two things I haven't fully read: the Understanding Strategy definition in F:6, and ADR-0123's event lifecycle/initiation doctrine.

This is a well-formed set of runtime questions, and the corpus has surprisingly strong answers to most of them — including two places where the ratified doctrine differs from your thoughts in ways worth discussing. Verdict per question: **(R)** = ratified-aligned, **(P)** = partially supported with corrections, **(D)** = your design proposal filling corpus silence.

## 1) What invokes it? — (R) with an addition

Your "Signals + Manual requests" is close, but ADR-0123 D6 ratifies the invocation taxonomy as **event provenance origin classes**: `System Initiated · Human Initiated · Persona Requested · Replay`. Add to your list:

- **Replay is itself an invocation class** — *"a replay is an Event with provenance class Replay, not an edit of the replayed event"* (D8). Re-execution with new inputs/versions is a first-class trigger.
- **Re-evaluation is event-driven** — *"mesh re-evaluation may trigger new Understanding Events (re-evaluation is event-driven) but never mutates"* (D10). This is the contradiction/ADR-0132 pathway.
- **Personas/Scenas trigger events** but are *"consumers, never owners, of the Understanding model"* (D9).

Where your "Signals" thought lands: **Signals are not currently a ratified invocation path.** IA-06 gives Understanding Signals *carriage-only* status; the FD-RE-EVALUATION-TRIGGER record class is declared with no executable loop; ED-31/ED-32 (signal class, stimulus engine) are conceptual-only; and the ten interpretive capabilities including Understanding Generation are routed to F:15 (AD-14-UL-3). So "signal-invoked understanding" is a legitimate design target but would be *new doctrine*, built on the trigger-stimuli work that Tranche-9 did implement and validate. Your instinct is right; the wiring doesn't exist yet by recorded decision.

## 2) How are lenses applied? — (P): your two-stage model is directionally right, with three corrections

Your two-stage split (deterministic stage → derivation stage) maps well onto ratified structure:

- **Stage 1 is supported:** lens thresholds *"select, never modify"* (ADR-0121 D3.1); the lens chain is an *accumulation process* over an **Intermediate Execution State** (F:4.7); ordering *"forms part of the deterministic definition of understanding"* (F:4.4); constraint accumulation, not knowledge filtering — a lens *"may prioritise/weight/rank/suppress/hide/promote/deprioritise while structures remain available"* (F:4.10).
- **Correction 1 — wording:** call it a deterministic *selection* stage, not "modification." The Knowledge Preservation Principle makes modification-by-lens architecturally impossible; what your stage produces is a top-N *selection over an accumulated execution state*, never altered assertions.
- **Correction 2 — "earlier goal wins" is a serial-flow assumption.** F:4.11 explicitly says understanding *"may execute through multiple Lens execution paths before producing an Engram, not limited to serial processing"*, and the ratified flow types are **Direct / Serial / Parallel / Federated / Engram Rehydration / Hybrid** (CAND-0124 register; flow-type binding ratified at responsibility grade). In a parallel flow, both goals execute and the ratified **conflict resolution modes** decide: Override, Merge, Preserve, Abort, Escalate, Least Privilege (F:4.10). "Earlier wins" is coherent *as an Override-mode semantics under ordering determinism* in serial flows — but it should be modelled as a conflict-behaviour choice, not a universal rule.
- **Correction 3 — where conflict behaviour lives:** the Understanding Strategy carries an explicit **Conflict Behaviour** field (F:6 §16 candidate structure). So "earlier goal wins" is exactly the kind of thing that should be a *strategy property*, selectable per event — which is a better home than a hard-coded runtime rule, and it's where the corpus already put the hook.

## 3) How are perspectives applied? — (P): inputs yes, vocabulary no

- **Inputs: ratified.** Exactly one **Driving Perspective** initiates and owns the event's intent and becomes the engram's Perspective Identity; others are **Perspective Contributors** (D4, Singular Attribution Rule). Significance belongs to the perspective; Perspective Confidence Profiles amend assertion confidence for the event (ADR-0116 D3). Perspective-as-primary-discriminator operating on inputs is exactly our reconciled framing.
- **Vocabulary/wording: correction.** Vocabulary is a **lens field**, not a perspective field — the ratified lens fields are Goals, Filters, **Vocabulary**, Relationship Preferences, Fact/Confidence Thresholds (ADR-0121 D2), and lens vocabulary resolves through the Registry (ADR-0119: *"lens vocabulary configuration resolves through the registry; execution consumes, never extends"*). A perspective influences wording only *indirectly*, by selecting/weighting the lens chain whose vocabulary shapes the prompt.
- **Hard boundary:** neither may rewrite. Wording influence happens in prompt construction over preserved structures; assertions are never re-worded (F:4.10, ADR-0116 D2).

## 4) How are goals applied? — (R), with a distinction to keep clean

Yes — goal application reaches the reasoning call. But note the corpus assigns this to the **Understanding Provider**: its ratified responsibilities are *Prompt Construction, Perspective Application, Lens Application, Reasoning Goal Application, Understanding Governance* (F:6 §9). And keep the two goal concepts separate (we established earlier this relationship is genuinely unspecified in the corpus):

- The **Reasoning Goal** (event-level, mandatory — F:6.2: *"Different Reasoning Goals may produce different Understanding outcomes from identical inputs"*) is what gets applied to the reasoning.
- The **Goals field inside lenses** has no ratified mechanical role.
- F:6 §9's division — *"Understanding determines what reasoning should occur; AI performs the reasoning"* — supports your "goals must be applied via the LLM" for AI providers, but the same doctrine also allows Deterministic Logic and Hybrid providers (F:6 §9), where "applied via the LLM" wouldn't hold. The invariant is *goal application is Provider responsibility*, not *goal application is LLM responsibility*.

## 5) How are Understanding Strategies applied? — the answer you asked me to explore

This is the best-specified part of the runtime, actually. The Strategy is a **Registry Artefact** (versioned, governed, reusable) whose candidate structure (F:6 §16) is essentially the runtime's behavioural configuration:

```text
Understanding Strategy
├─ Reasoning Style          (Educational / Formal / Executive Summary / Conservative / Exploratory — F:6 §8)
├─ Determinism Profile      (Strict / Deterministic / Stable / Probabilistic / Exploratory — F:6 §12)
├─ Confidence Behaviour     ← your candidate-vs-stronger question hooks here
├─ Conflict Behaviour       ← your "earlier goal wins" hooks here
├─ Escalation Behaviour
├─ Replay Behaviour
├─ Governance, Scope, Lifecycle, Metadata
```

Plus a **flow-type binding** (Direct/Serial/Parallel/Federated/Engram Rehydration/Hybrid). Critically, the **determinism profile is a property of the Event, not the resulting Engram** (F:6 §12) — so strategy selection is recorded per-execution on the event, which is what makes replay meaningful (Replay Behaviour is a strategy field; replay inputs include Strategy and Provider, F:6 §13).

So the runtime answer: **the strategy doesn't "execute" — it configures the event's execution semantics.** The runtime reads the strategy to determine: which flow type, how strict determinism is, how conflicts resolve, how confidence behaves, when to escalate, and what replay requires. Two grades of caveat: the strategy *schema* is ratified at **responsibility grade with elevation recorded** (D10), not full schema grade; and the semantics of Confidence Behaviour / Conflict Behaviour fields are **not specified anywhere in the corpus** — F6-OQ1/OQ2 residue routed to CAND-0126. Your runtime will need to make these concrete, and that's a design act, not a lookup.

## 6) How does it interact with an LLM? — (R) structure, with two additions to your prompt

Your prompt inventory (objective, inputs, perspective, lens chain) matches the ratified event composition (D6: inputs, Perspective, Lens Chain, Goal, Strategy, Provider). Add:

- **Strategy + determinism profile** must be in the prompt/execution context — otherwise the LLM can't honour Conservative vs Exploratory behaviour, and replay can't verify (pinned inputs include strategy and provider).
- **External Context as a distinct concern** (F:6 §4) — and the guard: *"context is never automatically converted into Assertions"* (F:6.4). Context shapes the reasoning; it doesn't become knowledge.

On structured response extraction: the ratified output taxonomy gives you the target schema — primary Engram output plus **candidate outputs of five classes: Assertion, Relationship, Confidence Adjustment, Metadata, Classification** (F:6 §10). Your "answer + derived assertions" is the Assertion-Candidate class plus the interpretation. The provider-abstraction layer is implemented (WTW-10-A list), but today's production reasoning is an **echo producer** (F14 matrix) — the real structured-prompt/structured-response loop is exactly the F:15 Understanding Generation capability.

## 7)–9) Results, candidates, derived assertions — (P): one framing correction

Your "understanding result object" maps to the ratified event output set: **primary Engram + candidate outputs** (F:6 §10). But your question 8 framing — *"is it a candidate or is it stronger than that, a matter of policy and/or confidence threshold"* — needs a correction:

- **Within the event, everything except the Engram is a candidate, by construction.** The five candidate classes are always candidates. The runtime doesn't decide "candidate vs stronger" — that decision belongs to the owning subsystem.
- **"Stronger than candidate" = promotion**, and promotion is an **owning-system authority act**, not a threshold evaluation: *"Understanding may propose; owning systems decide"* (IA-05 §17); *"candidate promotion by responsible subsystem"* (F:6 §16). The promoted derived assertion enters as a full Assertion via **Derived From** at Supposed Fact Status (ADR-0118 D-9) — and note the doctrine: *"confidence does not pre-assign status"* (D-9 ¶4). So a confidence threshold can *gate what understanding proposes*, but it cannot *decide acceptance* — that's the admissibility ≠ acceptance separation (ADR-0124).
- Your **Confidence Behaviour** strategy field is the right place for the proposal-gating policy — its semantics are yours to define (corpus silent), consistent with the promotion discipline above.
- **Derived assertions encapsulated in the engram** — ratified as doctrine (AD-14-ENGRAM-1 lists Derived Assertions as engram content), with the known implementation wrinkle: today they're carried in the ECOS-UNDERSTANDING artefact, and the engram contract lacks the field. Your runtime design should target the AD-14-ENGRAM-1 shape and treat the current implementation as the gap to close in F:15.

## The picture that emerges

```text
Invoke (Human Initiated / System Initiated / Persona Requested / Replay / Re-evaluation)
  → Governance Filter already applied (only visible inputs enter)
  → Event opens: Driving Perspective + Contributors, Lens Chain (ordered), Reasoning Goal,
     Strategy (flow type, determinism, conflict/confidence/escalation/replay behaviour), Provider
  → Deterministic lens stage: accumulate constraints over Intermediate Execution State,
     select top-N (never modify)
  → Provider executes reasoning (prompt construction = Provider responsibility;
     strategy + goal + lens vocabulary + external context in scope)
  → Structured response → primary Engram output + five candidate classes
  → Engram built (AD-14-ENGRAM-1 shape: derived assertions encapsulated, event referenced)
  → Candidates held as proposals; owning systems decide promotion (Derived From, Supposed)
```

The genuinely open design decisions your runtime must make (corpus silent, will need authority acts or CAND-0126-grade decisions): Confidence Behaviour and Conflict Behaviour semantics, the lens-Goals↔Reasoning-Goal relationship, signal-invoked triggering, and the Lens Execution mechanics themselves (deferred to F:15 per AD-14-UL-3 — so your two-stage lens model is *the* candidate design for that boundary, and nothing in the corpus contradicts it).

Which of these do you want to drill into first — I'd suggest the lens execution stage, since it's both the largest F:15 item and the one your two-stage proposal most directly shapes.

---

Question:
Re 1) I believe Signals and events may fall under the 'System Initiated' class?
2) so existing corpus already goes way beyond simple earlier goal wins resolution - that's good. - So lens application conceptually is far more mature than what I've described, again this is great
3) Understood regarding vocabulary, helps keep the reposnibilities between Lens and Perspective cleaner.

As such yes let's get into lens execution

Answer:

Good — and quick confirmation on 1): mapping Signals under `System Initiated` is the natural reading, but it's an inference, not a disposition — no corpus record explicitly says "a Signal-triggered event is System Initiated." It's consistent and low-risk, but if Signals become first-class triggers in F:15, record the mapping explicitly.

Now, lens execution. Let me pull the actual ratified execution text — ADR-0121's execution determinations and the F:4.7/F:4.11 data-flow findings — so we're working from the real semantics rather than my summary.

This is the right area to drill into, because the corpus has a clean stratification here: **the lens *model* is ratified; the lens *execution semantics* are deliberately Candidate-grade** — and lens execution itself is deferred to F:15 (AD-14-UL-3). So we're designing in the exact space the corpus left open, with firm guardrails. Here's the full picture.

## What's ratified vs Candidate-grade

| Element | Grade | Source |
|---|---|---|
| Lens fields: Goals, Filters, Vocabulary, Relationship Preferences, Fact/Confidence Thresholds | Ratified | ADR-0121 D2/D3/D4 |
| "Thresholds select; they never modify" | Ratified | ADR-0121 D3.1 |
| Vocabulary = references to registry entries; lenses configure interpretation, never extend | Ratified | ADR-0121 D4 |
| Five conflict classes (Vocabulary, Significance, Threshold, Relationship Preference, Governance) | Ratified | ADR-0121 D6.1 |
| Six resolution modes (Override, Merge, Preserve, Abort, Escalate, Least Privilege) — **declaratively** | Ratified | ADR-0121 D6.2 |
| Knowledge Preservation Principle; constraint accumulation not knowledge filtering | Ratified | ADR-0121 D6.3/D6.4 |
| Composition modes (Additive/Override/Merge/Protected); ordering = deterministic definition | Ratified | F:4.4/F:4.6, ADR-0121 |
| **Intermediate Execution State** fields (importance scores, thresholds, relationship visibility, vocabulary selection) | **Candidate Finding** | F:4.7 |
| **Flow types**: Serial, Parallel, Federated, Engram Rehydration | **Candidate Finding** | F:4.11 |
| Unpacking semantics (Opaque/Partial/Full), materialisation/cache semantics | **Candidate Finding** | F:4.8/F:4.9/F:4.11 |
| Resolution-mode *execution* at runtime | Routed to Understanding (CAND-0124 → now ADR-0123's ratified conflict execution semantics) | ADR-0121 D6.2/D6.5 |

The corpus explicitly flagged this split: conflict classes and modes are ratified *"as configurable lens/perspective properties"*, but *"mode precedence during execution is CAND-0124's; the modes' execution is Understanding's concern"* (ADR-0121 D6.2/D6.5).

## The execution model the corpus actually describes

Your two-stage model needs one structural adjustment: **the deterministic stage is not monolithic — it's per-lens, and it's an accumulator.** F:4.7's Intermediate Execution State (IES) is the key construct:

> Each lens may adjust *Importance Scores, Fact Acceptance Thresholds, Relationship Visibility, Relationship Classification Preferences, Vocabulary Selection* **before the next Lens executes**. Therefore Understanding should be considered an **accumulation process rather than a single transformation**.

And the accumulation is order-sensitive in a strong sense — F:4.6's deterministic execution:

> `Family → Travel` is *not equivalent to* `Travel → Family`, because each Lens may alter significance, vocabulary, relationship preferences, fact thresholds, confidence thresholds **before subsequent Lenses are applied**. Lens ordering forms part of the deterministic definition of Understanding; changing Lens order constitutes behavioural change.

So the runtime shape is:

```text
Candidate input set (already governance-filtered)
  ↓
Lens 1 → adjusts IES (selects, weights, projects vocabulary)
  ↓
Lens 2 → adjusts IES again (accumulates constraints)
  ↓
… per-lens passes, order-deterministic …
  ↓
Derivation (Provider): prompt built from the accumulated IES
  ↓
Engram + Candidates
```

Your "stage 1" is real but it's N small deterministic passes, not one — and each pass can change what the *next* lens sees. That's why ordering is behaviour.

## One direct correction to your "earlier goal wins" rule

F:4.10's ratified Override semantics runs the **other way**:

> **Override:** *Later Lens replaces previous behaviour* — Lens A → Lens B, **Lens B wins**.

Your proposal was earlier-goal-wins, excluding downstream goals. That's a coherent rule, but it's the *inverse* of the corpus's candidate Override semantics. You have three corpus-consistent options:

1. **Adopt Override as ratified (later wins)** — the downstream goal supersedes the earlier one's conflicting behaviour.
2. **Use Least Privilege for threshold-class conflicts** — this one is precisely specified: competing `Confidence > 0.50` vs `Confidence > 0.95` → effective `> 0.95`; competing Fact Status floors → effective `>= Authorised`. Note this isn't positional at all — it's "most restrictive interpretation wins," which the corpus flags as expected for security/governance/compliance scenarios.
3. **Preserve** — both outcomes remain visible, intentional divergence permitted (this is what ADR-0123's conflict execution reiterates for Preserve: *"both outcomes remain visible; intentional divergence is permitted and recorded"*).

Also note: conflict resolution modes are **per-lens/perspective configuration**, and where lenses in a composition carry conflicting modes, *"the composition's own configuration governs"* (ADR-0121 D6.2). So "earlier vs later wins" shouldn't be a runtime constant — it should be a property of the lens/composition/strategy, resolvable per event. Abort and Escalate complete the set: Abort halts execution; Escalate continues but records the conflict for governance/human review (escalation policy is Governance's, ADR-0124/CAND-0126).

## What the lens can operate over — wider than your stage-1 framing

F:4.7/F:4.11 ratify (at candidate grade) that lens inputs are **not restricted to raw assertions**:

- Information, Assertions, Relationship Assertions, Relationships, **Engrams**
- Existing Engrams are valid understanding inputs, consumed three ways: **Opaque** (whole artefact), **Partial** (selected assertions/relationships only), **Full** (complete unpack)

This matters for your runtime because it means lens execution isn't only a pre-LLM gate — it's also the mechanism of **Engram Rehydration**: `Engram → Unpack → Lens → New Engram`, the progressive construction of higher-order understanding. And materialised engrams act as understanding caches with explicit invalidation triggers (source change, fact status change, **lens definition change**, governance change) and candidate invalidation modes (Immediate Invalidate / Mark Stale / Rebuild On Demand / Lazy Rebuild / Permanent Snapshot) — which connects lens execution directly to the Engram Maturity and Re-Evaluation capabilities in the F:15 boundary.

## The four flow types (your serial assumption generalised)

F:4.11 defines all four at candidate grade:

- **Serial** — sequential accumulation over shared state; order significant (your model, as a special case)
- **Parallel** — independent paths producing Subsets A/B, then **Union**, then a further lens — *"allows different significance models to be applied simultaneously"* (this is where "earlier vs later wins" breaks down as a rule; union/merge semantics take over)
- **Federated** — each path produces its **own Engram**, then merge into a Compound Engram — explicitly chosen to *"maximise Explainability, Traceability, Governance Visibility"*. Note this is consistent with ACA-09 D-2's zero-to-many engrams per event (the superseded "exactly one primary engram" reading).
- **Engram Rehydration** — understanding over prior understanding

The flow type comes from the **Strategy's flow-type binding** (ratified at responsibility grade, ADR-0123 D10) — so flow selection is per-event configuration, not a runtime constant.

## Two boundary guardrails your design must respect

1. **No lens surface in Discovery.** The Lattice 1.0 record is explicit: *"discover offers no lens input surface"* (F:14:4 D-3), and ADR-0126 D10 keeps perspective inputs as filters/provenance, never interpretation. Lens execution begins *after* the Governance/Collection filters and discovery — your stage 1 operates on an already-visible, already-selected candidate set. Lenses cannot reach around visibility (consistent with our earlier discussion).
2. **The IES is execution state, not knowledge.** Importance scores, threshold adjustments and vocabulary selections live in the event's execution record — never on assertions or engrams as fields (ADR-0121 D3.3: *"preference is not knowledge state"*). For replay, the IES and lens chain + versions must be recorded on the event (ADR-0122 version-recording obligations make this mandatory for the resulting engram).

## My suggested runtime formulation

```text
Deterministic plane (no LLM):
  IES₀ = governance-admitted candidate set
  for each lens in ordered chain:
      IESᵢ = lensᵢ(IESᵢ₋₁)          # select (thresholds), weight (significance),
                                     # project vocabulary, adjust relationship prefs
      conflicts resolved per composition-declared mode
                                    # Override=later-wins · LeastPrivilege=most-restrictive
                                    # Preserve=keep both · Abort=halt · Escalate=record+continue
  IES_final = accumulated selection + ordering + annotations

Derivation plane (Provider):
  prompt = driving perspective + reasoning goal + strategy(style, determinism)
           + IES_final (top-N with significance/vocabulary annotations)
           + external context (never auto-converted to assertions)
  response → structured extraction → primary Engram output + 5 candidate classes

Recording (mandatory for replay):
  event pins: lens chain + versions, IES_final, goal, strategy, provider,
              determinism profile, conflict resolutions applied
```

What remains genuinely yours to design (no corpus contradiction, but no corpus support either — F:15 territory): the numeric composition of weights across lenses, the IES field types beyond F:4.7's five named adjustments, whether lens Goals participate mechanically (still unspecified), and the exact merge semantics for Parallel/Federated union. Which of those do you want to tackle — I'd suggest the IES field model, since everything else (conflict modes, replay, flow types) hangs off what the IES actually records.

Question:

Happy to concur regarding per-lens accumulation that is order-sensitive for IES (my two stage model was a high level sequence construction rather than a specific modelling constraint) - so corpus is correct. Also eralier goal wins can be discarded given the richer more mature merging and conflict strategies.

Re: what lenses can operate over - again I concur with your range of lens inputs being wider than assersions

Again concur with flow types from F:4.11

And boundary guardrails are also agreed.

From here explictly list the remaining F:15 design gaps, as well as the items that are candidate lwevel but not ratified or promoted to adr / design confirmed status

Answer: 

Let me verify the last pieces before giving you the definitive lists — F:4.12/F:4.13 subjects, the ADR-0123 successor-consumption routings, and the future-concern register.

Here are the two lists, fully sourced. One grading note first, because the corpus has *three* distinct below-ratified grades and conflating them causes errors: **(a) Candidate Finding** — shared-understanding material never promoted to ADR; **(b) responsibility grade with elevation recorded** — ratified, but explicitly at reduced schema grade, amendable by formal process; **(c) routed/deferred** — a named successor owns it and hasn't written it yet.

# Part A — The F:15 design gaps

## The ten interpretive capabilities (AD-14-UL-3, AUTHORITY-ECOS-F-14-4-DECISION-01; confirmed by WTW-10-B, F14-D4-D11 UCM-5, DECOR-ECOS-F-14)

Each is "bounded by a named executable negative and routed F:15" (ECOS-F-14-5-review-report §9):

| # | Capability | Executable negative (current state) | What the gap requires |
|---|---|---|---|
| 1 | **Perspective Execution** | No executable perspective application; significance/confidence-profile machinery absent | Making the Driving Perspective's significance model and PCP amendments operative in the event pipeline |
| 2 | **Lens Execution** | *"discover offers no lens input surface"* (F:14:4 D-3); no lens stage executes anywhere | The IES accumulation model, conflict-mode execution, lens-stage replay recording — the design we just discussed |
| 3 | **Interpretive Discovery** | Discovery is digest-invariant; perspective/lens inputs absent (G-1) | Discovery that consumes interpretation state without violating the ADR-0126 D10 boundary |
| 4 | **Understanding Generation** | *"production reasoning is an echo producer"* — returns pinned results only | The real structured-prompt/structured-response loop with a live provider |
| 5 | **Understanding Services** | Admit/retrieve execute via demonstration path only; *"no operator CLI surface"* | General operator/programmatic service surface for understanding artefacts |
| 6 | **Engram Production** | *"production is operator craft"* over the placeholder `fa-understanding-event-000` | Automated engram construction; closing the **AD-14-ENGRAM-1 coverage gap** — no Derived Assertions, Lenses or Evidence References as engram fields in the implemented contract |
| 7 | **Engram Maturity** | *"UPS-9 typed refusal on update"*; no maturity/decay machinery | Maturity lifecycle, decay, the invalidation modes (F:4.9/F:4.11 candidate semantics need promotion to drive this) |
| 8 | **Derived Assertions** | No record class in Register Rev 14; carried structurally in the ECOS-UNDERSTANDING artefact; never materialised | The encapsulated→promoted lifecycle at executable grade (ADR-0118 D-9 pipeline, currently doctrine-only) |
| 9 | **Confidence-Aware Retrieval** | *"discovery is confidence-invariant"* (G-5) | Retrieval/ranking that consumes Canonical Confidence, PCP, Engram Confidence |
| 10 | **Re-Evaluation** | *"replay re-executes pinned inputs only; no re-evaluation loop"*; FD-RE-EVALUATION-TRIGGER declared, no executable loop | UD-3 evolution machinery: evidence-driven confidence change, contradiction-triggered events |

## Adjacent unrealised areas (same closure record, DECOR-ECOS-F-14)

Explicitly listed alongside the ten in the Tranche-14 closure DECOR as not substantially realised:

- **Identity** — record-path identity for Understanding artefacts (digest identity exists; no `resolve`/`verify` path)
- **Roles** — role-holder bindings (schema ratified; all bindings estate policy)
- **Permissions** — permission matrices/delegations (same posture; AUTH-HOLD-01 active)
- **Attribution** — human/machine attribution machinery beyond provenance carriage
- **Signal Class** — ED-31, conceptual only
- **Retired Content Plane** — conceptual only
- **Programmatic Integration Surface** — the general non-CLI integration surface

## Routed-but-unwritten successors (named owners, not yet authored)

- **CAND-0126** (Governance Model successor) owns, per ADR-0123 Non-Goals: RBAC, escalation policy, acceptance mechanics, **replay authorisation**, **replay outcome governance** (which of Same/New/Replacement/Branched/Updated applies when — F6-OQ4), registry governance for Reasoning Goals and Strategies (F6-OQ1 residue). Also absorbs F5-OQ3 (reconstitution strategies), F5-OQ4 (evolution governance actors), F5-OQ5 (materialisation policies).
- **CAND-0143** — Persistence and Recovery (concept-grade): event record persistence mechanics.
- **CAND-0144** — Operational Durability (concept-grade): snapshot/durability mechanics.
- **AUTH commission** — role/permission/delegation *bindings* under AUTH-HOLD-01's hold rules.

## Unowned and undefined (recorded, no successor may assume them)

- **F6-FC1…FC8** (ADR-0123 D10, verbatim "remain recorded, unowned and undefined"): Reasoning Goal standard library · provider framework · human understanding workflows · replay infrastructure · cross-mesh understanding · understanding security boundaries · cost optimisation · persona/scena integration.
- **F4-OQ4 (Paradigm) and F4-FC4 (Chord)** — deliberately deferred by ADR-0121.
- **F8-OQ3 remainder** — collection eventing (deferred at ADR-0125 ratification).
- **ED-32 / F10-OQ1 / F11-OQ2 / F:13** — Chorais↔Lattice bridge realisation.
- **DF-A** — Distributed Fabric Foundations ADR, named venue for fabric-identity semantics (ADR-0133 D6).

# Part B — Candidate-level items not ratified or promoted

## F:4 perspective-model.md — Candidate Findings

| Item | Content | Note |
|---|---|---|
| **F:4.6** Compound Lens Composition | Composition model detail; **Protected sub-portions** (vocabulary/relationship/goals protected) | Ordering + composition modes ratified via ADR-0121; the protected-portion mechanics are candidate only |
| **F:4.7** Lens Execution Semantics | **IES five adjustments** (importance scores, fact-acceptance thresholds, relationship visibility, classification preferences, vocabulary selection); lens inputs/outputs; accumulation principle | The core of your stage-1 design — candidate, awaiting promotion into Lens Execution design |
| **F:4.8** Engram Reuse, Expansion, Unpacking | Opaque/Partial/Full unpacking; rollups; merging | Candidate |
| **F:4.9** Engram Materialisation & Cache Semantics | Staleness triggers; invalidation modes (Immediate Invalidate/Mark Stale/Rebuild On Demand/Lazy Rebuild/Permanent Snapshot); reconstructable flags | Candidate — F5-OQ3's ratified classes overlap; the fuller model is candidate |
| **F:4.10** (worked examples) | The five conflict-class worked examples and mode illustrations | Classes/modes ratified (ADR-0121 D6); the worked examples are candidate |
| **F:4.11** Compound Lens Data Flow | **All four flow types** (Serial/Parallel/Federated/Rehydration); union/merge diagrams; materialised-engram cache; unpacking semantics | Candidate — flow-type *binding* is ratified at responsibility grade (ADR-0123 D10), the flow *mechanics* are not |
| **F:4.12** Lens Data Model | Lenses carry "sufficient metadata to drive deterministic Understanding behaviour and Compound Lens execution" | Candidate finding — no ratified lens schema exists |
| **F:4.13** Engram Data Model | Provenance/attribution/lineage/reconstruction metadata model | Candidate (superseded in part by AD-14-ENGRAM-1's authoritative definition) |
| **F:4.14** Understanding Flow Types | Seven selection criteria for flow choice (performance, governance, explainability, determinism, knowledge volume, lens complexity, engram reuse) | Candidate |

## F:6 understanding-model.md — responsibility-grade-with-elevation and undefined

- **Reasoning Goal schema** — candidate structure ratified (Id, Name, Version, Description, Purpose, **Prompt Preamble**, Expected Outcome, Input/Output Constraints, Governance, Scope, Lifecycle, Metadata) at responsibility grade; **complete schema + registry governance routed to CAND-0126** (F6-OQ1 partial). Note Prompt Preamble exists — relevant to your prompt-construction design.
- **Understanding Strategy** — candidate structure + flow-type binding ratified at responsibility grade; **the field semantics (Confidence Behaviour, Conflict Behaviour, Escalation Behaviour, Replay Behaviour) are undefined**, and *"the standard strategy set remains deliberately undefined and deferred (F6-FC1); no successor may assume a standard strategy exists"* (F6-OQ2 partial).
- **Determinism taxonomy** — five profiles ratified as **working taxonomy** at responsibility grade with elevation recorded; extension requires formal amendment (F6-OQ3).
- **Replay outcome classes** (Same/New/Replacement/Branched/Updated) — ratified; **outcome governance routed to CAND-0126** (F6-OQ4).
- **Understanding Providers** — execution capabilities, explicitly *not* Registry Artefacts; the provider framework itself is F6-FC2, unowned.

## Elsewhere in the shared-understanding corpus

- **F:5** — reconstitution strategy classes, evolution governance actors, materialisation policies: routed to CAND-0126, unratified.
- **F:8** — eventing remainder (F8-OQ3) deferred at ADR-0125 ratification.
- **F:10/F:11** — Mesh snapshot Visibility Class **reserved and inactive** (CAND-0135-NQ2); fabric-identity semantics deferred to DF-A.
- **ADR-0116 Addendum B** assertion structure — explicitly marked **Provisional**; the field list (incl. Perspective Confidence Profiles, Derived From, Supersedes) was promoted into D3's ratified table, but the Addendum itself remains provisional working material.
- **ADR-0123 D8 event lifecycle** — ratified at **provisional elevated** grade, amendable by formal process.
- **PSU-001…008** — platform suitability assessments, advisory only, never ratified.
- **Interview corpus** (SIG/TOP/TEN/AUTH) — all findings Draft/candidate testimony; AUTH held.

## What this means for sequencing

The dependency structure is fairly clean: **Lens Execution (your IES design) is the load-bearing gap** — Understanding Generation, Engram Production, Engram Maturity, Confidence-Aware Retrieval and Re-Evaluation all consume its outputs. And several candidate findings (F:4.7, F:4.11, F:4.12) are exactly the raw material awaiting promotion into that design — meaning the F:15 tranche would, for the first time, be *promoting* an unusually rich candidate base rather than designing from silence. The biggest true-from-scratch designs are Signal Class (ED-31/32), the Identity/Roles/Permissions bindings, and the Retired Content Plane.

Natural next question: do you want to turn the IES discussion into a candidate design artefact (F:4.7-promotion-shaped), or scope the F:15 tranche boundary first?
