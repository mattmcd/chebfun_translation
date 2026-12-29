"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sample(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        Y = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
        X = ml.ml_dispatch('sample', f)
        Y = ml.zeros(2, 3, 3)
        Y = ml.ml_set_cow(Y, ml.ml_horzcat(ml.ml_neg(1), 0.5, 0.5), 2, ml.ML_COLON, 2)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(X, ml.ML_COLON), ml.ml_get(Y, ml.ML_COLON))), tol), 1)
        f = ballfun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        X = ml.ml_dispatch('sample', f, 3, 1, 4)
        r = ml.ml_vertcat(0, ml.sqrt(0.5), 1)
        cosT = ml.ml_horzcat(1, 0.5, ml.ml_neg(0.5), ml.ml_neg(1))
        Y = ml.reshape(ml.ml_mtimes(r, cosT), 3, 1, 4)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(X, ml.ML_COLON), ml.ml_get(Y, ml.ML_COLON))), tol), 2)
        f = ballfun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ballfun(ml.ml_dispatch('sample', f, 4, 4, 4)), f)), tol), 3)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
