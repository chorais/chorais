# WSG-C2 — Knowledge Exchange Canonical Example (EX-EXCH)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§5 EX-EXCH; §11 WSG-C2)
> Carry-forward of record: CF-WSG-2 EX-EXCH (R-17-6) — now EXECUTED
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G canonical example (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — WALKTHROUGH VERIFIED BY RUNTIME EXECUTION · ACCEPTED — CANONICAL KNOWLEDGE EXCHANGE EXAMPLE OF RECORD (CANONICAL-01-DISPOSITION-01 §3, 2026-12-10)
> Builds directly upon accepted OUV-4 / Model-1 Exchange Fabric evidence (commission §5).
> Validation: every command in §4–§6 was executed in `/tmp/exch-demo`; quoted outputs are real.

## 0. How to read this document

No RTM, CEM, verification packs or programme-history knowledge required
(AC-WSG-C10). Runtime distinction (R-17-5; commission §8):

| Runtime | Tool | Role in this example |
|---|---|---|
| Reference Runtime | `cmd/lrv` | Not used here — exchange is an operational fabric |
| Operational Runtime | `cmd/lattice`, `cmd/lattice-exchange` | The entirety of this example |
| Application Runtime | *(none yet)* | Future (WSG-D5 P5, deferred) |

## 1. Purpose and question (commission §5)

**Purpose:** explain governed knowledge exchange between stewards.
**Question:** *How does knowledge move without losing provenance?*

## 2. Canonical explanation — "How does knowledge move without losing provenance?"

Two independent knowledge fabrics — two teams, two organisations, two
deployment domains — each own their own knowledge. When one steward sends
knowledge to another, three rules make the transfer trustworthy:

1. **Governance before connectivity.** Exchange is governed before it is
   connected; topology alone never grants access
   (`ECOS-F/shared-understanding/knowledge-exchange-model.md L59–84, L278–364`).
   The existence of a network path implies nothing: no visibility, no
   subscription, no exchange rights
   (`knowledge-exchange-model.md L308–324`).

2. **Provenance is extended, never replaced.** Both sides keep adding to
   the knowledge's history instead of overwriting it:
   "Imported artefacts extend provenance. Imported artefacts do not
   replace provenance" (`knowledge-exchange-model.md L688–693`). The
   destination can always answer *who created this, who received it, who
   stewards it now, how did it move* — from evidence, not from memory.

3. **The exchange point is evidence, not a workspace.** Everything written
   to an exchange point — artefacts, per-artefact exchange records, the
   manifest, the import report — is **write-once**. A second attempt to
   write the same file is refused outright. Exchange points are audit
   surfaces; audit surfaces do not get edited.

Model 1 of record is the **Intra-Mesh Multi-Lattice** fabric: multiple
lattices inside one mesh, sharing infrastructure, governance and
registry, with separate knowledge strata
(`knowledge-exchange-model.md L98–163`). `cmd/lattice-exchange` is its
realised two-participant form (`lattice:internal/exchange/exchange.go L1–33`,
"LRV2 P2 realisation of WSF-D7-OD1"), operationally validated by OUV-4 —
disposition PASS ("the Model-1 Exchange Fabric has now been validated
operationally rather than merely by implementation review",
`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-DISPOSITION-01.md L9–10, L62`).

## 3. Coverage disposition (commission §5 coverage list)

| Coverage item | Where realised | Status |
|---|---|---|
| Export | `lattice-exchange -mode export`: enumerate origin store, gate every artefact, compose exchange point | REALISED — demonstrated §4 |
| Exchange | The exchange-point directory is the transport (manifest + artefacts + exchange records) | REALISED — demonstrated §4 |
| Governance | Authority-trust gate at origin AND at import-as-received; agreement gate; acceptance/refusal recorded as real governance records | REALISED — demonstrated §4, §6 |
| Import | `-mode import`: verify digest → agreement → gate → extend provenance → persist → record | REALISED — demonstrated §4 |
| Lineage | Provenance extension keys: `origin_steward`, `exchange_record`, `exchange_agreement`, `lineage_continuation` | REALISED — demonstrated §5 |
| Replay | `replay_reference` carried on the exchange record (defaults to the manifest locator) | REALISED — demonstrated §7 |
| Stewardship | Origin steward and receiving steward named in manifest/report/governance records | REALISED — demonstrated §5 |

## 4. Operator walkthrough (VERIFIED — commands executed)

Prerequisites: the `lattice` repository; two empty directories for two
independent stores; one directory for the exchange point.

```sh
cd /path/to/lattice
go build -o /tmp/lattice ./cmd/lattice
go build -o /tmp/lx ./cmd/lattice-exchange

mkdir -p /tmp/exch-demo/{store-a,store-b,point}

# 1. Steward A creates knowledge in their own store
/tmp/lattice assertion create asrt-demo-001 \
  --provider filesystem --location /tmp/exch-demo/store-a \
  --statement "Sample stewardship knowledge prepared for governed exchange" \
  --confidence 0.9
# → CREATED FA-ASSERTION/asrt-demo-001

# 2. Steward A EXPORTS through the governance gate.
#    -class is the contract class to export (FA-ASSERTION here);
#    EVERY artefact is evaluated through the authority-trust gate at the
#    origin — refused artefacts are recorded, never silently dropped.
/tmp/lx -mode export \
  -provider filesystem -root /tmp/exch-demo/store-a \
  -class FA-ASSERTION \
  -exchange-point /tmp/exch-demo/point \
  -steward steward-a -agreement AGMT-DEMO-001
# → export complete: 1 exported, 0 refused
#    exchange point now holds: manifest.yaml (written LAST — it locates the
#    completed run), asrt-demo-001.artefact.yaml, XCHG-001.exchange.yaml
#    (carries sha256 digest, agreement reference, origin steward, mode Import,
#    alignment level 1 "Governance Equivalence", replay reference)

# 3. Transport = hand over the exchange-point directory (USB, scp, object
#    store — the point itself is the unit of transport).

# 4. Steward B IMPORTS. The receiver must present the IDENTICAL agreement
#    reference or the whole run refuses, fail closed.
/tmp/lx -mode import \
  -provider filesystem -root /tmp/exch-demo/store-b \
  -exchange-point /tmp/exch-demo/point \
  -steward steward-b -agreement AGMT-DEMO-001
# → 1 accepted, 0 refused … (agreement matched: true)
```

Note: the CLI exits 0 even when entries are *refused* — "refusals are
recorded evidence, not failures of the command" (`lattice:cmd/lattice-exchange/main.go L22–25`).
Refusals are teaching moments, not errors.

## 5. What survived the journey (VERIFIED — inspect the evidence)

```sh
# 5.1 The imported artefact in steward B's store — Authority mapping EXTENDED:
cat /tmp/exch-demo/store-b/records/FA-ASSERTION/asrt-demo-001.yaml
#   pre-existing provenance keys preserved verbatim (authority_ref, regime)
#   plus appended:
#     origin_steward: steward-a
#     exchange_record: XCHG-001…
#     exchange_agreement: AGMT-DEMO-001
#     lineage_continuation: <sha256 of the artefact AS RECEIVED>
# extendAuthority refuses to act when provenance is not genuinely declared —
# it never fabricates lineage (lattice:internal/exchange/import.go L329–375).

# 5.2 The governance record — every admission decision is a real document:
cat /tmp/exch-demo/store-b/records/FB-GOVERNANCE-RECORDS/govrec-import-XCHG-001.yaml
#   accepted → Act of Acceptance under the Visibility instrument;
#   refused  → Act of Review under the Challenge instrument.
#   Attribution: steward-b, participant "exchange-import".

# 5.3 The write-once import report:
cat /tmp/exch-demo/point/import-report.yaml
#   per-entry: integrity verdict, lineage_continuation, persisted_ref,
#   governance_record.
```

**The stewardship answer to the commission question:** after import, the
origin steward, receiving steward, transfer history and governance
history are all reconstructable from persisted evidence alone — the exact
posture OUV-4 accepted ("can be answered through evidence rather than
institutional memory", `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-DISPOSITION-01.md L109–124`).

## 6. Governance demonstrations (VERIFIED — the fabric refusing)

Three refusals a new operator should see once, so trust is earned by
observation, not assertion:

```sh
# 6.1 WRONG AGREEMENT → whole run refuses, store untouched:
/tmp/lx -mode import … -exchange-point /tmp/exch-demo/point \
  -steward steward-c -agreement AGMT-WRONG-999 -report /tmp/exch-demo/report-c.yaml
# → 0 accepted, 1 refused (agreement matched: false) — store C remains EMPTY.

# 6.2 WRITE-ONCE COLLISION → hard failure (exit 1):
/tmp/lx -mode export …   # same exchange point again
# → ET-1 exchange-write: write-once refusal … file exists   [exit 1]
#    exchange points are evidence surfaces, never mutable workspaces.

# 6.3 TAMPERED TRANSPORT (on a copied point: appended "TAMPERED" to the
#     artefact file) → integrity refusal, artefact never persisted:
# → refused XCHG-001 (integrity /): artefact digest mismatch:
#      manifest 2e1bc50c…, received 180b817e…
#    refusal recorded as a Review/Challenge governance record.
```

Practical note: importing the *same* exchange point twice needs an
explicit `-report` path — the default `import-report.yaml` is write-once.
This is the same evidence discipline applying consistently.

## 7. Replay posture (commission AC-WSG-C4)

The exchange record carries the export run's `replay_reference` — without
the flag it defaults to the manifest locator (`manifest.yaml`), which is
"the single authoritative locator for an export run"
(`lattice:cmd/lattice-exchange/main.go L46` flag;
`lattice:internal/exchange/exchange.go L87–103, L258–286`). Verified in
the demo exchange record: `replay_reference: manifest.yaml@/tmp/exch-demo/point`.
Cross-service replay — a receiving fabric re-deriving the exported
understanding from the exchange evidence — was operationally validated by
OUV-4 (behaviour OUV4-B5, acceptance AC-LRV2-48..57;
`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-01.md L80–103, L105–158`).

## 8. Developer walkthrough (VERIFIED)

1. **The package is `internal/exchange`** (module-private): export pipeline
   `exchange.go Export()` L163–288 (enumerate → gate → compose → write-once);
   import pipeline `import.go Import()/importOne()` L95–254 (digest →
   agreement → gate-as-received → extend → persist → record).
2. **The gate runs twice by design**: once at the origin before anything
   leaves, once at the receiver on the artefact *as received, before any
   extension* — "provenance may travel, trust remains local"
   (`lattice:internal/exchange/import.go L1–10, L212–216`).
3. **Extend-never-replace is enforced, not conventional**: `extendAuthority`
   preserves every pre-existing key and appends exchange lineage; refuses
   absent/malformed mappings rather than fabricating provenance (L329–375).
   This implements KEM §10 verbatim ("Imported artefacts extend provenance…
   do not replace provenance", `knowledge-exchange-model.md L688–693`).
4. **Write-once is `O_EXCL`**: `exchange.go writeOnce()` L314–327 —
   collision is an ET-1 evidence discipline failure, exit 1.
5. **Do not conflate the record families**: `docs/contracts/generated/FD-EXCHANGE-RECORDS.md`
   documents the ADR-0130 *discovery-exchange* record family (requests/
   directives/responses) — adjacent doctrine, **not** the Model-1
   `lattice-exchange` record format demonstrated here.
6. **Trust levels shape capability, governance constrains it**: trust
   levels None/Limited/Moderate/Strong/Equivalent may influence import,
   discovery, federation and mirror rights — "Trust extends capability.
   Governance constrains capability" (`knowledge-exchange-model.md L1598–1652`).

## 9. Stewardship mapping (commission §7)

| Stewardship domain | Role in this example |
|---|---|
| **Lattice** | Owns knowledge import/export — the exchange surfaces exist because this stewardship capability exists |
| **Governance Framework** | Owns the gates (authority-trust at origin and receiver), the agreement check, and the acceptance/refusal acts recorded as governance documents |
| **RegistryHub** | Owns registry change history and family/contract inspection — the exchange point, import report and governance records are the reviewable history of a transfer |
| **Iceberg** | Owns snapshot/archive/recovery stewardship — the write-once exchange point is the preservation-grade evidence surface of a transfer |
| Synaptic / Pathfinder / Synthesis | Not exercised by this demonstration (relationship/discovery/understanding generation surfaces) — recorded as not-applicable rather than forced |

## 10. Traceability register (TD-WSG-C5)

| Claim | Evidence |
|---|---|
| Governance-first exchange | `ECOS-F/shared-understanding/knowledge-exchange-model.md L59–84, L278–364, L308–324, L354–365` |
| Provenance extend-never-replace | same file L654–699, L1488–1594 (F:11.27/11.28); `lattice:internal/exchange/import.go L13–17, L219–231, L329–375` |
| Model-1 shape | `knowledge-exchange-model.md L98–163, L857–904`; `lattice:internal/exchange/exchange.go L1–33` |
| OUV-4 acceptance | `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-DISPOSITION-01.md L9–10, L44–81, L83–124, L190–212`; commission `…OUV-4-01.md L35–158` |
| Verified runtime behaviour | /tmp/exch-demo executions recorded verbatim in §4–§6 (`manifest.yaml`, `XCHG-001.exchange.yaml`, `import-report.yaml`, store-B artefact + `govrec-import-XCHG-001.yaml`, refusal reports) |
| Prior scheduling | `ECOS-F/Tranche-17-Applications-Trust/WSG-D4-DEVELOPER-SURFACE-INVENTORY.md L68–73` (CF-WSG-2 ADOPTED — BASIS REALISED) |

**Confidence Score: 88 · Level: HIGH** — single-flight end-to-end
execution with three designed refusals observed and recorded; every
quoted output is real; the record-family conflation risk is disclosed
rather than hidden.
