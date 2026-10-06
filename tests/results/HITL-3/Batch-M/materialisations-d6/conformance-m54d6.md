# M.5.4.D-6 Output-Conformance Observation (evidence-only)

Observational classification of provider responses against each
persona's declared IO contract (M.5.4.B methodology; ruling C-2:
conformance is annotated, never enforced).

- field observations: 1113 (M.5.4.B baseline: 530 over 160 pairs)
- present: 827 (baseline 470)
- partial: 178 (baseline 16)
- absent: 108 (baseline 44)

## Truncation attribution (DP-D6-c)

- truncated responses (done_reason=length): 122/336 = 0.3631 (baseline 60/160 = 0.375)
- absent fields in truncated responses: 73 (baseline: 32 of 44)
- absent fields in complete responses: 35 (baseline: 12 of 44)
- firing pairs truncated: 3 of 12

## Firing vs non-firing conformance (DP-D6-c separation)

- firing pairs (12): {"absent": 6, "partial": 7, "present": 30}
- non-firing pairs: {"absent": 102, "partial": 171, "present": 797}

Firing-pair conformance MUST be read with its truncation count in
mind; no trigger conclusion relies on truncated responses without
classification.
