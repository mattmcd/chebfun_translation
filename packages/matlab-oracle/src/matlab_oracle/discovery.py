"""Discovery of native Chebfun MATLAB test files under ``vendor/chebfun/tests/``."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

STARTER_TEST_IDS: tuple[str, ...] = (
    "chebtech2/test_constructor",
    "chebtech2/test_chebpts",
    "chebtech2/test_coeffs2vals",
    "chebtech2/test_vals2coeffs",
    "chebfun/test_constructor_basic",
    "chebfun/test_plus",
    "chebfun/test_minus",
    "chebfun/test_times",
    "chebfun/test_diff",
    "chebfun/test_sum",
)


@dataclass(frozen=True, slots=True)
class ChebfunTestSpec:
    """Descriptor for a single Chebfun MATLAB test function."""

    category: str
    name: str
    path: Path

    @property
    def test_id(self) -> str:
        """Canonical ``<category>/<name>`` identifier (e.g. ``chebtech2/test_constructor``)."""
        return f"{self.category}/{self.name}"


def discover_chebfun_tests(
    chebfun_root: Path,
    *,
    categories: Sequence[str] | None = None,
    test_ids: Sequence[str] | None = None,
) -> list[ChebfunTestSpec]:
    """Scan ``<chebfun_root>/tests/`` for native Chebfun ``*.m`` test files.

    Matches Chebfun's own ``chebtest.m`` layout: top-level subdirectories of
    ``tests/`` represent categories and contain MATLAB test functions.

    Args:
        chebfun_root: Root directory of the Chebfun checkout.
        categories: Optional subset of category directory names to include.
        test_ids: Optional explicit ``<category>/<name>`` test IDs to include.
            Preserves the requested order when specified and raises ``ValueError``
            if any requested ID does not exist.
    """
    tests_dir = chebfun_root / "tests"
    if not tests_dir.is_dir():
        msg = f"Chebfun tests directory not found: {tests_dir}"
        raise FileNotFoundError(msg)

    category_filter = set(categories) if categories is not None else None
    discovered: list[ChebfunTestSpec] = []

    subdirs = sorted(
        p for p in tests_dir.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    for subdir in subdirs:
        if category_filter is not None and subdir.name not in category_filter:
            continue
        for m_file in sorted(subdir.glob("*.m")):
            discovered.append(
                ChebfunTestSpec(
                    category=subdir.name,
                    name=m_file.stem,
                    path=m_file.resolve(),
                )
            )

    if test_ids is None:
        return discovered

    by_id = {spec.test_id: spec for spec in discovered}
    selected: list[ChebfunTestSpec] = []
    missing: list[str] = []
    for raw_id in test_ids:
        normalized_id = raw_id.removesuffix(".m")
        spec = by_id.get(normalized_id)
        if spec is None:
            missing.append(raw_id)
        else:
            selected.append(spec)

    if missing:
        msg = f"Requested Chebfun test(s) not found under {tests_dir}: {', '.join(missing)}"
        raise ValueError(msg)

    return selected


def discover_starter_tests(chebfun_root: Path) -> list[ChebfunTestSpec]:
    """Return the curated Phase 1 starter subset of Chebfun tests."""
    return discover_chebfun_tests(chebfun_root, test_ids=STARTER_TEST_IDS)
