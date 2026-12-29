"""Pure-Python spherical/disk geometry tests and live MATLAB R2026a parity (M10.2)."""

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
    assert abs(c.imag) < 1e-13
    return float(c.real)


def test_spherical_runtime_stdlib_and_adversarial() -> None:
    # sph2cart / cart2sph round-trip across quadrants, poles, and origin
    az = ml.ml_horzcat(0.0, np.pi / 4, -2.0 * np.pi / 3, np.pi)
    el = ml.ml_horzcat(0.0, np.pi / 6, -np.pi / 3, np.pi / 2)
    rad = ml.ml_horzcat(1.0, 2.5, 0.75, 3.0)
    x, y, z = ml.ml_call_nargout(3, ml.sph2cart, az, el, rad)
    az2, el2, rad2 = ml.ml_call_nargout(3, ml.cart2sph, x, y, z)
    np.testing.assert_allclose(rad2, rad, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(el2, el, rtol=1e-13, atol=1e-13)
    # Azimuth is indeterminate at the pole (last entry, el = pi/2)
    np.testing.assert_allclose(az2[:, :3], az[:, :3], rtol=1e-13, atol=1e-13)

    # Origin round-trip
    az0, el0, r0 = ml.ml_call_nargout(3, ml.cart2sph, 0.0, 0.0, 0.0)
    assert float(ml.ml_scalar(r0)) == 0.0
    assert float(ml.ml_scalar(az0)) == 0.0
    assert float(ml.ml_scalar(el0)) == 0.0

    # legendre: n=0, scalar/vector/2D shapes, high-degree stability (no overflow at n=120)
    x_vec = ml.ml_horzcat(-0.5, 0.2, 0.8)
    p0_u = ml.legendre(0, x_vec, "unnorm")
    p0_s = ml.legendre(0, x_vec, "sch")
    p0_n = ml.legendre(0, x_vec, "norm")
    np.testing.assert_allclose(p0_u, [[1.0, 1.0, 1.0]])
    np.testing.assert_allclose(p0_s, [[1.0, 1.0, 1.0]])
    np.testing.assert_allclose(p0_n, [[np.sqrt(0.5)] * 3])

    p_mat = ml.legendre(2, np.array([[0.1, 0.2], [0.3, 0.4]]))
    assert p_mat.shape == (3, 2, 2)
    p_sc = ml.legendre(3, 0.5)
    assert p_sc.shape == (4, 1)

    p_hi = ml.legendre(120, x_vec, "norm")
    assert p_hi.shape == (121, 3)
    assert bool(np.all(np.isfinite(p_hi)))

    with pytest.raises(ml.MatlabError):
        ml.legendre(-1, x_vec)
    with pytest.raises(ml.MatlabError):
        ml.legendre(2, x_vec, "bogus")


def test_spherefun_core_harmonics_and_pdes() -> None:
    spherefun = chebfun_nd.spherefun

    # Construction & evaluation in Cartesian (x, y, z)
    f = spherefun(lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z)))
    px, py, pz = 1.0 / np.sqrt(3.0), 1.0 / np.sqrt(3.0), -1.0 / np.sqrt(3.0)
    assert float(ml.ml_scalar(ml.ml_get(f, px, py, pz))) == pytest.approx(
        np.cos(px * py * pz), abs=1e-13
    )

    # Spherical harmonics: orthonormality and Laplacian eigenfunction identity
    y32 = spherefun.sphharm(3, 2)
    y5m3 = spherefun.sphharm(5, -3)
    assert _real_scalar(ml.ml_dispatch("sum2", ml.ml_times(y32, y32))) == pytest.approx(
        1.0, abs=1e-13
    )
    assert _real_scalar(ml.ml_dispatch("sum2", ml.ml_times(y32, y5m3))) == pytest.approx(
        0.0, abs=1e-13
    )
    lap_y32 = ml.ml_dispatch("lap", y32)
    assert float(ml.ml_scalar(ml.norm(ml.ml_add(lap_y32, ml.ml_mtimes(12.0, y32))))) < 1e-11

    # minandmax2 with nargout > 1 isolation (returns (lambda, theta) locations)
    g = spherefun(lambda x, y, z: z)
    mm, locs = ml.ml_call_nargout(2, ml.ml_dispatch, "minandmax2", g)
    np.testing.assert_allclose(mm, [[-1.0, 1.0]], atol=1e-11)
    assert locs.shape == (2, 2)

    # Exact Poisson solve on unit sphere: lap(u) = -12 * Y_3^2 => u = Y_3^2 (zero mean)
    u_pois = spherefun.poisson(ml.ml_mtimes(-12.0, y32), 0.0, 64)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_pois, y32)))) < 1e-11

    # Exact Helmholtz solve on unit sphere: lap(u) + k^2 u = (k^2 - 12) * Y_3^2
    k = 2.0
    u_helm = spherefun.helmholtz(ml.ml_mtimes(k**2 - 12.0, y32), k, 64)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_helm, y32)))) < 1e-11


