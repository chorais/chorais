# M.5.4.D-6 vs M.5.4.D-4 — Materialisation Comparison

Generated: 2026-10-05T09:37:59+00:00

Activation gate ON for the D-6 validation run (DP-D6-a); the
accepted D-4 corpus was produced with the gate absent (OFF).

## Result

- Byte-identical pairs: **159/160**
- Differing pairs: **1** (expected exactly 1: creative x Q6)
- Firing-pair delta confined to the realised-state echo: **yes**
- Effective weights invariant across all pairs: **160/160** (R-D6-0, C-5 record-only)
- USER lineage verbatim: **160/160**

## What changed

The single firing pair (creative x Q6, low_risk 0.3 <= 0.3) gains a
`trigger_activation` echo inside REALISED EXECUTION STATE plus its
conditional narration sentence. All other realised surfaces —
including the D-4 `derived_context` carriage — are byte-identical.

## What did NOT change

Every non-firing pair is byte-identical to the accepted D-4 corpus.
No grammar change, no prompt-section restructuring, no weight or
behaviour-state mutation, no output-requirement change (R-D6-0).

## Firing-pair structural delta

- same_section_set: yes
- persona_identical: yes
- io_identical: yes
- task_identical: yes
- user_identical: yes
- realised_common_identical: yes
- trigger_activation_is_only_addition: yes
- weights_identical: yes
- derived_context_identical: yes
