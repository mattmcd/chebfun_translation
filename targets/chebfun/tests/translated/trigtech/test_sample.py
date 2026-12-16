"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sample(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = trigtech.techPref()
    f = trigtech((lambda x: ml.exp(ml.sin(ml.ml_sub(ml.ml_mtimes(ml.pi, x), 0.1)))))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'sample', f)
    v = _out_0
    p = _out_1
    p_ex = trigtech.trigpts(ml.length(f))
    v_ex = ml.feval(f, p_ex)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(p, p_ex)), ml.ml_mtimes(100, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(v, v_ex)), ml.ml_mtimes(100, ml.eps)))), 1)
    m = ml.round(ml.ml_mrdivide(ml.length(f), 2))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'sample', f, m)
    v = _out_0
    p = _out_1
    p_ex = trigtech.trigpts(m)
    v_ex = ml.feval(f, p_ex)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(p, p_ex)), ml.ml_mtimes(100, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(v, v_ex)), ml.ml_mtimes(100, ml.eps)))), 2)
    m = ml.round(ml.ml_mtimes(2, ml.length(f)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'sample', f, m)
    v = _out_0
    p = _out_1
    p_ex = trigtech.trigpts(m)
    v_ex = ml.feval(f, p_ex)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(p, p_ex)), ml.ml_mtimes(100, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(v, v_ex)), ml.ml_mtimes(100, ml.eps)))), 3)
    return pass_
