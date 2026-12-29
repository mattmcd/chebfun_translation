"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/projectOntoBMCI.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def projectOntoBMCI(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    feven = ml.ml_empty()
    fodd = ml.ml_empty()
    feven = f
    feven = ml.ml_setfield(feven, 'cols', ml.ml_get(ml.ml_getfield(feven, 'cols', False), ml.ML_COLON, ml.ml_getfield(feven, 'idxPlus')))
    feven = ml.ml_setfield(feven, 'rows', ml.ml_get(ml.ml_getfield(feven, 'rows', False), ml.ML_COLON, ml.ml_getfield(feven, 'idxPlus')))
    feven = projectOntoEvenBMCI(feven)
    fodd = f
    fodd = ml.ml_setfield(fodd, 'cols', ml.ml_get(ml.ml_getfield(fodd, 'cols', False), ml.ML_COLON, ml.ml_getfield(fodd, 'idxMinus')))
    fodd = ml.ml_setfield(fodd, 'rows', ml.ml_get(ml.ml_getfield(fodd, 'rows', False), ml.ML_COLON, ml.ml_getfield(fodd, 'idxMinus')))
    fodd = projectOntoOddBMCI(fodd)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'cols'), ml.ml_getfield(feven, 'cols'), ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
    f = ml.ml_setfield(f, 'cols', _nested_tmp)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'rows'), ml.ml_getfield(feven, 'rows'), ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
    f = ml.ml_setfield(f, 'rows', _nested_tmp)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'cols'), ml.ml_getfield(fodd, 'cols'), ml.ML_COLON, ml.ml_getfield(f, 'idxMinus'))
    f = ml.ml_setfield(f, 'cols', _nested_tmp)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'rows'), ml.ml_getfield(fodd, 'rows'), ml.ML_COLON, ml.ml_getfield(f, 'idxMinus'))
    f = ml.ml_setfield(f, 'rows', _nested_tmp)
    return f

def projectOntoEvenBMCI(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    X = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return f
    X = ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun'), 'coeffs')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, X)
    m = _out_0
    n = _out_1
    isevenM = ml.false
    if ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 0)):
        X = ml.ml_set_cow(X, ml.ml_mtimes(0.5, ml.ml_get(X, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        X = ml.ml_vertcat(X, ml.ml_get(X, 1, ml.ML_COLON))
        m = ml.ml_add(m, 1)
        isevenM = ml.true
    evenModes = ml.ml_colon(1, n)
    if ml.ml_bool(ml.ml_getfield(f, 'nonZeroPoles')):
        zeroMode = 1
        C = ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_get(X, ml.ml_colon(1, m), zeroMode), ml.ml_get(X, ml.ml_colon(m, 1, ml.ml_neg(1)), zeroMode)))
        X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ML_COLON, zeroMode), C), ml.ML_COLON, zeroMode)
        evenModes = ml.ml_colon(2, n)
    if ml.ml_bool(ml.ml_not(ml.isempty(evenModes))):
        C = ml.ml_mtimes(0.5, ml.ml_sub(ml.ml_get(X, ml.ml_colon(1, m), evenModes), ml.ml_get(X, ml.ml_colon(m, 1, ml.ml_neg(1)), evenModes)))
        X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ML_COLON, evenModes), C), ml.ML_COLON, evenModes)
        X = ml.ml_set_cow(X, ml.bsxfun(ml.ml_sub, ml.ml_get(X, ml.ml_colon(1, m, 2), evenModes), ml.ml_mtimes(ml.ml_mrdivide(2, ml.ml_add(m, 1)), ml.sum(ml.ml_get(X, ml.ml_colon(1, m, 2), evenModes), 1))), ml.ml_colon(1, m, 2), evenModes)
        X = ml.ml_set_cow(X, ml.bsxfun(ml.ml_sub, ml.ml_get(X, ml.ml_colon(2, m, 2), evenModes), ml.ml_mtimes(ml.ml_mrdivide(2, ml.ml_sub(m, 1)), ml.sum(ml.ml_get(X, ml.ml_colon(2, m, 2), evenModes), 1))), ml.ml_colon(2, m, 2), evenModes)
    if ml.ml_bool(isevenM):
        X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, 1, ml.ML_COLON), ml.ml_get(X, ml.ml_end(X, 0, 2), ml.ML_COLON)), 1, ml.ML_COLON)
        X = ml.ml_get(X, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON)
    ctechs = ml.real(trigtech(ml.ml_cell(('', X))))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun', ctechs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f, 'cols'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'cols'), 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'cols', _nested_tmp)
    X = ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'funs', False), 1), 'onefun'), 'coeffs')
    n = ml.size(X, 1)
    zeroMode = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    oddModes = ml.ml_horzcat(ml.fliplr(ml.ml_colon(ml.ml_sub(zeroMode, 1), 1, ml.ml_neg(2))), ml.ml_colon(ml.ml_add(zeroMode, 1), n, 2))
    X = ml.ml_set_cow(X, 0, oddModes, ml.ML_COLON)
    rtechs = ml.real(trigtech(ml.ml_cell(('', X))))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'funs', False), 1), 'onefun', rtechs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f, 'rows'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'rows'), 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'rows', _nested_tmp)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'cols'), 'pointValues', ml.feval(ctechs, ml.ml_vertcat(ml.ml_neg(1), 1)))
    f = ml.ml_setfield(f, 'cols', _nested_tmp)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'rows'), 'pointValues', ml.feval(rtechs, ml.ml_vertcat(ml.ml_neg(1), 1)))
    f = ml.ml_setfield(f, 'rows', _nested_tmp)
    return f

