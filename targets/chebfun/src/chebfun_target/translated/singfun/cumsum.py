"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_ne(dim, 1)))):
        ml.error('CHEBFUN:SINGFUN:cumsum:noSupport', 'SINGFUN does not support array-valued objects.')
    if ml.ml_bool(ml.ml_dispatch('issmooth', f)):
        g = ml.cumsum(ml.ml_getfield(f, 'smoothPart'))
        return g
    elif ml.ml_bool(ml.ml_not(ml.all(ml.ml_getfield(f, 'exponents')))):
        g = singIntegral(f)
    elif ml.ml_bool(ml.all(ml.ml_getfield(f, 'exponents'))):
        f = ml.ml_dispatch('restrict', f, ml.ml_horzcat(ml.ml_neg(1), 0, 1))
        g = ml.ml_cell_set(g, ml.ml_mrdivide(singIntegral(ml.ml_cell_get(f, 1)), 2), 1)
        g = ml.ml_cell_set(g, ml.ml_mrdivide(singIntegral(ml.ml_cell_get(f, 2)), 2), 2)
        rVal = ml.get(ml.ml_cell_get(g, 1), 'rval')
        g = ml.ml_cell_set(g, ml.ml_add(ml.ml_cell_get(g, 2), rVal), 2)
    else:
        ml.error('CHEBFUN:SINGFUN:cumsum:noSupport', 'CUMSUM() does not support the given case.')
    return g

