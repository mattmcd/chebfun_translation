"""Unit tests for matlab-runtime-numpy primitives and builtin shims."""

from __future__ import annotations

import numpy as np

import matlab_runtime_numpy as ml


def test_2d_minimum_array_and_colon() -> None:
    assert ml.ml_array(5).shape == (1, 1)
    assert ml.ml_empty().shape == (0, 0)

    r = ml.ml_colon(1, 5)
    assert r.shape == (1, 5)
    np.testing.assert_allclose(r, [[1, 2, 3, 4, 5]])

    rev = ml.ml_colon(5, 1, -2)
    np.testing.assert_allclose(rev, [[5, 3, 1]])

    empty = ml.ml_colon(5, 1)
    assert empty.shape == (1, 0)


def test_1_based_get_set_and_autogrow() -> None:
    a = ml.ml_vertcat(ml.ml_horzcat(1, 2, 3), ml.ml_horzcat(4, 5, 6))
    assert a.shape == (2, 3)
    np.testing.assert_allclose(ml.ml_get(a, 1, 2), [[2]])
    # Column-major linear indexing: a(2) == 4, a(3) == 2
    np.testing.assert_allclose(ml.ml_get(a, 2), [[4]])
    np.testing.assert_allclose(ml.ml_get(a, 3), [[2]])

    # End helper
    assert ml.ml_end(a, 0, 2) == 2
    assert ml.ml_end(a, 1, 2) == 3
    assert ml.ml_end(a, 0, 1) == 6

    # Auto-growing pass vector like Chebfun test files
    p = ml.ml_empty()
    p = ml.ml_set(p, True, 1)
    p = ml.ml_set(p, False, 2)
    p = ml.ml_set(p, True, 3)
    assert p.shape == (1, 3)
    assert p.tolist() == [[True, False, True]]

    # Auto-growing 2D matrix rows (like @chebtech/times.m prolong)
    m = ml.ml_vertcat(1, 2)
    m = ml.ml_set(m, 0, ml.ml_colon(3, 5), ml.ML_COLON)
    assert m.shape == (5, 1)
    np.testing.assert_allclose(m, [[1], [2], [0], [0], [0]])


def test_fft_ifft_linsolve_qr_svd_eps() -> None:
    # Row vector FFT/IFFT operates along axis 1
    row = ml.ml_horzcat(1, 2, 3, 4)
    np.testing.assert_allclose(ml.ifft(ml.fft(row)), row, rtol=1e-12, atol=1e-12)

    # Column vector FFT/IFFT operates along axis 0
    col = ml.ml_vertcat(1, 2, 3, 4)
    np.testing.assert_allclose(ml.ifft(ml.fft(col)), col, rtol=1e-12, atol=1e-12)

    # linsolve, qr, svd
    a = ml.ml_array([[3.0, 1.0], [1.0, 2.0]])
    b = ml.ml_array([[9.0], [8.0]])
    x = ml.linsolve(a, b)
    np.testing.assert_allclose(a @ x, b, rtol=1e-12, atol=1e-12)

    with ml.nargout_context(2):
        q, r = ml.qr(a)
    np.testing.assert_allclose(q @ r, a, rtol=1e-12, atol=1e-12)

    with ml.nargout_context(3):
        u, s, v = ml.svd(a)
    np.testing.assert_allclose(u @ s @ v.T, a, rtol=1e-12, atol=1e-12)

    assert ml.eps == float(np.finfo(np.float64).eps)


def test_nargout_context_and_ml_return() -> None:
    def multi() -> object:
        x = 1
        y = 2 if ml.nargout() > 1 else None
        z = 3 if ml.nargout() > 2 else None
        return ml.ml_return(x, y, z)

    assert multi() == 1
    assert ml.ml_call_nargout(2, multi) == (1, 2)
    assert ml.ml_call_nargout(3, multi) == (1, 2, 3)
    assert ml.nargout() == 1
