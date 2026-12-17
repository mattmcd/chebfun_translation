"""Milestone 6 OOP, preferences, thin Pythonic facade, and adversarial edge-case tests."""

from __future__ import annotations

import numpy as np
import pytest

import chebfun_target as cb
import matlab_runtime_numpy as ml
from matlab_backends import translate_source


def test_pythonic_facade_sympy_matlab_workflow() -> None:
    """Verify ergonomic ``cb.var``, ``cb.chebfun``, ``cb.diff``, ``cb.chebop``, ``L.solve``."""
    x = cb.var("x", [0.0, 1.0])
    f = cb.sin(5.0 * x) + x**2

    # Evaluation & calculus
    xx = np.linspace(0.0, 1.0, 21).reshape((-1, 1))
    np.testing.assert_allclose(f(xx), np.sin(5.0 * xx) + xx**2, rtol=1e-12, atol=1e-12)

    df = cb.diff(f)
    np.testing.assert_allclose(df(xx), 5.0 * np.cos(5.0 * xx) + 2.0 * xx, rtol=1e-11, atol=1e-11)

    area = float(ml.ml_scalar(cb.sum(f)))
    exact_area = (1.0 - np.cos(5.0)) / 5.0 + 1.0 / 3.0
    np.testing.assert_allclose(area, exact_area, rtol=1e-12, atol=1e-12)

    # Roots & extrema
    g = cb.sin(3.0 * np.pi * x)
    r = np.sort(cb.roots(g).ravel())
    np.testing.assert_allclose(r, [0.0, 1.0 / 3.0, 2.0 / 3.0, 1.0], atol=1e-12)

    # Reflected NumPy scalar precedence
    scaled = np.float64(2.5) * x + np.array([[1.0]])
    np.testing.assert_allclose(scaled(0.4), [[2.0]], rtol=1e-13)

    # Linear BVP: u'' - u = 0 on [0, 1], u(0) = 1, u(1) = 0
    L = cb.chebop(lambda u: cb.diff(u, 2) - u, [0.0, 1.0], lbc=1.0, rbc=0.0)
    u = L.solve(0.0)
    exact_u = np.sinh(1.0 - xx) / np.sinh(1.0)
    np.testing.assert_allclose(u(xx), exact_u, rtol=1e-12, atol=1e-12)


def test_mechanically_translated_chebtech_hierarchy_and_cow() -> None:
    """Verify inheritance, static dispatch, and Copy-on-Write isolation on translated classes."""
    assert issubclass(cb.chebtech2, cb.chebtech)
    assert issubclass(cb.chebtech1, cb.chebtech)
    assert issubclass(cb.chebtech, cb.smoothfun)
    assert issubclass(cb.smoothfun, cb.onefun)

    # Abstract static dispatch: 1st-kind vs 2nd-kind Chebyshev grids differ
    x1 = cb.chebtech1.chebpts(5)
    x2 = cb.chebtech2.chebpts(5)
    assert abs(float(x2[0, 0]) - (-1.0)) < 1e-15
    assert abs(float(x1[0, 0]) - (-1.0)) > 1e-2

    # Value-class Copy-on-Write: mutating a copy via prolong/plus must not alter original
    f = cb.chebtech2(lambda t: np.sin(t))
    orig_len = ml.ml_int(f.length())
    orig_coeffs = f.coeffs.copy()

    g = f.prolong(orig_len + 10)
    assert ml.ml_int(g.length()) == orig_len + 10
    assert ml.ml_int(f.length()) == orig_len
    np.testing.assert_array_equal(f.coeffs, orig_coeffs)

    h = f + 3.0
    np.testing.assert_allclose(h(0.0), [[3.0]], atol=1e-14)
    np.testing.assert_allclose(f(0.0), [[0.0]], atol=1e-14)


def test_nested_nargout_isolation_and_varargout() -> None:
    """Verify nested single-output calls inside multi-output functions do not leak nargout."""
    f = cb.chebtech2(lambda t: np.cos(np.pi * t))
    vals, pos = ml.ml_call_nargout(2, ml.minandmax, f)
    assert vals.shape == (2, 1)
    assert pos.shape == (2, 1)
    np.testing.assert_allclose(vals[1, 0], 1.0, atol=1e-13)
    np.testing.assert_allclose(vals[0, 0], -1.0, atol=1e-13)
    assert ml.nargout() == 1

    # varargout compiled through matlab-backends
    src = """
function varargout = multi_out(x)
    varargout{1} = x + 1;
    if nargout > 1
        varargout{2} = x + 2;
    end
    if nargout > 2
        varargout{3} = x + 3;
    end
end
"""
    code = translate_source(src, module_name="multi_out")
    ns: dict[str, object] = {}
    exec(code, ns)  # noqa: S102
    fn = ns["multi_out"]
    assert callable(fn)
    np.testing.assert_allclose(fn(10), [[11.0]])
    a, b = ml.ml_call_nargout(2, fn, 10)
    np.testing.assert_allclose(a, [[11.0]])
    np.testing.assert_allclose(b, [[12.0]])
    a, b, c = ml.ml_call_nargout(3, fn, 10)
    np.testing.assert_allclose(c, [[13.0]])


def test_adversarial_unhappy_singularities_and_error_catching() -> None:
    """Adversarial paths: unhappy sqrt(x+1), removable singularity sin(x)/x, try/catch ME."""
    # Unhappy non-smooth function on [-1, 1] returns ishappy=False cleanly without hanging
    pref = cb.chebtech.techPref()
    pref.maxLength = 257
    f_unhappy = cb.chebtech2(lambda t: np.sqrt(t + 1.0), ml.ml_empty(), pref)
    assert not bool(ml.ml_bool(f_unhappy.ishappy))

    # Removable singularity sin(x)/x at x=0 is extrapolated cleanly by chebtech2
    def _sinc(t: np.ndarray) -> np.ndarray:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.sin(t) / t

    f_sinc = cb.chebtech2(_sinc)
    assert bool(ml.ml_bool(f_sinc.ishappy))
    np.testing.assert_allclose(f_sinc(0.0), [[1.0]], atol=1e-13)

    # try/catch ME preserves MATLAB error identifier
    src = """
function id = catch_test()
    try
        error('CHEBFUN:adversarial:boom', 'kaboom');
        id = 'none';
    catch ME
        id = ME.identifier;
    end
end
"""
    code = translate_source(src, module_name="catch_test")
    ns: dict[str, object] = {}
    exec(code, ns)  # noqa: S102
    fn = ns["catch_test"]
    assert callable(fn)
    assert fn() == "CHEBFUN:adversarial:boom"


def test_preferences_layer_defaults_and_reset() -> None:
    p = cb.chebfunpref()
    assert bool(p.splitting) is False
    assert float(p.chebfuneps) == pytest.approx(2.0**-52)
    assert int(p.minSamples) == 17

    cb.chebfunpref.setDefaults("splitting", True)
    try:
        p2 = cb.chebfunpref()
        assert bool(p2.splitting) is True
    finally:
        cb.chebfunpref.setDefaults("factory")

    p3 = cb.chebfunpref()
    assert bool(p3.splitting) is False

    op_p = cb.cheboppref()
    assert op_p.discretization == "values"
    assert float(op_p.bvpTol) == pytest.approx(5e-13)
    op_p.discretization = "ultraS"
    assert op_p.discretization is cb.ultraS
    assert ml.func2str(op_p.ivpSolver) == "chebfun.ode113"
