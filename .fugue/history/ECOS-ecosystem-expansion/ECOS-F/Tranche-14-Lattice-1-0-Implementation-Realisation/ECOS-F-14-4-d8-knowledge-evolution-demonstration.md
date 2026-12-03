# ECOS-F-14-4-d8 — Knowledge Evolution Demonstration (F14-D4-D8)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D8.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Evidence: SM-14-D-5 transcript in `ECOS-F-14-4-scenarios.log`; corpus
> posture in `internal/evolution/doc.go`, `cmd/lattice/lifecycle.go`.

## 1. What is demonstrated (executable, positive)

**Assertion-class knowledge evolution is fully operational:**

1. `assertion create d5-claim -statement "Version 1: …"` → CREATED
   `FA-ASSERTION/d5-claim`.
2. `assertion update d5-claim -statement "Version 2: …"` → **SUPERSEDED**
   `FA-ASSERTION/d5-claim-2` — "successor of the chain tip; predecessor
   history retained, UPS-2".
3. `assertion show d5-claim` → chain located, tip `FA-ASSERTION/d5-claim-2`,
   document carries `Supersedes: [FA-ASSERTION/d5-claim]` — lineage is
   first-class record content, not out-of-band.
4. `registry query -class FA-ASSERTION -id d5-claim` → `state: ACTIVE`,
   `tip: FA-ASSERTION/d5-claim-2` — the registry is the authoritative tip
   authority.
5. Discovery after evolution (`d5-after-evolution`): 7 enumerated, 6 governed
   (one engram denial), both chain identities appear as candidates, and
   reference-resolution hands **both** addresses to the same tip
   (`assertion://d5-claim -> FA-ASSERTION/d5-claim-2`). Monotonic narrowing
   holds; ordering digest deterministic.

## 2. What is demonstrated (executable, boundary)

**Evolution stops at the assertion class.** The scenario executed the
attempted evolution of every other knowledge class:

- `perspective update d2-perspective …` → `PERSPECTIVE: FAIL (update):
  operator: class FA-PERSPECTIVE does not declare a Supersedes binding
  (UPS-9)` — exit 1.
- `lens update d3-lens …` → same typed UPS-9 refusal — exit 1.
- `engram update d4-engram …` → same typed UPS-9 refusal — exit 1.

These are doctrine-conformant typed failures (UPS-9), not defects: only
classes with a declared Supersedes binding may mutate. The consequence is
that perspectives, lenses and engrams are **immutable once admitted** in the
realised estate.

## 3. What is not demonstrated (honest disclosure)

- **No end-to-end knowledge evolution**: the corpus understanding chain
  (Assertion V1 → V2 → updated Perspective → updated Understanding → updated
  Engram) cannot execute because the downstream classes cannot evolve (UPS-9)
  and understanding→engram production is a placeholder (SM-14-D-4).
- **No re-evaluation-driven evolution**: discovery does not trigger
  re-evaluation; `re_evaluation_executed: false` (`internal/evolution/
  doc.go`); no re-eval sessions, degrees or cycle detection (IA-09); import
  does not trigger re-eval; FABRIC-FF-B/FF-C capability classes are declared
  but dormant.
- **No maturity progression**: FF-MATURITY-CANDIDATE/FF-DISSONANCE-* classes
  exist in the register and are fidelity-checked (FID-1 rows), but no
  stimulus/maturity machinery advances engram state (TA-01-deferred).

## 4. Verdict

Knowledge evolution is **real but narrow**: successor-chain mutation for
Supersedes-bound classes (assertions) with registry-authoritative tips and
lineage-carrying documents; typed, fail-closed refusal everywhere else; and
no stimulus/re-evaluation loop. The gap between "record evolution" and
"knowledge evolution" is precisely the understanding/maturity/evolution layer
recorded across F14-D4-D1/D2/D4.
