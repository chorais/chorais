# FCQR Candidate — ECOS-G Interpolation Reference Semantics (CAND-ECOS-G-INTERP-01)

> Record type: FCQR underlying record.
> Status: **ENTERED — FCQR Stream H, register ID ECOSG-FC-01 (2026-12-16)**.
> Candidate designation during authoring: CAND-ECOS-G-INTERP-01 (superseded
> by the register ID assigned at entry).
> Recorded: 2026-12-16. Entered: 2026-12-16.
> This record confers **no implementation authority**. Register entry,
> prioritisation and disposition authority rest with the ECOS-G successor
> authority and the FCQR mutation rules
> (`.fugue/future/fcqr/INDEX.md` §Change Rules — "new items enter by
> authority act").

## 1. Authority directions (verbatim, 2026-12-16)

> "ok lets put this in as a potential fcqr for ECOS-G - where we're dealing
> with content providers - I think this is likely to be the best candidate
> area to look at adding ordinal and richer interpolation semantics, and
> possibly even a parser change away from a simple 'string with special
> characters'"

Filed verbatim per faithful-reproduction discipline. The first direction
establishes the candidate's existence and destination; it does not open
ECOS-G, commission implementation, or amend the FCQR register.

## 2. Concern statement

Chord's interpolation/reference mechanism is currently a thin lexical
string-with-special-characters facility: dotted reference paths into
mapping-shaped values, a pipe-filter chain, and a legacy colon-format
suffix. Three structural limitations are recorded:

1. **No hosted structured-input surface.** Runtime `inputs.*` binding
   resolves against the authored scena metadata plus a single hosted
   `query` string only. There is no entry-point surface (CLI or
   programmatic) to pass an external JSON/YAML map as composition inputs
   (see §3, finding F-4).
2. **No ordinal/list indexing.** Dotted paths traverse mappings only, at
   every layer. A reference such as `inputs.items.0.name` is lexically
   tolerated inside interpolation content but fails resolution loudly at
   each resolver (see §3, finding F-2).
3. **No bracket (structured-segment) reference form.** A construct such as
   `a.b[1].fall` survives marker extraction (brackets pass the lexical
   regexes) but fails at the dot-splitting consumers; supporting it
   requires a bracket-aware path-expression parser across four call sites,
   a `ReferenceIR` canonical-shape decision, three traversal sites, four
   emitter round-trip surfaces, and — only for bare (non-interpolated)
   reference positions — an EBNF/parser commission (see §3, finding F-3).

ECOS-G (Knowledge & Content Providers — Provider Integration, Confluence,
Git, RAG, Retrieval, Content Acquisition, Provider Governance;
`AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01.md` §"ECOS-G — Knowledge
& Content Providers") is the strongest candidate destination: content
providers natively produce structured JSON/YAML payloads, and binding
provider content into compositions requires precisely the capabilities
absent above — hosted structured inputs, deep dotted access, and list
indexing — plus, plausibly, richer reference semantics beyond
string-special-character interpolation.

## 3. State-of-play findings (evidence base, verified 2026-12-16)

All findings below are facts established by direct code and specification
evidence in the chorais repository at the recorded date.

**F-1 — Dotted traversal into nested maps is supported and fail-loud, at
both layers.**
- Static: `chord/ir/effective_builder.py` `_resolve_reference` /
  `_resolve_path_in_value` (L1610–1641) traverse `MapIR.entries`
  segment-by-segment against authored assembly inputs; unknown segments
  raise `UnknownReferenceResolutionError`.
- Runtime: `chorais/chorais/runtime/stage_executor.py`
  `_ws3a_resolve_reference` root `inputs` (L4220–4224) resolves against
  `context.initial_payload` via `_lookup_path` (L4950–4959), mappings only,
  fail-loud (`binding.reference.unresolved_path`).

**F-2 — Ordinal indexes are unsupported at every layer.**
- Grammar: `spec/chord.ebnf` `ReferencePart ::= Identifier | KeyWord`
  (L60–63) — numeric segments are not expressible in authored bare
  references (`NUMBER_LITERAL` is not a `ReferencePart`).
- Static: `_resolve_path_in_value` raises `ReferenceToNonValueError` on
  reaching a `ListIR` (MapIR-only traversal).
- Runtime: `_lookup_path` returns `None` when the current value is a list
  → `binding.reference.unresolved_path`.
- Filter chain: the thirteen builtins (`chord/ir/filter_registry.py`
  L149–165: upper, lower, trim, replace, json, indent, split, join,
  regex_match, regex_replace, regex_extract, regex_findall, length)
  include no element-access/index filter.
- Note: inside `${...}`/`{{...}}` content a numeric segment passes parsing
  (interpolation is lexical, C-2) and fails only at resolution — fail-loud,
  not silent.

**F-3 — Bracket notation change map (if adopted).**
- Marker extraction already tolerates brackets:
  `chord/ir/builder.py` L2978 (`r'\$\{([^}]*?)\}|\{\{([^}]*?)\}\}'`) and
  `chorais/runtime/stage_executor.py` L143
  (`r"\$\{([^{}]*)\}|\{\{([^{}]*)\}\}"`).
- Required changes: bracket-aware path-expression parser replacing
  dot-splitting at `chord/ir/builder.py` `_parse_reference` (L3366),
  `chord/ir/effective_builder.py` `_parse_reference_expression` (L1798),
  `stage_executor.py` `_ws3a_resolve_reference` (L4166), and segment-aware
  base-segment handling in `_ws3c_parse_marker_content` (L361); a
  `ReferenceIR` canonical-shape decision (`path: list[str]`,
  `chord/ir/types.py` L119; normalisation contract requires canonical-shape
  preservation); list-index traversal in `_resolve_path_in_value`,
  `_try_resolve_static_reference_value` (L1964 — duplicate inline
  MapIR-only loop) and `_lookup_path`; round-trip rendering agreement across
  `chord/emitter/interpolated_string.py` `_emit_interpolation` (L59–74),
  `chord/emitter/common.py` `_render_interpolated_string`,
  `chorais/scena/ast.py` `_render_interpolation_part` and
  `chorais/runtime/hydration.py` `_render_interpolation_part` (the latter
  two under the WS3-A AD-2 byte-identical silent-serialisation contract).
- Grammar/EBNF change is required **only** for bare (non-interpolated)
  reference positions; interpolation content is lexical (C-2,
  `spec/chord.ebnf` L99–103) and would not require it. Heredoc
  interpolation reference nodes are parser-emitted
  (`chord/ir/builder.py` L3319–3338) and would need grammar support
  regardless. `tree-sitter-chord` would need a matching amendment.

**F-4 — No hosted structured-input surface exists.**
- CLI: `chord/cli.py` `run` accepts only path/encoding/no_color/output
  (L107–128); no `--inputs`, `--payload` or `--query` flag.
- Programmatic: `chord/bootstrap/run_chord.py` `run_chord_source` carries a
  single hosted input `query: str`, injected as `inputs.query` (WS3-A
  AD-16, L715–726, strictly additive, authored-wins).
- Runtime binding environment: `initial_payload = dict(scena_metadata)`
  (`_to_persona_runtime_context`, L476) — authored scena metadata plus
  AD-16 `query`. Governance is read from
  `initial_payload['metadata']['governance']` (`stage_executor.py`
  L1075–1083), so any payload-injection design must preserve authored-wins
  precedence over `metadata`.
- Static-interpolation environment is distinct: authored assembly `inputs`
  block (`AssemblyInputsField ::= "inputs" Map`, `spec/chord.ebnf` L701)
  resolved at build time; an external payload binds only at the WS3-A
  runtime layer unless both environments are unified by design.
- Secondary effects if hosted inputs are added: correlation_id and
  randomness_seed derive from an `initial_payload` hash
  (`chorais/runtime/context.py` L856–873); declared-vs-supplied input
  consistency is unenforced (the runtime does not validate `inputs.*`
  keys against the authored assembly INPUTS block).

## 4. Routing qualifications

- **WS-3 contract precedence.** The interpolation/binding mechanism is the
  accepted WS-3 (Data Flow, Interpolation and Memory) surface, with
  mandatory obligations C-8a (resolution contract, binding environment,
  precedence, missing-reference behaviour) and C-8b (result-binding
  contract) recorded in the FCQR Stream G. Any ECOS-G interpolation work
  **must consume the accepted WS-3 result-binding and resolution
  contracts** and must not introduce an independent binding or
  interpolation mechanism — the WS-3→WS-5 sequencing determination states
  this precedence for WS-5, and the same discipline is proposed here for
  ECOS-G (`FCQR-CURRENT-STATE.md` Addendum, WS-3→WS-5 sequencing;
  `INDEX.md` Stream G rows C-8a/C-8b).
- **Adjacent concern, not duplication.** RC-WS3C-2 (quoted filter
  arguments not authorable in Chord string literals — same
  "string with special characters" authoring limitation family) and the
  interpolation-format/escaping territory are related; the proposed ECOS-G
  concern should cite them by reference, and any language-level change
  (bracket segments in bare references, escaping, alternative literal
  forms) belongs to the separately-commissioned Chord language-evolution
  path (G4-first amendment, EBNF equivalence, parser-regression controls)
  per the RC-WS3C-2 routing.
- **ECOS-J consultation.** Where execution-contract formalisation is
  affected, ECOS-J (Plugin Formalisation) consultation applies per the
  standing Stream G routing conventions.
- **ECOS status.** ECOS is OPEN · DORMANT; ECOS-G is NOT OPENED
  (`ALPHA-DEMO/programme-charter.md` §2; CT-1 reconciliation record).
  Opening ECOS-G and any subsequent commissioning are separate authority
  acts. This candidate neither opens ECOS-G nor presumes its opening.

## 5. Register row (draft adopted as **ECOSG-FC-01**, FCQR Stream H, by authority direction 2026-12-16)

| Field | Draft value |
|---|---|
| ID | **ECOSG-FC-01** (assigned by the entering authority direction, 2026-12-16) |
| Type | FC |
| Origin | Authority direction 2026-12-16 (verbatim in `FCQR-CANDIDATE-ECOS-G-INTERPOLATION-SEMANTICS-01.md` §1); investigation F-1..F-4 §3 |
| Description | Richer interpolation reference semantics for structured provider content — hosted JSON/YAML structured-input carriage at the canonical entry points; ordinal/list-index access in reference paths (dotted or bracket form); possible evolution of the reference-expression mechanism beyond the lexical string-with-special-characters form (bracket-aware path parser, `ReferenceIR` segment-shape decision, EBNF/parser amendment for bare references). Must consume the accepted WS-3 binding/resolution contracts; no independent mechanism. |
| Priority | Not recorded (for prioritisation review) |
| Destination | ECOS-G (Knowledge & Content Providers) — Chord language evolution consultation per RC-WS3C-2 routing; ECOS-J consultation where execution contracts are affected |
| Underlying record | `FCQR-CANDIDATE-ECOS-G-INTERPOLATION-SEMANTICS-01.md` (this record) |

## 6. Disposition statement

- This record is a **catalogue position only**. It creates no work unit,
  opens no tranche, lifts no standing pause, and grants no implementation
  authority.
- The record has ENTERED the FCQR register (Stream H, ECOSG-FC-01) by
  authority direction 2026-12-16. Entry confers no implementation
  authority: prioritisation, commissioning and disposition rest with the
  ECOS-G successor authority (once opened) and the FCQR mutation rules.
- The state-of-play findings in §3 are current as of 2026-12-16 against
  the chorais repository state on that date; re-verification is required
  before any commissioning consumes them.

## 7. Entering authority direction (verbatim, 2026-12-16)

> "1) You are authorised to formally enter this into the FCQR INDEX
> 2) I thik it would be better to handle this at a single point so
> hosted-inputs (F-4) is better to be done at the same time"

Filed verbatim per faithful-reproduction discipline. Effects of this
direction, as executed:

1. The candidate record is formally entered into the FCQR INDEX as
   register item **ECOSG-FC-01**, FCQR **Stream H — ECOS Successor
   Programme Concerns** (`INDEX.md` Stream H), by authority direction per
   change rule 2. The register ID ECOSG-FC-01 supersedes the candidate
   designation CAND-ECOS-G-INTERP-01.
2. Hosted structured-input carriage (finding F-4) is **consolidated into
   the same single-point concern** — no separate register row for
   hosted-inputs. ECOSG-FC-01 deliberately covers (a) hosted
   structured-input carriage, (b) ordinal/list-index access and bracket
   reference form, and (c) possible evolution of the reference-expression
   mechanism, as one concern handled at a single point.

This direction does not open ECOS-G (ECOS remains OPEN · DORMANT;
ECOS-G/H/I/J NOT OPENED; no DORMANT → ACTIVE edge), does not commission
implementation, does not authorise EBNF/parser amendment work (that
remains separately commissioned per the G4-first language-evolution
path), and does not consume any dormancy record.
