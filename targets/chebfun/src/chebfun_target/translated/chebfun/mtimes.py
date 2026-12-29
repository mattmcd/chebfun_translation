"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
quasimatrix = LazySymbol('chebfun_target.translated.quasimatrix', 'quasimatrix')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    fIsChebfun = ml.isa(f, 'chebfun')
    gIsChebfun = ml.isa(g, 'chebfun')
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        f = ml.ml_empty()
    elif ml.ml_bool((ml.ml_bool(fIsChebfun) and ml.ml_bool(gIsChebfun))):
        fIsTrans = ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')
        gIsTrans = ml.ml_getfield(ml.ml_get(g, 1), 'isTransposed')
        if ml.ml_bool(ml.ml_eq(fIsTrans, gIsTrans)):
            try:
                f = ml.ml_times(f, g)
            except Exception as _raw_exc:
                ME = ml.ml_wrap_exception(_raw_exc)
                if ml.ml_bool(ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SINGFUN:cancelExponent:arrayvalued')):
                    f = ml.ml_times(quasimatrix(f), quasimatrix(g))
                else:
                    ml.rethrow(ME)
        elif ml.ml_bool((ml.ml_bool(fIsTrans) and ml.ml_bool(ml.ml_not(gIsTrans)))):
            f = ml.ml_dispatch('innerProduct', ml.conj(f), g)
        else:
            f = chebfun2.outerProduct(f, g)
    elif ml.ml_bool((ml.ml_bool(fIsChebfun) and ml.ml_bool(ml.isnumeric(g)))):
        if ml.ml_bool(ml.isscalar(g)):
            f = ml.ml_times(f, g)
        else:
            if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.size(g, 1), ml.size(f, 2))) or ml.ml_bool(ml.ml_gt(ml.ndims(g), 2)))):
                ml.error('CHEBFUN:CHEBFUN:mtimes:dims', 'Matrix dimensions must agree.')
            if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
                    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.ml_mtimes(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), g), k)
                    f = ml.ml_setfield(f, 'funs', _nested_tmp)
                f = ml.ml_setfield(f, 'pointValues', ml.ml_mtimes(ml.ml_getfield(f, 'pointValues'), g))
            else:
                numCols = ml.numel(f)
                if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
                    g = ml.ml_transpose(g)
                s = ml.ml_mtimes(ml.ml_get(f, 1), ml.ml_get(g, 1, ml.ML_COLON))
                for k in ml.ml_iter(ml.ml_colon(2, numCols)):
                    s = ml.ml_add(s, ml.ml_times(ml.ml_get(f, k), ml.ml_get(g, k, ml.ML_COLON)))
                f = s
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) and ml.ml_bool(gIsChebfun))):
        f = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(g), ml.ml_transpose(f)))
    elif ml.ml_bool(fIsChebfun):
        f = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(g), ml.ml_transpose(f)))
    else:
        ml.error('CHEBFUN:CHEBFUN:mtimes:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type ", '%s and %s.'), ml.class_(f), ml.class_(g))
    return f
