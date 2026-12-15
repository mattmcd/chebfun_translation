"""Parametrized pytest wrapper executing native Chebfun tests via MATLAB R2026a."""

from __future__ import annotations

import pytest

from matlab_oracle.discovery import ChebfunTestSpec
from matlab_oracle.engine import MatlabOracleSession


@pytest.mark.matlab
def test_chebfun_native(
    matlab_oracle: MatlabOracleSession,
    chebfun_test_spec: ChebfunTestSpec,
) -> None:
    """Run a discovered native Chebfun ``.m`` test in MATLAB R2026a and assert parity."""
    result = matlab_oracle.run_test(chebfun_test_spec)
    result.assert_passed()
    assert result.total_subtests > 0
