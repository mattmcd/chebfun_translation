"""Pure-Python tests executing machine-translated Chebfun kernels and tests (no MATLAB)."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import numpy as np
import pytest

import matlab_runtime_numpy as ml
from chebfun_target import Chebfun, chebfun, chebtech2, standardChop

_TRANSLATED_TESTS_DIR = Path(__file__).resolve().parent / "translated"


def _load_translated_test_func(module_name: str, func_name: str) -> Any:
    path = _TRANSLATED_TESTS_DIR / f"{module_name}.py"
    spec = importlib.util.spec_from_file_location(f"translated_{module_name}", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, func_name)


@pytest.mark.parametrize(
    ("module_name", "func_name", "expected_subtests"),
    [
        ("test_chebpts", "test_chebpts", 11),
        ("test_vals2coeffs", "test_vals2coeffs", 8),
        ("test_alias", "test_alias", 11),
    ],
)
def test_translated_chebfun_m_tests_pass_pure_python(
    module_name: str,
    func_name: str,
    expected_subtests: int,
) -> None:
    """Execute machine-translated Chebfun test_*.m files in pure Python/NumPy."""
    fn = _load_translated_test_func(module_name, func_name)
    pass_vec = ml.ml_array(fn()).ravel(order="F")
    assert pass_vec.size == expected_subtests
    failed = [int(i + 1) for i, ok in enumerate(pass_vec) if not bool(ok)]
    assert not failed, f"{func_name} failed subtests {failed}: {pass_vec.tolist()}"


def test_chebtech2_coeffs2vals_roundtrip_and_symmetries() -> None:
    c = ml.ml_colon(1, 5).T
    v = chebtech2.coeffs2vals(c)
    v_true = np.array([[3.0], [-4.0 + np.sqrt(2.0)], [3.0], [-4.0 - np.sqrt(2.0)], [15.0]])
    np.testing.assert_allclose(v, v_true, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(chebtech2.vals2coeffs(v), c, rtol=1e-13, atol=1e-13)


def test_standard_chop_pure_python() -> None:
    k = ml.ml_colon(1, 50)
    coeffs = ml.ml_power(10.0, ml.ml_neg(k))
    cutoff = ml.ml_int(standardChop(coeffs, ml.eps))
    assert 15 <= cutoff <= 20


def test_1d_chebfun_vertical_slice_calculus_pure_python() -> None:
    """Verify adaptive 1D Chebfun construction, +, -, *, diff, sum on [0, pi] and [-1, 1]."""
    f = chebfun(lambda x: np.sin(x), [0.0, np.pi])
    g = chebfun(lambda x: np.cos(x), [0.0, np.pi])
    assert isinstance(f, Chebfun)
    assert f.ishappy and g.ishappy

    xx = np.linspace(0.0, np.pi, 50).reshape((-1, 1))

    # Evaluation
    np.testing.assert_allclose(f(xx), np.sin(xx), rtol=1e-13, atol=1e-13)

    # +, -, *
    np.testing.assert_allclose((f + g)(xx), np.sin(xx) + np.cos(xx), rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose((f - g)(xx), np.sin(xx) - np.cos(xx), rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose((f * g)(xx), np.sin(xx) * np.cos(xx), rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose((2.5 * f + 1.0)(xx), 2.5 * np.sin(xx) + 1.0, rtol=1e-13, atol=1e-13)

    # diff (1st and 2nd derivatives)
    np.testing.assert_allclose(f.diff()(xx), np.cos(xx), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(f.diff(2)(xx), -np.sin(xx), rtol=1e-11, atol=1e-11)

    # sum (definite integral on [0, pi])
    np.testing.assert_allclose(f.sum(), [[2.0]], rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose((f * f).sum(), [[np.pi / 2.0]], rtol=1e-13, atol=1e-13)

    # Runge function on [-1, 1]
    runge = chebfun(lambda x: 1.0 / (1.0 + 25.0 * x**2), [-1.0, 1.0])
    assert runge.ishappy
    exact_int = (2.0 / 5.0) * np.arctan(5.0)
    np.testing.assert_allclose(runge.sum(), [[exact_int]], rtol=1e-13, atol=1e-13)
