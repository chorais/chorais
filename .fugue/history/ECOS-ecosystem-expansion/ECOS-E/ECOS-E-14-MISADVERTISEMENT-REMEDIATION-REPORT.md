# ECOS-E:14 — Misadvertisement Remediation Report

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E14-3 Misadvertisement Remediation. Every standing misadvertisement
finding is dispositioned: **Remediate / Validate / Retire / Reaffirm**,
with evidence. No governance trust assignment is performed; verification
states follow the E:10 evidence model.

## Standing finding 1 — INV-9-6 (Faiss `index: "faiss-compatible"`)

**E:10 finding:** Faiss declared `index: "faiss-compatible"` while
containing no faiss import — a pure in-process brute-force cosine index
over dictionaries. Misadvertised.

**Remediation (E-S):** `chorais/memory/backends/faiss_vector_memory.py`
`capabilities()`:

```python
"index": "in-process-brute-force-cosine",
"continuity_class": "execution-only",
```

- The declaration now states the **implemented mechanics**.
- The honest continuity class is declared (`execution-only` — the
  ephemeral, in-process reality).
- `supports_delete: True` added (delete mechanics exist; ADR-0114
  Determination 5 — deletion meaning stays boundary-owned).
- The old claim survives only inside the explanatory remediation comment;
  no live (non-comment) source line carries it.

**Validation (E-T):** `test_ma_1_ma_3_fiass_compatible_finding_remediated`
asserts no `import faiss`, no live `faiss-compatible` claim, and the
remediated claim present; the TA delta test pins
`index == "in-process-brute-force-cosine"`.

**Disposition: REMEDIATED + VALIDATED.**

## Standing finding 2 — INV-9-7 adjacent (Redis/Qdrant persistence claims)

**E:10 finding:** Redis `persistence: "configurable"` and Qdrant
`persistence: "durable"` were Unverified — no E-D (deployment) or E-O
(operational) evidence existed.

**Disposition: REAFFIRMED — Unverified, evidence-gated.**

- The claims are honest **Class C declarative facts** (storage behaviour
  self-descriptions); removing or weakening them would destroy truthful
  provider self-description.
- Their remediation path is **evidential, not declarative**: elevation
  requires deployment/operational evidence production, which is outside
  E:14's corrective scope and outside ECOS-E ownership (trust evaluation
  remains a GOV concern per the E:10 Governance Integration determination).
- E-T evidence pins the claims' continuation
  (`test_ma_4_ma_5_persistence_claims_reaffirmed_as_unverified_not_removed`).

## Standing finding 3 — derived-property advertisement (ADR-0114 Det 6)

**Assessment:** a full-provider sweep finds **zero** providers declaring
`replay_survivable` or `supports_replay_survivable` (machine-verified,
`test_ma_2_no_provider_declares_derived_properties`, parametrised over all
six). The E:12 projection's `E12-CP-001` violation diagnostic remains the
standing loud safeguard; no provider trips it.

**Disposition: NONE PRESENT — safeguard validated holding.**

## Standing finding 4 — INV-9-8 adjacent (Redis/Qdrant json-CRUD absence)

**E:10 finding:** Redis/Qdrant expose no JSON CRUD (no `write_json`,
`read_json`, `search_json`, `delete_json`).

**Disposition: ACCEPTED — honest absence.**

- Neither provider declares `supports_json_crud` or `supports_delete`;
  absence of declaration and absence of mechanics agree.
- The *hazard* component of INV-9-8 (the `MemoryRuntime.read_json`
  fallback returning a wrong key's value when filters are ignored) is
  remediated separately — see the Runtime Alignment Findings Report.

## Standing finding 5 — INV-E13-5 (file provider mechanics-without-declaration)

**E:11/E:13 finding:** the file provider's `delete_json` existed without a
`supports_delete` declaration; consumption failed loudly both ways.

**Remediation (E-S):** `tests/memory/file_persistent_memory_provider.py`
now declares `supports_delete: True` (with the ADR-0114 Determination 5
boundary-ownership comment).

**Validation (E-T):** delete consumption against the file provider now
succeeds with explicit, observable outcomes
(`test_fin_3_fiass_delete_consumption_explicit_outcome`; census rule
`test_ma_5_delete_declaration_now_matches_mechanics_everywhere`).
The E:13 tests that pinned the loud-absence shape were repointed to a
dedicated `DeleteMechanicsWithoutDeclarationBackend` stub, preserving their
original intent.

**Disposition: REMEDIATED + VALIDATED.**

## Summary matrix

| Finding | Subject | E:14 disposition |
|---|---|---|
| INV-9-6 | Faiss index claim | **Remediated + Validated** |
| INV-9-7 (adjacent) | Redis/Qdrant persistence claims | **Reaffirmed Unverified** (evidence-gated) |
| Derived advertisement | all providers | **None present** |
| INV-9-8 (declaration leg) | Redis/Qdrant json-CRUD absence | **Accepted** (honest absence) |
| INV-E13-5 | File provider delete declaration | **Remediated + Validated** |

## Determinations

1. No misadvertisement remains in the declared provider corpus.
2. Two findings are correctly evidential rather than declarative and are
   reaffirmed pending future evidence production.
3. All remediations are Class B declaration additions or Class C fact
   corrections — no capability-model, vocabulary or ADR changes.