def test_spherefun_adversarial_empty_zero_poles_and_rotate() -> None:
    spherefun = chebfun_nd.spherefun

    # Empty, real zero, complex zero
    assert ml.ml_bool(ml.isempty(spherefun()))
    z0 = spherefun(0)
    assert float(ml.ml_scalar(ml.norm(z0))) == 0.0
    assert float(ml.ml_scalar(ml.norm(ml.ml_mtimes(1j, z0)))) == 0.0

    # Smooth evaluation at North & South Poles
    f = spherefun(lambda x, y, z: ml.ml_add(ml.exp(z), ml.ml_times(0.5, x)))
    assert float(ml.ml_scalar(ml.ml_get(f, 0.0, 0.0, 1.0))) == pytest.approx(np.e, abs=1e-13)
    assert float(ml.ml_scalar(ml.ml_get(f, 0.0, 0.0, -1.0))) == pytest.approx(
        np.exp(-1.0), abs=1e-13
    )

    # Rotation preserves integral & norm; inverse rotation recovers f
    g = ml.ml_dispatch("rotate", f, 0.4, 0.7, -0.3)
    assert _real_scalar(ml.ml_dispatch("sum2", g)) == pytest.approx(
        _real_scalar(ml.ml_dispatch("sum2", f)), rel=1e-12
    )
    h = ml.ml_dispatch("rotate", g, 0.3, -0.7, -0.4)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(f, h)))) < 1e-11

    # Random smooth function on the sphere
    rf = chebfun_nd.randnfunsphere(0.8)
    assert ml.ml_bool(ml.isa(rf, "spherefun"))
    assert np.isfinite(float(ml.ml_scalar(ml.norm(rf))))


def test_spherefunv_vector_calculus() -> None:
    spherefun = chebfun_nd.spherefun

    f = spherefun(lambda x, y, z: ml.cos(ml.ml_add(x, ml.ml_times(2.0, y))))
    grad_f = ml.ml_dispatch("grad", f)
    gradient_f = ml.ml_dispatch("gradient", f)
    assert ml.ml_bool(ml.isequal(grad_f, gradient_f))

    # Surface identities: div(grad(f)) == lap(f), vort(grad(f)) == 0, div(curl(f)) == 0
    assert float(
        ml.ml_scalar(ml.norm(ml.ml_sub(ml.ml_dispatch("div", grad_f), ml.ml_dispatch("lap", f))))
    ) < 1e-10
    assert float(ml.ml_scalar(ml.norm(ml.ml_dispatch("vort", grad_f)))) < 1e-10
    assert float(
        ml.ml_scalar(ml.norm(ml.ml_dispatch("div", ml.ml_dispatch("curl", f))))
    ) < 1e-10


def test_diskfun_core_harmonics_pdes_and_vector_calculus() -> None:
    diskfun = chebfun_nd.diskfun
    diskfunv = chebfun_nd.diskfunv

    # Cartesian & polar construction + integral of x^2 + y^2 over unit disk = pi/2
    f = diskfun(lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)))
    assert _real_scalar(ml.ml_dispatch("sum2", f)) == pytest.approx(np.pi / 2.0, rel=1e-12)
    assert _real_scalar(ml.ml_dispatch("integral2", f)) == pytest.approx(
        np.pi / 2.0, rel=1e-12
    )

    fp = diskfun(lambda t, r: ml.ml_times(ml.ml_power(r, 2), ml.cos(ml.ml_mtimes(2.0, t))), "polar")
    assert float(ml.ml_scalar(ml.ml_get(fp, 0.5, 0.0))) == pytest.approx(0.25, abs=1e-13)

    # Exact Poisson solve on unit disk: lap(u) = -1, u|_bdry = 0 => u = (1 - r^2) / 4
    exact_p = diskfun(
        lambda x, y: ml.ml_mtimes(
            0.25, ml.ml_sub(1.0, ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)))
        )
    )
    u_p = diskfun.poisson(
        lambda t, r: ml.ml_add(-1.0, ml.ml_mtimes(0.0, t)),
        lambda t: ml.ml_mtimes(0.0, t),
        40,
    )
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_p, exact_p)))) < 1e-12

    # Exact Helmholtz solve on unit disk: lap(u) + k^2 u = rhs
    k = 1.5
    tru = diskfun(lambda x, y: ml.cos(ml.ml_times(x, y)))
    rhs_h = ml.ml_add(ml.ml_dispatch("laplacian", tru), ml.ml_mtimes(k**2, tru))
    u_h = diskfun.helmholtz(rhs_h, k, lambda t: ml.cos(ml.ml_times(ml.cos(t), ml.sin(t))), 50)
    assert float(ml.ml_scalar(ml.norm(ml.ml_sub(u_h, tru)))) < 1e-11

    # diskfunv vector calculus: div(grad(f)) == lap(f) == 4
    grad_f = ml.ml_dispatch("grad", f)
    assert ml.ml_bool(ml.isa(grad_f, "diskfunv"))
    div_grad = ml.ml_dispatch("div", grad_f)
    assert _real_scalar(ml.ml_get(div_grad, 0.3, -0.4)) == pytest.approx(4.0, abs=1e-11)
    fv = diskfunv(
        diskfun(lambda x, y: ml.ml_neg(y)),
        diskfun(lambda x, y: x),
    )
    curl_fv = ml.ml_dispatch("curl", fv)
    assert _real_scalar(ml.ml_get(curl_fv, 0.2, 0.3)) == pytest.approx(2.0, abs=1e-12)


