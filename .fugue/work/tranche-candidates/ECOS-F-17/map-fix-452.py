#!/usr/bin/env python3
"""Repair the merged :17-opening-01/End-of-map line (defect from sed insert without trailing newline) and insert the :17-registry-refresh-01 entry before the End line."""
import io

MAP = ".fugue/state/ecos/tranche-map.md"
END_TXT = "*End of tranche map. Working state only; programme records in `.fugue/history/ECOS-ecosystem-expansion/` take precedence over this map where they diverge.*\n"

with io.open(MAP, encoding="utf-8", newline="") as f:
    lines = f.readlines()

# --- 1. Verify defect: last line contains entry + End text merged
last = lines[-1]
assert last.startswith("**`:17-opening-01`"), last[:80]
assert END_TXT in last and not last == END_TXT, "expected merged line"
split_at = last.index("*End of tranche map")
entry = last[:split_at] + "\n"
end_line = last[split_at:]
assert end_line == END_TXT
lines[-1] = entry
lines.append(end_line)

# --- 2. Insert :17-registry-refresh-01 entry before the End line (append-only discipline)
refresh_entry = (
    "**`:17-registry-refresh-01` — 2026-12-10** — AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01 "
    "EXECUTED — REGISTRY REFRESH 452 — INDEX.md ECOS row moved OPEN · INTER-TRANCHE → "
    "**OPEN · ACTIVE-TRANCHE** (derived-registry-view alignment only; commission §10 \"no "
    "programme findings changed\") — refresh-451 inter-tranche row preserved verbatim "
    "byte-identical at `ECOS-F/state/registry-ecos-row-refresh-451-preservation.md` (RR-D1; "
    "1847 bytes single line); active row of record: ECOS-F:17 — Applications, Runtime Surfaces "
    "& Trust Foundations — OPEN · ACTIVE · AUTHORISED TO COMMENCE (USABILITY & TRUST) with "
    "**T17-W1 WS-G — ACTIVE — Proof Of Usability** and **T17-W2 WS-S — ACTIVE — Proof Of "
    "Trust** visible (commission §5) and lineage chain Tranche-15 → LATTICE REALISED → "
    "Tranche-16 → UNDERSTANDING OPERATIONALISED → Tranche-17 → USABILITY & TRUST preserved "
    "(commission §6); refresh-log entry 452 prepended newest-first (refresh 451 intact — no "
    "historical refresh mutation); commission assertions §7 ALL PASS (exactly one ECOS row · "
    "exactly one ACTIVE-TRANCHE entry · no pipe drift · no historical mutation · no "
    "duplication · no preservation loss); deliverables RR-D1/D2/D3 filed (REGISTRY_REFRESH_RECORD.md · "
    "REGISTRY_ACTIVATION_VERIFICATION.md in Tranche-17-Applications-Trust/); act filed verbatim "
    "at `ECOS-F/AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01.md`; disclosure carried: INDEX.md "
    "refresh-log 411–450 gap remains a disclosed F:16-era condition. UNCOMMITTED (G-12 "
    "programme-governance controlled). **Posture: ECOS-F:17 OPEN · ACTIVE — USABILITY & TRUST "
    "— WS-G · WS-S ACTIVE — reflected consistently across registry · state · active-tranche "
    "record · programme records.** Source: session-log §6.\n"
)
end_idx = lines.index(END_TXT)
lines.insert(end_idx, refresh_entry)

with io.open(MAP, "w", encoding="utf-8", newline="") as f:
    f.writelines(lines)

# --- 3. Post-write assertions
with io.open(MAP, encoding="utf-8", newline="") as f:
    out = f.readlines()
assert out[-1] == END_TXT, "End line must be its own final line"
assert sum(1 for l in out if "*End of tranche map" in l) == 1
e17 = [l for l in out if l.startswith("**`:17-opening-01`")]
r17 = [l for l in out if l.startswith("**`:17-registry-refresh-01`")]
assert len(e17) == 1 and e17[0].endswith("\n") and not e17[0].endswith(END_TXT)
assert len(r17) == 1 and r17[0].endswith("\n")
assert out.index(e17[0]) < out.index(r17[0]) < len(out) - 1
# 16-tranche-closure entry immediately before 17-opening entry (append-only order preserved)
clo = [i for i, l in enumerate(out) if l.startswith("**:16-tranche-closure-01")]
assert len(clo) == 1 and out[clo[0] + 1] == e17[0]
print("OK: merged line split; :17-registry-refresh-01 inserted before End line; order preserved")
