"""Pytest configuration for targets/chebfun-nd pure-Python and MATLAB parity tests."""

from __future__ import annotations

import importlib.util

if importlib.util.find_spec("matlab_oracle") is not None:
    pytest_plugins = ["matlab_oracle.pytest_plugin"]
collect_ignore = ["translated"]