def test_diskfun_adversarial_empty_zero_center_and_bounds() -> None:
    diskfun = chebfun_nd.diskfun

    assert ml.ml_bool(ml.isempty(diskfun()))
    z0 = diskfun(0)
    assert float(ml.ml_scalar(ml.norm(z0))) == 0.0

    # Smooth evaluation at origin (0, 0)
    f = diskfun(lambda x, y: ml.exp(ml.ml_add(x, y)))
    assert float(ml.ml_scalar(ml.ml_get(f, 0.0, 0.0))) == pytest.approx(1.0, abs=1e-13)

    # Point strictly outside unit disk must raise MATLAB error ID
    with pytest.raises(ml.MatlabError) as exc_info:
        ml.ml_get(f, 1.0, 1.0)
    assert exc_info.value.identifier == "CHEBFUN:DISKFUN:FEVAL:pointsNotOnDisk"

    # Random smooth function on the disk
    rf = chebfun_nd.randnfundisk(0.8)
    assert ml.ml_bool(ml.isa(rf, "diskfun"))
    assert np.isfinite(float(ml.ml_scalar(ml.norm(rf))))


@pytest.mark.matlab
def test_spherefun_and_diskfun_parity_against_matlab_r2026a(
    matlab_oracle: Any,
) -> None:
    """Compare translated spherefun/spherefunv/diskfun/diskfunv & stdlib vs MATLAB R2026a."""
    eng = matlab_oracle.eng
    spherefun = chebfun_nd.spherefun
    diskfun = chebfun_nd.diskfun

    # 1. legendre parity across all 3 normalizations and moderate/higher degrees
    x_pts = np.array([[-0.7, -0.1, 0.4, 0.95]])
    for n_deg in (0, 3, 25):
        for mode in ("unnorm", "sch", "norm"):
            py_p = ml.legendre(n_deg, x_pts, mode)
            eng.eval(f"P_ml = legendre({n_deg}, [-0.7, -0.1, 0.4, 0.95], '{mode}');", nargout=0)
            ml_p = _to_numpy(eng.eval("P_ml", nargout=1))
            np.testing.assert_allclose(py_p, ml_p, rtol=1e-12, atol=1e-12)

    # 2. spherefun construction, sum2, norm, feval, Poisson, Helmholtz, and grad/div
    sf_py = spherefun(
        lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(2.0, x)), ml.sin(ml.ml_times(y, z)))
    )
    eng.eval("sf_ml = spherefun(@(x,y,z) cos(2*x) + sin(y.*z));", nargout=0)
    np.testing.assert_allclose(
        ml.ml_dispatch("sum2", sf_py),
        _to_numpy(eng.eval("sum2(sf_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.norm(sf_py),
        _to_numpy(eng.eval("norm(sf_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    p_sph = (0.3, -0.4, np.sqrt(1.0 - 0.09 - 0.16))
    np.testing.assert_allclose(
        ml.ml_get(sf_py, *p_sph),
        _to_numpy(eng.eval(f"sf_ml({p_sph[0]}, {p_sph[1]}, {p_sph[2]})", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )

    u_sp_py = spherefun.poisson(sf_py, 0.0, 64)
    eng.eval("u_sp_ml = spherefun.poisson(sf_ml, 0, 64);", nargout=0)
    np.testing.assert_allclose(
        ml.ml_get(u_sp_py, *p_sph),
        _to_numpy(eng.eval(f"u_sp_ml({p_sph[0]}, {p_sph[1]}, {p_sph[2]})", nargout=1)),
        rtol=1e-11,
        atol=1e-11,
    )

    # 3. diskfun construction, sum2, norm, feval, and Helmholtz
    df_py = diskfun(
        lambda x, y: ml.ml_add(ml.exp(ml.ml_times(0.5, x)), ml.cos(ml.ml_times(2.0, y)))
    )
    eng.eval("df_ml = diskfun(@(x,y) exp(0.5*x) + cos(2*y));", nargout=0)
    np.testing.assert_allclose(
        ml.ml_dispatch("sum2", df_py),
        _to_numpy(eng.eval("sum2(df_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        ml.norm(df_py),
        _to_numpy(eng.eval("norm(df_ml)", nargout=1)),
        rtol=1e-12,
        atol=1e-12,
    )
    u_dk_py = diskfun.helmholtz(df_py, 2.0, lambda t: ml.sin(t), 48)
    eng.eval("u_dk_ml = diskfun.helmholtz(df_ml, 2, @(t) sin(t), 48);", nargout=0)
    for px, py in ((0.0, 0.0), (0.4, -0.3), (-0.5, 0.25)):
        np.testing.assert_allclose(
            ml.ml_get(u_dk_py, px, py),
            _to_numpy(eng.eval(f"u_dk_ml({px}, {py})", nargout=1)),
            rtol=1e-11,
            atol=1e-11,
        )
