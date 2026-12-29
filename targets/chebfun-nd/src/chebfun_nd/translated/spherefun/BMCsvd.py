"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/BMCsvd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def BMCsvd(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        C = _out_0
        D = _out_1
        R = _out_2
        dom = ml.ml_getfield(f, 'domain')
        width = ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2)))
        height = ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4)))
        if ml.ml_bool(ml.ml_eq(ml.norm(D), 0)):
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                f = spherefun(ml.ml_anon((lambda x, y, z: ml.ones(ml.size(x))), '@(x,y,z)ones(size(x))'), dom)
                U = ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(width)), ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols')))
                V = ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(height)), ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows')))
                varargout = ml.ml_cell((U, 0, V))
            else:
                varargout = ml.ml_cell((0,))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(f, 'idxPlus')))):
            Cplus = ml.ml_get(C, ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
            Rplus = ml.ml_get(R, ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
            Dplus = ml.ml_get(D, ml.ml_getfield(f, 'idxPlus'), ml.ml_getfield(f, 'idxPlus'))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, svdCDR, Cplus, Dplus, Rplus)
            Uplus = _out_0
            Splus = _out_1
            Vplus = _out_2
        else:
            Uplus = ml.ml_empty()
            Splus = ml.ml_empty()
            Vplus = ml.ml_empty()
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(f, 'idxMinus')))):
            Cminus = ml.ml_get(C, ml.ML_COLON, ml.ml_getfield(f, 'idxMinus'))
            Rminus = ml.ml_get(R, ml.ML_COLON, ml.ml_getfield(f, 'idxMinus'))
            Dminus = ml.ml_get(D, ml.ml_getfield(f, 'idxMinus'), ml.ml_getfield(f, 'idxMinus'))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, svdCDR, Cminus, Dminus, Rminus)
            Uminus = _out_0
            Sminus = _out_1
            Vminus = _out_2
        else:
            Uminus = ml.ml_empty()
            Sminus = ml.ml_empty()
            Vminus = ml.ml_empty()
        s = ml.ml_vertcat(ml.diag(Splus), ml.diag(Sminus))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, s, 1, 'descend')
        s = _out_0
        id = _out_1
        U = ml.ml_horzcat(Uplus, Uminus)
        U = ml.ml_get(U, ml.ML_COLON, id)
        S = ml.diag(s)
        V = ml.ml_horzcat(Vplus, Vminus)
        V = ml.ml_get(V, ml.ML_COLON, id)
        if ml.ml_bool(ml.ml_le(_nargout, 1)):
            varargout = ml.ml_cell((ml.full(ml.diag(S)),))
        elif ml.ml_bool(ml.ml_eq(_nargout, 3)):
            varargout = ml.ml_cell((U, S, V))
        return ml.ml_unpack_varargout(varargout, _nargout)

def svdCDR(C: Any = _UNSET, D: Any = _UNSET, R: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        U = ml.ml_empty()
        S = ml.ml_empty()
        V = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, C)
        Qleft = _out_0
        Rleft = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, R)
        Qright = _out_0
        Rright = _out_1
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(ml.ml_mtimes(Rleft, D), ml.ml_transpose(Rright)))
        U = _out_0
        S = _out_1
        V = _out_2
        U = ml.ml_mtimes(Qleft, U)
        V = ml.ml_mtimes(Qright, V)
        return ml.ml_return_n(_nargout, U, S, V)
