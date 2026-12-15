"""Smoke tests verifying live MATLAB R2026a Engine connectivity and Chebfun setup."""

from __future__ import annotations

from pathlib import Path

import pytest

from matlab_oracle.discovery import ChebfunTestSpec
from matlab_oracle.engine import MatlabOracleSession
from matlab_oracle.runner import result_from_pass_vector


@pytest.mark.matlab
def test_matlab_r2026a_session_and_chebfun_path(
    matlab_oracle: MatlabOracleSession,
    chebfun_root: Path,
) -> None:
    assert "R2026a" in matlab_oracle.matlab_version
    active_root = Path(str(matlab_oracle.eng.chebfunroot())).resolve()
    assert active_root == chebfun_root.resolve()


@pytest.mark.matlab
def test_baseline_matlab_smoke_script(matlab_oracle: MatlabOracleSession) -> None:
    report = matlab_oracle.run_smoke()
    assert bool(report["passed"]) is True
    assert float(report["integral_error"]) < 1e-13
    assert float(report["deriv_error"]) < 1e-12
    assert int(report["num_tests"]) >= 2


@pytest.mark.matlab
def test_matlab_pass_vector_parity_via_engine(matlab_oracle: MatlabOracleSession) -> None:
    """Verify MATLAB logical pass vectors map accurately to pass/fail results."""
    raw_mixed = matlab_oracle.eng.eval("logical([1 1 0 1])", nargout=1)
    spec = ChebfunTestSpec(
        category="synthetic",
        name="test_mixed_pass_vector",
        path=Path("synthetic/test_mixed_pass_vector.m"),
    )
    result = result_from_pass_vector(spec, raw_mixed)
    assert result.passed is False
    assert result.pass_vector == (True, True, False, True)
    assert result.failed_indices == (3,)
