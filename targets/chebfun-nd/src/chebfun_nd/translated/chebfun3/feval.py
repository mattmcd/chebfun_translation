"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET, z: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isa(x, 'chebfun')) and ml.ml_bool(ml.isa(y, 'chebfun')))) and ml.ml_bool(ml.isa(z, 'chebfun')))):
        out = chebfun((lambda f=f, x=x, y=y, z=z: ml.ml_anon((lambda t: ml.feval(f, ml.ml_get(x, t), ml.ml_get(y, t), ml.ml_get(z, t))), '@(t)feval(f,x(t),y(t),z(t))'))(), ml.ml_getfield(x, 'domain'))
        return out
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    rX = _out_0
    rY = _out_1
    rZ = _out_2
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))):
        n = ml.size(x)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(n), 2)) and ml.ml_bool(ml.ml_eq(ml.min(n), 1)))):
            out = vectorCase(f, x, y, z)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(n), 2)) and ml.ml_bool(ml.ml_gt(ml.min(n), 1)))):
            out = matrixCase(f, x, y, z)
            if ml.ml_bool(ml.ml_ne(ml.size(out), ml.size(x))):
                out = ml.ml_transpose(out)
        elif ml.ml_bool(ml.ml_eq(ml.length(n), 3)):
            out = tensorCase(f, x, y, z, n)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.strcmpi(z, ':')))):
        out = f
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.strcmpi(z, ':')))):
        x = ml.ml_get(x, ml.ML_COLON)
        core = ml.squeeze(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.feval(ml.ml_getfield(f, 'cols'), x), 1))
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(rY, 1)) or ml.ml_bool(ml.ml_eq(rZ, 1)))):
            core = ml.ml_transpose(core)
        out = chebfun2(ml.ml_mtimes(ml.ml_mtimes(ml.ml_getfield(f, 'tubes'), ml.ml_transpose(core)), ml.ml_transpose(ml.ml_getfield(f, 'rows'))))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.strcmpi(z, ':')))):
        y = ml.ml_get(y, ml.ML_COLON)
        core = ml.squeeze(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.feval(ml.ml_getfield(f, 'rows'), y), 2))
        if ml.ml_bool(ml.ml_eq(rX, 1)):
            core = ml.ml_transpose(core)
        out = chebfun2(ml.ml_mtimes(ml.ml_mtimes(ml.ml_getfield(f, 'tubes'), ml.ml_transpose(core)), ml.ml_transpose(ml.ml_getfield(f, 'cols'))))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.isnumeric(z)))):
        z = ml.ml_get(z, ml.ML_COLON)
        core = ml.squeeze(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.feval(ml.ml_getfield(f, 'tubes'), z), 3))
        out = chebfun2(ml.ml_mtimes(ml.ml_mtimes(ml.ml_getfield(f, 'rows'), ml.ml_transpose(core)), ml.ml_transpose(ml.ml_getfield(f, 'cols'))))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.isnumeric(z)))):
        core = chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.feval(ml.ml_getfield(f, 'rows'), y), 2), ml.feval(ml.ml_getfield(f, 'tubes'), z), 3)
        out = ml.ml_mtimes(ml.ml_getfield(f, 'cols'), core)
        if ml.ml_bool(ml.isa(out, 'chebfun')):
            out = ml.ml_dispatch('simplify', out)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.strcmpi(y, ':')))) and ml.ml_bool(ml.isnumeric(z)))):
        core = ml.ml_ctranspose(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.feval(ml.ml_getfield(f, 'cols'), x), 1), ml.feval(ml.ml_getfield(f, 'tubes'), z), 3))
        out = ml.ml_mtimes(ml.ml_getfield(f, 'rows'), core)
        if ml.ml_bool(ml.isa(out, 'chebfun')):
            out = ml.ml_dispatch('simplify', out)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))) and ml.ml_bool(ml.strcmpi(z, ':')))):
        core = ml.squeeze(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.feval(ml.ml_getfield(f, 'cols'), x), 1), ml.feval(ml.ml_getfield(f, 'rows'), y), 2))
        out = ml.ml_mtimes(ml.ml_getfield(f, 'tubes'), core)
        if ml.ml_bool(ml.isa(out, 'chebfun')):
            out = ml.ml_dispatch('simplify', out)
    return out

