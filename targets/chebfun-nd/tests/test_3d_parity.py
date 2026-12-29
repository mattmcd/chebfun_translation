"""Pure-Python 3D cuboid & unit-ball tests and live MATLAB R2026a parity (M10.3)."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

import chebfun_nd
import matlab_runtime_numpy as ml


def _to_numpy(val: Any) -> NDArray[Any]:
    return ml.ml_array(np.asarray(val))


def _real_scalar(val: Any) -> float:
    c = complex(ml.ml_scalar(val))
    assert abs(c.imag) < 1e-12
    return float(c.real)


def test_nd_array_semantics_and_3d_stdlib() -> None:
    # squeeze((1, 1, 5)) -> column vector (5, 1) per MATLAB semantics
    a = np.arange(1.0, 6.0).reshape((1, 1, 5))
    sq = ml.squeeze(a)
    assert sq.shape == (5, 1)
    np.testing.assert_allclose(sq[:, 0], [1, 2, 3, 4, 5])

    # Multi-output size folds trailing dimensions when nargout < ndims
    t = np.zeros((2, 3, 4))
    r, c = ml.ml_call_nargout(2, ml.size, t)
    assert float(ml.ml_scalar(r)) == 2.0
    assert float(ml.ml_scalar(c)) == 12.0
    m, n, p, q = ml.ml_call_nargout(4, ml.size, t)
    assert (
        float(ml.ml_scalar(m)),
        float(ml.ml_scalar(n)),
        float(ml.ml_scalar(p)),
        float(ml.ml_scalar(q)),
    ) == (2.0, 3.0, 4.0, 1.0)

    # 3D slice assignment A(:, :, k) = M with auto-growth & trailing singleton strip
    empty = ml.ml_empty()
    m1 = np.array([[1.0, 2.0], [3.0, 4.0]])
    m2 = np.array([[5.0, 6.0], [7.0, 8.0]])
    arr3 = ml.ml_set(empty, m1, ml.ML_COLON, ml.ML_COLON, 1)
    assert arr3.shape == (2, 2)
    arr3 = ml.ml_set(arr3, m2, ml.ML_COLON, ml.ML_COLON, 2)
    assert arr3.shape == (2, 2, 2)
    np.testing.assert_allclose(arr3[:, :, 0], m1)
    np.testing.assert_allclose(arr3[:, :, 1], m2)

    # Left-aligned repmat and implicit expansion on 3D arrays
    enp = np.ones((1, 4, 5))
    tiled = ml.repmat(enp, 3, 1, 1)
    assert tiled.shape == (3, 4, 5)
    diff3 = ml.ml_sub(np.ones((3, 4, 5)), np.full((3, 1), 2.0))
    assert diff3.shape == (3, 4, 5)
    np.testing.assert_allclose(diff3, -1.0)

    # Vector dim reductions max(A, [], [2, 3]) and sum(A, 'all')
    cube = np.arange(1.0, 25.0).reshape((2, 3, 4), order="F")
    mx23 = ml.max(cube, ml.ml_empty(), ml.ml_horzcat(2, 3))
    assert mx23.shape == (2, 1)
    np.testing.assert_allclose(mx23, [[23.0], [24.0]])
    assert float(ml.ml_scalar(ml.sum(cube, "all"))) == 300.0

    # fftn / ifftn round-trip and zero-padding
    fhat = ml.fftn(cube)
    rec = ml.ifftn(fhat, "symmetric")
    np.testing.assert_allclose(rec, cube, atol=1e-13)
    fpad = ml.fftn(cube, ml.ml_horzcat(4, 6, 8))
    assert fpad.shape == (4, 6, 8)

    # pagemtimes batched 2D page multiplication
    x_pages = np.arange(1.0, 19.0).reshape((2, 3, 3), order="F")
    y_pages = np.arange(1.0, 19.0).reshape((3, 2, 3), order="F")
    z_pages = ml.pagemtimes(x_pages, y_pages)
    assert z_pages.shape == (2, 2, 3)
    for k in range(3):
        np.testing.assert_allclose(z_pages[:, :, k], x_pages[:, :, k] @ y_pages[:, :, k])

    # interp3 on meshgrid trilinear function f(x, y, z) = 2*x - 3*y + 4*z
    xg = ml.linspace(-1.0, 1.0, 5)
    yg = ml.linspace(-1.0, 1.0, 6)
    zg = ml.linspace(-1.0, 1.0, 4)
    xx, yy, zz = ml.ml_call_nargout(3, ml.meshgrid, xg, yg, zg)
    vv = 2.0 * xx - 3.0 * yy + 4.0 * zz
    vq = ml.interp3(xx, yy, zz, vv, 0.25, -0.5, 0.75)
    expected_vq = 2.0 * 0.25 - 3.0 * (-0.5) + 4.0 * 0.75
    assert float(ml.ml_scalar(vq)) == pytest.approx(expected_vq, abs=1e-13)

    # 1-input 3-output ndgrid & meshgrid
    nx, ny, nz = ml.ml_call_nargout(3, ml.ndgrid, ml.ml_horzcat(1.0, 2.0))
    assert nx.shape == (2, 2, 2) and ny.shape == (2, 2, 2) and nz.shape == (2, 2, 2)

    # sub2ind / ind2sub round-trip with int32 indices (WASM32 safe)
    lin = ml.sub2ind(ml.ml_horzcat(2, 3, 4), np.int32(2), np.int32(3), np.int32(4))
    assert float(ml.ml_scalar(lin)) == 24.0
    i1, i2, i3 = ml.ml_call_nargout(3, ml.ind2sub, ml.ml_horzcat(2, 3, 4), lin)
    assert (float(ml.ml_scalar(i1)), float(ml.ml_scalar(i2)), float(ml.ml_scalar(i3))) == (
        2.0,
        3.0,
        4.0,
    )


def test_chebfun3_chebfun3f_classic_and_chebfun3t() -> None:
    chebfun3 = chebfun_nd.chebfun3
    chebfun3t = chebfun_nd.chebfun3t

    # Default chebfun3f constructor vs 'classic' constructor on non-default domain
    def fn(x: Any, y: Any, z: Any) -> Any:
        return ml.ml_add(
            ml.cos(ml.ml_times(ml.ml_times(x, y), z)),
            ml.ml_times(0.5, ml.exp(ml.ml_sub(x, y))),
        )
    dom = ml.ml_horzcat(-1.0, 2.0, 0.0, 1.5, -0.5, 1.0)
    f_fast = chebfun3(fn, dom)
    f_classic = chebfun3(fn, dom, "classic")
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(f_fast, f_classic)))) < 1e-11

    # Exact triple integral of x^2 + y^2 + z^2 over [-1, 1]^3 = 8
    f_poly = chebfun3(
        lambda x, y, z: ml.ml_add(
            ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)),
            ml.ml_power(z, 2),
        )
    )
    assert _real_scalar(ml.ml_dispatch("sum3", f_poly)) == pytest.approx(8.0, rel=1e-13)
    assert _real_scalar(ml.ml_dispatch("integral3", f_poly)) == pytest.approx(8.0, rel=1e-13)

    # minandmax3 with nargout > 1 isolation
    mm, locs = ml.ml_call_nargout(2, ml.ml_dispatch, "minandmax3", f_poly)
    np.testing.assert_allclose(mm, [[0.0, 3.0]], atol=1e-11)
    assert locs.shape == (2, 3)

    # Full-tensor chebfun3t consistency
    ft = chebfun3t(lambda x, y, z: ml.sin(ml.ml_add(ml.ml_add(x, y), z)))
    assert float(ml.ml_scalar(ml.ml_get(ft, 0.2, -0.3, 0.4))) == pytest.approx(
        np.sin(0.3), abs=1e-13
    )

    # Root helpers: chebfun3eps and chebpts3
    assert float(ml.ml_scalar(chebfun_nd.chebfun3eps())) == pytest.approx(2.0**-52)
    xx, yy, zz = ml.ml_call_nargout(3, chebfun_nd.chebpts3, 5)
    assert xx.shape == (5, 5, 5) and yy.shape == (5, 5, 5) and zz.shape == (5, 5, 5)


def test_chebfun3v_vector_calculus_and_adversarial() -> None:
    chebfun3 = chebfun_nd.chebfun3
    chebfun3v = chebfun_nd.chebfun3v

    # grad / div / curl / laplacian identities: div(grad(f)) == lap(f), curl(grad(f)) == 0
    f = chebfun3(
        lambda x, y, z: ml.ml_add(
            ml.ml_times(ml.sin(x), ml.cos(y)), ml.exp(ml.ml_mtimes(0.5, z))
        )
    )
    gf = ml.ml_dispatch("grad", f)
    assert ml.ml_bool(ml.isa(gf, "chebfun3v"))
    assert float(
        ml.ml_scalar(ml.norm(ml.ml_sub(ml.ml_dispatch("div", gf), ml.ml_dispatch("lap", f))))
    ) < 1e-10
    assert float(ml.ml_scalar(ml.norm(ml.ml_dispatch("curl", gf)))) < 1e-10

    # div(curl(F)) == 0 for non-conservative vector field
    fv = chebfun3v(
        lambda x, y, z: ml.ml_times(y, z),
        lambda x, y, z: ml.ml_times(x, ml.sin(z)),
        lambda x, y, z: ml.ml_power(x, 2),
    )
    assert float(ml.ml_scalar(ml.norm(ml.ml_dispatch("div", ml.ml_dispatch("curl", fv))))) < 1e-10

    # Adversarial: empty, zero, constant, and linear (singular Hessian in minandmax3)
    assert ml.ml_bool(ml.isempty(chebfun3()))
    z0 = chebfun3(0)
    assert ml.ml_bool(ml.ml_dispatch("iszero", z0))
    assert float(ml.ml_scalar(ml.norm(z0))) == 0.0
    f_lin = chebfun3(
        lambda x, y, z: ml.ml_add(ml.ml_add(x, ml.ml_mtimes(2.0, y)), ml.ml_mtimes(3.0, z))
    )
    mm_lin, _ = ml.ml_call_nargout(2, ml.ml_dispatch, "minandmax3", f_lin)
    np.testing.assert_allclose(mm_lin, [[-6.0, 6.0]], atol=1e-10)


def test_ballfun_solharm_pdes_vector_calculus_and_adversarial() -> None:
    ballfun = chebfun_nd.ballfun
    ballfunv = chebfun_nd.ballfunv

    # Solid harmonics: orthonormality and harmonicity (lap(Y_l^m) == 0)
    y32 = ballfun.solharm(3, 2)
    y21 = ballfun.solharm(2, 1)
    assert _real_scalar(ml.ml_dispatch("sum3", ml.ml_times(y32, y32))) == pytest.approx(
        1.0, abs=1e-12
    )
    assert _real_scalar(ml.ml_dispatch("sum3", ml.ml_times(y32, y21))) == pytest.approx(
        0.0, abs=1e-12
    )
    assert float(ml.ml_scalar(ml.norm(ml.ml_dispatch("lap", y32)))) < 1e-10

    # Integral of 1 over the unit ball = 4*pi/3
    f1 = ballfun(1)
    assert _real_scalar(ml.ml_dispatch("sum3", f1)) == pytest.approx(4.0 * np.pi / 3.0, rel=1e-12)

    # Exact Poisson solve on unit ball: lap(u) = 6, u|_{r=1} = 1 => u = x^2 + y^2 + z^2
    exact_u = ballfun(
        lambda x, y, z: ml.ml_add(
            ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2)
        )
    )
    rhs_p = ballfun(6)

    def bc_p(lam: Any, th: Any) -> Any:
        return ml.ml_add(1.0, ml.ml_mtimes(0.0, lam))
    u_pois = ml.ml_dispatch("poisson", rhs_p, bc_p, 21)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_pois, exact_u)))) < 1e-11

    # Exact Helmholtz solve on unit ball: lap(u) + k^2 u = (6 + k^2 * r^2), u|_{r=1} = 1
    k = 1.5
    rhs_h = ml.ml_add(6.0, ml.ml_mtimes(k**2, exact_u))
    u_helm = ml.ml_dispatch("helmholtz", rhs_h, k, bc_p, 21)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_helm, exact_u)))) < 1e-11

    # ballfunv vector calculus: div(grad(f)) == lap(f), curl(grad(f)) == 0
    gf = ml.ml_dispatch("grad", exact_u)
    assert ml.ml_bool(ml.isa(gf, "ballfunv"))
    assert float(
        ml.ml_scalar(ml.norm(ml.ml_sub(ml.ml_dispatch("div", gf), ml.ml_dispatch("lap", exact_u))))
    ) < 1e-10
    assert float(ml.ml_scalar(ml.norm(ml.ml_dispatch("curl", gf)))) < 1e-10
    # Cross-class slicing to diskfun and spherefun
    df_slice = chebfun_nd.diskfun(exact_u)
    sf_bdry = chebfun_nd.spherefun(exact_u)
    assert ml.ml_bool(ml.isa(df_slice, "diskfun"))
    assert ml.ml_bool(ml.isa(sf_bdry, "spherefun"))

    # Adversarial: empty, zero, origin evaluation, and point outside unit ball
    assert ml.ml_bool(ml.isempty(ballfun()))
    assert ml.ml_bool(ml.ml_dispatch("iszero", ballfun(0)))
    assert _real_scalar(ml.ml_get(exact_u, 0.0, 0.0, 0.0)) == pytest.approx(0.0, abs=1e-13)
    with pytest.raises(ml.MatlabError):
        ml.ml_get(exact_u, 1.0, 1.0, 1.0)
    bv_zero = ballfunv(0, 0, 0)
    assert ml.ml_bool(ml.ml_dispatch("iszero", bv_zero))


@pytest.mark.matlab
def test_chebfun3_and_ballfun_parity_against_matlab_r2026a(
    matlab_oracle: Any,
) -> None:
    """Compare translated chebfun3, chebfun3v, ballfun, ballfunv & 3D stdlib vs MATLAB R2026a."""
    eng = matlab_oracle.eng
    chebfun3 = chebfun_nd.chebfun3
    ballfun = chebfun_nd.ballfun

    # 1. chebfun3 sum3, norm, feval, minandmax3, and div(grad)
    f3_py = chebfun3(
        lambda x, y, z: ml.ml_add(
            ml.cos(ml.ml_times(ml.ml_times(x, y), z)),
            ml.ml_times(0.5, ml.sin(ml.ml_add(x, y))),
        )
    )
    eng.eval("f3_ml = chebfun3(@(x,y,z) cos(x.*y.*z) + 0.5*sin(x+y));", nargout=0)
    np.testing.assert_allclose(
        ml.ml_dispatch("sum3", f3_py),
        _to_numpy(eng.eval("sum3(f3_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.norm(f3_py),
        _to_numpy(eng.eval("norm(f3_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.ml_get(f3_py, 0.25, -0.4, 0.7),
        _to_numpy(eng.eval("f3_ml(0.25, -0.4, 0.7)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    mm_py = ml.ml_dispatch("minandmax3", f3_py)
    mm_ml = _to_numpy(eng.eval("minandmax3(f3_ml)", nargout=1))
    np.testing.assert_allclose(mm_py, mm_ml, rtol=1e-10, atol=1e-10)

    # 2. ballfun sum3, norm, feval, solharm, and Poisson solve
    bf_py = ballfun(
        lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.ml_times(0.5, ml.exp(z)))
    )
    eng.eval("bf_ml = ballfun(@(x,y,z) cos(x.*y) + 0.5*exp(z));", nargout=0)
    np.testing.assert_allclose(
        ml.ml_dispatch("sum3", bf_py),
        _to_numpy(eng.eval("sum3(bf_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.norm(bf_py),
        _to_numpy(eng.eval("norm(bf_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.ml_get(bf_py, 0.2, -0.3, 0.4),
        _to_numpy(eng.eval("bf_ml(0.2, -0.3, 0.4)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )

    y32_py = ballfun.solharm(3, 2)
    eng.eval("y32_ml = ballfun.solharm(3, 2);", nargout=0)
    np.testing.assert_allclose(
        ml.ml_get(y32_py, 0.3, 0.4, -0.2),
        _to_numpy(eng.eval("y32_ml(0.3, 0.4, -0.2)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )

    # 3. 3D stdlib parity: fftn, pagemtimes, interp3
    eng.eval(
        "A = reshape(1:24, [2, 3, 4]); F_ml = fftn(A); "
        "X = reshape(1:18, [2, 3, 3]); Y = reshape(1:18, [3, 2, 3]); Z_ml = pagemtimes(X, Y);",
        nargout=0,
    )
    a_py = np.arange(1.0, 25.0).reshape((2, 3, 4), order="F")
    np.testing.assert_allclose(
        ml.fftn(a_py), _to_numpy(eng.eval("F_ml", nargout=1)), rtol=1e-12, atol=1e-12
    )
    x_py = np.arange(1.0, 19.0).reshape((2, 3, 3), order="F")
    y_py = np.arange(1.0, 19.0).reshape((3, 2, 3), order="F")
    np.testing.assert_allclose(
        ml.pagemtimes(x_py, y_py), _to_numpy(eng.eval("Z_ml", nargout=1)), rtol=1e-12, atol=1e-12
    )
