"""Pytest configuration and dynamic parametrization for the MATLAB Chebfun oracle."""

from __future__ import annotations

import pytest

from matlab_oracle.discovery import (
    ChebfunTestSpec,
    discover_chebfun_tests,
    discover_starter_tests,
)
from matlab_oracle.paths import get_chebfun_root

pytest_plugins = ["matlab_oracle.pytest_plugin"]


def pytest_addoption(parser: pytest.Parser) -> None:
    group = parser.getgroup("matlab-oracle", "MATLAB R2026a Chebfun oracle options")
    group.addoption(
        "--chebfun-category",
        action="append",
        default=[],
        help="Run all Chebfun tests in the given tests/<category> directory (repeatable).",
    )
    group.addoption(
        "--chebfun-test",
        action="append",
        default=[],
        help="Run a specific Chebfun test by <category>/<name> ID (repeatable).",
    )
    group.addoption(
        "--chebfun-all",
        action="store_true",
        default=False,
        help="Run the entire vendor/chebfun/tests suite (slow).",
    )


def _select_chebfun_specs(config: pytest.Config) -> list[ChebfunTestSpec]:
    chebfun_root = get_chebfun_root()
    run_all = bool(config.getoption("--chebfun-all"))
    categories: list[str] = list(config.getoption("--chebfun-category"))
    test_ids: list[str] = list(config.getoption("--chebfun-test"))

    if run_all:
        return discover_chebfun_tests(chebfun_root)
    if categories or test_ids:
        return discover_chebfun_tests(
            chebfun_root,
            categories=categories or None,
            test_ids=test_ids or None,
        )
    return discover_starter_tests(chebfun_root)


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    if "chebfun_test_spec" in metafunc.fixturenames:
        specs = _select_chebfun_specs(metafunc.config)
        metafunc.parametrize(
            "chebfun_test_spec",
            specs,
            ids=[spec.test_id for spec in specs],
        )
