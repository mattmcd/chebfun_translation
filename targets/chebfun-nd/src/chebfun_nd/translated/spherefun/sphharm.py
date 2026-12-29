"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/sphharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sphharm(l: Any = _UNSET, m: Any = _UNSET) -> Any:
    Y = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(l, ml.abs(m))):
        ml.error('CHEBFUN:SPHEREFUN:sphHarm', 'Degree must be >= order for spherical harmonic ')
    coord = 0
    if ml.ml_bool(ml.ml_eq(coord, 1)):
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.ml_mrdivide(ml.pi, 2))
    else:
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi)
    ll = trigpts(ml.ml_add(ml.ml_mtimes(2, ml.abs(m)), 2), ml.ml_get(dom, ml.ml_colon(1, 2)))
    tt = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), ml.ml_add(ml.ml_mtimes(2, l), 2))
    Y = spherefun(mySphHarm(l, m, ll, tt), dom)
    return Y

def mySphHarm(l_max: Any = _UNSET, m_max: Any = _UNSET, lam: Any = _UNSET, th: Any = _UNSET) -> Any:
    Y = ml.ml_empty()
    abs_m_max = ml.abs(m_max)
    lam = ml.ml_transpose(lam)
    th = ml.ml_transpose(th)
    p = ml.length(th)
    CosTh = ml.cos(th)
    Pold = ml.ones(p, 1)
    for m in ml.ml_iter(ml.ml_colon(1, abs_m_max)):
        Pold = ml.ml_mtimes(ml.sqrt(ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(2, m), 1), ml.ml_sub(ml.ml_mtimes(2, m), ml.ml_eq(m, 1)))), Pold)
    Poldold = ml.zeros(p, 1)
    for l in ml.ml_iter(ml.ml_colon(ml.ml_add(abs_m_max, 1), l_max)):
        anm = ml.sqrt(ml.ml_mrdivide(ml.ml_sub(ml.ml_mtimes(4, ml.ml_mpower(l, 2)), 1), ml.ml_mtimes(ml.ml_sub(l, abs_m_max), ml.ml_add(l, abs_m_max))))
        bnm = ml.sqrt(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(ml.ml_mtimes(2, l), 1), ml.ml_sub(ml.ml_add(l, abs_m_max), 1)), ml.ml_sub(ml.ml_sub(l, abs_m_max), 1)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_sub(l, abs_m_max), ml.ml_add(l, abs_m_max)), ml.ml_sub(ml.ml_mtimes(2, l), 3))))
        Pl = ml.ml_sub(ml.ml_times(ml.ml_mtimes(anm, CosTh), Pold), ml.ml_mtimes(bnm, Poldold))
        Poldold = Pold
        Pold = Pl
    Pold = ml.ml_mrdivide(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), abs_m_max), ml.ml_power(ml.sin(th), abs_m_max)), Pold), ml.sqrt(ml.ml_mtimes(4, ml.pi)))
    pos = ml.abs(ml.max(0, ml.sign(ml.ml_add(m_max, 1))))
    Y = ml.ml_mtimes(Pold, ml.ml_add(ml.ml_mtimes(pos, ml.cos(ml.ml_mtimes(m_max, lam))), ml.ml_mtimes(ml.ml_sub(1, pos), ml.sin(ml.ml_mtimes(ml.abs(m_max), lam)))))
    return Y
