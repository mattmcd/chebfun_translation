"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(786)
    x = ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(2, ml.rand(100, 1)))
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'none')))
    f = singfun((lambda x: x), data, pref)
    pass_ = ml.ml_set(pass_, ml.isempty(ml.feval(f, ml.ml_empty())), 1)
    fh = (lambda x: ml.sin(ml.cos(ml.ml_mtimes(10, ml.ml_power(x, 2)))))
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'none')))
    f = singfun(fh, data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(fh, x)), ml.inf), ml.ml_mtimes(1e1, ml.eps)), 2)
    a = ml.ml_add(1, ml.rand())
    b = ml.ml_add(1, ml.rand())
    fh = (lambda a=a, b=b: (lambda x: ml.ml_rdivide(ml.sin(ml.cos(ml.ml_mtimes(10, ml.ml_power(x, 2)))), ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.ml_power(ml.ml_sub(1, x), b)))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(a), ml.ml_neg(b)))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'sing')))
    f = singfun(fh, data, pref)
    err = ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(fh, x)), ml.inf)
    tol = ml.ml_mtimes(2e3, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    a = ml.rand()
    b = ml.rand()
    fh = (lambda a=a, b=b: (lambda x: ml.ml_times(ml.ml_times(ml.sin(ml.cos(ml.ml_mtimes(10, ml.ml_power(x, 2)))), ml.ml_power(ml.ml_add(1, x), a)), ml.ml_power(ml.ml_sub(1, x), b))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, b))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('root', 'root')))
    f = singfun(fh, data, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.feval(fh, x)), ml.inf), ml.ml_mtimes(1e1, ml.eps)), 4)
    return pass_
