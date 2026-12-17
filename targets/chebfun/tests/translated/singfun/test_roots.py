"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_roots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = 0.56
    b = ml.ml_neg(0.56)
    c = 1.28
    d = ml.ml_neg(1.28)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('root', 'none')))
    f = singfun((lambda a=a: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.exp(x))))(), data, pref)
    r = ml.roots(f)
    r_exact = ml.ml_neg(1)
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 1)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_add(d, 1), 0))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'none')))
    f = singfun((lambda d=d: (lambda x: ml.ml_times(ml.ml_power(ml.ml_add(1, x), d), ml.sin(ml.ml_mtimes(ml.ml_mtimes(50, ml.pi), x)))))(), data, pref)
    r = ml.roots(f)
    r_exact = ml.ml_transpose(ml.ml_colon(ml.ml_add(ml.ml_neg(1), ml.ml_mrdivide(1, 50)), 1, ml.ml_mrdivide(1, 50)))
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 2)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'sing')))
    f = singfun((lambda c=c: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), c), ml.cos(x))))(), data, pref)
    r = ml.roots(f)
    r_exact = 1
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 3)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(0, ml.ml_add(1, b)))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('none', 'root')))
    f = singfun((lambda b=b: (lambda x: ml.ml_times(ml.ml_power(ml.ml_sub(1, x), b), ml.ml_sub(ml.exp(x), ml.exp(1)))))(), data, pref)
    r = ml.roots(f)
    r_exact = 1
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 4)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, c))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'root')))
    f = singfun((lambda b=b, c=c: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_add(1, x), b), ml.sin(x)), ml.ml_power(ml.ml_sub(1, x), c))))(), data, pref)
    r = ml.roots(f)
    r_exact = ml.ml_vertcat(0, 1)
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 5)
    p = ml.ml_sub(1, 1e-14)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(b, b))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('sing', 'sing')))
    f = singfun((lambda b=b, p=p: (lambda x: ml.ml_times(ml.ml_times(ml.ml_power(ml.ml_add(1, x), b), ml.sin(ml.ml_sub(x, p))), ml.ml_power(ml.ml_sub(1, x), b))))(), data, pref)
    r = ml.roots(f)
    r_exact = p
    err = ml.ml_sub(r, r_exact)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(10, ml.get(f, 'vscale')), ml.eps)), 6)
    return pass_
