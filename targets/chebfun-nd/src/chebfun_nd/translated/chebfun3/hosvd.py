"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/hosvd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def hosvd(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        g = ml.ml_empty()
        sv = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            return ml.ml_unpack_varargout(varargout, _nargout)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(f, 'cols'))
        Q1 = _out_0
        R1 = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(f, 'rows'))
        Q2 = _out_0
        R2 = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_getfield(f, 'tubes'))
        Q3 = _out_0
        R3 = _out_1
        tempCore = chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), R1, 1), R2, 2), R3, 3)
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, chebfun3.discreteHOSVD, tempCore)
        core = _out_0
        U1 = _out_1
        U2 = _out_2
        U3 = _out_3
        sv = ml.ml_cell_set(sv, ml.zeros(ml.size(core, 1), 1), 1)
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(core, 1))):
            _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(sv, 1), ml.norm(ml.squeeze(ml.ml_get(core, i, ml.ML_COLON, ml.ML_COLON)), 'fro'), i)
            sv = ml.ml_cell_set(sv, _nested_tmp, 1)
        sv = ml.ml_cell_set(sv, ml.zeros(ml.size(core, 2), 1), 2)
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(core, 2))):
            _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(sv, 2), ml.norm(ml.squeeze(ml.ml_get(core, ml.ML_COLON, i, ml.ML_COLON)), 'fro'), i)
            sv = ml.ml_cell_set(sv, _nested_tmp, 2)
        sv = ml.ml_cell_set(sv, ml.zeros(ml.size(core, 3), 1), 3)
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(core, 3))):
            _nested_tmp = ml.ml_set_cow(ml.ml_cell_get(sv, 3), ml.norm(ml.ml_get(core, ml.ML_COLON, ml.ML_COLON, i), 'fro'), i)
            sv = ml.ml_cell_set(sv, _nested_tmp, 3)
        if ml.ml_bool(ml.ml_eq(_nargout, 1)):
            varargout = ml.ml_cell((sv,))
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            cols = ml.ml_mtimes(Q1, U1)
            rows = ml.ml_mtimes(Q2, U2)
            tubes = ml.ml_mtimes(Q3, U3)
            varargout = ml.ml_cell((sv, core, cols, rows, tubes))
        if ml.ml_bool(ml.ml_eq(_nargout, 2)):
            g = chebfun3()
            g = ml.ml_setfield(g, 'domain', ml.ml_getfield(f, 'domain'))
            g = ml.ml_setfield(g, 'cols', cols)
            g = ml.ml_setfield(g, 'rows', rows)
            g = ml.ml_setfield(g, 'tubes', tubes)
            g = ml.ml_setfield(g, 'core', core)
            varargout = ml.ml_cell((sv, g))
        return ml.ml_unpack_varargout(varargout, _nargout)
