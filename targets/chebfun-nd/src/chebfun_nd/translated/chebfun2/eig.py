"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/eig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def eig(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        V = ml.ml_empty()
        dom = ml.ml_getfield(f, 'domain')
        if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.ml_get(dom, 1), ml.ml_get(dom, 3))) or ml.ml_bool(ml.ml_ne(ml.ml_get(dom, 2), ml.ml_get(dom, 4))))):
            ml.error('CHEBFUN:CHEBFUN2:eig:domainerr', 'Domain of chebfun2 needs to be in form [a b a b]')
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, f)
        u = _out_0
        S = _out_1
        v = _out_2
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.eig, ml.ml_mtimes(ml.ml_mtimes(ml.ml_ctranspose(v), u), S))
        V = _out_0
        D = _out_1
        V = ml.ml_mtimes(ml.ml_mtimes(u, S), V)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            for ii in ml.ml_iter(ml.ml_colon(1, ml.size(V, 2))):
                V = ml.ml_set_cow(V, ml.ml_mrdivide(ml.ml_get(V, ml.ML_COLON, ii), ml.norm(ml.ml_get(V, ml.ML_COLON, ii))), ml.ML_COLON, ii)
            varargout = ml.ml_cell((V, D))
        else:
            varargout = ml.ml_cell((ml.diag(D),))
        return ml.ml_unpack_varargout(varargout, _nargout)
