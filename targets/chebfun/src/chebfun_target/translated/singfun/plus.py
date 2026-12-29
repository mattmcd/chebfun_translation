"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    s = ml.ml_empty()
    data = ml.ml_empty()
    newExps = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        s = singfun()
        return s
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'singfun'))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'smoothfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(f, 'double'))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(g, 'singfun'))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'smoothfun'))))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'double'))))))):
        ml.error('CHEBFUN:SINGFUN:plus:badInput', 'Input can only be a SINGFUN, a SMOOTHFUN or a double')
    if ml.ml_bool(ml.isa(f, 'double')):
        if ml.ml_bool(ml.ml_eq(f, 0)):
            s = g
            return s
        f = ml.ml_getfield(g, 'smoothPart').make(f)
        f = singfun.smoothFun2SingFun(f)
    elif ml.ml_bool(ml.isa(g, 'double')):
        if ml.ml_bool(ml.ml_eq(g, 0)):
            s = f
            return s
        g = ml.ml_getfield(f, 'smoothPart').make(g)
        g = singfun.smoothFun2SingFun(g)
    if ml.ml_bool(ml.isa(f, 'smoothfun')):
        f = singfun.smoothFun2SingFun(f)
    elif ml.ml_bool(ml.isa(g, 'smoothfun')):
        g = singfun.smoothFun2SingFun(g)
    fExps = ml.ml_getfield(f, 'exponents')
    gExps = ml.ml_getfield(g, 'exponents')
    tolExps = ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'blowupPrefs'), 'exponentTol')
    tolSmth = ml.ml_mtimes(1e3, ml.eps)
    if ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(fExps, gExps)), tolExps))):
        s = f
        s = ml.ml_setfield(s, 'smoothPart', ml.ml_add(ml.ml_getfield(f, 'smoothPart'), ml.ml_getfield(g, 'smoothPart')))
        if ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_getfield(s, 'smoothPart')), tolSmth)):
            s = singfun.zeroSingFun()
    elif ml.ml_bool(ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.round(ml.ml_sub(fExps, gExps)), ml.ml_sub(fExps, gExps))), tolExps))):
        factorF = (lambda x: ml.ml_add(1, ml.ml_mtimes(0, x)))
        factorG = (lambda x: ml.ml_add(1, ml.ml_mtimes(0, x)))
        newExps = ml.zeros(1, 2)
        for side in ml.ml_iter(ml.ml_colon(1, 2)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.ml_horzcat(ml.ml_get(fExps, side), ml.ml_get(gExps, side)))
            e = _out_0
            k = _out_1
            newExps = ml.ml_set_cow(newExps, ml.ml_get(e, 1), side)
            if ml.ml_bool(ml.ml_eq(side, 1)):
                newFactor = (lambda e=e: (lambda x: ml.ml_power(ml.ml_add(1, x), ml.diff(e))))()
            else:
                newFactor = (lambda e=e: (lambda x: ml.ml_power(ml.ml_sub(1, x), ml.diff(e))))()
            if ml.ml_bool(ml.ml_eq(ml.ml_get(k, 1), 1)):
                factorG = (lambda factorG=factorG, newFactor=newFactor: (lambda x: ml.ml_times(ml.ml_get(factorG, x), ml.ml_get(newFactor, x))))()
            else:
                factorF = (lambda factorF=factorF, newFactor=newFactor: (lambda x: ml.ml_times(ml.ml_get(factorF, x), ml.ml_get(newFactor, x))))()
        s = f
        s = ml.ml_setfield(s, 'smoothPart', ml.ml_add(ml.ml_times(ml.ml_getfield(f, 'smoothPart'), ml.ml_getfield(f, 'smoothPart').make(factorF)), ml.ml_times(ml.ml_getfield(g, 'smoothPart'), ml.ml_getfield(g, 'smoothPart').make(factorG))))
        s = ml.ml_setfield(s, 'exponents', newExps)
        if ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_getfield(s, 'smoothPart')), tolSmth)):
            s = singfun.zeroSingFun()
    else:
        if ml.ml_bool(ml.ml_dispatch('iszero', f)):
            s = g
            return s
        elif ml.ml_bool(ml.ml_dispatch('iszero', g)):
            s = f
            return s
        ml.warning('CHEBFUN:SINGFUN:plus:exponentDiff', ml.ml_horzcat('Non-integer difference in the exponents of the two SINGFUN ', 'objects: The result may not be accurate.'))
        op = (lambda f=f, g=g: (lambda x: ml.ml_add(ml.feval(f, x), ml.feval(g, x))))()
        vScale = ml.ml_add(ml.get(f, 'vscale'), ml.get(g, 'vscale'))
        exps = ml.ml_vertcat(ml.get(f, 'exponents'), ml.get(g, 'exponents'))
        exps = ml.min(exps)
        data = ml.ml_setfield(data, 'exponents', exps)
        data = ml.ml_setfield(data, 'vscale', vScale)
        s = singfun(op, data, ml.ml_empty())
    if ml.ml_bool(ml.ml_dispatch('issmooth', s)):
        s = ml.ml_getfield(s, 'smoothPart')
    return s
