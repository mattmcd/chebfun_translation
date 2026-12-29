"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/svd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def svd(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.isempty(f)):
            varargout = ml.ml_cell((chebfun(), ml.ml_empty(), chebfun()))
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
        cols = _out_0
        D = _out_1
        rows = _out_2
        d = ml.diag(D)
        dom = ml.ml_getfield(f, 'domain')
        width = ml.diff(ml.ml_get(dom, ml.ml_colon(1, 2)))
        height = ml.diff(ml.ml_get(dom, ml.ml_colon(3, 4)))
        if ml.ml_bool(ml.ml_eq(ml.norm(d), 0)):
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                f = ml.ml_add(1, ml.ml_mtimes(0, f))
                U = ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(width)), ml.ml_dispatch('simplify', ml.ml_getfield(f, 'cols'), ml.ml_empty(), 'globaltol'))
                V = ml.ml_mtimes(ml.ml_mrdivide(1, ml.sqrt(height)), ml.ml_dispatch('simplify', ml.ml_getfield(f, 'rows'), ml.ml_empty(), 'globaltol'))
                varargout = ml.ml_cell((U, 0, V))
            else:
                varargout = ml.ml_cell((0,))
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, cols)
            Qleft = _out_0
            Rleft = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, rows)
            Qright = _out_0
            Rright = _out_1
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ml.ml_mtimes(ml.ml_mtimes(Rleft, D), ml.ml_transpose(Rright)))
            U = _out_0
            S = _out_1
            V = _out_2
            U = ml.ml_mtimes(Qleft, U)
            V = ml.ml_mtimes(Qright, V)
            if ml.ml_bool(ml.ml_gt(_nargout, 1)):
                varargout = ml.ml_cell((U, S, V))
            else:
                varargout = ml.ml_cell((ml.diag(S),))
        return ml.ml_unpack_varargout(varargout, _nargout)
