"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
jacpts = LazySymbol('chebfun_target.translated.jacpts', 'jacpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    M = ml.ml_empty()
    if ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'exponents'), 0))):
        out = ml.sum(ml.ml_getfield(f, 'smoothPart'))
        return out
    elif ml.ml_bool(ml.all(ml.ml_le(ml.ml_getfield(f, 'exponents'), ml.ml_neg(1)))):
        if ml.ml_bool(ml.isreal(f)):
            sl = ml.sign(ml.get(ml.ml_getfield(f, 'smoothPart'), 'lval'))
            sr = ml.sign(ml.get(ml.ml_getfield(f, 'smoothPart'), 'rval'))
            if ml.ml_bool(ml.ml_eq(sl, sr)):
                out = ml.ml_times(sl, ml.inf)
            else:
                out = ml.NaN
        else:
            rsl = ml.sign(ml.real(ml.get(ml.ml_getfield(f, 'smoothPart'), 'lval')))
            rsr = ml.sign(ml.real(ml.get(ml.ml_getfield(f, 'smoothPart'), 'rval')))
            isl = ml.sign(ml.imag(ml.get(ml.ml_getfield(f, 'smoothPart'), 'lval')))
            isr = ml.sign(ml.imag(ml.get(ml.ml_getfield(f, 'smoothPart'), 'rval')))
            if ml.ml_bool((ml.ml_bool(ml.ml_eq(rsl, rsr)) and ml.ml_bool(ml.ml_eq(isl, isr)))):
                out = ml.ml_add(ml.Inf, ml.ml_mtimes(1j, ml.Inf))
            else:
                out = ml.NaN
        return out
    elif ml.ml_bool(ml.any(ml.ml_le(ml.ml_getfield(f, 'exponents'), ml.ml_neg(1)))):
        if ml.ml_bool(ml.isreal(f)):
            sl = ml.sign(ml.get(ml.ml_getfield(f, 'smoothPart'), 'lval'))
            sr = ml.sign(ml.get(ml.ml_getfield(f, 'smoothPart'), 'rval'))
            s = ml.ml_horzcat(sl, sr)
            ind = ml.ml_le(ml.ml_getfield(f, 'exponents'), ml.ml_neg(1))
            out = ml.ml_mtimes(ml.Inf, ml.ml_get(s, ind))
        else:
            rsl = ml.sign(ml.real(ml.get(ml.ml_getfield(f, 'smoothPart'), 'lval')))
            rsr = ml.sign(ml.real(ml.get(ml.ml_getfield(f, 'smoothPart'), 'rval')))
            isl = ml.sign(ml.imag(ml.get(ml.ml_getfield(f, 'smoothPart'), 'lval')))
            isr = ml.sign(ml.imag(ml.get(ml.ml_getfield(f, 'smoothPart'), 'rval')))
            rs = ml.ml_horzcat(rsl, rsr)
            is_ = ml.ml_horzcat(isl, isr)
            ind = ml.ml_le(ml.ml_getfield(f, 'exponents'), ml.ml_neg(1))
            realPart = 0
            if ml.ml_bool(ml.any(rs)):
                realPart = ml.ml_mtimes(ml.Inf, ml.ml_get(rs, ind))
            imagPart = 0
            if ml.ml_bool(ml.any(is_)):
                imagPart = ml.ml_mtimes(ml.Inf, ml.ml_get(is_, ind))
            out = ml.ml_add(realPart, imagPart)
        return out
    if ml.ml_bool(ml.isa(ml.ml_getfield(f, 'smoothPart'), 'chebtech')):
        n = ml.length(f)
        a = ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)
        if ml.ml_bool(ml.ml_eq(ml.diff(ml.ml_getfield(f, 'exponents')), 0)):
            r = ml.ml_add(a, 0.5)
            m0 = ml.ml_mrdivide(ml.ml_mtimes(ml.gamma(ml.ml_add(r, 0.5)), ml.sqrt(ml.pi)), ml.gamma(ml.ml_add(r, 1)))
            k = ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_sub(n, 1), 2)))
            m = ml.ml_mtimes(m0, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_sub(ml.ml_sub(k, r), 1), ml.ml_add(k, r)))))
            M = ml.ml_set_cow(M, m, ml.ml_colon(1, n, 2))
            M = ml.ml_set_cow(M, 0, ml.ml_colon(2, n, 2))
        else:
            b = ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)
            c1 = ml.ml_add(a, 1)
            c2 = ml.ml_add(b, 1)
            c3 = ml.ml_add(ml.ml_add(a, b), 1)
            c4 = ml.ml_add(c1, c2)
            c5 = ml.ml_sub(a, b)
            c0 = ml.ml_mtimes(ml.ml_mpower(2, c3), ml.beta(c1, c2))
            M = ml.zeros(1, n)
            M = ml.ml_set_cow(M, 1, 1)
            if ml.ml_bool(ml.ml_gt(n, 1)):
                M = ml.ml_set_cow(M, ml.ml_mrdivide(c5, c4), 2)
                for j in ml.ml_iter(ml.ml_colon(3, n)):
                    M = ml.ml_set_cow(M, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(2, c5), ml.ml_get(M, ml.ml_sub(j, 1))), ml.ml_mtimes(ml.ml_sub(ml.ml_sub(j, 2), c4), ml.ml_get(M, ml.ml_sub(j, 2)))), ml.ml_sub(ml.ml_add(c3, j), 1)), j)
            M = ml.ml_mtimes(c0, M)
        coeffs = ml.get(f, 'coeffs')
        out = ml.ml_mtimes(M, coeffs)
    else:
        n = 1000
        _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, ml.ml_add(ml.ceil(ml.ml_mrdivide(n, 2)), 1), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1))
        x = _out_0
        w = _out_1
        out = ml.ml_mtimes(w, ml.feval(ml.ml_getfield(f, 'smoothPart'), x))
    return out
