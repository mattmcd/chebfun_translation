"""Unit tests for Milestone 6 OOP dispatch and expanded stdlib shims in ``matlab-runtime-numpy``."""

from __future__ import annotations

import numpy as np
import pytest

import matlab_runtime_numpy as ml


def test_sparse_and_linear_algebra_shims() -> None:
    s = ml.spdiags(np.ones((5, 3)), [-1, 0, 1], 5, 5)
    assert bool(ml.issparse(s)[0, 0])
    assert int(ml.ml_scalar(ml.nnz(s))) == 13
    dense = ml.full(s)
    assert dense.shape == (5, 5)
    assert dense[0, 0] == 1.0 and dense[0, 1] == 1.0 and dense[0, 2] == 0.0

    ones_s = ml.spones(s * 5.0)
    np.testing.assert_allclose(ml.full(ones_s), dense)

    e_s = ml.speye(4)
    np.testing.assert_allclose(ml.full(e_s), np.eye(4))

    # eig / eigs / lu / chol / expm / pinv / null / orth
    a = np.array([[4.0, 1.0], [1.0, 3.0]])
    vals = ml.eig(a)
    np.testing.assert_allclose(np.sort(vals.ravel()), np.sort(np.linalg.eigvals(a)))

    v_eigs, d_eigs = ml.ml_call_nargout(2, ml.eigs, a, 2)
    np.testing.assert_allclose(a @ v_eigs, v_eigs @ d_eigs, atol=1e-12)

    l_m, u_m, p_m = ml.ml_call_nargout(3, ml.lu, a)
    np.testing.assert_allclose(p_m @ a, l_m @ u_m, atol=1e-12)

    r_chol = ml.chol(a)
    np.testing.assert_allclose(r_chol.T @ r_chol, a, atol=1e-12)

    np.testing.assert_allclose(ml.expm(np.zeros((2, 2))), np.eye(2), atol=1e-14)
    np.testing.assert_allclose(ml.pinv(a) @ a, np.eye(2), atol=1e-12)
    assert ml.null(np.array([[1.0, 2.0], [2.0, 4.0]])).shape == (2, 1)
    assert ml.orth(np.array([[1.0, 2.0], [2.0, 4.0]])).shape == (2, 1)


def test_array_cell_set_and_special_shims() -> None:
    # cellfun & arrayfun
    c = ml.ml_cell((ml.ml_array([1.0, 2.0]), ml.ml_array([3.0, 4.0, 5.0])))
    lens = ml.cellfun("length", c)
    np.testing.assert_allclose(lens, [[2.0, 3.0]])

    # unique, intersect, ismember, setdiff, accumarray
    u = ml.unique([3.0, 1.0, 2.0, 1.0])
    np.testing.assert_allclose(u, [[1.0, 2.0, 3.0]])
    inter = ml.intersect([1.0, 2.0, 3.0], [2.0, 3.0, 4.0])
    np.testing.assert_allclose(inter.ravel(), [2.0, 3.0])
    tf, loc = ml.ml_call_nargout(2, ml.ismember, [4.0, 2.0], [1.0, 2.0, 3.0])
    np.testing.assert_array_equal(tf, [[False, True]])
    np.testing.assert_allclose(loc, [[0.0, 2.0]])
    acc = ml.accumarray([[1], [2], [1]], [[10.0], [20.0], [5.0]])
    np.testing.assert_allclose(acc, [[15.0], [20.0]])

    # sub2ind / ind2sub / toeplitz / hankel / blkdiag / circshift
    ind = ml.sub2ind([3, 4], 2, 3)
    assert ml.ml_int(ind) == 8
    r, col = ml.ml_call_nargout(2, ml.ind2sub, [3, 4], 8)
    assert (ml.ml_int(r), ml.ml_int(col)) == (2, 3)

    t = ml.toeplitz([1, 2, 3])
    assert t.shape == (3, 3) and t[0, 2] == 3
    h = ml.hankel([1, 2], [2, 3])
    assert h.shape == (2, 2) and h[1, 1] == 3
    bd = ml.blkdiag(np.eye(2), 2 * np.eye(2))
    assert bd.shape == (4, 4) and bd[3, 3] == 2.0

    # Special functions
    np.testing.assert_allclose(ml.besselj(0, 0.0), [[1.0]], atol=1e-14)
    np.testing.assert_allclose(ml.gamma(5.0), [[24.0]], atol=1e-12)
    np.testing.assert_allclose(ml.erf(0.0), [[0.0]], atol=1e-14)
    assert np.isfinite(ml.airy(1j)[0, 0])

    # Deletion via ml_set(a, [], idx)
    v = ml.ml_array([10.0, 20.0, 30.0, 40.0])
    v2 = ml.ml_set(v, ml.ml_empty(), [2, 4])
    np.testing.assert_allclose(v2, [[10.0, 30.0]])


def test_ode_bridge_and_error_and_handle_semantics() -> None:
    opts = ml.odeset("RelTol", 1e-10, "AbsTol", 1e-12)
    t, y = ml.ml_call_nargout(2, ml.ode113, lambda _t, y: -y, [0.0, 1.0], [1.0], opts)
    np.testing.assert_allclose(y[-1, 0], np.exp(-1.0), rtol=1e-8)
    assert t[0, 0] == 0.0 and t[-1, 0] == 1.0

    with pytest.raises(ml.MatlabError) as exc_info:
        ml.error("CHEBFUN:test:badInput", "Bad value %d", 42)
    assert exc_info.value.identifier == "CHEBFUN:test:badInput"
    assert "42" in exc_info.value.message

    class ValBox(ml.MatlabObject):
        def __init__(self, x: float) -> None:
            self.x = x

    class HandleBox(ml.MatlabHandleObject):
        def __init__(self, x: float) -> None:
            self.x = x

    vb = ValBox(1.0)
    vb_copy = ml.ml_copy(vb)
    vb_copy.x = 2.0
    assert vb.x == 1.0

    hb = HandleBox(1.0)
    hb_copy = ml.ml_copy(hb)
    hb_copy.x = 2.0
    assert hb.x == 2.0

    assert not bool(ml.verLessThan("matlab", "9.1")[0, 0])
    assert ml.get_xp(np.array([1.0])) is np
