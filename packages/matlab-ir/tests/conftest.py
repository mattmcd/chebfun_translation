"""Shared pytest fixtures for matlab-ir tests."""

from __future__ import annotations

from pathlib import Path

import pytest

from matlab_ir import MatlabSymbolTable


def _find_chebfun_root() -> Path:
    origin = Path(__file__).resolve()
    for candidate in (origin, *origin.parents):
        chebfun_dir = candidate / "vendor" / "chebfun"
        if chebfun_dir.is_dir():
            return chebfun_dir
    msg = f"Could not locate vendor/chebfun from {origin}"
    raise FileNotFoundError(msg)


@pytest.fixture(scope="session")
def chebfun_root() -> Path:
    return _find_chebfun_root()


@pytest.fixture(scope="session")
def chebfun_symbol_table(chebfun_root: Path) -> MatlabSymbolTable:
    return MatlabSymbolTable.from_directories([chebfun_root])
