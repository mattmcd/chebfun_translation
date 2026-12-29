"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if g is not _UNSET:
        g = ml.ml_copy(g)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'chebfun3')):
        if ml.ml_bool(ml.isa(g, 'double')):
            if ml.ml_bool(ml.ml_eq(ml.numel(g), 1)):
                if ml.ml_bool(ml.ml_eq(g, 0)):
                    h = chebfun3(ml.ml_anon((lambda x, y, z: 0), '@(x,y,z)0'), ml.ml_getfield(f, 'domain'))
                else:
                    h = f
                    h = ml.ml_setfield(h, 'core', ml.ml_times(ml.ml_getfield(h, 'core'), g))
            else:
                ml.error('CHEBFUN:CHEBFUN3:mtimes:size', 'Sizes are inconsistent.')
        elif ml.ml_bool(ml.isa(g, 'chebfun')):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
            fCore = _out_0
            fCols = _out_1
            fRows = _out_2
            fTubes = _out_3
            X = ml.ml_dispatch('innerProduct', fCols, g)
            temp = ml.squeeze(chebfun3.txm(fCore, ml.ml_transpose(X), 1))
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, temp)
            U = _out_0
            S = _out_1
            V = _out_2
            h = chebfun2()
            h = ml.ml_setfield(h, 'rows', ml.ml_mtimes(fRows, U))
            h = ml.ml_setfield(h, 'cols', ml.ml_mtimes(fTubes, V))
            h = ml.ml_setfield(h, 'pivotValues', ml.ml_rdivide(1, ml.diag(S)))
            h = ml.ml_setfield(h, 'domain', ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(3, 6)))
        elif ml.ml_bool(ml.isa(g, 'chebfun2')):
            _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
            fCore = _out_0
            fCols = _out_1
            fRows = _out_2
            fTubes = _out_3
            gRows = ml.ml_getfield(g, 'rows')
            gCols = ml.ml_getfield(g, 'cols')
            gPivots = ml.diag(ml.ml_rdivide(1, ml.ml_getfield(g, 'pivotValues')))
            X = ml.ml_dispatch('innerProduct', fCols, gRows)
            temp = ml.squeeze(chebfun3.txm(fCore, ml.ml_transpose(X), 1))
            h = chebfun3()
            h = ml.ml_setfield(h, 'cols', gCols)
            h = ml.ml_setfield(h, 'rows', fRows)
            h = ml.ml_setfield(h, 'tubes', fTubes)
            h = ml.ml_setfield(h, 'core', chebfun3.txm(temp, gPivots, 1))
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(h, 'domain'), ml.ml_get(ml.ml_getfield(g, 'domain', False), ml.ml_colon(3, 4)), ml.ml_colon(1, 2))
            h = ml.ml_setfield(h, 'domain', _nested_tmp)
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(h, 'domain'), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(3, 6)), ml.ml_colon(3, 6))
            h = ml.ml_setfield(h, 'domain', _nested_tmp)
        elif ml.ml_bool(ml.isa(g, 'chebfun3')):
            ml.error('CHEBFUN:CHEBFUN3:mtimes', ml.ml_horzcat('CHEBFUN3 does not support this', 'operation.'))
        elif ml.ml_bool(ml.isa(g, 'chebfun3v')):
            nG = ml.ml_getfield(g, 'nComponents')
            h = g
            gc = ml.ml_getfield(g, 'components')
            for jj in ml.ml_iter(ml.ml_colon(1, nG)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(h, 'components'), ml.ml_times(f, ml.ml_cell_get(gc, jj)), jj)
                h = ml.ml_setfield(h, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN3:mtimes:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type %s ", 'and %s.'), ml.class_(f), ml.class_(g))
    elif ml.ml_bool((ml.ml_bool(ml.isa(f, 'double')) and ml.ml_bool(ml.isa(g, 'chebfun3')))):
        h = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(g), ml.ml_transpose(f)))
    else:
        ml.error('CHEBFUN:CHEBFUN3:mtimes:size', 'Sizes are inconsistent.')
    return h
