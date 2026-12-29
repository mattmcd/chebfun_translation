"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinpref3/test_spinpref3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref3 = LazySymbol('chebfun_nd.translated.spinpref3._class', 'spinpref3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinpref3() -> Any:
    pass_ = ml.ml_empty()
    pref = spinpref3('Clim', ml.ml_horzcat(0, 10), 'dataplot', 'abs', 'dealias', 'off')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Clim'), ml.ml_horzcat(0, 10)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dataplot'), 'abs'), 2)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dealias'), 'off'), 3)
    pref = spinpref3('iterplot', 10, 'M', 100)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'iterplot'), 10), 4)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'M'), 100), 5)
    pref = spinpref3('Nplot', 2, 'plot', 'movie', 'scheme', 'lawson4')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Nplot'), 2), 6)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'plot'), 'movie'), 7)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'scheme'), 'lawson4'), 8)
    pref = spinpref3('slices', ml.ml_horzcat(10, 2, 4))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'slices'), ml.ml_horzcat(10, 2, 4)), 9)
    return pass_
