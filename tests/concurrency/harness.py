from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from typing import Callable, Generic, Sequence, TypeVar

from chorais.runtime.replay_contract import hash_provenance_bundle, canonical_json

T = TypeVar("T")
U = TypeVar("U")


@dataclass(frozen=True, slots=True)
class ConcurrencyRunResult:
    """Result from a single concurrent execution."""

    index: int
    value: object
    hash_value: str


@dataclass(frozen=True, slots=True)
class ConcurrencyEqualityReport:
    """Report on concurrent execution equivalence."""

    total_runs: int
    unique_hashes: set[str]
    is_deterministic: bool
    hash_distribution: dict[str, int]


def run_concurrent(
    task: Callable[[int], T],
    *,
    concurrency: int = 50,
) -> list[ConcurrencyRunResult]:
    """Run a task concurrently N times and collect results with hashes."""

    results: list[ConcurrencyRunResult] = []
    with ThreadPoolExecutor(max_workers=min(concurrency, 32)) as pool:
        futures = {pool.submit(task, index): index for index in range(concurrency)}
        for future in as_completed(futures):
            index = futures[future]
            value = future.result()
            hash_value = canonical_json(value) if value is not None else ""
            results.append(ConcurrencyRunResult(index=index, value=value, hash_value=hash_value))
    return sorted(results, key=lambda row: row.index)


def run_concurrent_with_hash_fn(
    task: Callable[[int], T],
    hash_fn: Callable[[T], str],
    *,
    concurrency: int = 50,
) -> list[ConcurrencyRunResult]:
    """Run a task concurrently, hashing results with a custom hash function."""

    results: list[ConcurrencyRunResult] = []
    with ThreadPoolExecutor(max_workers=min(concurrency, 32)) as pool:
        futures = {pool.submit(task, index): index for index in range(concurrency)}
        for future in as_completed(futures):
            index = futures[future]
            value = future.result()
            hash_value = hash_fn(value)
            results.append(ConcurrencyRunResult(index=index, value=value, hash_value=hash_value))
    return sorted(results, key=lambda row: row.index)


def assert_concurrent_determinism(
    results: Sequence[ConcurrencyRunResult],
    *,
    message: str = "Concurrency determinism violation",
) -> ConcurrencyEqualityReport:
    """Assert all concurrent results are deterministic (identical hashes)."""

    hashes = {row.hash_value for row in results}
    hash_distribution: dict[str, int] = {}
    for row in results:
        hash_distribution[row.hash_value] = hash_distribution.get(row.hash_value, 0) + 1

    is_deterministic = len(hashes) == 1

    if not is_deterministic:
        hash_list = "\n  ".join(sorted(hashes))
        raise AssertionError(f"{message}\n  Found {len(hashes)} unique hashes:\n  {hash_list}")

    return ConcurrencyEqualityReport(
        total_runs=len(results),
        unique_hashes=hashes,
        is_deterministic=is_deterministic,
        hash_distribution=hash_distribution,
    )


def assert_concurrent_determinism_per_case(
    results: Sequence[ConcurrencyRunResult],
    case_key: str = "case_index",
    *,
    message: str = "Concurrency determinism violation per case",
) -> dict[int, ConcurrencyEqualityReport]:
    """Assert concurrent results are deterministic within each case (groups by case_key).
    
    This is useful when testing multiple cases concurrently where each case has its own
    expected behavior. Results are grouped by the case_key field in the value dict, and
    determinism is verified within each group.
    """
    # Group results by case_index
    by_case: dict[int, list[ConcurrencyRunResult]] = {}
    for result in results:
        case_idx = result.value.get(case_key)
        if case_idx is None:
            raise ValueError(f"Result missing '{case_key}' field: {result.value.keys()}")
        if case_idx not in by_case:
            by_case[case_idx] = []
        by_case[case_idx].append(result)
    
    # Check determinism per case
    reports: dict[int, ConcurrencyEqualityReport] = {}
    for case_idx in sorted(by_case.keys()):
        case_results = by_case[case_idx]
        hashes = {r.hash_value for r in case_results}
        is_deterministic = len(hashes) == 1
        hash_distribution: dict[str, int] = {}
        for r in case_results:
            hash_distribution[r.hash_value] = hash_distribution.get(r.hash_value, 0) + 1
        
        if not is_deterministic:
            hash_list = "\n    ".join(sorted(hashes))
            raise AssertionError(
                f"{message} (case {case_idx})\n  "
                f"Found {len(hashes)} unique hashes:\n    {hash_list}"
            )
        
        reports[case_idx] = ConcurrencyEqualityReport(
            total_runs=len(case_results),
            unique_hashes=hashes,
            is_deterministic=is_deterministic,
            hash_distribution=hash_distribution,
        )
    
    return reports


def assert_concurrent_provenance_equivalence(
    results: Sequence[ConcurrencyRunResult],
    *,
    message: str = "Provenance equivalence violation under concurrency",
) -> ConcurrencyEqualityReport:
    """Assert all concurrent provenance bundles are equivalent."""

    provenance_hashes = {row.hash_value for row in results}
    hash_distribution: dict[str, int] = {}
    for row in results:
        hash_distribution[row.hash_value] = hash_distribution.get(row.hash_value, 0) + 1

    is_equivalent = len(provenance_hashes) == 1

    if not is_equivalent:
        hash_list = "\n  ".join(sorted(provenance_hashes))
        raise AssertionError(f"{message}\n  Found {len(provenance_hashes)} unique provenance hashes:\n  {hash_list}")

    return ConcurrencyEqualityReport(
        total_runs=len(results),
        unique_hashes=provenance_hashes,
        is_deterministic=is_equivalent,
        hash_distribution=hash_distribution,
    )


def deterministic_scena_builder(
    index: int, *, seed_scenario
) -> tuple[object, object]:  # (ReplayContext, ProvenanceBundle)
    """Build a deterministic scena from a base scenario with index variation."""
    from dataclasses import replace

    context, provenance = seed_scenario()
    return context, provenance


def deterministic_replay_runner(
    index: int, *, contexts_and_provenances, replay_fn
) -> object:  # ReplayEquivalenceReport
    """Run concurrent replay from precomputed contexts and provenances."""
    from tests.replay_golden.scenarios import run_case

    case_index = index % len(contexts_and_provenances)
    context, provenance = contexts_and_provenances[case_index]
    _, _, report = replay_fn(context, provenance)
    return report