def singIntegral(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    aa = ml.ml_empty()
    c = ml.ml_empty()
    cc = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(f, 'smoothPart'), 'chebtech'))):
        ml.error('CHEBFUN:SINGFUN:cumsum:noSupport', ml.ml_horzcat('CUMSUM() does not support a singfun with the current type of ', 'smoothPart.'))
    flip = ml.false
    if ml.ml_bool(ml.ml_ne(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2), 0)):
        f = ml.flipud(f)
        flip = ml.true
    exps = ml.ml_getfield(f, 'exponents')
    s = ml.ml_getfield(f, 'smoothPart')
    a = ml.ml_neg(ml.ml_get(exps, 1))
    ra = ml.max(ml.round(a), 1)
    xs = ml.ml_times(ml.ml_getfield(f, 'smoothPart').make((lambda x: ml.ml_add(x, 1))), s)
    N = ml.ml_sub(ml.length(xs), 1)
    oldN = N
    if ml.ml_bool(ml.ml_lt(N, ml.ml_add(ra, 2))):
        N = ml.ml_add(ra, 2)
        xs = ml.ml_dispatch('prolong', xs, ml.ml_add(N, 1))
    aa = ml.ml_getfield(xs, 'coeffs')
    c = ml.zeros(N, 1)
    c = ml.ml_set_cow(c, ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_get(aa, ml.ml_add(N, 1))), ml.ml_sub(1, ml.ml_rdivide(a, N))), N)
    c = ml.ml_set_cow(c, ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_sub(ml.ml_get(aa, N), ml.ml_get(c, N))), ml.ml_sub(1, ml.ml_rdivide(a, ml.ml_sub(N, 1)))), ml.ml_sub(N, 1))
    for k in ml.ml_iter(ml.ml_colon(ml.ml_sub(N, 2), ml.ml_add(ra, 1), ml.ml_neg(1))):
        c = ml.ml_set_cow(c, ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_sub(ml.ml_sub(ml.ml_get(aa, ml.ml_add(k, 1)), ml.ml_get(c, ml.ml_add(k, 1))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(c, ml.ml_add(k, 2)), 0.5), ml.ml_add(1, ml.ml_rdivide(a, k))))), ml.ml_sub(1, ml.ml_rdivide(a, k))), k)
    Cm = ml.ml_mtimes(ml.ml_mpower(2, ml.ml_sub(ra, 1)), ml.ml_sub(ml.ml_sub(ml.ml_get(aa, ml.ml_add(ra, 1)), ml.ml_get(c, ml.ml_add(ra, 1))), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_get(c, ml.ml_add(ra, 2)), ml.ml_add(1, ml.ml_rdivide(a, ra))), 2)))
    xa = ml.ml_getfield(f, 'smoothPart').make((lambda ra=ra: (lambda x: ml.ml_power(ml.ml_add(x, 1), ra)))())
    aa = ml.ml_set_cow(aa, ml.ml_sub(ml.ml_get(aa, ml.ml_colon(1, ml.ml_add(ra, 1))), ml.ml_mtimes(Cm, ml.flipud(ml.ml_getfield(xa, 'coeffs')))), ml.ml_colon(1, ml.ml_add(ra, 1)))
    for k in ml.ml_iter(ml.ml_colon(ml.ml_sub(ra, 1), 1, ml.ml_neg(1))):
        c = ml.ml_set_cow(c, ml.ml_rdivide(ml.ml_mtimes(2, ml.ml_sub(ml.ml_sub(ml.ml_get(aa, ml.ml_add(k, 1)), ml.ml_get(c, ml.ml_add(k, 1))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_get(c, ml.ml_add(k, 2)), 0.5), ml.ml_add(1, ml.ml_rdivide(a, k))))), ml.ml_sub(1, ml.ml_rdivide(a, k))), k)
    kk = ml.ml_ctranspose(ml.ml_colon(1, N))
    c = ml.ml_mtimes(0.5, c)
    dd1 = ml.ml_rdivide(c, kk)
    dd2 = ml.ml_rdivide(ml.ml_neg(ml.ml_get(c, ml.ml_colon(3, ml.ml_end(c, 0, 1)))), ml.ml_get(kk, ml.ml_colon(1, ml.ml_sub(ml.ml_end(kk, 0, 1), 2))))
    cc = ml.ml_vertcat(0, ml.ml_add(dd1, ml.ml_vertcat(dd2, 0, 0)))
    cc = ml.ml_set_cow(cc, ml.ml_sub(ml.sum(ml.ml_get(cc, ml.ml_colon(2, ml.ml_end(cc, 0, 1), 2))), ml.sum(ml.ml_get(cc, ml.ml_colon(3, ml.ml_end(cc, 0, 1), 2)))), 1)
    if ml.ml_bool(ml.ml_gt(N, ml.ml_add(oldN, 2))):
        cc = ml.ml_get(cc, ml.ml_colon(1, ml.ml_add(oldN, 2)))
    ind = ml.find(ml.ml_ne(cc, 0), 1, 'last')
    if ml.ml_bool(ml.isempty(ind)):
        cc = 0
    else:
        cc = ml.ml_get(cc, ml.ml_colon(1, ind))
    u = ml.ml_getfield(f, 'smoothPart').make(ml.ml_cell((ml.ml_empty(), cc)))
    g = singfun()
    tol = ml.ml_mtimes(ml.eps, ml.get(f, 'vscale'))
    if ml.ml_bool(ml.ml_gt(ml.abs(ml.ml_sub(ra, a)), tol)):
        CM = ml.ml_mrdivide(Cm, ml.ml_sub(ra, a))
        if ml.ml_bool((ml.ml_bool(ml.ml_dispatch('iszero', u)) and ml.ml_bool(ml.ml_gt(ml.abs(CM), ml.ml_mtimes(tol, ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart'))))))):
            g = ml.ml_setfield(g, 'smoothPart', ml.ml_getfield(f, 'smoothPart').make((lambda CM=CM: (lambda x: ml.ml_add(CM, ml.ml_mtimes(0, x))))()))
            g = ml.ml_setfield(g, 'exponents', ml.ml_horzcat(ml.ml_sub(ra, a), 0))
        elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_dispatch('iszero', u))) and ml.ml_bool(ml.ml_lt(ml.abs(CM), tol)))):
            g = ml.ml_setfield(g, 'smoothPart', u)
            g = ml.ml_setfield(g, 'exponents', exps)
            g = ml.ml_dispatch('extractBoundaryRoots', g, ml.ml_vertcat(1, 0))
        else:
            g = ml.ml_setfield(g, 'smoothPart', ml.ml_add(u, ml.ml_mtimes(CM, xa)))
            g = ml.ml_setfield(g, 'exponents', exps)
            g = ml.ml_dispatch('extractBoundaryRoots', g, ml.ml_vertcat(1, 0))
    elif ml.ml_bool(ml.ml_lt(ml.abs(Cm), tol)):
        g = ml.ml_setfield(g, 'smoothPart', u)
        g = ml.ml_setfield(g, 'exponents', exps)
        g = ml.ml_dispatch('extractBoundaryRoots', g, ml.ml_vertcat(1, 0))
    else:
        ml.error('CHEBFUN:SINGFUN:cumsum:noLog', ml.ml_horzcat('cumsum does not support the case in which the indefinite ', 'integral has a logarithmic term.'))
    if ml.ml_bool(flip):
        g = ml.ml_neg(ml.flipud(g))
    if ml.ml_bool(ml.ml_ge(ml.ml_get(ml.ml_getfield(g, 'exponents', False), 1), 0)):
        warnState = ml.warning('off', 'CHEBFUN:SINGFUN:plus:exponentDiff')
        g = ml.ml_sub(g, ml.get(g, 'lval'))
        ml.warning(warnState)
    return g
