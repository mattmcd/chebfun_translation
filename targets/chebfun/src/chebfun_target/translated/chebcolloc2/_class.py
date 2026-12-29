"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc2/chebcolloc2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebcolloc._class import chebcolloc as chebcolloc
from chebfun_target.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebcolloc2(chebcolloc):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebcolloc2'):
            return getattr(_arg0_cls, 'chebcolloc2')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(disc: Any, *_varargin: Any) -> Any:
        varargin = [list(_varargin)] if _varargin else []
        disc = chebcolloc._matlab_ctor(disc, *(varargin[0] if varargin else ()))
        return disc

    @staticmethod
    def returnTech() -> Any:
        tech = ml.ml_empty()
        tech = chebtech2
        return tech

    @staticmethod
    def diffmat(N: Any = _UNSET, k: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (N, k) if _a is not _UNSET])
        D = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            k = 1
        x = chebtech2.chebpts(N)
        w = chebtech2.barywts(N)
        t = chebtech2.angles(N)
        D = chebcolloc.baryDiffMat(x, w, k, t)
        return D

    @staticmethod
    def cumsummat(N: Any = _UNSET) -> Any:
        Q = ml.ml_empty()
        B = ml.ml_empty()
        CACHE = ml.ml_empty()
        k2 = ml.ml_empty()
        v = ml.ml_empty()
        N = ml.ml_sub(N, 1)
        if ml.ml_bool(ml.ml_eq(N, 0)):
            Q = 1
            return Q
        CACHE = _PERSIST.get('cumsummat:CACHE', ml.ml_empty())
        if ml.ml_bool(ml.isempty(CACHE)):
            CACHE = ml.ml_cell()
            _PERSIST['cumsummat:CACHE'] = CACHE
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(ml.length(CACHE), N)) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(CACHE, N)))))):
            Q = ml.ml_cell_get(CACHE, N)
            return Q
        else:
            CACHE = ml.ml_cell_set(CACHE, ml.ml_empty(), N)
            _PERSIST['cumsummat:CACHE'] = CACHE
        T = chebtech2.coeffs2vals(ml.eye(ml.ml_add(N, 1)))
        Tinv = chebtech2.vals2coeffs(ml.eye(ml.ml_add(N, 1)))
        k = ml.ml_colon(1, N)
        k2 = ml.ml_mtimes(2, ml.ml_sub(k, 1))
        k2 = ml.ml_set_cow(k2, 1, 1)
        B = ml.ml_sub(ml.diag(ml.ml_rdivide(1, ml.ml_mtimes(2, k)), ml.ml_neg(1)), ml.diag(ml.ml_rdivide(1, k2), 1))
        v = ml.ones(N, 1)
        v = ml.ml_set_cow(v, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(v, 0, 1), 2))
        B = ml.ml_set_cow(B, ml.sum(ml.ml_mtimes(ml.diag(v), ml.ml_get(B, ml.ml_colon(2, ml.ml_add(N, 1)), ml.ML_COLON)), 1), 1, ml.ML_COLON)
        B = ml.ml_set_cow(B, ml.ml_mtimes(2, ml.ml_get(B, ml.ML_COLON, 1)), ml.ML_COLON, 1)
        Q = ml.ml_mtimes(ml.ml_mtimes(T, B), Tinv)
        Q = ml.ml_set_cow(Q, 0, 1, ml.ML_COLON)
        CACHE = ml.ml_cell_set(CACHE, Q, N)
        _PERSIST['cumsummat:CACHE'] = CACHE
        return Q

# --- Bound standalone @ClassName/*.m methods ---
from . import equationPoints as _m_equationPoints
chebcolloc2.equationPoints = _m_equationPoints.equationPoints
from . import functionPoints as _m_functionPoints
chebcolloc2.functionPoints = _m_functionPoints.functionPoints
from . import toFunctionIn as _m_toFunctionIn
chebcolloc2.toFunctionIn = _m_toFunctionIn.toFunctionIn
from . import toFunctionOut as _m_toFunctionOut
chebcolloc2.toFunctionOut = _m_toFunctionOut.toFunctionOut
from . import toValues as _m_toValues
chebcolloc2.toValues = _m_toValues.toValues
