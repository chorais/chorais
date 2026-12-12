# P3-D4 — Synaptic Surface Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Do the Synaptic operator surfaces of record (Relate, Contradictions, Explain, Trace, Relationship Impact) keep provenance and lineage visibility complete (P3-4), and are any parity gaps closed without amending the governed write plane?

## 2. Surfaces assessed

Assessed against `cmd/lattice/synaptic.go` (command surface) and the new SDK closure `sdk/synaptic.go` (this commission).

| P3-4 surface | Command surface | SDK surface | Assessment |
|---|---|---|---|
| Relate | `synaptic relate` | — (doctrinal posture) | Governed write plane: candidate → assertion → governance review → accepted relationship of record. Remains CLI stewardship surface only (SDK-C2 governance gate; AC-SDK-R7). |
| Contradictions | `synaptic contradictions [-impact]` | `RelationshipContradictions(withImpact)` | **Closed by this commission**; contradiction entities + impact assessment keyed identically to the command surface |
| Explain | `synaptic relationship-explain` | `RelationshipExplain()` | **Closed by this commission**; full provenance/authority/behaviour/metadata disclosure mirrored field-for-field (WSG-SYNP6) |
| Trace | `synaptic relationship-trace` | `RelationshipTrace()` | **Closed by this commission**; promotion chain Relationship → Decision → Assertion → Candidate → Evidence → Source; missing links disclosed, never fabricated (A1 AC-11) |
| Relationship Impact | `synaptic supports / corroborates / relationship-impact` | — | Refused future-candidate surfaces of record (DESIGN-05 disposition §11): the command surface itself declines these verbs; no SDK mirror is possible or warranted against a refused surface |

## 3. Provenance and lineage verification

- **F4.1** The SDK `Relationship` mirror carries all sixteen contract fields of the FA-RELATIONSHIP surface — including Provenance, Authority, Behaviour, PerspectiveContext, DerivedFrom and Contradictions — field-for-field, nil-preserving. Nothing is elided, nothing is fabricated (WSG-SYNP6).
- **F4.2** Contradiction impact assessment is keyed by the entity's FA-RELATIONSHIP identifier on both surfaces; an entity with no dependent records discloses an empty impact set, never a silent omission (A1 CE-6).
- **F4.3** The contradiction recipe exercised in acceptance (trusted `Causes` auto-accept, then trusted `Does-Not-Cause` escalation surfacing the Logical contradiction entity of record) is the certified TestTIT15 posture; the SDK surfaces the identical entity identity and `conflict_type` the CLI discloses.
- **F4.4** The SDK write-plane refusal holds: no SDK relate path exists, compile-time and runtime. The governed write plane's stewardship ownership is unchanged.

## 4. Gaps requiring closure

The three read-plane SDK gaps (Contradictions, Explain, Trace) were **closed by this commission** via `sdk/synaptic.go` with CLI-parity acceptance tests (`sdk/synaptic_test.go`). The relationship-impact verb family is a refused surface of record — disclosed, not a gap.

## 5. Determination

Synaptic operator surfaces: **COMPLETE — provenance and lineage visibility complete; write-plane stewardship untouched.**
