"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_quantumstates.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_quantumstates(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_neg(3), 3)
    x = chebfun((lambda x: x), dom)
    V = ml.ml_power(x, 2)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'quantumstates', V, 'noplot')
    efuns = _out_0
    evals = _out_1
    D = ml.diag(evals)
    err = ml.norm(ml.ml_sub(ml.diff(D), 0.2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 1e-12), 1)
    h = 0.24
    V = ml.ml_mtimes(0.1, ml.abs(ml.ml_sub(x, 2)))
    n = 6
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'quantumstates', V, n, h, 'noplot')
    efuns = _out_0
    evals = _out_1
    efuns = ml.ml_horzcat(ml.ml_cell_get(efuns, ml.ml_colon(1, n)))
    op = (lambda V=V, h=h, n=n: (lambda u: ml.ml_add(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(h, 2)), ml.diff(u, 2)), ml.ml_times(ml.repmat(V, 1, n), u))))()
    err = ml.norm(ml.ml_sub(ml.ml_get(op, efuns), ml.ml_mtimes(efuns, evals)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, 5e-8), 2)
    V = chebfun('sin(pi*x/2)^2', 'trig')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'quantumstates', V, 'noplot')
    U = _out_0
    D = _out_1
    e = ml.diag(D)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(e, 3), 0.68934055)), 1e-3), 3)
    pass_ = ml.ml_set(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_cell_get(U, 1)), 4)
    return pass_
