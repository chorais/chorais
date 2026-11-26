"""REAL-CHO-03 PC-3 mechanical relabel pass (evidence artefact).

Applies the D-REAL-CHO-12 §2 rename map as exact-string replacements to every
*.py file under chorais/, chord/, tests/, scripts/ that contains at least one
token. Genuine-discovery surfaces (D-REAL-CHO-11 §4) contain none of these
admission-class tokens and are therefore untouched by construction.
"""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
SCANS = [REPO / "chorais", REPO / "chord", REPO / "tests", REPO / "scripts"]
SKIP_DIRS = {"__pycache__", ".venv", "results", "archive", "node_modules"}

# Ordered longest-first to keep overlapping tokens correct.
TOKENS: list[tuple[str, str]] = [
    ("test_loader_discovery_security_gate_authoritative_x841", "test_loader_admission_security_gate_authoritative_x841"),
    ("run_loader_discovery_security_gate_authoritative", "run_loader_admission_security_gate_authoritative"),
    ("run_loader_discovery_security_gate", "run_loader_admission_security_gate"),
    ("run_discovery_security_gate_shadow", "run_admission_security_gate_shadow"),
    ("run_discovery_security_gate_canonical", "run_admission_security_gate_canonical"),
    ("run_discovery_security_gate_authoritative", "run_admission_security_gate_authoritative"),
    ("loader_discovery_security_gate", "loader_admission_security_gate"),
    ("discovery_security_gate", "admission_security_gate"),
    ("chorais/execution/discovery", "chorais/execution/admission"),
    ("execution/discovery", "execution/admission"),
    ("execution.discovery", "execution.admission"),
    ("DiscoveryIngestionBoundary", "AdmissionIngestionBoundary"),
    ("RegistryDiscoveryError", "RegistryAdmissionError"),
    ("DiscoverySecurityMetadata", "AdmissionSecurityMetadata"),
    ("DiscoverySecurityGate", "AdmissionSecurityGate"),
    ("ADMISSION_DISCOVERY_DIAGNOSTIC_CODE", "ADMISSION_REJECTED_DIAGNOSTIC_CODE"),
    ("discovery_boundary_contract", "admission_boundary_contract"),
    ("discovery_contract", "admission_contract"),
    ("discovery_ingestion", "admission_ingestion"),
    ("discovery_mechanism", "admission_mechanism"),
    ("discovery_context", "admission_context"),
    ("discovery_group", "admission_group"),
    ("loader_discovery", "loader_admission"),
    ("LOADER_DISCOVERY", "LOADER_ADMISSION"),
    ("runtime.discovery.unsupported_mode", "runtime.admission.unsupported_mode"),
    ("discovery_errors", "admission_errors"),
    ("registry_autodiscovery", "registry_autoload"),
    ("autodiscovery", "autoload"),
    ("auto-discovery", "auto-load"),
    ("test_registry_autodiscovery", "test_registry_autoload"),
    ("test_pipe_discovery_x81h", "test_pipe_admission_x81h"),
    ("test_fastlane_loader_discovery", "test_fastlane_loader_admission"),
    ("test_x9_loader_discovery_enforcement", "test_x9_loader_admission_enforcement"),
    (".discover(", ".ingest("),
    ("def discover(", "def ingest("),
    ("scan_entry_points", "ingest_entry_points"),
    ("_scan_group", "_ingest_group"),
    ("discovery_loader", "admission_loader"),
    ('call_site="discovery"', 'call_site="admission"'),
    ('call_site == "discovery"', 'call_site == "admission"'),
    ("Discovery rejected due to governed metadata violation", "Admission rejected due to governed metadata violation"),
    ('"discovery", "loader"', '"admission", "loader"'),
    ('_assert_no_shadow_call(mod, "discovery")', '_assert_no_shadow_call(mod, "admission")'),
    ('_assert_authoritative_call(mod, "discovery")', '_assert_authoritative_call(mod, "admission")'),
    ("Loader/Discovery", "Loader/Admission"),
    ("loader/discovery", "loader/admission"),
    ("Loader and Discovery", "Loader and Admission"),
    ("Discovery Loaders", "Admission Loaders"),
    ("Discovery ingestion uses", "Admission ingestion uses"),
    ("at loader, discovery, runtime hub", "at loader, admission, runtime hub"),
    ("evaluate at load and discovery", "evaluate at load and admission"),
    ("discovery merge", "admission merge"),
    ("Discovery security evaluation", "Admission security evaluation"),
]

# Files whose residual prose is relabelled wholesale (wholly admission-class
# content). Word-level pass after the token pass, with protected literals.
WORD_PASS_FILES: dict[str, tuple[str, ...]] = {
    "chorais/execution/admission.py": (),
    "chorais/admission_security_gate.py": ('"discovery"',),
    "chorais/execution/registry_contract_test_matrix.py": (),
    "tests/unit/test_registry_autoload.py": ("Auto-Discovery Mechanism",),
    "tests/unit/test_pipe_admission_x81h.py": (),
}

WORD_PATTERNS = [
    (re.compile(r"\bDiscovery\b"), "Admission"),
    (re.compile(r"\bdiscovery\b"), "admission"),
    (re.compile(r"\bDiscovered\b"), "Admitted"),
    (re.compile(r"\bdiscovered\b"), "admitted"),
]

TOKEN_RE = re.compile("|".join(re.escape(old) for old, _ in TOKENS))


def iter_py_files() -> list[Path]:
    out: list[Path] = []
    for root in SCANS:
        for path in root.rglob("*.py"):
            if any(part in SKIP_DIRS for part in path.parts):
                continue
            out.append(path)
    return out


def main() -> None:
    total_files = 0
    for path in iter_py_files():
        rel = path.relative_to(REPO).as_posix()
        text = path.read_text(encoding="utf-8")
        if not TOKEN_RE.search(text):
            continue
        new_text = text
        file_count = 0
        for old, new in TOKENS:
            if old in new_text:
                file_count += new_text.count(old)
                new_text = new_text.replace(old, new)
        if rel in WORD_PASS_FILES:
            protected = WORD_PASS_FILES[rel]
            for lit in protected:
                new_text = new_text.replace(lit, "\x00PROT\x00")
            for pattern, repl in WORD_PATTERNS:
                new_text, n = pattern.subn(repl, new_text)
                file_count += n
            for lit in protected:
                new_text = new_text.replace("\x00PROT\x00", lit)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            total_files += 1
            print(f"{file_count:4d}  {rel}")
    print(f"--- {total_files} files changed")


if __name__ == "__main__":
    main()
