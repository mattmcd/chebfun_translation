"""Regression tests for Milestone 7.5 runtime hardening semantics."""

from __future__ import annotations

import numpy as np
import pytest

import matlab_runtime_numpy as ml


class _DummyFun(ml.MatlabObject):
    def __init__(self, val: float) -> None:
        self.val = val
        self.last_subs: object = None

    @staticmethod
    def size(_f: object, dim: object = None) -> object:
        if dim is not None:
            return ml.ml_array(np.inf if ml.ml_int(dim) == 1 else 1.0)
        return np.array([[np.inf, 1.0]], dtype=np.float64)

    @staticmethod
    def subsref(f: object, s: ml.MatlabStruct) -> object:
        return (s.type, s.subs, type(f).__name__)

    @staticmethod
    def end(_f: object, k: object, _n: object) -> object:
        return 1.0 if ml.ml_int(k) == 1 else 2.0


def test_subsref_colon_and_cell_brace_dispatch() -> None:
    f = _DummyFun(3.0)
    typ, subs, _ = ml.ml_get(f, ml.ML_COLON, 2)
    assert typ == "()"
    assert subs == [[":", 2]]

    typ_c, subs_c, _ = ml.ml_cell_get(f, -1.0, 1.0)
    assert typ_c == "{}"
    assert subs_c == [[-1.0, 1.0]]

    assert ml.ml_end(f, 0, 1) == 1.0
    assert ml.ml_end(f, 1, 2) == 2.0
    assert not bool(ml.ml_bool(ml.isscalar(f)))


def test_object_array_getfield_and_cell_repmat() -> None:
    arr = np.empty((1, 1), dtype=object)
    arr[0, 0] = _DummyFun(7.0)
    assert ml.ml_getfield(arr, "val") == 7.0

    tiled = ml.repmat(ml.ml_cell((_DummyFun(1.0),)), 1, 3)
    assert isinstance(tiled, list)
    assert len(tiled) == 1 and len(tiled[0]) == 3


def test_complex_rounding_and_inverse_trig() -> None:
    z = np.array([[1.7 - 2.3j]], dtype=np.complex128)
    assert ml.fix(z)[0, 0] == 1.0 - 2.0j
    assert ml.floor(z)[0, 0] == 1.0 - 3.0j
    assert ml.ceil(z)[0, 0] == 2.0 - 2.0j
    assert ml.round(z)[0, 0] == 2.0 - 2.0j

    assert np.isclose(ml.acosh(0.5)[0, 0], np.arccosh(0.5 + 0j))
    assert np.isclose(ml.asind(2.0)[0, 0], (180.0 / np.pi) * np.arcsin(2.0 + 0j))
    assert np.isclose(ml.erfcx(1.0)[0, 0], 0.427583576155807)


def test_nd_deletion_trailing_squeeze_and_colon_string() -> None:
    a = np.arange(1, 7, dtype=np.float64).reshape((3, 2, 1))
    squeezed = ml.ml_array(a)
    assert squeezed.shape == (3, 2)

    b = np.arange(1, 13, dtype=np.float64).reshape((3, 2, 2))
    trimmed = ml.ml_set(b, ml.ml_empty(), np.array([[True, False, True]]), ml.ML_COLON, ml.ML_COLON)
    assert trimmed.shape == (1, 2, 2)
    assert ml.ml_get(b, 1, ":", 1).shape == (1, 2)

    # Shorter logical mask indexing matches MATLAB semantics
    v = np.arange(1, 6, dtype=np.float64).reshape((1, 5))
    picked = ml.ml_get(v, np.array([[True, False, True]], dtype=np.bool_))
    assert np.array_equal(picked, np.array([[1.0, 3.0]]))


def test_bsxfun_pascal_polyder_strfind_and_strcmpi_cell() -> None:
    w = np.array([[1.0, 2.0, 3.0]])
    m = np.array([[4.0, 5.0, 6.0], [7.0, 8.0, 9.0]])
    res = ml.bsxfun(lambda u, v: ml.ml_mtimes(u, v), w, m)
    assert np.allclose(res, w * m)

    p1 = ml.pascal(4, 1)
    assert np.allclose(np.abs(p1), [[1, 0, 0, 0], [1, 1, 0, 0], [1, 2, 1, 0], [1, 3, 3, 1]])

    assert np.allclose(ml.polyder([3.0, 2.0, 1.0]), [[6.0, 2.0]])
    assert np.allclose(ml.strfind("chebfun fun", "fun"), [[5.0, 9.0]])
    assert ml.cond(ml.ml_empty())[0, 0] == 0.0

    # 1-element cell broadcast in strcmpi
    cmp = ml.strcmpi([["left"]], [["left", "-"]])
    assert np.array_equal(cmp, np.array([[True, False]]))

    # Vector index assignment in ml_cell_set
    c = ml.ml_cell_set([], 42.0, np.array([[1.0, 3.0]]))
    assert c[0][0] == 42.0 and c[0][2] == 42.0

    with pytest.raises(ml.MatlabError):
        ml.reallog(-1.0)
