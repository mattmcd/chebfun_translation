"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/jacpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
jac2cheb = LazySymbol('chebfun_target.translated.jac2cheb', 'jac2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jacpoly(n: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, a, b, dom) if _a is not _UNSET])
    p = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        ml.error('CHEBFUN:jacpoly:inputs', 'JACPOLY() requires at least 3 inputs.')
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    if ml.ml_bool(ml.any(ml.isinf(dom))):
        ml.error('CHEBFUN:jacpoly:infdomain', 'Jacobi polynomials are not defined over an unbounded domain.')
    defaultPref = chebfunpref()
    pref = defaultPref
    tech = ml.feval(ml.ml_getfield(pref, 'tech'))
    if ml.ml_bool(ml.ml_not(ml.isa(tech, 'chebtech'))):
        pref = ml.ml_setfield(pref, 'tech', chebtech2)
    N = ml.ml_add(ml.max(n), 1)
    c = ml.eye(N)
    c = jac2cheb(ml.ml_get(c, ml.ML_COLON, ml.ml_add(n, 1)), a, b)
    p = chebfun(c, ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1))), 'coeffs')
    p = ml.ml_dispatch('restrict', p, dom)
    if ml.ml_bool(ml.ml_gt(ml.size(n, 1), 1)):
        p = ml.ml_transpose(p)
    return p
