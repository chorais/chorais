# F14-DS-D3 — Operator Runbooks

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

Human walkthroughs (Mode C) for LS-1..LS-7. Each runbook is executable by an operator with **no
implementation knowledge**. Prerequisites for all runbooks:

1. A `lattice` binary (`go build -o lattice ./cmd/lattice` at the lattice repository root, or a
   supplied release binary).
2. One fresh working directory per scenario (estates are created on first use; a used estate refuses
   re-admission of the same identities — this is correct behaviour).
3. The command convention used throughout: lifecycle commands take `-config <estate>/.lattice/config.yaml`
   after the positional arguments; registry/topology/address commands take
   `-provider filesystem -location <estate>` after the operation.

The authoritative command sequences are the Mode B transcript
(`lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.log`);
each runbook below names the transcript section it mirrors. Full documents for every record created are
listed in the transcript — an operator can diff their own session against it.

---

## R-1 — Delayed Project (LS-1)

**You will feel:** two teams blame each other for a delay; Lattice keeps both stories, labels the
contradiction, and neither overwrites the other.

1. Create the engineering cause and the sales cause as two registry records. Each declares the other in
   its `Contradictions` field, and each carries its own confidence profile (`engineering`, `sales`).
   Copy the two `registry create` commands from transcript §LS-1.
2. Run `lattice lookup ls1- ...` — both causes are listed.
3. Run `lattice discover -id ls1-discovery-baseline ...` — note the ORDERING DIGEST line.
4. Create two perspectives and a risk lens (`perspective create` ×2, `lens create`). Ask for one with
   `perspective show` — Lattice answers honestly: located, ACTIVE, **content withheld** (fail-closed
   plane). This is expected behaviour, not an error.
5. Run `lattice discover -id ls1-discovery-with-perspectives ...` — the ORDERING DIGEST is identical to
   step 3. **This is the recorded honest gap:** discovery does not yet vary by perspective.
6. Form an engram (`engram create -perspective … -knowledge …`), then `verify` and `trace` it.
7. Ask each cause separately (`lattice query assertion://ls1-eng-cause`, `…ls1-sales-cause`) — both
   deliver, both coexist.
8. Close with `lattice explain assertion://ls1-eng-cause` — the six-step resolution legend.

## R-2 — Corporate Reorganisation (LS-2)

**You will feel:** the organisation changed its mind; Lattice keeps the old truth as history without
letting it masquerade as current truth.

1. Create `ls2-org-design` (centralised reporting). Discover; note the digest.
2. `assertion update ls2-org-design -statement "…federated reporting lines…"` — Lattice supersedes, never
   overwrites: the successor chain tip changes, predecessors are retained (UPS-2).
3. `assertion show` the design — you get the current statement. `trace` it — you see the chain.
4. Create `ls2-policy-escalation`, then `assertion retire` it. Enumerate: ACTIVE / RETIRED / TOMBSTONE
   rows appear.
5. `lattice lookup ls2-` again — the retired policy no longer lists (active tips only), with the honest
   note that retired chains are located by resolution, not listed.
6. `assertion show` the retired policy — located, RETIRED, **content withheld**. Recorded gap.
7. Run `lattice discover -id ls2-discovery-post-retirement` — this **fails closed** ("estate
   inconsistency"): a retired candidate is designated but cannot deliver content. Recorded gap: do not
   run discovery after retiring in the same estate; this is disclosed behaviour, not an operator error.

## R-3 — Product Strategy Conflict (LS-3)

1. Create the three conflicting objective assertions (product/engineering/security), cross-contradicted
   via typed `Contradictions`.
2. Discover (baseline digest); create three perspectives + one strategy lens; discover again — digests
   equal (recorded gap G-1).
3. Query each objective address — all three deliver; truth was not overwritten.

## R-4 — Family Memory (LS-4)

1. Create the two competing memories (1998, Experiential, confidence 0.55; 2001, Declared, 0.80), each
   with per-person confidence profiles and cross-referencing contradictions.
2. `lattice lookup ls4-` — both listed. `assertion show` each — both deliver with their confidence and
   profiles visible in the document.
3. Create grandad's and aunty's perspectives (with confidence).
4. Discover — both memories remain discoverable; ordering is confidence-invariant (recorded gap G-5:
   there is no "highest-confidence retrieval" operator yet).

## R-5 — Knowledge Evolution (LS-5)

1. Create `ls5-hypothesis` V1; `assertion update` twice to V3 — watch confidence rise with the evidence.
2. `assertion show` — the tip; `trace` — the chain; `explain` — why resolution delivered this content.
3. Create an incident-review perspective, then attempt `perspective update` — Lattice refuses with
   UPS-9 (perspectives are immutable at Register Revision 14). Recorded gap G-6.
4. Form `ls5-engram-outage` over the evolved chain; `inspect` it — located but content withheld (G-7).

## R-6 — Chorais Understanding Formation (LS-6)

1. Try `lattice lookup -class SIGNAL` — refused: no Signal class exists (IR-1). Signals enter as
   operator-captured assertions; capture the two support signals as assertions.
2. Run a Chorais-shaped discovery request (`discover -id ls6-chorais-request`).
3. Create the correlating perspective and support-health lens.
4. Run the understanding realisation demonstrator:
   `go run ./cmd/understanding -root <fresh-dir> -evidence-out <fresh-dir>` → UNDERSTANDING: PASS.
   This is the in-tree demonstrator; production understanding machinery is a recorded gap (G-2).
5. Form the engram; `trace`, `verify`, `inspect` it — the inspect outcome is the honest negative
   VISIBILITY-DENIED.
6. `lattice capabilities` — the operator-visible capability inventory.

## R-7 — The Meaning of "Customer" (LS-7)

1. Create the four definitions (Finance/Sales/Support/Legal) with per-role confidence profiles.
2. Discover baseline; `lattice lookup ls7-` — all four listed.
3. Create the four role perspectives; discover again — digest unchanged (G-1), all four definitions
   still discoverable.
4. Query each definition — four different answers coexist. Lattice understands that definitions are
   contextual; it cannot yet retrieve "the highest-confidence definition" (G-5).
5. Form and verify the finance engram; `explain` the finance definition.

---

**Honest-failure convention for operators:** whenever a step in these runbooks produces a typed refusal
(IR-1, UPS-9, B-7 VISIBILITY-DENIED, content-free discovery denial, or the LS-2 fail-closed chain), the
refusal is the system telling the truth. The full classification is visible in `lattice explain`'s
legend and in the corroborating gates log. No step requires reading source code.
