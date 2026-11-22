# ECOS-F:6:V-01 D-3 — Query Reality Validation Report

Work unit ECOS-F:6:V-01. Deliverable D-3: adversarial challenge to
**B-9 Query reality** (VV-3; AC-3). The review specifically searched
for stub semantics, partial semantics and unreachable operators.
Status: Submitted for Authority Acceptance Determination (no
self-acceptance).

## 1. Operator census (stub hunt)

Direct reading of `internal/query/request.go`, `Filter.matches`
(L106–137): every ratified IA-04 §6 operator carries real evaluation
logic against the realised view:

`=` `!=` `~=` `^=` `$=` `>` `>=` `<` `<=` `in` — plus a terminal
fail-closed default branch rejecting any operator outside the closed
set (`E-UNKNOWN-OPERATOR`). **No operator is a stub, no operator is
partially realised, no operator is unreachable.**

## 2. Runtime reachability (production CLI)

4 query shapes × 3 providers, fresh process each, all exit 0:

| Shape | Probe | Outcome |
|---|---|---|
| `as: records` | q-pos | byte-identical × 3 |
| records + conjunctive `where` filter | q-pos-filter | byte-identical × 3 |
| records + `in` set operator | q-pos-in | byte-identical × 3 |
| `as: payloads` + `sort` + `limit` | q-pos-full | byte-identical × 3 |
| `as: count` (trust posture class) | q-posture-count | byte-identical × 3 |

`capabilities` and `enumerate` also executed × 3; outputs byte-identical
(caps differs only in the `PROVIDER:` header line — a declaration of
provider identity, not a behavioural divergence).

## 3. Fail-closed battery (success-shaped-failure hunt)

11 distinct contracted failure surfaces exercised through the
production CLI, every one exit 1 with contracted, content-free error
text; error stderr byte-identical × 3 providers (filesystem / sqlite /
postgres) for the registry, boolean and malformed probes:

| Surface | Trigger | Contracted outcome |
|---|---|---|
| E-UNKNOWN-FIELD | unknown section; unknown scope key; unknown FROM class | rejected |
| E-BOOLEAN-OPERATOR | IA-04 §5.3 disallowed boolean composition | rejected |
| E-UNKNOWN-OPERATOR | operator outside the §6 closed set | rejected |
| E-REGISTRY-SURFACE | `from: chorais://lattice` / `plugins://all` (§16) | rejected — registry-mode FROM recognised but fail-closed; no registry capability advertised (§18.3) |
| E-DUPLICATE-KEY | duplicate request key | rejected |
| E-MALFORMED-VALUE | value parse failure; unsafe `../` path traversal | rejected |
| E-ENVELOPE | empty request document | rejected |
| unknown provider | `-provider unknown` | exit 1 refusal (re-verified with a clean exit-code capture after an initial head-pipe artifact polluted `$?`) |

## 4. FROM resolution semantics (§3)

`resolveFromTarget` (request.go L322+): plain register class IDs are
admitted against the register-declared field surface (all 42 classes,
including FB-* governance-bridge classes); knowledge schemes
(`<scheme>://**|*`) resolve through the register-derived `classScheme`
map (drift-proof, never hardcoded); registry schemes are recognised and
fail-closed; knowledge paths other than `**`/`*` are rejected (the
provider estate is flat).

**OBS-V01-A (recorded)**: an early probe observation recorded
`enumerated: 0` for a query against `FB-TRUST-POSTURE-RECORD` while
`enumerate` returned 1 record. After restoration of the probe record
file, the same query returns `enumerated: 1 / visibility denied: 1 /
count: 0` and the observation was **unreproducible with the record
present**. The initial reading is attributed to probe sequencing (the
record file had been moved during staleness probing before the
observation was pinned), not to runtime behaviour. The superseding
evidence is itself doctrine-positive: enumeration tracks store state at
access and the visibility gate denies uniformly (D-4). Disposition:
RESOLVED — probe artefact, not a runtime finding.

## 5. Determination

Query behaviour is real, complete and executable. Determination VD-3
(Query Real) is carried in D-7/D-8.
