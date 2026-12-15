"""Reusable pytest fixtures for MATLAB R2026a Engine oracle sessions."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from matlab_oracle.engine import MatlabEngineUnavailableError, MatlabOracleSession
from matlab_oracle.paths import get_chebfun_root


@pytest.fixture(scope="session")
def chebfun_root() -> Path:
    """Return the resolved path to ``vendor/chebfun``."""
    return get_chebfun_root()


@pytest.fixture(scope="session")
def matlab_oracle(chebfun_root: Path) -> Iterator[MatlabOracleSession]:
    """Session-scoped MATLAB R2026a Engine oracle with ``vendor/chebfun`` on path."""
    session = MatlabOracleSession(chebfun_root=chebfun_root)
    try:
        session.start()
    except MatlabEngineUnavailableError as exc:
        pytest.skip(str(exc))
    try:
        yield session
    finally:
        session.close()


@pytest.fixture(scope="session")
def matlab_engine(matlab_oracle: MatlabOracleSession) -> Any:
    """Session-scoped raw MATLAB Engine handle."""
    return matlab_oracle.eng
