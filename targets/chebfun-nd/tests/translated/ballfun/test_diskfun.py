"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/ballfun/test_diskfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diskfun(pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
        pass_ = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            pref = chebfunpref()
        tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'techPrefs'), 'chebfuneps'))
        f = ballfun((lambda x, y, z: ml.cos(ml.ml_times(x, y))))
        g = diskfun(f)
        h = diskfun((lambda x, y: ml.cos(ml.ml_times(x, y))))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 1)
        f = ballfun((lambda x, y, z: ml.cos(ml.ml_times(x, y))))
        g = diskfun(f, 'z')
        h = diskfun((lambda x, y: ml.cos(ml.ml_times(x, y))))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 2)
        f = ballfun((lambda x, y, z: ml.ml_times(x, z)))
        g = diskfun(f, 'y')
        h = diskfun((lambda x, y: ml.ml_times(x, y)))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 3)
        f = ballfun((lambda x, y, z: ml.ml_times(x, y)))
        g = diskfun(f, 'z')
        h = diskfun((lambda x, y: ml.ml_times(x, y)))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 4)
        f = ballfun((lambda x, y, z: ml.cos(ml.ml_add(z, ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x)))))))
        g = diskfun((lambda x, y, z: ml.cos(ml.ml_add(0.9, ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.pi, x), ml.sqrt(ml.ml_sub(1, ml.ml_mpower(0.9, 2))))))))))
        h = ml.ml_get(f, ml.ML_COLON, ml.ML_COLON, 0.9)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 5)
        f = ballfun((lambda x, y, z: ml.cos(ml.ml_add(z, ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.pi, x)))))))
        g = diskfun((lambda x, y, z: ml.cos(ml.ml_add(ml.ml_neg(0.9), ml.ml_mtimes(ml.pi, ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.pi, x), ml.sqrt(ml.ml_sub(1, ml.ml_mpower(0.9, 2))))))))))
        h = ml.ml_get(f, ml.ML_COLON, ml.ML_COLON, ml.ml_neg(0.9))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, h)), tol), 6)
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            pass_ = ml.all(ml.ml_get(pass_, ml.ML_COLON))
        return pass_