def vectorCase(f: Any = _UNSET, xVec: Any = _UNSET, yVec: Any = _UNSET, zVec: Any = _UNSET) -> Any:
    outVec = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, xVec)
    m = _out_0
    n = _out_1
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool(ml.ml_gt(n, 1)))):
        xVec = ml.ml_transpose(xVec)
        yVec = ml.ml_transpose(yVec)
        zVec = ml.ml_transpose(zVec)
    colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xVec)
    rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yVec)
    tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zVec)
    txm1 = chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1)
    txm2 = ml.pagemtimes(ml.permute(txm1, ml.ml_horzcat(3, 2, 1)), ml.permute(rowsVals, ml.ml_horzcat(2, 3, 1)))
    txm3 = ml.sum(ml.ml_times(txm2, ml.permute(tubesVals, ml.ml_horzcat(2, 3, 1))), 1)
    outVec = ml.reshape(txm3, ml.size(xVec))
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool(ml.ml_gt(n, 1)))):
        outVec = ml.ml_transpose(outVec)
    return outVec

def tensorCase(f: Any = _UNSET, xeval: Any = _UNSET, yeval: Any = _UNSET, zeval: Any = _UNSET, n: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    fevalNew = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, ml.ML_COLON, 1, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, 1, ml.ML_COLON, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, 1, ml.ML_COLON)))))), 0)))):
        xeval = ml.ml_get(xeval, ml.ML_COLON, 1, 1)
        yeval = ml.ml_transpose(ml.ml_get(yeval, 1, ml.ML_COLON, 1))
        zeval = ml.squeeze(ml.ml_get(zeval, 1, 1, ml.ML_COLON))
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        out = chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1), rowsVals, 2), tubesVals, 3)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, 1, ml.ML_COLON)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, ml.ML_COLON, 1, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, ml.ML_COLON, 1)))))), 0)))):
        xeval = ml.squeeze(ml.ml_get(xeval, 1, 1, ml.ML_COLON))
        yeval = ml.ml_get(yeval, ml.ML_COLON, 1, 1)
        zeval = ml.ml_transpose(ml.ml_get(zeval, 1, ml.ML_COLON, 1))
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        fCore = ml.permute(ml.ml_getfield(f, 'core'), ml.ml_horzcat(2, 3, 1))
        out = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, colsVals, 3), rowsVals, 1), tubesVals, 2)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, ml.ML_COLON, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, 1, 1, ml.ML_COLON)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, ml.ML_COLON, 1, 1)))))), 0)))):
        xeval = ml.ml_transpose(ml.ml_get(xeval, 1, ml.ML_COLON, 1))
        yeval = ml.squeeze(ml.ml_get(yeval, 1, 1, ml.ML_COLON))
        zeval = ml.ml_get(zeval, ml.ML_COLON, 1, 1)
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        fCore = ml.permute(ml.ml_getfield(f, 'core'), ml.ml_horzcat(3, 1, 2))
        out = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, colsVals, 2), rowsVals, 3), tubesVals, 1)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, ml.ML_COLON, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, ml.ML_COLON, 1, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, 1, ml.ML_COLON)))))), 0)))):
        xeval = ml.ml_transpose(ml.ml_get(xeval, 1, ml.ML_COLON, 1))
        yeval = ml.ml_get(yeval, ml.ML_COLON, 1, 1)
        zeval = ml.squeeze(ml.ml_get(zeval, 1, 1, ml.ML_COLON))
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        fCore = ml.permute(ml.ml_getfield(f, 'core'), ml.ml_horzcat(2, 1, 3))
        out = chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, rowsVals, 1), colsVals, 2), tubesVals, 3)
    else:
        xx1 = ml.ml_transpose(chebfun3.unfold(xeval, 1))
        yy1 = ml.ml_transpose(chebfun3.unfold(yeval, 1))
        zz1 = ml.ml_transpose(chebfun3.unfold(zeval, 1))
        fevalNew = ml.zeros(ml.ml_mtimes(ml.ml_get(n, 2), ml.ml_get(n, 3)), ml.ml_get(n, 1))
        for i in ml.ml_iter(ml.ml_colon(1, ml.ml_get(n, 1))):
            fevalNew = ml.ml_set_cow(fevalNew, vectorCase(f, ml.ml_get(xx1, ml.ML_COLON, i), ml.ml_get(yy1, ml.ML_COLON, i), ml.ml_get(zz1, ml.ML_COLON, i)), ml.ML_COLON, i)
        out = chebfun3.fold(ml.ml_transpose(fevalNew), n, 1, ml.ml_horzcat(2, 3))
    return out

