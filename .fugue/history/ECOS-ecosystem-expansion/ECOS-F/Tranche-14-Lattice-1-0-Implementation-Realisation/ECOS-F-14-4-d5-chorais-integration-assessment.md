# ECOS-F-14-4-d5 — Chorais Integration Assessment (F14-D4-D5)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D5 (Domain A).
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Authority question: *Can Chorais operationally use Lattice as intended?*

## 1. Integration-surface inventory

| Required interaction (Domain A) | Realised surface | Evidence | Verdict |
|---|---|---|---|
| Assertion creation | CLI `lattice assertion create` (lifecycle) | SM-14-D-1: `ASSERTION: CREATED FA-ASSERTION/tranche-start-census address assertion://tranche-start-census` | YES (CLI only) |
| Assertion retrieval | `lattice assertion show` / `lattice query` | SM-14-D-1: content delivered, B-7 held | YES (CLI only) |
| Perspective retrieval | `lattice perspective show` | SM-14-D-2: record ACTIVE, **content withheld on VG-2 fail-closed plane** | PARTIAL |
| Lens retrieval | `lattice lens show` / `query` | SM-14-D-3: same fail-closed withholding | PARTIAL |
| Engram retrieval | `lattice engram show` / `trace` | SM-14-D-4: located, content VISIBILITY-DENIED | PARTIAL |
| Discovery queries | `lattice discover` (DM-1 chain) | SM-14-D-6: full chain, persisted discovery record, deterministic ordering digest | YES (CLI only; ratified scope set excludes FA-PERSPECTIVE/FA-LENS) |
| Address resolution | `lattice trace` / `query` / `inspect` / `explain` | SM-14-D-6: identity-first resolution with typed outcome legend | YES (CLI only) |
| Registry interaction | `lattice registry` (10 operations) | SM-14-D-1/D-7: families, query, envelope-conformant create | YES (CLI only) |
| Knowledge publication | CLI lifecycle commands | Create/successor/export/import estate (F:14-3 gates) | PARTIAL (CLI only; no service surface) |

## 2. Determination

**Integration viability is demonstrated at the CLI operator surface — and
only there.**

- There is no programmatic Chorais client, no service surface (no net/http
  anywhere in the codebase), no gRPC/HTTP binding. Every "Chorais → Lattice"
  interaction named in Domain A must be executed as a CLI subprocess by a
  human or shell driver.
- The CLI surface itself is complete and disciplined for the interactions it
  realises: typed outcomes, fail-closed refusals, persisted discovery
  records, deterministic digests.
- Content-plane asymmetry is the second material finding: assertions deliver
  content; perspectives, lenses and engrams are located and verifiable but
  their **content is withheld on the VG-2 fail-closed plane** (B-7 DENIED on
  show/query/trace; discovery counts the denial content-free). Chorais
  retrieving a perspective or engram through the only realised boundary
  receives an honest denial, not content.

## 3. Consequence for the knowledge substrate goal

Chorais can today: write assertions, evolve assertions through successor
chains, discover them, resolve and verify addresses, and read discovery
records. Chorais cannot today: read back perspective/lens/engram content
through any realised interface, execute a discovery request under a lens, or
publish into a role-attributed identity model. The F:14 objective of
"Chorais using Lattice as its knowledge substrate" is therefore
**demonstrable for the assertion plane only**.

## 4. Honest negatives retained

- No fabricated positive finding: the PARTIAL rows above are backed by exit
  codes and withheld-content transcripts, not narrative.
- Cross-estate federation/collaboration/exchange are absent by disposition
  (F14-ARCH-1 Option B; ADR-0150) and machine-verified absent (AB-1..AB-7
  PASS, 46 register classes / 216 Go files scanned).
- A Chorais-side discovery scenario (SM-14-D-6) was executed as the CLI
  contract shape; no live Chorais code path calls Lattice in either repo.

## 5. Routing recommendation

Programmatic integration binding (client library or service surface over the
existing CLI semantics) is the smallest change that converts Domain A from
"CLI-mediated" to "operational integration"; it should enter the next
implementation backlog subject to Authority decision. No such work is
authorised by this work unit.
