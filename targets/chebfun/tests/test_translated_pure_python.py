"""Pure-Python tests executing machine-translated Chebfun kernels and tests (no MATLAB)."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import numpy as np
import pytest

import matlab_runtime_numpy as ml
from chebfun_target import Chebfun, chebfun, chebop, chebtech2, standardChop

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


def test_chebfun_demo_extensions_cumsum_roots_extrema_and_ufuncs() -> None:
    """Verify chebfun('x', [a, b]), ufunc composition, cumsum, roots, minandmax, and norm."""
    x = chebfun("x", [0.0, 2.0 * np.pi])
    f = ml.exp(-0.3 * x) * ml.sin(2.0 * x)

    # Indefinite integral via translated @chebtech/cumsum.m
    indef = ml.cumsum(f)
    np.testing.assert_allclose(indef(0.0), [[0.0]], atol=1e-13)
    np.testing.assert_allclose(indef(2.0 * np.pi), f.sum(), rtol=1e-12, atol=1e-12)
    xx = np.linspace(0.0, 2.0 * np.pi, 31).reshape((-1, 1))
    np.testing.assert_allclose(indef.diff()(xx), f(xx), rtol=1e-11, atol=1e-11)

    # Roots and extrema on [0, 2*pi]
    s = ml.sin(x)
    r = ml.roots(s).ravel()
    np.testing.assert_allclose(r, [0.0, np.pi, 2.0 * np.pi], rtol=1e-12, atol=1e-12)
    with ml.nargout_context(2):
        vals, pos = ml.minandmax(s)
    np.testing.assert_allclose(vals.ravel(), [-1.0, 1.0], rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(pos.ravel(), [1.5 * np.pi, 0.5 * np.pi], rtol=1e-11, atol=1e-11)

    # L2 and L-inf norms
    np.testing.assert_allclose(ml.norm(s), [[np.sqrt(np.pi)]], rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(ml.norm(s, ml.inf), [[1.0]], rtol=1e-12, atol=1e-12)

    # Division / Runge function
    x1 = chebfun("x", [-1.0, 1.0])
    runge = ml.ml_rdivide(1.0, 1.0 + 25.0 * ml.ml_power(x1, 2))
    np.testing.assert_allclose(runge.sum(), [[(2.0 / 5.0) * np.arctan(5.0)]], rtol=1e-12)


def test_chebop_exploring_odes_bvps_pure_python() -> None:
    """Verify MATLAB-style chebop BVP solves for boundary layer, Airy, and Neumann problems."""
    # 1. Advection-diffusion boundary layer: eps*u'' + u' = 1, u(0)=u(1)=0
    eps_val = 0.05
    op_bl = chebop(0.0, 1.0)
    op_bl.op = lambda _x, u: eps_val * ml.diff(u, 2) + ml.diff(u)
    op_bl.lbc = 0.0
    op_bl.rbc = 0.0
    u_bl = ml.ml_mldivide(op_bl, 1.0)
    xx = np.linspace(0.0, 1.0, 41).reshape((-1, 1))
    u_exact = xx - (1.0 - np.exp(-xx / eps_val)) / (1.0 - np.exp(-1.0 / eps_val))
    np.testing.assert_allclose(u_bl(xx), u_exact, rtol=1e-11, atol=1e-11)

    # 2. Neumann steady-state heat BVP: u'' - u = -x, u'(0) = 0, u(1) = 1
    op_neu = chebop(0.0, 1.0)
    op_neu.op = lambda _x, u: ml.diff(u, 2) - u
    op_neu.lbc = lambda u: ml.diff(u)
    op_neu.rbc = 1.0
    x = chebfun("x", [0.0, 1.0])
    u_neu = ml.ml_mldivide(op_neu, -x)
    u_neu_exact = xx + np.tanh(1.0) * np.cosh(xx) - np.sinh(xx)
    np.testing.assert_allclose(u_neu(xx), u_neu_exact, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(ml.feval(ml.diff(u_neu), 0.0), [[0.0]], atol=1e-11)
    np.testing.assert_allclose(u_neu(1.0), [[1.0]], atol=1e-12)

    # 3. Variable-coefficient Airy equation: eps*u'' - x*u = 0, u(-1)=1, u(1)=0
    op_airy = chebop(-1.0, 1.0)
    op_airy.op = lambda xv, u: 0.01 * ml.diff(u, 2) - ml.ml_times(xv, u)
    op_airy.lbc = 1.0
    op_airy.rbc = 0.0
    u_airy = ml.ml_mldivide(op_airy, 0.0)
    assert isinstance(u_airy, Chebfun)
    np.testing.assert_allclose(u_airy(-1.0), [[1.0]], atol=1e-12)
    np.testing.assert_allclose(u_airy(1.0), [[0.0]], atol=1e-12)
    # Check PDE residual at interior points
    x_int = np.linspace(-0.9, 0.9, 25).reshape((-1, 1))
    res = 0.01 * u_airy.diff(2)(x_int) - x_int * u_airy(x_int)
    np.testing.assert_allclose(res, 0.0, atol=1e-9)


def test_singularity_safeguards_and_high_degree_subdivided_roots() -> None:
    """Verify clear errors on poles/singularities and fast subdivided roots for high degree."""
    # Smooth tan on [0, 1] succeeds cleanly
    x_ok = chebfun("x", [0.0, 1.0])
    f_ok = ml.tan(x_ok)
    assert f_ok.ishappy and f_ok.length() < 60
    np.testing.assert_allclose(f_ok(0.5), [[np.tan(0.5)]], rtol=1e-13)

    # tan on [0, 8] crosses poles -> fails fast with a clear ValueError
    x_pole = chebfun("x", [0.0, 8.0])
    with pytest.raises(ValueError, match="did not converge|non-finite"):
        ml.tan(x_pole)

    # 1 / x on [-1, 1] hits Inf at x = 0 -> fails immediately on non-finite check
    x_sym = chebfun("x", [-1.0, 1.0])
    with pytest.raises(ValueError, match="non-finite"):
        ml.ml_rdivide(1.0, x_sym)

    # High-degree smooth function (degree > 50) triggers recursive roots subdivision
    f_osc = ml.sin(120.0 * x_sym)
    assert f_osc.length() > 140
    r = ml.roots(f_osc).ravel()
    k_max = int(np.floor(120.0 / np.pi))
    expected_roots = np.arange(-k_max, k_max + 1, dtype=np.float64) * (np.pi / 120.0)
    assert r.size == expected_roots.size
    np.testing.assert_allclose(r, expected_roots, rtol=1e-12, atol=1e-12)
