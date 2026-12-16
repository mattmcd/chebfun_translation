"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_trig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trig(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    pref = ml.ml_setfield(pref, 'splitting', 1)
    seedRNG(7681)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    trigFunctions = ml.ml_cell((ml.acos, (lambda *_a: ml.ml_dispatch('acosd', *_a)), ml.acosh, (lambda *_a: ml.ml_dispatch('acot', *_a)), (lambda *_a: ml.ml_dispatch('acotd', *_a)), (lambda *_a: ml.ml_dispatch('acoth', *_a)), (lambda *_a: ml.ml_dispatch('acsc', *_a)), (lambda *_a: ml.ml_dispatch('acscd', *_a)), (lambda *_a: ml.ml_dispatch('acsch', *_a)), (lambda *_a: ml.ml_dispatch('asec', *_a)), (lambda *_a: ml.ml_dispatch('asecd', *_a)), (lambda *_a: ml.ml_dispatch('asech', *_a)), ml.asin, (lambda *_a: ml.ml_dispatch('asind', *_a)), ml.asinh, ml.atan, (lambda *_a: ml.ml_dispatch('atand', *_a)), ml.atanh, ml.cos, ml.cosd, ml.cosh, ml.cot, (lambda *_a: ml.ml_dispatch('cotd', *_a)), ml.coth, ml.csc, (lambda *_a: ml.ml_dispatch('cscd', *_a)), ml.csch, ml.sec, (lambda *_a: ml.ml_dispatch('secd', *_a)), ml.sech, ml.sin, ml.sind, ml.sinh, ml.tan, ml.tand, ml.tanh, mysinc))
    base_op = (lambda x: ml.ml_add(ml.ml_mtimes(ml.ml_times(ml.ml_times(ml.sign(ml.ml_sub(x, 0.1)), ml.abs(ml.ml_add(x, 0.2))), ml.sin(ml.ml_mtimes(3, x))), ml.ml_mrdivide(ml.pi, 16)), ml.ml_mrdivide(ml.pi, 8)))
    f = chebfun(base_op, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.2), 0.1, 1), pref)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(trigFunctions), 1)):
        trig_op = ml.ml_cell_get(trigFunctions, k)
        g_exact = (lambda base_op=base_op, trig_op=trig_op: (lambda x: ml.ml_get(trig_op, base_op(x))))()
        g = ml.ml_get(trig_op, f, pref)
        err = ml.ml_sub(ml.feval(g, xr), g_exact(xr))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), ml.ml_mtimes(ml.ml_mtimes(50, ml.ml_dispatch('vscale', g)), ml.eps)), k)
    return pass_

def mysinc(x: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    y = ml.ml_empty()
    y = ml.ml_rdivide(ml.sin(x), x)
    return y