def projectOntoOddBMCI(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    X = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return f
    X = ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun'), 'coeffs')
    m = ml.size(X, 1)
    isevenM = ml.false
    if ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 0)):
        X = ml.ml_set_cow(X, ml.ml_mtimes(0.5, ml.ml_get(X, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        X = ml.ml_vertcat(X, ml.ml_get(X, 1, ml.ML_COLON))
        m = ml.ml_add(m, 1)
        isevenM = ml.true
    C = ml.ml_mtimes(0.5, ml.ml_add(ml.ml_get(X, ml.ml_colon(1, m), ml.ML_COLON), ml.ml_get(X, ml.ml_colon(m, 1, ml.ml_neg(1)), ml.ML_COLON)))
    X = ml.ml_sub(X, C)
    if ml.ml_bool(isevenM):
        X = ml.ml_set_cow(X, ml.ml_add(ml.ml_get(X, 1, ml.ML_COLON), ml.ml_get(X, ml.ml_end(X, 0, 2), ml.ML_COLON)), 1, ml.ML_COLON)
        X = ml.ml_get(X, ml.ml_colon(1, ml.ml_sub(m, 1)), ml.ML_COLON)
    ctechs = ml.real(trigtech(ml.ml_cell(('', X))))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'cols'), 'funs', False), 1), 'onefun', ctechs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f, 'cols'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'cols'), 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'cols', _nested_tmp)
    X = ml.ml_getfield(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'funs', False), 1), 'onefun'), 'coeffs')
    n = ml.size(X, 1)
    zeroMode = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    evenModes = ml.ml_horzcat(ml.fliplr(ml.ml_colon(ml.ml_sub(zeroMode, 2), 1, ml.ml_neg(2))), ml.ml_colon(zeroMode, n, 2))
    X = ml.ml_set_cow(X, 0, evenModes, ml.ML_COLON)
    rtechs = ml.real(trigtech(ml.ml_cell(('', X))))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f, 'rows'), 'funs', False), 1), 'onefun', rtechs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f, 'rows'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'rows'), 'funs', _nested_tmp)
    f = ml.ml_setfield(f, 'rows', _nested_tmp)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'cols'), 'pointValues', ml.feval(ctechs, ml.ml_vertcat(ml.ml_neg(1), 1)))
    f = ml.ml_setfield(f, 'cols', _nested_tmp)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f, 'rows'), 'pointValues', ml.feval(rtechs, ml.ml_vertcat(ml.ml_neg(1), 1)))
    f = ml.ml_setfield(f, 'rows', _nested_tmp)
    return f
