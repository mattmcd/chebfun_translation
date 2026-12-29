"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs(f: Any = _UNSET, N: Any = _UNSET, kind: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N, kind) if _a is not _UNSET])
    out = ml.ml_empty()
    g = ml.ml_empty()
    if ml.ml_bool(ml.any(ml.ml_le(ml.ml_getfield(f, 'exponents'), ml.ml_neg(0.5)))):
        ml.error('CHEBFUN:SINGFUN:chebcoeffs:notIntegrable', 'F does not have a well-defined Chebyshev expansion.')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(N)))):
        ml.error('CHEBFUN:SINGFUN:chebcoeffs:input', 'F does not have a finite Chebyshev series. Please input N.')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(kind)))):
        kind = 1
    if ml.ml_bool(ml.ml_eq(kind, 1)):
        if ml.ml_bool(ml.isa(ml.ml_getfield(f, 'smoothPart'), 'chebtech')):
            n = ml.length(f)
            w = ml.ml_transpose(computeWeights(ml.ml_sub(ml.ml_getfield(f, 'exponents'), ml.ml_horzcat(0.5, 0.5)), ml.ml_sub(ml.ml_add(n, N), 1)))
            b = ml.ml_mtimes(0.5, ml.ml_vertcat(ml.get(f, 'coeffs'), ml.zeros(ml.ml_sub(N, 1), 1)))
            out = ml.ml_sub(ml.ml_add(fastToeplitzMult(b, w), fastHankelMult(b, w)), ml.ml_mtimes(ml.ml_get(w, 1), b))
            out = ml.ml_get(out, ml.ml_colon(1, N))
        else:
            out = ml.zeros(N, 1)
            for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(N, 1))):
                Tk = ml.ml_getfield(f, 'smoothPart').make((lambda k=k: (lambda x: ml.cos(ml.ml_mtimes(k, ml.acos(x)))))())
                g = ml.ml_times(f, Tk)
                g = ml.ml_setfield(g, 'exponents', ml.ml_sub(ml.ml_getfield(g, 'exponents'), ml.ml_horzcat(0.5, 0.5)))
                out = ml.ml_set_cow(out, ml.sum(g), ml.ml_add(k, 1))
        out = ml.ml_set_cow(out, ml.ml_mrdivide(ml.ml_get(out, 1), 2), 1)
        out = ml.ml_mtimes(ml.ml_mrdivide(2, ml.pi), out)
    elif ml.ml_bool(ml.ml_eq(kind, 2)):
        out = chebtech.chebTcoeffs2chebUcoeffs(ml.chebcoeffs(f, ml.ml_add(N, 2), 1))
        out = ml.ml_get(out, ml.ml_colon(1, N), ml.ML_COLON)
    else:
        ml.error('CHEBFUN:SINGFUN:chebcoeffs:badKind', "'kind' input must be 1 or 2.")
    return out

def computeWeights(exps: Any = _UNSET, n: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    a = ml.ml_get(exps, 1)
    if ml.ml_bool(ml.ml_eq(ml.diff(exps), 0)):
        r = ml.ml_add(a, 0.5)
        m0 = ml.ml_mrdivide(ml.ml_mtimes(ml.gamma(ml.ml_add(r, 0.5)), ml.sqrt(ml.pi)), ml.gamma(ml.ml_add(r, 1)))
        k = ml.ml_colon(1, ml.floor(ml.ml_mrdivide(ml.ml_sub(n, 1), 2)))
        m = ml.ml_mtimes(m0, ml.ml_horzcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_sub(ml.ml_sub(k, r), 1), ml.ml_add(k, r)))))
        w = ml.ml_set_cow(w, m, ml.ml_colon(1, n, 2))
        w = ml.ml_set_cow(w, 0, ml.ml_colon(2, n, 2))
    else:
        b = ml.ml_get(exps, 2)
        c1 = ml.ml_add(a, 1)
        c2 = ml.ml_add(b, 1)
        c3 = ml.ml_add(ml.ml_add(a, b), 1)
        c4 = ml.ml_add(c1, c2)
        c5 = ml.ml_sub(a, b)
        c0 = ml.ml_mtimes(ml.ml_mpower(2, c3), ml.beta(c1, c2))
        w = ml.zeros(1, n)
        w = ml.ml_set_cow(w, 1, 1)
        if ml.ml_bool(ml.ml_gt(n, 1)):
            w = ml.ml_set_cow(w, ml.ml_mrdivide(c5, c4), 2)
            for j in ml.ml_iter(ml.ml_colon(3, n)):
                w = ml.ml_set_cow(w, ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(ml.ml_mtimes(2, c5), ml.ml_get(w, ml.ml_sub(j, 1))), ml.ml_mtimes(ml.ml_sub(ml.ml_sub(j, 2), c4), ml.ml_get(w, ml.ml_sub(j, 2)))), ml.ml_sub(ml.ml_add(c3, j), 1)), j)
        w = ml.ml_mtimes(c0, w)
    return w

def fastToeplitzMult(a: Any = _UNSET, b: Any = _UNSET, x: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (a, b, x) if _a is not _UNSET])
    if a is not _UNSET:
        a = ml.ml_copy(a)
    y = ml.ml_empty()
    a = ml.ml_set_cow(a, ml.ml_mtimes(2, ml.ml_get(a, 1)), 1)
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        x = b
        b = a
    n = ml.length(a)
    p = ml.ifft(ml.ml_times(ml.fft(ml.ml_vertcat(a, 0, ml.flipud(ml.ml_get(b, ml.ml_colon(2, ml.ml_end(b, 0, 1)))))), ml.fft(ml.ml_vertcat(x, ml.zeros(n, 1)))))
    y = ml.ml_get(p, ml.ml_colon(1, n))
    return y

def fastHankelMult(a: Any = _UNSET, b: Any = _UNSET, x: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (a, b, x) if _a is not _UNSET])
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        n = ml.length(b)
        x = b
        b = ml.ml_vertcat(ml.ml_get(a, ml.ml_end(a, 0, 1)), ml.zeros(ml.ml_sub(n, 1), 1))
    n = ml.length(x)
    p = ml.ifft(ml.ml_times(ml.fft(ml.ml_vertcat(b, 0, ml.ml_get(a, ml.ml_colon(1, ml.ml_sub(ml.ml_end(a, 0, 1), 1))))), ml.fft(ml.ml_vertcat(ml.ml_get(x, ml.ml_colon(ml.ml_end(x, 0, 1), 1, ml.ml_neg(1))), ml.zeros(n, 1)))))
    y = ml.ml_get(p, ml.ml_colon(1, n))
    return y
