# PFR2-D5 — Understanding Differential Evidence (EI-2)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

EI-2 (Understanding Differential): hold knowledge, relationships, tension and prompt materialisation constant; alter only the Discovery Output. Pass condition: understanding divergence caused by discovery. Failure condition: understanding unchanged.

## 2. Leg 01 — understanding per arm (primary EI-2 execution)

```text
=== 01-differential-discovery-base (verbatim excerpt) ===
— UNDERSTANDING (arm PF-DI1)
working set digest: 12131334d17ec22f41b5af1d90f1ba687def4508124213c6082efff5a1ac6528
result digest: 3747dfa7941a416f72c3263455f3d6da82faa2fa08edb07f7a9f569aebdbc938
document digest: 063e7044cc8558186b9bcd5777fb10941a04e1162d7f1d2a3a5761872d46f467
materialised request digest: cf2cbeb9de60aa5c35c749042f368479524552ef535a9d905ac990ebb507833b

— UNDERSTANDING (arm PF-DI2)
working set digest: 12131334d17ec22f41b5af1d90f1ba687def4508124213c6082efff5a1ac6528
result digest: 3747dfa7941a416f72c3263455f3d6da82faa2fa08edb07f7a9f569aebdbc938
document digest: 063e7044cc8558186b9bcd5777fb10941a04e1162d7f1d2a3a5761872d46f467
materialised request digest: cf2cbeb9de60aa5c35c749042f368479524552ef535a9d905ac990ebb507833b
```

Both arms — blind enumeration and the full governed discovery chain — produced byte-identical understanding results. With the EI-1 candidate differential already absent (PFR2-D4), the EI-2 pass condition is unreachable in this configuration: identical candidates feeding identical formation produce identical understanding.

## 3. EI-2 is nonetheless tested to exhaustion — the only cross-estate divergence, attributed

The battery did not stop at the unreachable pass condition. The only understanding divergence observed anywhere that was not a designed formation-input change is leg 01 (base estate) vs leg 03 (tension estate):

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== TENSION INDEPENDENCE (E5 dynamic): leg01 vs leg03 (capture headers stripped) ===
DIFFERENTIAL PRESENT — every delta line below is attributed in leg 13 (DP-2 dereference-by-effect over FA-RELATIONSHIP records; discovery candidates identical)
< result digest: 3747dfa7941a416f72c3263455f3d6da82faa2fa08edb07f7a9f569aebdbc938
> result digest: 578830f398913994cf494111d8764261cb861992d002f43072d325969451c1f9
```

Critically, the candidate digests byte-match (`9f3ae5b3…` both estates — PFR2-D4 §4), so **discovery is already exonerated before attribution begins**: the divergence cannot have flowed through the discovery output. Leg 13 identifies the actual mechanism.

## 4. Leg 13 — attribution probe: materialised request, base vs tension estate, identical declared evidence

```text
=== 13a-materialised-base-render.txt / 13b-materialised-tension-render.txt (verbatim excerpts) ===
base:    Manifest digest: 0508842a959675ef159c75f982ca3d3067d159022da0d42e25d0f2df38fba654 (4 assertion blocks, 1 relationship blocks, 0 exclusions, over 4 declared corpus references)
base:    result-digest: e41224df3026db70209362b438c3bfa8c4f86ec215ea760ccc8d57a3c3d816a2
tension: Manifest digest: 34dca94db9799fb3714dcaebdb16a1e481985fd1ad29706da194331f2033dc22 (4 assertion blocks, 7 relationship blocks, 0 exclusions, over 4 declared corpus references)
tension: result-digest: 446874e0c86c9cdf7657d345c0901c5100767c7e1afe6469a46131d773f7787c
```

Both renders declare the identical corpus references (4 declared corpus references, 0 exclusions in both). The full divergence mechanism:

```text
=== 13-attribution.txt (verbatim excerpt) ===
87a88,141
>     FA-RELATIONSHIP/rel-act-b8b6c381ac78e0bd
>         Type: Causes
>         Direction: FA-ASSERTION/asrt-sun-001 -> FA-ASSERTION/asrt-heat-001 (derived from the declared participant order — first participant to second; the contract carries no direction field, disclosed per IMPLEMENTATION-04)
>         Acceptance state: Accepted
>         Confidence: 0.90
>     FA-RELATIONSHIP/rel-con-3ccff075240ffd0c
>         Type: Contradicts
>         Acceptance state: Proposed
>         Confidence: 0.80
>         Strength: surfaced
219a364,369
>     - 'DP-2 dereference-by-effect: relationship FA-RELATIONSHIP/rel-act-b8b6c381ac78e0bd projects because both declared participants resolve within the declared corpus — type "Causes", derived direction FA-ASSERTION/asrt-sun-001 -> FA-ASSERTION/asrt-heat-001 (the contract carries no direction field; the derivation is disclosed), acceptance state "Accepted", confidence "0.90", strength "strong"'
>     - 'DP-2 dereference-by-effect: relationship FA-RELATIONSHIP/rel-con-3ccff075240ffd0c projects because both declared participants resolve within the declared corpus — type "Contradicts", derived direction FA-ASSERTION/asrt-sun-001 -> FA-ASSERTION/asrt-heat-001 (the contract carries no direction field; the derivation is disclosed), acceptance state "Proposed", confidence "0.80", strength "surfaced"'
```

**Attribution complete:** the entire cross-estate divergence is the DP-2 dereference-by-effect projection of the tension estate's seven FA-RELATIONSHIP records (versus base's one) into the declared evidence — the pre-existing, separately proven IMPLEMENTATION-04 Relationship Influence channel operating through Synaptic. Discovery played no part: candidates were identical, and the divergence enters through evidence dereference, not discovery output. This simultaneously discharges EI-3 attribution for the only observed divergence.

## 5. Instrument sensitivity controls (the battery can detect differences)

A null result is only meaningful if the instrument demonstrably detects differences. Two controls:

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== INSTRUMENT SENSITIVITY: leg06b vs leg07 (identical evidence, differing corpus) ===
CONTENT-IDENTICAL (headers stripped) — understanding is insensitive to unreferenced corpus membership:
  the corpus delta (asrt-flow-001 present/absent) enters understanding only via declared-evidence dereference
  (DP-2), consistent with the leg-13 attribution mechanism. Not a control failure:
--- leg06 vs leg07 (evidence-set change):
DIFFERENT (headers stripped) — evidence-set membership changes understanding formation (primary instrument-sensitivity control holds)
```

