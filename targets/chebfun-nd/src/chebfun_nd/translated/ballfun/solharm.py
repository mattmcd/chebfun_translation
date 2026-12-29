"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/solharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solharm(l: Any = _UNSET, m: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (l, m) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    f = ml.ml_empty()
    F = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        F = complex_solharm(l, ml.abs(m))
        pos = ml.abs(ml.max(0, ml.sign(ml.ml_add(m, 1))))
        F = ml.ml_set_cow(F, ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), ml.ml_sub(1, pos)), ml.ml_get(F, ml.ML_COLON, ml.ml_add(ml.ml_mtimes(2, ml.abs(m)), 1), ml.ML_COLON)), ml.ML_COLON, 1, ml.ML_COLON)
        F = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1j), ml.ml_sub(1, pos)), F), ml.ml_add(1, ml.ml_ne(m, 0)))
        f = ballfun(F, 'coeffs')
    elif ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 2)) and ml.ml_bool(ml.strcmp(ml.ml_cell_get(varargin, 1), 'complex')))):
        F = ml.ml_mrdivide(complex_solharm(l, m), ml.sqrt(ml.ml_add(1, ml.ml_gt(ml.abs(m), 0))))
        f = ballfun(F, 'coeffs')
    else:
        ml.error('CHEBFUN:BALLFUN:solharm:input', 'Unrecognized inputs.')
    return f

def complex_solharm(l: Any = _UNSET, m: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(l, ml.abs(m))):
        ml.error('CHEBFUN:BALLFUN:solHarm', 'Degree must be >= order for solid harmonic ')
    S = ml.ml_horzcat(ml.ml_add(l, 1), ml.ml_add(ml.ml_mtimes(2, ml.abs(m)), 1), ml.ml_add(ml.ml_mtimes(2, l), 1))
    Plm = normalized_legendre(l, ml.abs(m))
    if ml.ml_bool(ml.ml_lt(m, 0)):
        Plm = ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), m), Plm)
    Plm = ml.ml_mtimes(Plm, ml.sqrt(ml.ml_add(ml.ml_mtimes(2, l), 3)))
    r = chebpts(ml.ml_add(l, 1), ml.ml_horzcat(ml.ml_neg(1), 1))
    monomial = ml.ml_power(r, l)
    monomial = chebtech2.vals2coeffs(monomial)
    F = ml.zeros(S)
    F = ml.ml_set_cow(F, ml.reshape(ml.ml_mtimes(monomial, ml.ml_transpose(Plm)), ml.ml_add(l, 1), 1, ml.ml_add(ml.ml_mtimes(2, l), 1)), ml.ML_COLON, ml.ml_add(ml.ml_add(ml.abs(m), m), 1), ml.ML_COLON)
    return F

def normalized_legendre(l_max: Any = _UNSET, m_max: Any = _UNSET) -> Any:
    Pold = ml.ml_empty()
    p = ml.ml_add(ml.ml_mtimes(2, l_max), 1)
    th = ml.ml_mtimes(ml.pi, trigpts(p))
    CosTh = ml.cos(th)
    Pold = ml.ones(p, 1)
    for m in ml.ml_iter(ml.ml_colon(1, m_max)):
        Pold = ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(2, m), 1), ml.ml_sub(ml.ml_mtimes(2, m), ml.ml_eq(m, 1)))), Pold)
    Poldold = ml.zeros(p, 1)
    for l in ml.ml_iter(ml.ml_colon(ml.ml_add(m_max, 1), l_max)):
        anm = ml.sqrt(ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(4, ml.ml_mpower(l, 2)), 1), ml.ml_mtimes(ml.ml_sub(l, m_max), ml.ml_add(l, m_max))))
        bnm = ml.sqrt(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, l), 1), ml.ml_sub(ml.ml_add(l, m_max), 1)), ml.ml_sub(ml.ml_sub(l, m_max), 1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(l, m_max), ml.ml_add(l, m_max)), ml.ml_sub(ml.ml_mtimes(2, l), 3))))
        Pl = ml.ml_sub(ml.ml_times(ml.ml_mtimes(anm, CosTh), Pold), ml.ml_mtimes(bnm, Poldold))
        Poldold = Pold
        Pold = Pl
    Pold = ml.ml_mrdivide(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), m_max), ml.ml_power(ml.sin(th), m_max)), Pold), ml.sqrt(ml.ml_mtimes(4, ml.pi)))
    Pold = trigtech.vals2coeffs(Pold)
    return Pold
