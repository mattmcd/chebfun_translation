"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_residue.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_residue(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.ml_times(ml.ml_times(ml.ml_sub(x, 1.1), ml.ml_add(ml.ml_power(x, 2), 1)), ml.ml_sub(x, 10j))), pref)
    g = chebfun((lambda x: ml.ml_power(x, 5)), pref)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'residue', g, f)
    r = _out_0
    p = _out_1
    k = _out_2
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'residue', r, p, k)
    G = _out_0
    F = _out_1
    tol = ml.ml_mtimes(100, ml.eps)
    pexact = ml.ml_vertcat(10j, 1.1, ml.ml_neg(1j), 1j)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(ml.norm(ml.ml_sub(ml.sort(ml.real(p)), ml.sort(ml.real(pexact)))), ml.norm(ml.ml_sub(ml.sort(ml.imag(p)), ml.sort(ml.imag(pexact))))), ml.ml_mtimes(10, tol)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_rdivide(ml.ml_dispatch('normest', ml.ml_sub(ml.ml_times(g, F), ml.ml_times(G, f))), ml.ml_dispatch('vscale', ml.ml_times(g, F))), ml.ml_mtimes(ml.ml_mtimes(10, tol), ml.ml_dispatch('vscale', k))), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(k, chebfun((lambda x: ml.ml_add(ml.ml_add(x, 10j), 1.1))))), ml.ml_mtimes(10, tol)), 3)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'residue', ml.ml_horzcat(1, 1), ml.ml_horzcat(1, ml.ml_neg(1)), chebfun())
    B = _out_0
    A = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(B, chebfun((lambda x: ml.ml_mtimes(2, x))))), tol)) and ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(A, chebfun((lambda x: ml.ml_sub(ml.ml_power(x, 2), 1))))), tol))), 4)
    return pass_
