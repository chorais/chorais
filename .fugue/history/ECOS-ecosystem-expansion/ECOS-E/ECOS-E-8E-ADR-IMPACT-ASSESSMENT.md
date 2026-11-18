# ECOS-E:8E — ADR Impact Assessment

Tranche: ECOS-E:8E
Status: Advisory — awaiting authority closure
Scope: ADR-0107…0113 (the Memory Governance Set) — assessed against implementation realities determined by this tranche

## 1. Standard applied

The commission states: "Implementation convenience alone is not sufficient
justification for ADR modification." Each ADR is assessed against the
implementation architecture determined across the E:8E reports for: (a)
conflict with ratified content, (b) ambiguity requiring clarification, (c)
capability extension anticipated by the ADR, (d) supersession pressure.

## 2. Per-ADR assessment

**ADR-0107 (Memory Layer Separation) — No ADR action.**
The boundary implementation report realises the ratified three-surface model
(Execution Memory → Memory Boundary → Provider Memory) literally; no
conflict, no gap. PF-MEM-002 (spaces only in Provider Memory) is honoured —
execution-private persistence uses an execution-private partition, not a
space.

**ADR-0108 (Execution Memory Contract) — No ADR action.**
`DefaultMemoryAdapter`/`InMemoryBackend` are untouched by the plan; scopes
remain the L-3 layer; execution persistence is implemented as a *runtime*
facility (ADR-0108-compliant), not a provider.

**ADR-0109 (Provider Memory Contract) — No ADR action.**
The delete/TTL capability extensions are additions *within* the contract's
capability mechanism (`capabilities()` map, protocol members), context-free
by construction. The Ratification Act's Additional Clarification already
interprets this exact case: "provider capabilities may expand without
expanding provider semantics… This clarification is interpretative and does
not amend ADR-0109, ADR-0110 or ADR-0113." Protocol evolution is therefore
governed by existing ratified text plus the clarification — an ADR amendment
is unnecessary. Recommendation: record the concrete protocol surface
(`delete`, `delete_json`, `supports_delete`) in the FC-004B provider
documentation standards rather than the ADR corpus.

**ADR-0110 (Memory Boundary Layer) — No ADR action.**
The implementation places the boundary in its own module
(`chorais/memory_boundary.py`), satisfying the ADR's requirement that
boundary concerns not remain embedded inside Provider Memory. Promotion/
persistence/restoration/translation/attribution/identity-carriage map
one-to-one onto the ADR's enumerated responsibilities.

**ADR-0111 (Identity Carriage Model) — No ADR action.**
The reserved-key namespacing (`chorais.` prefix) is the ADR's own follow-on
consideration ("Reserved-key namespacing and documentation alignment belong
with the provider configuration documentation surface") — implementation,
not amendment. Backward-compatibility treatment (absent keys tolerated)
implements the ADR's compatibility-note requirement.

**ADR-0112 (Memory Space Topology) — No ADR action.**
L-1/L-2/L-3, space-name derivation, one-level composition as declared view,
default-deny grants: all implemented as ratified. The optional `namespace`
declaration key is an L-1 configuration surface, not a topology change.

**ADR-0113 (Memory Lifecycle, Persistence & Recovery Model) — No ADR
action.**
Lifecycle taxonomy, policy/mechanics split, deletion-fact provenance
(four-fact tombstone), continuity derivation, and identity allocation are
implemented verbatim. Replay-as-selection (never resurrection) is honoured
by the `restore(replay=True)` design.

## 3. Conclusion

**No ADR clarification, extension, supersession, or creation is
recommended.** The ratified set fully constrains the implementation; every
implementation discovery fit inside ratified text or the Ratification Act's
interpretative clarification. Two documentation-surface duties are noted for
the FC-004B standards (reserved-key namespacing; delete-capability
convention) — these are documentation acts, not ADR acts.