- **Primary control holds:** changing evidence-set membership (4-id vs 3-id) changes the understanding result (leg 06 vs 07, 22 content delta lines). The instrument is sensitive.
- **Corpus-membership finding (informative, not a failure):** with identical declared evidence, base vs reduced estate produce content-identical understanding (leg 06b vs 07). Corpus membership outside the declared evidence does not enter formation — it enters only through dereference of declared evidence, which is precisely the leg-13 attribution mechanism. This strengthens the causal model: the dereference channel is the *only* route by which estate composition affects understanding.

## 6. Tension disclosure invariance (E5, formation surface of record)

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== TENSION DISCLOSURE INVARIANCE: leg08 vs leg09 (TENSION CONTEXT stripped, capture headers stripped) ===
BYTE-IDENTICAL after TENSION CONTEXT strip — disclosure is the ONLY delta
```

The disclosed block (leg 09 verbatim):

```text
TENSION CONTEXT (advisory disclosure — informational only, never a decision input; ADR-0160 / TI-5A / TDI-PD-5)
scope: fa-assertion|asrt-heat-001->fa-assertion|asrt-sun-001
assessment: HIGH
driver: contradiction
driver: support-opposition-balance
advisory status: informational only
estate writes: none — the Synthesis Service wrote nothing to the estate (TD-SYN-5; ENG-4/ENG-5: persistence is Lattice's, preservation Iceberg's)
```

Tension disclosure appears in materialisation and alters nothing else — consistent with the ratified advisory doctrine and with the dispositive statement that tension consumption is integration, not influence (NE-4).

## 7. EI-2 verdict

**EI-2 pass condition not met for Discovery.** Identical discovery output produced identical understanding in every same-estate comparison; the sole cross-estate divergence is fully attributed to the DP-2 relationship-dereference channel, not to discovery. Understanding formation is sensitive to its declared inputs (control holds) and insensitive to unreferenced corpus membership and to tension disclosure.

## 8. Non-evidence discipline audit

No claim rests on NE-1..NE-4. The attribution rests on executed dereference evidence (leg 13), not on ordering, metadata, quantity, or tension-consumption observations.
