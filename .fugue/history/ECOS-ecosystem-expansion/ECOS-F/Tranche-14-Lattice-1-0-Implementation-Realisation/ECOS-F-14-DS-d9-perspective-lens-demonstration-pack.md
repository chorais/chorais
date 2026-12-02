# F14-DS-D9 — Perspective & Lens Demonstration Pack

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

This pack is the corpus's most important honest document: it consolidates exactly what perspectives and
lenses do — and do not — do at Register Revision 14. Commission §10 requires truth over favourable
findings; the SP-7 evidence below is the corpus's headline negative result.

## 1. What perspectives and lenses ARE today

Created through the certified lifecycle, admitted through governed registries, assigned canonical
addresses, resolvable and machine-verifiable:

```text
PERSPECTIVE: CREATED FA-PERSPECTIVE/ls7-persp-finance address perspective://ls7-persp-finance
LENS:        CREATED FA-LENS/ls1-lens-risk        address lens://ls1-lens-risk
```

- Ten perspectives and two lenses were created across the corpus (LS-1: 2+1; LS-3: 3+1; LS-4: 2;
  LS-5: 1; LS-6: 1+1; LS-7: 4).
- Each carries a purpose and a confidence value (`-confidence`), accepted at admission.
- Each is registry-discoverable as an object and addressable (`perspective://…`, `lens://…`).
- Each is immutable: update attempts are typed-refused (UPS-9).

## 2. What they DO NOT do — the SP-7 negative result

**Discovery is perspective-invariant.** The DM-1 chain ordering digest is identical before and after
perspective/lens creation in every scenario that ran the pair:

| Scenario | Digest before | Digest after | Verdict |
|---|---|---|---|
| LS-1 | `9d8dd600d84583f1fd94336d6be389471087b2fa0f04bb971b689044d50412e0` | identical | invariant |
| LS-3 | `e929d81a75180478659e591254c54084b08fb3934ad626ec92660d7fa4bbd73b` | identical | invariant |
| LS-7 | `4c12e5f7908888bf07eff578de056bc5b21830c6eeeb67fb49592160e4d1047b` | identical | invariant |

Mechanism (recovered, not invented): FA-PERSPECTIVE and FA-LENS sit **outside the ratified discovery
scope set** (content-free ECOS-F:6 Scoped Read-Path Enumeration denial — a persisted, terminal,
doctrine-shaped outcome, ADR-0126 posture) **and** are B-7 visibility-denied (content-free, counted,
never content-identified). There is no `-lens` input on `discover`. Discovery scopes are a closed set
derived from register authority; enabling perspective-scoped discovery would require an Authority
disposition — it is outside F:14 conformance scope and is **routed, not implemented**.

**Content plane:** `show`/`query`/`trace`/`inspect` on perspectives, lenses and engrams return
located-but-`VISIBILITY-DENIED` (B-7 fail-closed plane). The records exist; their content is not
readable through any CLI surface. This is the fail-closed posture doing its job — nothing is
synthesised — but it means an operator cannot yet read a perspective.

## 3. What the confidence layer DOES demonstrate (LS-4, LS-7)

Confidence is recorded and verified on documents — Canonical Confidence and per-perspective Perspective
Confidence Profiles — and perspectives carry authored confidence:

```yaml
Canonical Confidence: "0.80"
Perspective Confidence Profiles:
  aunty: "0.85"
  grandad: "0.30"
```

Recorded gap G-5: no retrieval operator selects by confidence ("get the customer definition using the
highest-confidence perspective" is not executable); discovery ordering is confidence-invariant.

## 4. Definitions-are-contextual demonstration (LS-7)

Four definitions of "customer" coexist, each discoverable and queryable:

```text
ls7-customer-finance  "A customer is any organisation that has generated revenue."
ls7-customer-sales    "A customer is any organisation with an active commercial relationship."
ls7-customer-support  "A customer is any user consuming support services."
ls7-customer-legal    "A customer is any organisation covered by contractual obligations."
```

The contextual-storage aha is demonstrated (SP-1/SP-3/SP-4). The contextual-retrieval aha (the same
question returning different answers by perspective) is not yet executable — G-1 and G-5.

## 5. Routing recommendations

- G-1 (perspective-invariant discovery): route to future Authority disposition on discovery-scope
  extension; no F:14 implementation action.
- G-7 (withheld content plane): route with the F:14:4 visibility findings; fail-closed posture is
  correct until visibility governance extends to these classes.
- G-5 (confidence-selective retrieval): route as a future capability candidate; confidence data
  foundation already exists.
