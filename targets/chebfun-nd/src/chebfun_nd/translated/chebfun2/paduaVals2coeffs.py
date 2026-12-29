"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/paduaVals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
paduapts = LazySymbol('chebfun_nd.translated.paduapts', 'paduapts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def paduaVals2coeffs(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, dom) if _a is not _UNSET])
        C = ml.ml_empty()
        V = ml.ml_empty()
        X = ml.ml_empty()
        Y = ml.ml_empty()
        G = ml.ml_empty()
        w = ml.ml_empty()
        useFFTwhenNisMoreThan = 100
        m = ml.length(f)
        n = ml.round(ml.ml_add(ml.ml_neg(1.5), ml.sqrt(ml.ml_add(0.25, ml.ml_mtimes(2, m)))))
        _out_0, _out_1 = ml.ml_call_nargout(2, paduapts, n)
        x = _out_0
        idx = _out_1
        w = ml.ml_add(ml.ml_mtimes(0, ml.ml_get(x, ml.ML_COLON, 1)), ml.ml_rdivide(1, ml.ml_mtimes(n, ml.ml_add(n, 1))))
        idx1 = ml.all(ml.ml_eq(ml.abs(x), 1), 2)
        w = ml.ml_set_cow(w, ml.ml_mtimes(0.5, ml.ml_get(w, idx1)), idx1)
        idx2 = ml.all(ml.ml_ne(ml.abs(x), 1), 2)
        w = ml.ml_set_cow(w, ml.ml_mtimes(2, ml.ml_get(w, idx2)), idx2)
        G = ml.zeros(ml.size(idx))
        G = ml.ml_set_cow(G, ml.ml_times(ml.ml_mtimes(4, w), f), idx)
        if ml.ml_bool(ml.ml_lt(n, useFFTwhenNisMoreThan)):
            Tn1 = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_transpose(ml.ml_colon(0, n)), ml.ml_colon(0, n)), ml.pi), n))
            Tn2 = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_transpose(ml.ml_colon(0, ml.ml_add(n, 1))), ml.ml_colon(0, ml.ml_add(n, 1))), ml.pi), ml.ml_add(n, 1)))
            C = ml.ml_mtimes(ml.ml_mtimes(Tn2, G), Tn1)
        else:
            dct = ml.ml_anon((lambda c: chebtech2.coeffs2vals(c)), '@(c)chebtech2.coeffs2vals(c)')
            C = ml.rot90(ml.ml_get(dct, ml.ml_transpose(ml.ml_get(dct, ml.ml_transpose(G)))), 2)
        C = ml.ml_set_cow(C, ml.ml_mtimes(0.5, ml.ml_get(C, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        C = ml.ml_set_cow(C, ml.ml_mtimes(0.5, ml.ml_get(C, ml.ML_COLON, 1)), ml.ML_COLON, 1)
        C = ml.ml_set_cow(C, ml.ml_mtimes(0.5, ml.ml_get(C, 1, ml.ml_end(C, 1, 2))), 1, ml.ml_end(C, 1, 2))
        C = ml.ml_set_cow(C, ml.ml_empty(), ml.ml_end(C, 0, 2), ml.ML_COLON)
        C = ml.triu(ml.ml_get(C, ml.ML_COLON, ml.ml_colon(ml.ml_end(C, 1, 2), 1, ml.ml_neg(1))))
        C = ml.ml_get(C, ml.ML_COLON, ml.ml_colon(ml.ml_end(C, 1, 2), 1, ml.ml_neg(1)))
        if ml.ml_bool(ml.ml_lt(_nargout, 2)):
            return ml.ml_return_n(_nargout, C, V, X, Y)
        if ml.ml_bool(ml.ml_lt(n, useFFTwhenNisMoreThan)):
            V = ml.ml_mtimes(ml.ml_mtimes(Tn1, C), Tn1)
        else:
            V = ml.ml_get(dct, ml.ml_transpose(ml.ml_get(dct, ml.ml_transpose(C))))
        if ml.ml_bool(ml.ml_lt(_nargout, 3)):
            return ml.ml_return_n(_nargout, C, V, X, Y)
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)
        xnp1 = chebpts(ml.ml_add(n, 1), ml.ml_get(dom, ml.ml_colon(1, 2)))
        ynp1 = chebpts(ml.ml_add(n, 1), ml.ml_get(dom, ml.ml_colon(3, 4)))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, xnp1, ynp1)
        X = _out_0
        Y = _out_1
        return ml.ml_return_n(_nargout, C, V, X, Y)
