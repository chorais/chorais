# ECOS-F:6:0 D-4 — Invocation Surface Definition

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-4). Establishes the execution
boundaries of the Authority-adopted Scoped Runtime Invocation Surface
(ECOS-F:6 Charter Approval Determination, Finding AP-F6-4 — scope
INCLUDED within ECOS-F:6 authority). Definition only: no production
invocation surface is constructed by this work unit (commission E-3).
Submitted for the ECOS-F:6:0 Disposition Review; no self-acceptance
occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Adopted scope | Charter §Included — Scoped Runtime Invocation Surface (C-2 adopted) |
| M-4 requirement | M4-3 — discovery and query honour consumed behaviours at runtime |
| SI-1 | `Tranche-5-Behaviour-Invariants/SUCCESSOR_INPUTS.md` — `cmd/lattice` declared placeholder; invocation-surface gap is successor-facing inheritance |
| Repository truth | `lattice/cmd/lattice/main.go` — placeholder (`func main() {}`); `cmd/semantic-matrix` — B-1 CLI precedent; behaviours B-2..B-7, B-12, X-12 execute via tests and corpus runtime gates, class-complete, not production-wired |

# 2. Owned Entry Points

| ID | Entry Point | Realisation Unit | Responsibility |
|---|---|---|---|
| INV-1 | `cmd/lattice` — discovery/query portion (discovery and query subcommands) | Future implementation unit under serial commissioning | The discovery/query CLI entry through which B-8/B-9 execute; realises the SI-1 declared placeholder **for the discovery/query portion only** |
| INV-2 | Internal runtime API — the query realisation package(s) hosting the document model, validator, and evaluation pipeline | Future implementation unit | The in-process invocation surface through which discovery/query executes; the CLI (INV-1) is a thin entry over it |

Both entry points execute the same pipeline over the same Scoped
Read-Path Enumeration; neither is privileged. The internal API is the
primary M-4 evidence surface (runtime invocation paths per FBR-2);
the CLI realises the declared placeholder.

# 3. Consumed Behaviours (invocation paths)

| Consumed | Realisation (existing) | Consumption Posture |
|---|---|---|
| B-7 visibility | `internal/behaviour/visibility.go` (VIS-EVAL-AT-ACCESS; VIS-CLASS-* fail-closed surfaces) | Visibility-gated discovery: visibility evaluated at discovery access, every access; no visibility path caching |
| B-6 trust | `internal/behaviour/trust.go` (TR-EVAL-AT-USE) | Trust posture consumed within evaluation context; Trust Never Cached — evaluated at use per evaluation |
| B-1 layer-2 semantic evaluation | `internal/semantic` Engine over CorpusView | Discovery/query evaluation executes through the realised substrate; no authority migration |
| B-12 non-mutation | ECOS-F:5 realisation | Discovery/query never mutate persisted state; sole write path is discovery-record persistence through realised validated `Persist` |
| X-12 estate policy consumption | `internal/behaviour/estate.go` | Consumed only where estate policy surfaces affect evaluation posture; no new governance authority |
| Contract validation | `internal/contract/gen` (sole validation authority) | Any discovery-record persistence validates through the generated layer; no parallel validation path |

# 4. Runtime Responsibilities

The invocation surface:

1. parses and validates query documents (IA-04 §2, §18);
2. resolves FROM search spaces through the Scoped Read-Path
   Enumeration (D-5) — nothing beyond it;
3. gates access through visibility (B-7) and consumes trust posture
   (B-6) at evaluation time;
4. evaluates through the layer-2 substrate (B-1);
5. materialises results per AS scope (IA-04 §15) with canonical
   ordering (IA-04 §13) and LIMIT (§14);
6. fails closed on every invalid input, unsupported field, ambiguity
   and unreachable state;
7. persists discovery records only through realised `Store.Persist`.

The invocation surface never:

1. grants trust or visibility (Engines Propose, Governance Decides);
2. mutates provider state (B-12) beyond discovery-record persistence;
3. caches trust or visibility outcomes;
4. touches layer-1 contracts, the generated register or Register
   Revision 11 (E-1/E-7/E-8);
5. wires invocation for behaviours beyond what discovery/query
   consumes (charter E-2/E-3).

# 5. Excluded Areas — Ownership Confirmations

| Excluded Area | Owner | Gate | Confirmation |
|---|---|---|---|
| B-2 residual invocation wiring (evolution-pipeline, mesh re-evaluation consumption); B-11 | **ECOS-F:7** | G-6 | **ECOS-F:7 OWNERSHIP PRESERVED** — no wiring constructed; the Scoped Runtime Invocation Surface covers only what M-4 requires |
| B-10 (Maturity / understanding-engram surfaces); IA-05 | **ECOS-F:8** | G-4 | **ECOS-F:8 OWNERSHIP PRESERVED** — no invocation surface constructed |
| B-13 | **ECOS-F:12** | G-8 | Excluded from ECOS-F:6 invocation wiring |
| External API/DSL packaging, platform shape, authentication, configuration/deployment forms (P-9 packaging half) | **ECOS-F:10** | PSU-001/PSU-004 | **ECOS-F:10 OWNERSHIP PRESERVED** — `cmd/lattice` realisation is a local runtime entry, not platform packaging |
| OP-1/OP-2/OP-4/OP-5 generalisation | **ECOS-F:11** | — | Confirmed at D-5 |
| Distributed discovery execution | **ECOS-F:9** | M-7 | Local/single-node only (charter E-5) |
| Synaptic IA-09 traversal | no ECOS-F:6 routing | — | Confirmed (charter E-6) |

# 6. Boundary Statement

The Scoped Runtime Invocation Surface is exactly: the discovery/query
CLI portion of the declared `cmd/lattice` placeholder (INV-1), the
internal runtime API over which it executes (INV-2), and the runtime
consumption paths M-4 requires (visibility-gated discovery, trust
posture, semantic evaluation over realised records, discovery-record
persistence). Everything else remains excluded with preserved
ownership as tabled in §5. No entry point is constructed by this work
unit; realisation authority belongs to future serial-commissioned
implementation units only.

End of D-4.
