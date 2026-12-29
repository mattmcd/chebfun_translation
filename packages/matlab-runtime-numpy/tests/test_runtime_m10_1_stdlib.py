"""Unit and adversarial tests for Milestone 10.1 2D stdlib shims and CoW array paths."""

from __future__ import annotations

import numpy as np
import pytest

import matlab_runtime_numpy as ml


def test_fft2_ifft2_roundtrip_and_padding() -> None:
    rng = np.random.default_rng(42)
    x = rng.standard_normal((5, 7))
    f = ml.fft2(x)
    x_rec = ml.ifft2(f)
    np.testing.assert_allclose(x_rec, x, rtol=1e-12, atol=1e-12)

    f_pad = ml.fft2(x, 8, 12)
    assert f_pad.shape == (8, 12)
    x_pad_rec = ml.ifft2(f_pad, 8, 12)
    np.testing.assert_allclose(x_pad_rec[:5, :7], x, rtol=1e-12, atol=1e-12)


def test_qz_and_ordqz_invariants() -> None:
    a = np.array([[1.0, 2.0, -1.0], [0.5, -3.0, 2.0], [1.0, 0.0, 4.0]])
    b = np.array([[2.0, 0.5, 0.0], [0.0, 1.5, -0.5], [0.2, 0.0, 1.0]])

    aa, bb, q, z = ml.ml_call_nargout(4, ml.qz, a, b)
    np.testing.assert_allclose(q @ a @ z, aa, rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(q @ b @ z, bb, rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(q @ q.conj().T, np.eye(3), rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(z @ z.conj().T, np.eye(3), rtol=1e-11, atol=1e-11)

    # Real QZ + ordqz moving LHP eigenvalues to top-left
    aa_r, bb_r, q_r, z_r = ml.ml_call_nargout(4, ml.qz, a, b, "real")
    np.testing.assert_allclose(q_r @ a @ z_r, aa_r, rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(q_r @ b @ z_r, bb_r, rtol=1e-11, atol=1e-11)

    aas, bbs, qs, zs = ml.ml_call_nargout(4, ml.ordqz, aa_r, bb_r, q_r, z_r, "lhp")
    np.testing.assert_allclose(qs @ a @ zs, aas, rtol=1e-10, atol=1e-10)
    np.testing.assert_allclose(qs @ b @ zs, bbs, rtol=1e-10, atol=1e-10)
    eigs_top = np.real(aas[0, 0] / bbs[0, 0])
    assert eigs_top < 0.0


def test_ordschur_and_rsf2csf() -> None:
    # Matrix with one real negative eigenvalue and one complex conjugate pair in RHP
    m = np.array([[2.0, -3.0, 0.0], [3.0, 2.0, 0.0], [0.0, 0.0, -1.5]])
    u_r, t_r = ml.ml_call_nargout(2, ml.schur, m, "real")
    us, ts = ml.ml_call_nargout(2, ml.ordschur, u_r, t_r, "lhp")
    np.testing.assert_allclose(us @ ts @ us.T, m, rtol=1e-12, atol=1e-12)
    assert ts[0, 0] == pytest.approx(-1.5, rel=1e-12)

    u_c, t_c = ml.ml_call_nargout(2, ml.rsf2csf, u_r, t_r)
    np.testing.assert_allclose(u_c @ t_c @ u_c.conj().T, m, rtol=1e-12, atol=1e-12)
    # Strictly lower triangle must vanish in complex Schur form
    np.testing.assert_allclose(np.tril(t_c, -1), 0.0, atol=1e-12)


def test_lyap_and_dlyap() -> None:
    a = np.array([[-2.0, 1.0], [0.0, -3.0]])
    q = np.array([[1.0, 0.5], [0.5, 2.0]])
    x = ml.lyap(a, q)
    np.testing.assert_allclose(a @ x + x @ a.T + q, 0.0, atol=1e-12)

    b = np.array([[-1.0, 0.2], [0.0, -4.0]])
    c = np.array([[1.0, -1.0], [2.0, 0.5]])
    xs = ml.lyap(a, b, c)
    np.testing.assert_allclose(a @ xs + xs @ b + c, 0.0, atol=1e-12)

    ad = np.array([[0.4, 0.2], [0.0, 0.5]])
    xd = ml.dlyap(ad, q)
    np.testing.assert_allclose(ad @ xd @ ad.T - xd + q, 0.0, atol=1e-12)


def test_pol2cart_cart2pol_and_repelem() -> None:
    th = np.array([[0.0, np.pi / 4, np.pi / 2]])
    rho = np.array([[1.0, 2.0, 3.0]])
    x, y = ml.ml_call_nargout(2, ml.pol2cart, th, rho)
    th2, rho2 = ml.ml_call_nargout(2, ml.cart2pol, x, y)
    np.testing.assert_allclose(th2, th, atol=1e-12)
    np.testing.assert_allclose(rho2, rho, atol=1e-12)

    rep_vec = ml.repelem(np.array([[1.0, 2.0, 3.0]]), 2)
    np.testing.assert_allclose(rep_vec, np.array([[1.0, 1.0, 2.0, 2.0, 3.0, 3.0]]))
    rep_mat = ml.repelem(np.array([[1.0, 2.0], [3.0, 4.0]]), 2, 3)
    assert rep_mat.shape == (4, 6)
    np.testing.assert_allclose(rep_mat[:2, :3], 1.0)
    np.testing.assert_allclose(rep_mat[2:, 3:], 4.0)


def test_interp1_and_interp2() -> None:
    x = np.linspace(0.0, 2.0 * np.pi, 50).reshape((1, -1))
    v = np.sin(x) + 1j * np.cos(x)
    xq = np.array([[0.5, 1.25, 3.0]])
    vq = ml.interp1(x, v, xq, "spline")
    np.testing.assert_allclose(vq, np.sin(xq) + 1j * np.cos(xq), rtol=1e-5, atol=1e-5)

    gx = np.linspace(-1.0, 1.0, 15).reshape((1, -1))
    gy = np.linspace(-1.0, 1.0, 15).reshape((-1, 1))
    xx, yy = np.meshgrid(gx.ravel(), gy.ravel())
    zz = 2.0 * xx - 3.0 * yy + 1.0
    zq = ml.interp2(xx, yy, zz, np.array([[0.25, -0.5]]), np.array([[-0.3, 0.4]]), "linear")
    expected = 2.0 * np.array([[0.25, -0.5]]) - 3.0 * np.array([[-0.3, 0.4]]) + 1.0
    np.testing.assert_allclose(zq, expected, atol=1e-12)


def test_optimization_and_quadrature_shims() -> None:
    opts = ml.optimset("TolX", 1e-10)
    root, fval = ml.ml_call_nargout(2, ml.fzero, lambda x: np.cos(x) - x, [0.0, 1.0], opts)
    assert float(ml.ml_scalar(root)) == pytest.approx(0.7390851332151607, abs=1e-9)
    assert abs(float(ml.ml_scalar(fval))) < 1e-9

    xmin, fmin = ml.ml_call_nargout(
        2, ml.fminbnd, lambda x: (x - 0.3) ** 2 + 1.0, 0.0, 1.0, opts
    )
    assert float(ml.ml_scalar(xmin)) == pytest.approx(0.3, abs=1e-7)
    assert float(ml.ml_scalar(fmin)) == pytest.approx(1.0, abs=1e-10)

    x_nm, f_nm = ml.ml_call_nargout(
        2, ml.fminsearch, lambda v: (v[0, 0] - 1.0) ** 2 + (v[0, 1] + 2.0) ** 2, [0.0, 0.0]
    )
    np.testing.assert_allclose(x_nm, [[1.0, -2.0]], atol=1e-3)
    assert float(ml.ml_scalar(f_nm)) < 1e-6

    q1 = ml.integral(lambda x: np.sin(x), 0.0, np.pi)
    assert float(ml.ml_scalar(q1)) == pytest.approx(2.0, abs=1e-12)

    q2 = ml.integral2(lambda x, y: x**2 + y**2, 0.0, 1.0, 0.0, 1.0)
    assert float(ml.ml_scalar(q2)) == pytest.approx(2.0 / 3.0, abs=1e-10)

    sp = ml.spalloc(4, 5, 10)
    assert sp.shape == (4, 5)
    assert ml.ml_bool(ml.isnumeric(sp))


def test_pure_numpy_contourc_circle_and_empty() -> None:
    x = np.linspace(-1.0, 1.0, 41).reshape((1, -1))
    y = np.linspace(-1.0, 1.0, 41).reshape((1, -1))
    xx, yy = np.meshgrid(x.ravel(), y.ravel())
    z = xx**2 + yy**2 - 0.25

    c = ml.contourc(x, y, z, [0.0, 0.0])
    assert c.shape[0] == 2
    assert c.shape[1] > 10
    # Parse header and verify all points lie near radius 0.5
    col = 0
    pts_x: list[float] = []
    pts_y: list[float] = []
    while col < c.shape[1]:
        assert c[0, col] == pytest.approx(0.0)
        npts = int(round(c[1, col]))
        pts_x.extend(c[0, col + 1 : col + 1 + npts].tolist())
        pts_y.extend(c[1, col + 1 : col + 1 + npts].tolist())
        col += 1 + npts
    radii = np.hypot(pts_x, pts_y)
    np.testing.assert_allclose(radii, 0.5, atol=1e-2)

    # Adversarial: out-of-range level returns (2, 0) empty contour matrix
    c_empty = ml.contourc(x, y, z, [10.0, 10.0])
    assert c_empty.shape == (2, 0)


def test_ml_set_cow_aliasing_view_dtype_and_string_adversarial() -> None:
    # 1. Unaliased local mutates in place (O(1), same buffer identity)
    a = np.zeros((5, 1), dtype=np.float64)
    a_id = id(a)
    a = ml.ml_set_cow(a, 7.0, 3)
    assert id(a) == a_id
    assert a[2, 0] == 7.0

    # 2. Aliased local preserves Copy-on-Write (must NOT mutate alias b!)
    b = a
    a = ml.ml_set_cow(a, 99.0, 3)
    assert a[2, 0] == 99.0
    assert b[2, 0] == 7.0
    assert id(a) != id(b)

    # 3. View safety: mutating a slice view must NOT corrupt parent array
    parent = np.ones((4, 4), dtype=np.float64)
    view = parent[:2, :2]
    view = ml.ml_set_cow(view, 42.0, 1, 1)
    assert view[0, 0] == 42.0
    assert parent[0, 0] == 1.0

    # 4. Pure ml_set never mutates original even when unaliased
    orig = np.array([[1.0, 2.0, 3.0]])
    mod = ml.ml_set(orig, 55.0, 2)
    assert orig[0, 1] == 2.0
    assert mod[0, 1] == 55.0

    # 5. Dtype promotion (float64 -> complex128) & auto-growth
    c = np.zeros((1, 2), dtype=np.float64)
    c = ml.ml_set_cow(c, 1.0 + 2.0j, 1, 2)
    assert np.iscomplexobj(c)
    assert c[0, 1] == 1.0 + 2.0j
    c = ml.ml_set_cow(c, 3.0, 1, 4)
    assert c.shape == (1, 4)
    assert c[0, 3] == 3.0

    # 6. String deletion and 3D slice deletion
    s = ml.ml_set_cow("t,x,u", ml.ml_empty(), ml.ml_colon(1, 2))
    assert s == "x,u"
    arr3 = np.arange(12.0).reshape((2, 2, 3))
    arr3_del = ml.ml_set_cow(arr3, ml.ml_empty(), ml.ML_COLON, ml.ML_COLON, 2)
    assert arr3_del.shape == (2, 2, 2)


def test_complex_infinity_division_and_strtrim_char_array() -> None:
    # C99 Annex G / MATLAB complex infinity division produces no NaN
    r = ml.ml_rdivide(ml.inf, 1j)
    assert not np.isnan(r).any()
    assert np.isinf(r).any()
    inv_r = ml.ml_rdivide(1.0, r)
    assert not np.isnan(inv_r).any()
    np.testing.assert_allclose(inv_r, [[0.0 + 0.0j]], atol=0.0)

    # 2D char array row indexing + strtrim
    names = ml.ml_vertcat("Eps      ", "Plot     ", "N        ")
    row2 = ml.ml_get(names, 2, ml.ML_COLON)
    assert ml.strtrim(row2) == "Plot"
