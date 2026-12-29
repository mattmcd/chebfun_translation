"""Pure-Python 2D functional/adversarial tests and live MATLAB R2026a parity (M10.1)."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

import chebfun_nd
import matlab_runtime_numpy as ml
from chebfun_target.translated.chebfun._class import chebfun as ml_chebfun


def _to_numpy(val: Any) -> NDArray[Any]:
    return ml.ml_array(np.asarray(val))


def test_chebfun2_core_operations_and_factorizations() -> None:
    chebfun2 = chebfun_nd.chebfun2
    f = chebfun2(lambda x, y: ml.cos(ml.ml_times(x, y)))
    assert float(ml.ml_scalar(ml.ml_get(f, 0.5, -0.3))) == pytest.approx(
        np.cos(0.5 * -0.3), abs=1e-13
    )

    # Double integral of x^2 + y^2 over [0, 2] x [-1, 3]:
    # int_0^2 x^2 dx * 4 + 2 * int_-1^3 y^2 dy = (8/3)*4 + 2*(28/3) = 88/3
    g = chebfun2(
        lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)),
        ml.ml_horzcat(0.0, 2.0, -1.0, 3.0),
    )
    assert float(ml.ml_scalar(ml.ml_dispatch("sum2", g))) == pytest.approx(
        88.0 / 3.0, rel=1e-12
    )
    assert float(ml.ml_scalar(ml.ml_dispatch("integral2", g))) == pytest.approx(
        88.0 / 3.0, rel=1e-12
    )

    # Laplacian of x^2 + y^2 is identically 4
    lap_g = ml.ml_dispatch("laplacian", g)
    assert float(ml.ml_scalar(ml.ml_get(lap_g, 1.0, 1.0))) == pytest.approx(4.0, abs=1e-11)

    # SVD, QR, minandmax2 (with nargout > 1 isolation)
    u_svd, s_svd, v_svd = ml.ml_call_nargout(3, ml.svd, f)
    assert ml.ml_int(ml.size(s_svd, 1)) >= 1
    assert u_svd is not None and v_svd is not None

    mm, locs = ml.ml_call_nargout(2, ml.ml_dispatch, "minandmax2", g)
    np.testing.assert_allclose(mm, [[0.0, 13.0]], atol=1e-10)
    assert locs.shape == (2, 2)


def test_chebfun2_adversarial_zero_empty_complex_and_outer_product() -> None:
    chebfun2 = chebfun_nd.chebfun2

    # Empty chebfun2
    empty_f = chebfun2()
    assert ml.ml_bool(ml.isempty(empty_f))

    # Real zero and complex zero (regression for C99 Annex G inf / 1j -> no NaN in svd/norm)
    z = chebfun2(0)
    assert float(ml.ml_scalar(ml.norm(z))) == 0.0
    cz = ml.ml_mtimes(1j, z)
    assert float(ml.ml_scalar(ml.norm(cz))) == 0.0

    # Periodic ('trig') chebfun2
    ft = chebfun2(
        lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y))),
        "trig",
    )
    assert float(ml.ml_scalar(ml.ml_get(ft, 0.25, 0.5))) == pytest.approx(
        np.cos(np.pi * 0.25) * np.sin(np.pi * 0.5), abs=1e-13
    )

    # 1D outer product f * g.' produces a chebfun2 (via chebfun_m8 external_symbols bridge)
    fx = ml_chebfun(lambda x: ml.sin(x))
    gy = ml_chebfun(lambda y: ml.cos(y))
    h = ml.ml_mtimes(fx, ml.ml_transpose(gy))
    assert ml.ml_bool(ml.isa(h, "chebfun2"))
    assert float(ml.ml_scalar(ml.ml_get(h, 0.3, -0.4))) == pytest.approx(
        np.sin(-0.4) * np.cos(0.3), abs=1e-13
    )


def test_chebfun2v_vector_calculus_and_2d_roots() -> None:
    chebfun2 = chebfun_nd.chebfun2
    chebfun2v = chebfun_nd.chebfun2v

    # Gradient, divergence, curl on F = [x^2*y, -x*y^2]
    f1 = chebfun2(lambda x, y: ml.ml_times(ml.ml_power(x, 2), y))
    f2 = chebfun2(lambda x, y: ml.ml_neg(ml.ml_times(x, ml.ml_power(y, 2))))
    fv = chebfun2v(f1, f2)
    # div(F) = 2xy - 2xy = 0
    div_fv = ml.ml_dispatch("div", fv)
    assert float(ml.ml_scalar(ml.norm(div_fv))) < 1e-12
    # curl(F) = d(f2)/dx - d(f1)/dy = -y^2 - x^2
    curl_fv = ml.ml_dispatch("curl", fv)
    assert float(ml.ml_scalar(ml.ml_get(curl_fv, 0.4, -0.5))) == pytest.approx(
        -(0.4**2 + 0.5**2), abs=1e-12
    )

    # 2D isolated roots: x^2 + y^2 - 0.5 = 0 and y - x = 0 -> (+-0.5, +-0.5)
    c1 = chebfun2(lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), 0.5))
    c2 = chebfun2(lambda x, y: ml.ml_sub(y, x))
    r = ml.roots(chebfun2v(c1, c2))
    assert r.shape == (2, 2)
    r_sorted = r[np.argsort(r[:, 0])]
    np.testing.assert_allclose(r_sorted, [[-0.5, -0.5], [0.5, 0.5]], atol=1e-12)


def test_chebop2_poisson_helmholtz_and_complex_operator() -> None:
    chebfun2 = chebfun_nd.chebfun2
    chebop2 = chebfun_nd.chebop2

    # 1. Poisson PDE: u_xx + u_yy = -2*pi^2*sin(pi*x)*sin(pi*y), u = 0 on boundary of [0, 1]^2
    dom = ml.ml_horzcat(0.0, 1.0, 0.0, 1.0)
    exact = chebfun2(
        lambda x, y: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, y))),
        dom,
    )
    rhs = chebfun2(
        lambda x, y: ml.ml_times(
            ml.ml_mtimes(-2.0 * np.pi**2, ml.sin(ml.ml_mtimes(ml.pi, x))),
            ml.sin(ml.ml_mtimes(ml.pi, y)),
        ),
        dom,
    )
    n_op = chebop2(lambda u: ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), dom)
    n_op = ml.ml_setfield(n_op, "bc", 0.0)
    u = ml.ml_mldivide(n_op, rhs)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u, exact)))) < 1e-11

    # 2. Helmholtz PDE: u_xx + u_yy + 4*u = (4 - 2*pi^2)*sin(pi*x)*sin(pi*y)
    n_helm = chebop2(
        lambda u: ml.ml_add(ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)), ml.ml_mtimes(4.0, u)),
        dom,
    )
    n_helm = ml.ml_setfield(n_helm, "bc", 0.0)
    rhs_h = ml.ml_mtimes(4.0 - 2.0 * np.pi**2, exact)
    u_h = ml.ml_mldivide(n_helm, rhs_h)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_h, exact)))) < 1e-11

    # 3. Complex operator separableFormat (regression for complex zero RHS)
    n_cplx = chebop2(
        lambda x, y, u: ml.ml_add(
            ml.ml_mtimes(1j, ml.diff(u, 1, 1)),
            ml.ml_mtimes(1.0 + 1j, ml.diff(u, 1, 2)),
        )
    )
    u_sep, s_sep, v_sep = ml.ml_call_nargout(3, chebop2.separableFormat, n_cplx)
    assert u_sep is not None and s_sep is not None and v_sep is not None


def test_2d_root_functions() -> None:
    x, y = ml.ml_call_nargout(2, chebfun_nd.chebpts2, 5, 7)
    assert x.shape == (7, 5)
    assert y.shape == (7, 5)
    pts = chebfun_nd.paduapts(4)
    assert pts.shape == (15, 2)
    assert float(ml.ml_scalar(chebfun_nd.chebfun2eps())) == pytest.approx(2.0**-52)


@pytest.mark.matlab
def test_chebfun2_and_chebop2_parity_against_matlab_r2026a(
    matlab_oracle: Any,
) -> None:
    """Compare translated 2D Chebfun (chebfun2, chebfun2v, chebop2) vs live MATLAB R2026a."""
    eng = matlab_oracle.eng
    chebfun2 = chebfun_nd.chebfun2
    chebfun2v = chebfun_nd.chebfun2v
    chebop2 = chebfun_nd.chebop2

    # 1. chebfun2 feval, sum2, norm, svd, minandmax2
    f_py = chebfun2(
        lambda x, y: ml.ml_add(
            ml.exp(ml.ml_times(0.5, ml.cos(ml.ml_times(x, y)))),
            ml.ml_times(0.3, ml.sin(ml.ml_add(x, y))),
        )
    )
    eng.eval("f_ml = chebfun2(@(x,y) exp(0.5*cos(x.*y)) + 0.3*sin(x+y));", nargout=0)

    np.testing.assert_allclose(
        ml.ml_dispatch("sum2", f_py),
        _to_numpy(eng.eval("sum2(f_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.norm(f_py),
        _to_numpy(eng.eval("norm(f_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.ml_get(f_py, 0.37, -0.61),
        _to_numpy(eng.eval("f_ml(0.37, -0.61)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    py_mm, _ = ml.ml_call_nargout(2, ml.ml_dispatch, "minandmax2", f_py)
    ml_mm = _to_numpy(eng.eval("minandmax2(f_ml)", nargout=1))
    np.testing.assert_allclose(py_mm, ml_mm, rtol=1e-11, atol=1e-11)

    # 2. chebfun2v roots parity
    c1_py = chebfun2(lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), 0.64))
    c2_py = chebfun2(lambda x, y: ml.ml_sub(ml.ml_power(x, 2), ml.ml_add(y, 0.2)))
    r_py = ml.roots(chebfun2v(c1_py, c2_py))
    eng.eval(
        "r_ml = roots(chebfun2v(@(x,y) x.^2 + y.^2 - 0.64, @(x,y) x.^2 - y - 0.2));",
        nargout=0,
    )
    r_ml = _to_numpy(eng.eval("r_ml", nargout=1))
    np.testing.assert_allclose(
        r_py[np.argsort(r_py[:, 0])],
        r_ml[np.argsort(r_ml[:, 0])],
        rtol=1e-11,
        atol=1e-11,
    )

    # 3. chebop2 variable-coefficient PDE parity
    dom = ml.ml_horzcat(-1.0, 1.0, -1.0, 1.0)
    n_py = chebop2(
        lambda x, y, u: ml.ml_add(
            ml.ml_add(ml.diff(u, 2, 1), ml.diff(u, 2, 2)),
            ml.ml_times(ml.ml_add(1.0, ml.ml_power(x, 2)), u),
        ),
        dom,
    )
    n_py = ml.ml_setfield(n_py, "bc", 0.0)
    u_py = ml.ml_mldivide(n_py, chebfun2(lambda x, y: ml.cos(ml.ml_add(x, y)), dom))

    eng.eval(
        "N_ml = chebop2(@(x,y,u) diff(u,2,1) + diff(u,2,2) + (1 + x.^2).*u, [-1 1 -1 1]); "
        "N_ml.bc = 0; "
        "u_ml = N_ml \\ chebfun2(@(x,y) cos(x+y), [-1 1 -1 1]);",
        nargout=0,
    )
    pts = [(-0.5, 0.25), (0.0, 0.0), (0.4, -0.3)]
    for px, py in pts:
        py_val = float(ml.ml_scalar(ml.ml_get(u_py, px, py)))
        ml_val = float(eng.eval(f"u_ml({px}, {py})", nargout=1))
        assert py_val == pytest.approx(ml_val, rel=1e-11, abs=1e-11)
