"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_chebpade.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpade(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    warnState = ml.warning('off')
    dom = ml.ml_horzcat(ml.ml_neg(1), 3)
    P = chebfun(ml.ml_vertcat(0.5045, ml.ml_neg(1.3813), 2.1122, 0.0558, ml.ml_neg(0.6817)), dom, 'coeffs')
    Q = chebfun(ml.ml_vertcat(1, 0.1155, ml.ml_neg(0.8573), ml.ml_neg(0.2679), 0.5246), dom, 'coeffs')
    R = ml.ml_rdivide(P, Q)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', R, 4, 4, 'maehly')
    p = _out_0
    q = _out_1
    r = _out_2
    err = ml.ml_add(ml.norm(ml.ml_sub(P, p)), ml.norm(ml.ml_sub(Q, q)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', R)), ml.eps)), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', ml.ml_rdivide(P, Q), 6, 5, 'maehly')
    p = _out_0
    q = _out_1
    r = _out_2
    err = ml.ml_add(ml.norm(ml.ml_sub(P, p)), ml.norm(ml.ml_sub(Q, q)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', R)), ml.eps)), 2)
    a = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(464), 6375), ml.ml_mrdivide(ml.ml_neg(742), 6375), ml.ml_mrdivide(349, 12750), ml.ml_mrdivide(512, 6375), ml.ml_mrdivide(13, 3400), ml.ml_mrdivide(2129, 51000), ml.ml_mrdivide(1333, 8160), ml.ml_mrdivide(9703, 34000))
    b = ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(32), 85), ml.ml_mrdivide(ml.ml_neg(28), 85), 1)
    f = chebfun((lambda a=a, b=b: (lambda x: ml.ml_rdivide(ml.polyval(a, x), ml.polyval(b, x))))())
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', f, 7, 2)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q)), ml.inf), 2e-15), 3)
    cp = ml.chebcoeffs(p, ml.length(p))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(cp, 1), ml.ml_mrdivide(17, 46))), 1e-13), 4)
    f = chebfun(ml.exp)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', f, 2, 3)
    p = _out_0
    q = _out_1
    r = _out_2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', ml.ml_mtimes(1j, f), 2, 3)
    p2 = _out_0
    q2 = _out_1
    r2 = _out_2
    ratio1 = ml.ml_mrdivide(ml.ml_get(p2, 0.3), ml.ml_get(p, 0.3))
    ratio2 = ml.ml_mrdivide(ml.ml_get(r2, ml.ml_neg(0.4)), ml.ml_get(r, ml.ml_neg(0.4)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_horzcat(ratio1, ratio2), ml.ml_horzcat(1j, 1j)), ml.inf), 1e-13), 5)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'chebpade', f, 2, 2, 10)
    p = _out_0
    q = _out_1
    r = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_rdivide(p, q))), 2e-4), 6)
    ml.warning(warnState)
    return pass_
