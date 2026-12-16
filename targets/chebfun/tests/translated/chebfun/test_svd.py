"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_svd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_svd() -> Any:
    _nargin = 0
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    f = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 0, 0.5, 1))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, f)
    U = _out_0
    S = _out_1
    V = _out_2
    g = ml.ml_mtimes(ml.ml_mtimes(U, S), ml.ml_ctranspose(V))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(U, 'isTransposed'))) and ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(f, g)), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps), ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(U), U), ml.eye(3)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', U)), ml.eps)), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(V), V), ml.eye(3)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 3)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.svd(f), ml.diag(S)), 4)
    ft = ml.ml_transpose(f)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, ft)
    U = _out_0
    S = _out_1
    V = _out_2
    g = ml.ml_mtimes(ml.ml_mtimes(U, S), ml.ml_ctranspose(V))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_not(ml.ml_getfield(V, 'isTransposed'))) and ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.ml_sub(ft, g)), ml.ml_mtimes(1e2, ml.max(ml.ml_mtimes(ml.ml_dispatch('vscale', ft), ml.eps), ml.ml_mtimes(ml.ml_dispatch('vscale', g), ml.eps)))))), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(U), U), ml.eye(3)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(V), V), ml.eye(3)), 'fro'), ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', V)), ml.eps)), 7)
    try:
        g = ml.svd(f, 1)
        pass_ = ml.ml_set(pass_, ml.false, 8)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:CHEBFUN:svd:twoArgs'), 7)
    return pass_
