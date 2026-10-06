# M.5.4.E Response Handoff Contract — Provider Completion Metadata to Chorais

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Author | Zed (GC) |
| Date | 2026-10-05 |
| Tranche | HITL-3 / Batch M — M.5.4.E (workstream E-8) |
| Status | VALIDATED (F-3, 2026-10-06) — proposed fields confirmed implementable and sufficient from existing delegated metadata; amendments recorded in `m5s4f-response-handoff-validation.md`. Still design-only: no runtime adoption authorised. |
| Evidence basis | M.5.4.E certification corpus (672/672 pairs), D-6 truncation findings, completion-budget ownership trace |

---

## 1. Motivation (evidence-backed)

The accepted D-6 corpus (336 pairs) recorded 122 truncated responses
(`done_reason=length`, `eval_count=512`) and the M.5.4.E corpus (672 pairs
across two models) recorded 302. In every case the truncation information
existed at the bridge boundary but did not reach the Chorais-visible result
surface.

Current state (verified in the M.5.4.E roundtrip capture):

- `ProviderResponse.raw_output` (bridge-side) carries `done_reason`,
  `eval_count`, `prompt_eval_count`, `thinking`, `response`.
- `result.provider_metadata` (Chorais-side) carries `delegated`,
  `actor_reference`, `requested_provider`, `requested_model` — **no
  completion/truncation fields**.
- The response envelope `payload.outputs.provider` block carries carriage
  identity — no completion fields.

Consequence: **Chorais cannot know when provider output is incomplete.**
Truncation is currently discoverable only by out-of-band analysis of bridge
ledgers. This is the gap the contract closes.

## 2. Proposed minimum fields

| Field | Type | Authority | Source | Semantics |
| --- | --- | --- | --- | --- |
| `completion_status` | enum `complete` / `truncated` / `failed` | Host (derived) | derived from `done_reason` + budget | Host-classified completion disposition; `failed` reserved for loud-failure paths (never silent) |
| `done_reason` | string (provider-verbatim) | Provider runtime | ollama `done_reason` (`length`, `stop`, ...) | Passed through unmodified — the provider is the authority; no host rewriting |
| `truncated` | boolean | Host (derived) | `done_reason == "length"` (equivalently `completion_tokens >= completion_budget`) | The single bit Chorais needs to know output is incomplete |
| `completion_tokens` | integer | Provider runtime | `eval_count` | Tokens actually generated |
| `completion_budget` | integer | Host (configuration) | the `num_predict` value actually sent | The budget the host declared; enables budget-vs-actual comparison |
| `container_type` | string | Host (derived, optional) | output-format classification (`json`, `json-truncated`, `json-malformed`, `markdown-labelled`, `markdown-light`, `prose`) | Structural container of the output; derivation requires a runtime classifier — flagged as a design decision below |

Ownership is consistent with the ratified ownership model (M.5.4.C / G-3 /
R-C5): provider-verbatim fields are never rewritten by the host; host-derived
fields are deterministic functions of provider-verbatim plus host-known
values; the LLM is the authority for **none** of these fields.

## 3. Transport and attachment points

1. **Bridge attachment (authoritative origin):** the ProviderBackend writes
   the provider-verbatim fields (`done_reason`, `completion_tokens`) into
   `ProviderResponse.metadata` at the crossing, alongside the host-known
   `completion_budget` it sent. This is where the information already exists
   today (`raw_output`) — the contract formalises its carriage.
2. **Envelope carriage:** the delegated response envelope
   `payload.outputs.provider` block mirrors the same fields (bridge-generated
   execution metadata, R-C5 family).
3. **Chorais result surface:** the Cognition Result provider surface exposes
   the six fields to the host runtime. Chorais may then classify completion
   per its own governance rules.

## 4. Relationship to R-C5 materialisation traceability

R-C5 requires host-generated execution metadata (`materialisation_tier`,
`materialisation_version`, `materialisation_hash`) for replay/audit. The
completion metadata defined here belongs to the same traceability family but
with distinct provenance: materialisation metadata is **host-rendered
pre-provider**; completion metadata is **provider-observed post-provider**
(plus host-derived classifications). Both are recorded as execution metadata;
neither is LLM-authored. A replay record should therefore carry both groups.

## 5. Behavioural neutrality

The contract is observational. No field feeds back into weight composition,
behaviour modes, reasoning paths or output requirements. `truncated=true`
informs the host; it does not by itself authorise retry, continuation or
repair behaviour. Any such consumer behaviour is future work under separate
authority.

## 6. Design decisions flagged (not decided here)

1. **Runtime `container_type` classifier** — the M.5.4.B/D-6 container
   classifier exists only as analysis-side scripts. Attaching
   `container_type` at runtime requires a small deterministic host classifier
   (or deferral of the field). Implementation tranche decision.
2. **`completion_status` vs raw fields** — Chorais may prefer to derive
   status itself from `done_reason` + `completion_budget` rather than trust a
   bridge-derived enum. Both patterns satisfy the contract; the enum is a
   convenience.
3. **Failure-path fields** — loud-failure paths currently raise; the contract
   proposes `failed` as the reserved status for any future soft-failure
   surface. No silent-failure path is introduced or permitted.

## 7. Out of scope

Streaming adoption, retry/continuation policy, output repair, runtime
validator construction, and any behavioural consumption of these fields. All
remain under separate future authority.