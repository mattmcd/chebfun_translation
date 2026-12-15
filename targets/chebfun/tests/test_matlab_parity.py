"""Numerical parity tests comparing pure-Python translated Chebfun against MATLAB R2026a."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target import chebfun, chebop, chebtech, chebtech2, standardChop
from matlab_oracle.engine import MatlabOracleSession


def _to_numpy(val: Any) -> NDArray[Any]:
    return ml.ml_array(np.asarray(val))


@pytest.mark.matlab
def test_chebtech2_kernels_parity_against_matlab_r2026a(
    matlab_oracle: MatlabOracleSession,
) -> None:
    eng = matlab_oracle.eng

    # 1. chebpts (x, w, v, t) for n = 17
    n = 17
    py_x, py_w, py_v, py_t = ml.ml_call_nargout(4, chebtech2.chebpts, n)
    ml_x, ml_w, ml_v, ml_t = eng.eval(f"chebtech2.chebpts({n})", nargout=4)
    np.testing.assert_allclose(py_x, _to_numpy(ml_x), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(py_w, _to_numpy(ml_w), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(py_v, _to_numpy(ml_v), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(py_t, _to_numpy(ml_t), rtol=1e-12, atol=1e-12)

    # 2. vals2coeffs, coeffs2vals, alias, clenshaw
    py_vals = np.exp(py_x) * np.sin(3.0 * py_x)
    py_coeffs = chebtech2.vals2coeffs(py_vals)
    ml_coeffs = eng.eval(
        "chebtech2.vals2coeffs(exp(chebtech2.chebpts(17)).*sin(3*chebtech2.chebpts(17)))",
        nargout=1,
    )
    np.testing.assert_allclose(py_coeffs, _to_numpy(ml_coeffs), rtol=1e-12, atol=1e-12)

    py_roundtrip = chebtech2.coeffs2vals(py_coeffs)
    ml_roundtrip = eng.eval(
        "chebtech2.coeffs2vals("
        "chebtech2.vals2coeffs(exp(chebtech2.chebpts(17)).*sin(3*chebtech2.chebpts(17))))",
        nargout=1,
    )
    np.testing.assert_allclose(py_roundtrip, _to_numpy(ml_roundtrip), rtol=1e-12, atol=1e-12)

    py_alias = chebtech2.alias(py_coeffs, 9)
    ml_alias = eng.eval(
        "chebtech2.alias("
        "chebtech2.vals2coeffs(exp(chebtech2.chebpts(17)).*sin(3*chebtech2.chebpts(17))), 9)",
        nargout=1,
    )
    np.testing.assert_allclose(py_alias, _to_numpy(ml_alias), rtol=1e-12, atol=1e-12)

    xx = np.linspace(-1.0, 1.0, 25).reshape((-1, 1))
    py_clen = chebtech.clenshaw(xx, py_coeffs)
    ml_clen = eng.eval(
        "chebtech.clenshaw(linspace(-1, 1, 25).', "
        "chebtech2.vals2coeffs(exp(chebtech2.chebpts(17)).*sin(3*chebtech2.chebpts(17))))",
        nargout=1,
    )
    np.testing.assert_allclose(py_clen, _to_numpy(ml_clen), rtol=1e-12, atol=1e-12)

    # 3. standardChop exact integer parity
    k = ml.ml_colon(1, 50)
    c_test = ml.ml_power(10.0, ml.ml_neg(k))
    py_cut = ml.ml_int(standardChop(c_test, 1e-12))
    ml_cut = int(eng.eval("standardChop(10.^-(1:50), 1e-12)", nargout=1))
    assert py_cut == ml_cut


@pytest.mark.matlab
def test_1d_chebfun_operations_parity_against_matlab_r2026a(
    matlab_oracle: MatlabOracleSession,
) -> None:
    """Compare translated 1D Chebfun (+, -, *, diff, sum, feval) vs MATLAB R2026a."""
    eng = matlab_oracle.eng

    # Pure-Python translated Chebfun on [0, pi]
    f_py = chebfun(lambda x: np.exp(0.3 * x) * np.sin(2.0 * x), [0.0, np.pi])
    g_py = chebfun(lambda x: np.cos(1.5 * x) + 0.5 * x, [0.0, np.pi])
    xx = np.linspace(0.0, np.pi, 41).reshape((-1, 1))

    # Native MATLAB R2026a Chebfun on [0, pi]
    eng.eval("f_ml = chebfun(@(x) exp(0.3*x).*sin(2*x), [0, pi]);", nargout=0)
    eng.eval("g_ml = chebfun(@(x) cos(1.5*x) + 0.5*x, [0, pi]);", nargout=0)
    eng.eval("xx_ml = linspace(0, pi, 41).';", nargout=0)

    # Construction / evaluation parity
    np.testing.assert_allclose(
        f_py(xx), _to_numpy(eng.eval("feval(f_ml, xx_ml)", nargout=1)), rtol=1e-12, atol=1e-12
    )
    # Plus parity
    np.testing.assert_allclose(
        (f_py + g_py)(xx),
        _to_numpy(eng.eval("feval(f_ml + g_ml, xx_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    # Minus parity
    np.testing.assert_allclose(
        (f_py - g_py)(xx),
        _to_numpy(eng.eval("feval(f_ml - g_ml, xx_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    # Times parity
    np.testing.assert_allclose(
        (f_py * g_py)(xx),
        _to_numpy(eng.eval("feval(f_ml .* g_ml, xx_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    # Diff parity
    np.testing.assert_allclose(
        f_py.diff()(xx),
        _to_numpy(eng.eval("feval(diff(f_ml), xx_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    # Sum (definite integral) parity
    np.testing.assert_allclose(
        f_py.sum(),
        _to_numpy(eng.eval("sum(f_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        (f_py * g_py).sum(),
        _to_numpy(eng.eval("sum(f_ml .* g_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )


@pytest.mark.matlab
def test_demo_extensions_and_chebop_parity_against_matlab_r2026a(
    matlab_oracle: MatlabOracleSession,
) -> None:
    """Compare translated cumsum, roots, minandmax, norm, and chebop against MATLAB R2026a."""
    eng = matlab_oracle.eng

    # 1. cumsum, roots, minandmax, norm parity on [0, 8]
    x = chebfun("x", [0.0, 8.0])
    f_py = ml.sin(x) + 0.5 * ml.cos(2.3 * x)
    xx = np.linspace(0.0, 8.0, 41).reshape((-1, 1))

    eng.eval("x_ml = chebfun('x', [0, 8]);", nargout=0)
    eng.eval("f_ml = sin(x_ml) + 0.5*cos(2.3*x_ml);", nargout=0)
    eng.eval("xx_ml = linspace(0, 8, 41).';", nargout=0)

    np.testing.assert_allclose(
        ml.cumsum(f_py)(xx),
        _to_numpy(eng.eval("feval(cumsum(f_ml), xx_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.roots(f_py),
        _to_numpy(eng.eval("roots(f_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    with ml.nargout_context(2):
        py_vals, py_pos = ml.minandmax(f_py)
    ml_vals, ml_pos = eng.eval("minandmax(f_ml)", nargout=2)
    np.testing.assert_allclose(py_vals, _to_numpy(ml_vals), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(py_pos, _to_numpy(ml_pos), rtol=1e-10, atol=1e-10)
    np.testing.assert_allclose(
        ml.norm(f_py),
        _to_numpy(eng.eval("norm(f_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )

    # 2. Airy BVP chebop parity on [-1, 1]
    op_py = chebop(-1.0, 1.0)
    op_py.op = lambda xv, u: 0.008 * ml.diff(u, 2) - ml.ml_times(xv, u)
    op_py.lbc = 1.0
    op_py.rbc = 0.0
    u_py = ml.ml_mldivide(op_py, 0.0)
    xx_airy = np.linspace(-1.0, 1.0, 41).reshape((-1, 1))

    eng.eval("L_ml = chebop(-1, 1);", nargout=0)
    eng.eval("L_ml.op = @(x, u) 0.008*diff(u, 2) - x.*u;", nargout=0)
    eng.eval("L_ml.lbc = 1; L_ml.rbc = 0;", nargout=0)
    eng.eval("u_ml = L_ml \\ 0;", nargout=0)
    eng.eval("xx_airy = linspace(-1, 1, 41).';", nargout=0)
    np.testing.assert_allclose(
        u_py(xx_airy),
        _to_numpy(eng.eval("feval(u_ml, xx_airy)", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )
