"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_end.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_end(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))))
    out = ml.ml_get(f, ml.ml_end(f, 0, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.ml_eq(ml.length(out), 1)))) and ml.ml_bool(ml.ml_lt(ml.abs(out), ml.eps))), 1)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), x)))
    out = ml.ml_get(f, ml.ml_end(f, 0, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(out), ml.ml_horzcat(1, 3)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(out, ml.ml_horzcat(0, ml.ml_neg(1), 1)), ml.inf), ml.eps))), 2)
    out = ml.ml_get(f, ml.ml_end(f, 0, 2), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.ml_eq(ml.numel(out), 1)))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_add(out, 1)), ml.eps))), 3)
    g = ml.ml_transpose(f)
    out = ml.ml_get(g, ml.ml_end(g, 0, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(out), ml.ml_horzcat(3, 1)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(out, ml.ml_transpose(ml.ml_horzcat(0, ml.ml_neg(1), 1))), ml.inf), ml.eps))), 4)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), x)))
    out = ml.ml_get(f, 0, ml.ml_end(f, 1, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.ml_eq(ml.length(out), 1)))) and ml.ml_bool(ml.ml_lt(ml.abs(out), ml.eps))), 5)
    g = ml.ml_transpose(f)
    out = ml.ml_get(f, 0, ml.ml_end(f, 1, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.ml_eq(ml.length(out), 1)))) and ml.ml_bool(ml.ml_lt(ml.abs(out), ml.eps))), 6)
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(ml.ml_mtimes(ml.pi, x)), ml.cos(ml.ml_mtimes(ml.pi, x)), x)))
    out = ml.ml_get(f, ml.ml_end(f, 0, 2), ml.ML_COLON)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(out), ml.ml_horzcat(1, 3)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(out, ml.ml_horzcat(0, ml.ml_neg(1), 1)), ml.inf), ml.eps))), 7)
    out = ml.ml_get(f, ml.ML_COLON, ml.ml_end(f, 1, 2))
    x = chebfun((lambda x: x))
    err = normest(ml.ml_sub(out, x))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.eps), 8)
    g = ml.ml_transpose(f)
    out = ml.ml_get(g, ml.ml_end(g, 0, 2), ml.ML_COLON)
    err = normest(ml.ml_sub(out, ml.ml_transpose(x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.eps), 9)
    out = ml.ml_get(g, ml.ML_COLON, ml.ml_end(g, 1, 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(out), ml.ml_horzcat(3, 1)))))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(out, ml.ml_transpose(ml.ml_horzcat(0, ml.ml_neg(1), 1))), ml.inf), ml.eps))), 10)
    dom = ml.ml_horzcat(ml.ml_neg(2), 7)
    pow = ml.ml_neg(0.5)
    op = (lambda dom=dom, pow=pow: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(x, ml.ml_get(dom, 2)), pow), ml.sin(ml.ml_mtimes(100, x)))))()
    f = chebfun(op, dom, 'exps', ml.ml_horzcat(0, pow), 'splitting', 'on')
    out = ml.ml_get(f, ml.ml_end(f, 0, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(out), ml.ones(1, 2))))), 11)
    dom = ml.ml_horzcat(0, ml.Inf)
    op = (lambda x: ml.ml_add(0.75, ml.ml_rdivide(ml.sin(ml.ml_mtimes(10, x)), ml.exp(x))))
    f = chebfun(op, dom, 'splitting', 'on')
    out = ml.ml_get(f, ml.ml_end(f, 0, 1))
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.isnumeric(out)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(out), ml.ones(1, 2)))))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(out, 0.75)), ml.ml_mtimes(1e2, ml.eps)))), 12)
    return pass_

def normest(f: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dom) if _a is not _UNSET])
    out = ml.ml_empty()
    seedRNG(6178)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        x = ml.ml_sub(ml.ml_mtimes(2, ml.rand(100, 1)), 1)
    else:
        x = ml.ml_sub(ml.ml_mtimes(ml.sum(dom), ml.rand(10, 1)), ml.ml_get(dom, 1))
    out = ml.norm(ml.feval(f, x), ml.inf)
    return out
