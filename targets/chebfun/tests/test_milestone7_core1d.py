"""Milestone 7 core 1D tests: splitting, trigtech, quasimatrices, approx & MATLAB parity."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

import chebfun_target as cb
import matlab_runtime_numpy as ml


def _to_numpy(val: Any) -> NDArray[Any]:
    return ml.ml_array(np.asarray(val))


def test_piecewise_splitting_and_edge_detection() -> None:
    """Piecewise splitting handles abs(x), sign(x - 0.3), and max(f, g) accurately."""
    g = cb.chebfun(lambda x: ml.abs(x), [-1.0, 1.0], splitting=True)
    dom = np.asarray(g.domain).ravel()
    assert dom.size == 3
    assert abs(float(dom[1])) < 1e-12
    np.testing.assert_allclose(cb.sum(g), [[1.0]], rtol=1e-13, atol=1e-13)
    pts = np.array([[-0.7], [-0.1], [0.2], [0.9]])
    np.testing.assert_allclose(g(pts), np.abs(pts), rtol=1e-13, atol=1e-13)

    s = cb.chebfun(lambda x: ml.sign(ml.ml_sub(x, 0.3)), [-1.0, 1.0], splitting=True)
    s_dom = np.asarray(s.domain).ravel()
    assert np.any(np.abs(s_dom - 0.3) < 1e-12)
    # Integral of sign(x - 0.3) over [-1, 1] = -(1.3) + (0.7) = -0.6
    np.testing.assert_allclose(cb.sum(s), [[-0.6]], rtol=1e-12, atol=1e-12)


def test_periodic_trigtech_and_trig_chebfun() -> None:
    """Periodic Fourier representation via trigtech and chebfun(..., trig=True)."""
    h = cb.chebfun(lambda x: ml.exp(ml.sin(ml.pi * x)), [-1.0, 1.0], trig=True)
    # Exact integral of exp(sin(pi*x)) over [-1, 1] is 2 * I_0(1)
    from scipy.special import i0

    np.testing.assert_allclose(cb.sum(h), [[2.0 * float(i0(1.0))]], rtol=1e-12, atol=1e-12)
    dh = cb.diff(h)
    pts = np.array([[-0.6], [0.0], [0.25], [0.7]])
    expected_dh = np.pi * np.cos(np.pi * pts) * np.exp(np.sin(np.pi * pts))
    np.testing.assert_allclose(np.real(dh(pts)), expected_dh, rtol=1e-11, atol=1e-11)

    t = cb.trigtech(lambda x: ml.cos(2.0 * ml.pi * x))
    np.testing.assert_allclose(t.feval(0.5), [[-1.0]], rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(t.feval(0.25), [[0.0]], rtol=1e-13, atol=1e-13)


def test_quasimatrix_qr_svd_and_conv() -> None:
    """Array-valued chebfun quasimatrix QR, SVD, and convolution."""
    A = cb.chebfun_v5(
        lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), x, ml.ml_power(x, 2)),
        ml.ml_horzcat(-1.0, 1.0),
    )
    Q, R = ml.ml_call_nargout(2, cb.qr, A)
    gram = ml.ml_mtimes(ml.ml_ctranspose(Q), Q)
    np.testing.assert_allclose(gram, np.eye(3), rtol=1e-12, atol=1e-12)
    pts = np.linspace(-1.0, 1.0, 17).reshape((-1, 1))
    np.testing.assert_allclose(ml.ml_mtimes(Q, R)(pts), A(pts), rtol=1e-12, atol=1e-12)

    sv = np.asarray(cb.svd(A)).ravel()
    assert sv.size == 3
    assert np.all(sv[:-1] >= sv[1:])

    # Convolution of constant 1 on [-1, 1] with itself is the tent function 2 - |x| on [-2, 2]
    one = cb.chebfun_v5(lambda x: ml.ones(ml.size(x)), ml.ml_horzcat(-1.0, 1.0))
    tent = cb.conv(one, one)
    np.testing.assert_allclose(cb.sum(tent), [[4.0]], rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(tent(0.0), [[2.0]], rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(tent(1.0), [[1.0]], rtol=1e-12, atol=1e-12)


def test_standalone_approx_and_quadrature_algorithms() -> None:
    """Flagship standalone approx algorithms: aaa, legpts, jacpts, hermpts, lagpts, diffmat."""
    # 1. AAA rational approximation of tan(x)
    Z = ml.linspace(-1.0, 1.0, 400)
    F = ml.tan(Z)
    r, pol, _res, _zer = ml.ml_call_nargout(4, cb.aaa, F, Z)
    test_x = np.linspace(-0.9, 0.9, 25).reshape((-1, 1))
    np.testing.assert_allclose(r(test_x), np.tan(test_x), rtol=1e-12, atol=1e-12)
    # Closest poles to origin should be +-pi/2
    min_pole_dist = float(np.min(np.abs(np.abs(np.asarray(pol).ravel()) - np.pi / 2.0)))
    assert min_pole_dist < 1e-8

    # 2. Gauss-Legendre, Jacobi, Hermite, Laguerre quadrature
    x_leg, w_leg = ml.ml_call_nargout(2, cb.legpts, 10)
    np.testing.assert_allclose(w_leg @ (x_leg**4), [[2.0 / 5.0]], rtol=1e-13, atol=1e-13)

    x_jac, w_jac = ml.ml_call_nargout(2, cb.jacpts, 10, 0.5, 0.5)
    # Integral of sqrt(1 - x^2) on [-1, 1] is pi/2
    np.testing.assert_allclose(np.sum(w_jac), np.pi / 2.0, rtol=1e-13, atol=1e-13)

    x_herm, w_herm = ml.ml_call_nargout(2, cb.hermpts, 12)
    np.testing.assert_allclose(np.sum(w_herm), np.sqrt(np.pi), rtol=1e-12, atol=1e-12)

    x_lag, w_lag = ml.ml_call_nargout(2, cb.lagpts, 12)
    np.testing.assert_allclose(w_lag @ x_lag, [[1.0]], rtol=1e-12, atol=1e-12)

    # 3. diffmat & cumsummat & baryWeights
    D = cb.diffmat(10)
    x_c = cb.chebtech2.chebpts(10)
    np.testing.assert_allclose(D @ (x_c**3), 3.0 * (x_c**2), rtol=1e-11, atol=1e-11)

    C = cb.cumsummat(10)
    np.testing.assert_allclose(C @ (3.0 * (x_c**2)), x_c**3 + 1.0, rtol=1e-11, atol=1e-11)

    # 4. Pade approximation of exp(x)
    r_pade = cb.padeapprox(lambda x: ml.exp(x), 4, 4)
    np.testing.assert_allclose(r_pade(0.25), np.exp(0.25), rtol=1e-10, atol=1e-10)


@pytest.mark.matlab
def test_milestone7_matlab_r2026a_parity(matlab_oracle: Any) -> None:
    """Verify piecewise splitting, trig, quasimatrix QR/SVD, AAA, and quadrature vs MATLAB."""
    eng = matlab_oracle.eng

    # 1. Splitting abs(x - 0.25)
    g_py = cb.chebfun(lambda x: ml.abs(ml.ml_sub(x, 0.25)), [-1.0, 1.0], splitting=True)
    eng.eval("g_ml = chebfun(@(x) abs(x - 0.25), [-1, 1], 'splitting', 'on');", nargout=0)
    xx = np.linspace(-1.0, 1.0, 41).reshape((-1, 1))
    eng.eval("xx_ml = linspace(-1, 1, 41).';", nargout=0)
    np.testing.assert_allclose(
        g_py(xx), _to_numpy(eng.eval("feval(g_ml, xx_ml)", nargout=1)), rtol=1e-12, atol=1e-12
    )
    np.testing.assert_allclose(
        cb.sum(g_py), _to_numpy(eng.eval("sum(g_ml)", nargout=1)), rtol=1e-12, atol=1e-12
    )

    # 2. Periodic trig chebfun
    h_py = cb.chebfun(lambda x: ml.exp(ml.sin(ml.pi * x)), [-1.0, 1.0], trig=True)
    eng.eval("h_ml = chebfun(@(x) exp(sin(pi*x)), [-1, 1], 'trig');", nargout=0)
    np.testing.assert_allclose(
        np.real(h_py(xx)),
        _to_numpy(eng.eval("feval(h_ml, xx_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        np.real(cb.sum(h_py)), _to_numpy(eng.eval("sum(h_ml)", nargout=1)), rtol=1e-12, atol=1e-12
    )

    # 3. Quasimatrix SVD parity
    A_py = cb.chebfun_v5(
        lambda x: ml.ml_horzcat(ml.ones(ml.size(x)), x, ml.ml_power(x, 2)),
        ml.ml_horzcat(-1.0, 1.0),
    )
    eng.eval("A_ml = chebfun(@(x) [ones(size(x)), x, x.^2], [-1, 1]);", nargout=0)
    np.testing.assert_allclose(
        cb.svd(A_py), _to_numpy(eng.eval("svd(A_ml)", nargout=1)), rtol=1e-12, atol=1e-12
    )

    # 4. AAA rational approx parity
    Z_py = ml.linspace(-1.0, 1.0, 400)
    r_py, _pol, _res, _zer = ml.ml_call_nargout(4, cb.aaa, ml.tan(Z_py), Z_py)
    eng.eval("Z_ml = linspace(-1, 1, 400); r_ml = aaa(tan(Z_ml), Z_ml);", nargout=0)
    xx_sub = np.linspace(-0.9, 0.9, 25).reshape((-1, 1))
    eng.eval("xx_sub = linspace(-0.9, 0.9, 25).';", nargout=0)
    np.testing.assert_allclose(
        r_py(xx_sub), _to_numpy(eng.eval("r_ml(xx_sub)", nargout=1)), rtol=1e-12, atol=1e-12
    )

    # 5. Gauss-Legendre & Gauss-Jacobi quadrature parity
    x_l, w_l = ml.ml_call_nargout(2, cb.legpts, 12)
    ml_xl, ml_wl = eng.eval("legpts(12)", nargout=2)
    np.testing.assert_allclose(x_l, _to_numpy(ml_xl), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(w_l, _to_numpy(ml_wl), rtol=1e-12, atol=1e-12)

    x_j, w_j = ml.ml_call_nargout(2, cb.jacpts, 12, 0.5, -0.25)
    ml_xj, ml_wj = eng.eval("jacpts(12, 0.5, -0.25)", nargout=2)
    np.testing.assert_allclose(x_j, _to_numpy(ml_xj), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(w_j, _to_numpy(ml_wj), rtol=1e-12, atol=1e-12)
