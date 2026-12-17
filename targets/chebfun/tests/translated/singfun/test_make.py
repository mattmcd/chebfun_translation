"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/singfun/test_make.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_make(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    data = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    a = ml.rand()
    b = ml.rand()
    fh = (lambda a=a, b=b: (lambda x: ml.ml_rdivide(ml.sin(x), ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.ml_power(ml.ml_sub(1, x), b)))))()
    f = singfun(fh)
    g = f.make(fh)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 1)
    a = ml.rand()
    b = ml.rand()
    fh = (lambda a=a, b=b: (lambda x: ml.ml_times(ml.ml_times(ml.sin(x), ml.ml_power(ml.ml_add(1, x), a)), ml.ml_power(ml.ml_sub(1, x), b))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, b))
    f = singfun(fh, data)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(a, b))
    g = f.make(fh, data)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 2)
    a = ml.ceil(ml.ml_mtimes(10, ml.rand()))
    b = ml.ceil(ml.ml_mtimes(10, ml.rand()))
    fh = (lambda a=a, b=b: (lambda x: ml.ml_rdivide(ml.exp(x), ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.ml_power(ml.ml_sub(1, x), b)))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'pole')))
    f = singfun(fh, data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'pole')))
    g = f.make(fh, data, pref)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 3)
    a = ml.rand()
    b = ml.rand()
    fh = (lambda a=a, b=b: (lambda x: ml.ml_rdivide(ml.exp(ml.sin(x)), ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.ml_power(ml.ml_sub(1, x), b)))))()
    data = ml.struct()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(a), ml.ml_neg(b)))
    f = singfun(fh, data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(a), ml.ml_neg(b)))
    g = f.make(fh, data, pref)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 4)
    a = ml.rand()
    b = ml.rand()
    fh = (lambda a=a, b=b: (lambda x: ml.ml_times(ml.ml_times(ml.sin(ml.exp(ml.cos(x))), ml.ml_power(ml.ml_add(1, x), a)), ml.ml_power(ml.ml_sub(1, x), b))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('root', 'root')))
    f = singfun(fh, data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_empty())
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('root', 'root')))
    g = f.make(fh, data, pref)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 5)
    a = ml.ceil(ml.ml_mtimes(5, ml.rand()))
    b = ml.ceil(ml.ml_mtimes(5, ml.rand()))
    fh = (lambda a=a, b=b: (lambda x: ml.ml_rdivide(ml.exp(ml.sin(ml.ml_power(x, 2))), ml.ml_times(ml.ml_power(ml.ml_add(1, x), a), ml.ml_power(ml.ml_sub(1, x), b)))))()
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(a), ml.ml_neg(b)))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'pole')))
    f = singfun(fh, data, pref)
    data = ml.ml_setfield(data, 'exponents', ml.ml_horzcat(ml.ml_neg(a), ml.ml_neg(b)))
    data = ml.ml_setfield(data, 'singType', ml.ml_cell(('pole', 'pole')))
    g = f.make(fh, data, pref)
    pass_ = ml.ml_set(pass_, ml.isequal(f, g), 6)
    return pass_
