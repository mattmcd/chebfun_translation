"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinpref/test_spinpref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref = LazySymbol('chebfun_nd.translated.spinpref._class', 'spinpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinpref() -> Any:
    pass_ = ml.ml_empty()
    pref = spinpref('Ylim', ml.ml_horzcat(0, 1), 'dataplot', 'real', 'dealias', 'on')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Ylim'), ml.ml_horzcat(0, 1)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dataplot'), 'real'), 2)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dealias'), 'on'), 3)
    pref = spinpref('iterplot', 10, 'M', 100)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'iterplot'), 10), 4)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'M'), 100), 5)
    pref = spinpref('Nplot', 2, 'plot', 'movie', 'scheme', 'lawson4')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Nplot'), 2), 6)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'plot'), 'movie'), 7)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'scheme'), 'lawson4'), 8)
    return pass_
