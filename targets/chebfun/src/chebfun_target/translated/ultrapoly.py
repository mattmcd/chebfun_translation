"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/ultrapoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
jac2cheb = LazySymbol('chebfun_target.translated.jac2cheb', 'jac2cheb')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ultrapoly(n: Any = _UNSET, lam: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, lam, dom) if _a is not _UNSET])
    p = ml.ml_empty()
    pref = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        ml.error('CHEBFUN:ultrapoly:inputs', 'ULTRAPOLY() requires at least 2 inputs.')
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    if ml.ml_bool(ml.any(ml.isinf(dom))):
        ml.error('CHEBFUN:ultrapoly:infdomain', 'Ultraspherical polynomials are not defined over an unbounded domain.')
    if ml.ml_bool(ml.ml_le(lam, 0)):
        ml.error('CHEBFUN:ultrapoly:infdomain', 'Ultraspherical polynomials are not defined for LAMBDA <= 0.')
    if ml.ml_bool(ml.ml_eq(lam, 0.5)):
        p = legpoly(n, dom)
        return p
    elif ml.ml_bool(ml.ml_eq(lam, 1)):
        p = chebpoly(n, dom, 2)
        return p
    defaultPref = chebfunpref()
    pref = defaultPref
    tech = ml.feval(ml.ml_getfield(pref, 'tech'))
    if ml.ml_bool(ml.ml_not(ml.isa(tech, 'chebtech'))):
        pref = ml.ml_setfield(pref, 'tech', chebtech2)
    nn = ml.ml_colon(0, ml.max(n))
    scl = ml.ml_mtimes(ml.ml_mrdivide(ml.gamma(ml.ml_add(lam, 0.5)), ml.gamma(ml.ml_mtimes(2, lam))), ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_mtimes(2, lam), nn)), ml.gammaln(ml.ml_add(ml.ml_add(lam, nn), 0.5)))))
    c = ml.diag(scl)
    c = jac2cheb(ml.ml_get(c, ml.ML_COLON, ml.ml_add(n, 1)), ml.ml_sub(lam, 0.5), ml.ml_sub(lam, 0.5))
    p = chebfun(c, ml.ml_get(dom, ml.ml_horzcat(1, ml.ml_end(dom, 0, 1))), pref, 'coeffs')
    p = ml.ml_dispatch('restrict', p, dom)
    if ml.ml_bool(ml.ml_gt(ml.size(n, 1), 1)):
        p = ml.ml_transpose(p)
    return p
