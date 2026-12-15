"""Unit tests for the NumPy IR code-generation backend."""

from __future__ import annotations

from typing import Any

import numpy as np

import matlab_runtime_numpy as ml
from matlab_backends import translate_source


def _exec_translated(code: str) -> dict[str, Any]:
    ns: dict[str, Any] = {}
    exec(compile(code, "<translated>", "exec"), ns)
    return ns


def test_translate_and_execute_function_with_cow_nargout_and_end() -> None:
    matlab_src = """
    function [y, s] = scale_and_sum(x, k)
        if nargin < 2
            k = 2;
        end
        x(1:2:end) = x(1:2:end) * k;
        y = x;
        if nargout > 1
            s = sum(y);
        end
    end
    """
    py_code = translate_source(matlab_src)
    ns = _exec_translated(py_code)
    fn = ns["scale_and_sum"]

    # Verify Copy-on-Write: caller's array must not be mutated
    orig = ml.ml_vertcat(1, 2, 3, 4)
    orig_snapshot = orig.copy()
    y = fn(orig)
    np.testing.assert_allclose(orig, orig_snapshot)
    np.testing.assert_allclose(y, [[2], [2], [6], [4]])

    # Verify nargout == 2 and explicit k = 3
    y2, s2 = ml.ml_call_nargout(2, fn, orig, 3)
    np.testing.assert_allclose(y2, [[3], [2], [9], [4]])
    np.testing.assert_allclose(s2, [[18]])


def test_translate_pass_keyword_escaping() -> None:
    matlab_src = """
    function pass = test_simple()
        pass(1) = (1 + 1 == 2);
        pass(2) = (2 * 3 == 6);
    end
    """
    py_code = translate_source(matlab_src)
    ns = _exec_translated(py_code)
    res = ns["test_simple"]()
    assert res.shape == (1, 2)
    assert res.tolist() == [[True, True]]
