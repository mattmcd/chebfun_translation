"""MATLAB R2026a oracle package for executing and asserting Chebfun tests."""

from matlab_oracle._version import __version__
from matlab_oracle.discovery import (
    STARTER_TEST_IDS,
    ChebfunTestSpec,
    discover_chebfun_tests,
    discover_starter_tests,
)
from matlab_oracle.engine import (
    MATLAB_STARTUP_OPTIONS,
    MatlabEngineUnavailableError,
    MatlabOracleSession,
)
from matlab_oracle.paths import find_repo_root, get_chebfun_root, get_matlab_scripts_dir
from matlab_oracle.runner import (
    ChebfunTestResult,
    normalize_int_vector,
    normalize_pass_vector,
    result_from_matlab_struct,
    result_from_pass_vector,
)

__all__ = [
    "ChebfunTestResult",
    "ChebfunTestSpec",
    "MATLAB_STARTUP_OPTIONS",
    "MatlabEngineUnavailableError",
    "MatlabOracleSession",
    "STARTER_TEST_IDS",
    "__version__",
    "discover_chebfun_tests",
    "discover_starter_tests",
    "find_repo_root",
    "get_chebfun_root",
    "get_matlab_scripts_dir",
    "normalize_int_vector",
    "normalize_pass_vector",
    "result_from_matlab_struct",
    "result_from_pass_vector",
]