def matrixCase(f: Any = _UNSET, xeval: Any = _UNSET, yeval: Any = _UNSET, zeval: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, ml.ML_COLON, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, 1, ml.ML_COLON)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, 1)))))), 0)))):
        xeval = ml.ml_get(xeval, ml.ML_COLON, 1)
        yeval = ml.ml_ctranspose(ml.ml_get(yeval, 1, ml.ML_COLON))
        zeval = ml.ml_get(zeval, 1, 1)
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        out = chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1), rowsVals, 2), tubesVals, 3)
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, ml.ML_COLON, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, 1, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, ml.ML_COLON)))))), 0)))):
        xeval = ml.ml_get(xeval, ml.ML_COLON, 1)
        yeval = ml.ml_get(yeval, 1, 1)
        zeval = ml.ml_ctranspose(ml.ml_get(zeval, 1, ml.ML_COLON))
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        out = ml.squeeze(chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1), rowsVals, 2), tubesVals, 3))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, ml.ML_COLON, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, ml.ML_COLON)))))), 0)))):
        xeval = ml.ml_get(xeval, 1, 1)
        yeval = ml.ml_get(yeval, ml.ML_COLON, 1)
        zeval = ml.ml_ctranspose(ml.ml_get(zeval, 1, ml.ML_COLON))
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        out = ml.squeeze(chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1), rowsVals, 2), tubesVals, 3))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, ml.ML_COLON)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, ml.ML_COLON, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, 1, 1)))))), 0)))):
        xeval = ml.ml_transpose(ml.ml_get(xeval, 1, ml.ML_COLON))
        yeval = ml.ml_get(yeval, ml.ML_COLON, 1)
        zeval = ml.ml_get(zeval, 1, 1)
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        fCore = ml.permute(ml.ml_getfield(f, 'core'), ml.ml_horzcat(2, 1, 3))
        out = ml.ml_transpose(chebfun3.txm(chebfun3.txm(chebfun3.txm(fCore, rowsVals, 1), colsVals, 2), tubesVals, 3))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, ml.ML_COLON)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, 1, 1)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, ml.ML_COLON, 1)))))), 0)))):
        xeval = ml.ml_transpose(ml.ml_get(xeval, 1, ml.ML_COLON))
        yeval = ml.ml_get(yeval, 1, 1)
        zeval = ml.ml_get(zeval, ml.ML_COLON, 1)
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        out = ml.ml_transpose(ml.squeeze(chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1), rowsVals, 2), tubesVals, 3)))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, xeval, ml.ml_get(xeval, 1, 1)))))), 0)) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, yeval, ml.ml_get(yeval, 1, ml.ML_COLON)))))), 0)))) and ml.ml_bool(ml.ml_eq(ml.max(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, zeval, ml.ml_get(zeval, ml.ML_COLON, 1)))))), 0)))):
        xeval = ml.ml_get(xeval, 1, 1)
        yeval = ml.ml_ctranspose(ml.ml_get(yeval, 1, ml.ML_COLON))
        zeval = ml.ml_get(zeval, ml.ML_COLON, 1)
        colsVals = ml.ml_get(ml.ml_getfield(f, 'cols', False), xeval)
        rowsVals = ml.ml_get(ml.ml_getfield(f, 'rows', False), yeval)
        tubesVals = ml.ml_get(ml.ml_getfield(f, 'tubes', False), zeval)
        out = ml.ml_transpose(ml.squeeze(chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), colsVals, 1), rowsVals, 2), tubesVals, 3)))
    else:
        out = vectorCase(f, ml.ml_get(xeval, ml.ML_COLON), ml.ml_get(yeval, ml.ML_COLON), ml.ml_get(zeval, ml.ML_COLON))
        out = ml.reshape(out, ml.size(xeval, 1), ml.size(xeval, 2))
    return out
