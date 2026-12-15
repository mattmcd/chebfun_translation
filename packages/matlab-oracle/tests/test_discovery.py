"""Pure-Python unit tests for Chebfun test discovery and pass-vector normalization."""

from __future__ import annotations

from pathlib import Path

import pytest

from matlab_oracle.discovery import (
    STARTER_TEST_IDS,
    ChebfunTestSpec,
    discover_chebfun_tests,
    discover_starter_tests,
)
from matlab_oracle.paths import find_repo_root, get_chebfun_root, get_matlab_scripts_dir
from matlab_oracle.runner import (
    normalize_pass_vector,
    result_from_matlab_struct,
    result_from_pass_vector,
)


class _FakeMatlabArray:
    """Minimal stand-in mimicking ``matlab.logical`` / ``matlab.double`` ``_data`` layout."""

    def __init__(self, data: list[int | bool], size: tuple[int, ...]) -> None:
        self._data = data
        self.size = size


def test_repo_and_chebfun_paths_exist() -> None:
    repo_root = find_repo_root()
    chebfun_root = get_chebfun_root(repo_root)
    scripts_dir = get_matlab_scripts_dir()

    assert (chebfun_root / "chebtest.m").is_file()
    assert (chebfun_root / "tests").is_dir()
    assert (scripts_dir / "smoke_chebfun.m").is_file()
    assert (scripts_dir / "run_chebfun_test.m").is_file()


def test_discover_full_chebfun_suite(chebfun_root: Path) -> None:
    specs = discover_chebfun_tests(chebfun_root)
    assert len(specs) > 1000
    assert all(spec.path.is_file() for spec in specs)
    ids = [spec.test_id for spec in specs]
    assert "chebtech2/test_constructor" in ids
    assert "chebfun/test_constructor_basic" in ids


def test_discover_filter_by_category_and_test_id(chebfun_root: Path) -> None:
    chebtech2_specs = discover_chebfun_tests(chebfun_root, categories=["chebtech2"])
    assert len(chebtech2_specs) >= 6
    assert all(spec.category == "chebtech2" for spec in chebtech2_specs)

    single = discover_chebfun_tests(chebfun_root, test_ids=["chebtech2/test_constructor.m"])
    assert [spec.test_id for spec in single] == ["chebtech2/test_constructor"]

    with pytest.raises(ValueError, match="nonexistent/test_missing"):
        discover_chebfun_tests(chebfun_root, test_ids=["nonexistent/test_missing"])


def test_discover_starter_tests(chebfun_root: Path) -> None:
    specs = discover_starter_tests(chebfun_root)
    assert tuple(spec.test_id for spec in specs) == STARTER_TEST_IDS
    assert all(spec.path.is_file() for spec in specs)


def test_normalize_pass_vector_variants() -> None:
    assert normalize_pass_vector(True) == (True,)
    assert normalize_pass_vector(False) == (False,)
    assert normalize_pass_vector(1.0) == (True,)
    assert normalize_pass_vector(0.0) == (False,)
    assert normalize_pass_vector([1, 1, 0, 1]) == (True, True, False, True)
    assert normalize_pass_vector([[1, 0], [1, 1]]) == (True, False, True, True)
    assert normalize_pass_vector(_FakeMatlabArray([1, 0, 1], (1, 3))) == (True, False, True)
    assert normalize_pass_vector([]) == ()
    assert normalize_pass_vector(None) == ()


def test_result_from_pass_vector_maps_failures() -> None:
    spec = ChebfunTestSpec(
        category="chebfun",
        name="test_example",
        path=Path("/tmp/test_example.m"),
    )

    ok_res = result_from_pass_vector(spec, [1, 1, 1], duration_sec=0.12)
    assert ok_res.passed is True
    assert ok_res.total_subtests == 3
    assert ok_res.passed_subtests == 3
    assert ok_res.failed_indices == ()
    ok_res.assert_passed()

    fail_res = result_from_pass_vector(spec, [1, 1, 0, 1, 0], duration_sec=0.25)
    assert fail_res.passed is False
    assert fail_res.total_subtests == 5
    assert fail_res.passed_subtests == 3
    assert fail_res.failed_subtests == 2
    assert fail_res.failed_indices == (3, 5)
    with pytest.raises(AssertionError, match=r"\{3,5\}"):
        fail_res.assert_passed()


def test_result_from_matlab_struct_handles_crash_and_empty() -> None:
    spec = ChebfunTestSpec(
        category="chebtech2",
        name="test_crash",
        path=Path("/tmp/test_crash.m"),
    )

    crashed = result_from_matlab_struct(
        spec,
        {
            "crashed": True,
            "passed": False,
            "duration_sec": 0.05,
            "error_id": "MATLAB:UndefinedFunction",
            "error_message": "Unrecognized function 'foo'.",
            "error_stack": "Error in test_crash (line 4)",
        },
    )
    assert crashed.passed is False
    assert crashed.crashed is True
    with pytest.raises(AssertionError, match="CRASHED"):
        crashed.assert_passed()

    empty = result_from_matlab_struct(
        spec,
        {
            "crashed": False,
            "passed": False,
            "pass_vector": [],
            "shape": [0, 0],
            "failed_indices": [],
            "duration_sec": 0.01,
        },
    )
    assert empty.passed is False
    with pytest.raises(AssertionError, match="empty pass vector"):
        empty.assert_passed()
