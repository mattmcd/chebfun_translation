"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f,) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.isempty(f)):
        f = diskfun()
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
        K = 1
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        dim = ml.ml_cell_get(varargin, 1)
        K = 1
    else:
        dim = ml.ml_cell_get(varargin, 1)
        K = ml.ml_cell_get(varargin, 2)
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(dim, 1)) and ml.ml_bool(ml.ml_ne(dim, 2)))):
        ml.error('DISKFUN:DIFF:DIM', 'Unrecognized coordinate dimension.')
    if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(K, ml.round(K))), ml.eps)):
        ml.error('DISKFUN:DIFF:DIFFORDER', 'Fractional derivatives not allowed.')
    K = ml.round(K)
    for j in ml.ml_iter(ml.ml_colon(1, K)):
        f = onediff(f, dim)
    return f

def onediff(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    ctechs = ml.ml_empty()
    f1 = ml.ml_empty()
    f2 = ml.ml_empty()
    rtechs = ml.ml_empty()
    f = ml.ml_dispatch('simplify', f)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    C = _out_0
    R = _out_2
    parity = ml.mod(ml.length(C), 2)
    n = ml.ml_add(ml.length(C), parity)
    m = ml.length(R)
    m = ml.ml_add(m, 2)
    n = ml.ml_add(n, 2)
    Msinm = ml.ml_mtimes(.5j, ml.spdiags(ml.ml_mtimes(ml.ones(m, 1), ml.ml_horzcat(ml.ml_neg(1), 1)), ml.ml_horzcat(ml.ml_neg(1), 1), m, m))
    Mcosm = ml.ml_mtimes(0.5, ml.spdiags(ml.ml_mtimes(ml.ones(m, 1), ml.ml_horzcat(1, 1)), ml.ml_horzcat(ml.ml_neg(1), 1), m, m))
    Mn = ultraS.multmat(n, ml.ml_vertcat(0, 1), 0)
    ctechs = ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(C, 'funs', False), 1), 'onefun')
    rtechs = ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(R, 'funs', False), 1), 'onefun')
    ctechs = ml.ml_setfield(ctechs, 'coeffs', ctechs.alias(ml.ml_getfield(ctechs, 'coeffs'), n))
    rtechs = ml.ml_setfield(rtechs, 'coeffs', rtechs.alias(ml.ml_getfield(rtechs, 'coeffs'), m))
    dCdr = ml.diff(ctechs)
    dRdth = ml.ml_mrdivide(ml.diff(rtechs), ml.pi)
    rinv = ml.ml_mldivide(Mn, ml.ml_getfield(ctechs, 'coeffs'))
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        C1 = rinv
        R1 = ml.ml_mtimes(ml.ml_neg(Msinm), ml.ml_getfield(dRdth, 'coeffs'))
        C2 = ml.ml_getfield(dCdr, 'coeffs')
        R2 = ml.ml_mtimes(Mcosm, ml.ml_getfield(rtechs, 'coeffs'))
    else:
        C1 = rinv
        R1 = ml.ml_mtimes(Mcosm, ml.ml_getfield(dRdth, 'coeffs'))
        C2 = ml.ml_getfield(dCdr, 'coeffs')
        R2 = ml.ml_mtimes(Msinm, ml.ml_getfield(rtechs, 'coeffs'))
    f1 = f
    c1techs = chebtech2(ml.ml_cell((' ', C1)))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'cols'), 'funs', False), 1), 'onefun', c1techs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f1, 'cols'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f1, 'cols'), 'funs', _nested_tmp)
    f1 = ml.ml_setfield(f1, 'cols', _nested_tmp)
    r1techs = ml.real(trigtech(ml.ml_cell(('', R1))))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f1, 'rows'), 'funs', False), 1), 'onefun', r1techs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f1, 'rows'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f1, 'rows'), 'funs', _nested_tmp)
    f1 = ml.ml_setfield(f1, 'rows', _nested_tmp)
    temp = ml.ml_getfield(f1, 'idxPlus')
    f1 = ml.ml_setfield(f1, 'idxPlus', ml.ml_getfield(f1, 'idxMinus'))
    f1 = ml.ml_setfield(f1, 'idxMinus', temp)
    f2 = f
    c2techs = chebtech2(ml.ml_cell(('', C2)))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f2, 'cols'), 'funs', False), 1), 'onefun', c2techs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f2, 'cols'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f2, 'cols'), 'funs', _nested_tmp)
    f2 = ml.ml_setfield(f2, 'cols', _nested_tmp)
    r2techs = ml.real(trigtech(ml.ml_cell(('', R2))))
    _nested_tmp = ml.ml_setfield(ml.ml_cell_get(ml.ml_getfield(ml.ml_getfield(f2, 'rows'), 'funs', False), 1), 'onefun', r2techs)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(ml.ml_getfield(f2, 'rows'), 'funs'), _nested_tmp, 1)
    _nested_tmp = ml.ml_setfield(ml.ml_getfield_or_empty(f2, 'rows'), 'funs', _nested_tmp)
    f2 = ml.ml_setfield(f2, 'rows', _nested_tmp)
    temp = ml.ml_getfield(f2, 'idxPlus')
    f2 = ml.ml_setfield(f2, 'idxPlus', ml.ml_getfield(f2, 'idxMinus'))
    f2 = ml.ml_setfield(f2, 'idxMinus', temp)
    m = ml.ml_add(m, ml.mod(m, 2))
    f = diskfun(ml.ml_add(ml.ml_dispatch('sample', f1, m, ml.ml_add(ml.ml_mrdivide(n, 2), 1)), ml.ml_dispatch('sample', f2, m, ml.ml_add(ml.ml_mrdivide(n, 2), 1))))
    return f
