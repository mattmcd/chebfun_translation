"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinprefsphere/test_spinprefsphere.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinprefsphere = LazySymbol('chebfun_nd.translated.spinprefsphere._class', 'spinprefsphere')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinprefsphere() -> Any:
    pass_ = ml.ml_empty()
    pref = spinprefsphere('Clim', ml.ml_horzcat(0, 10), 'dataplot', 'abs', 'dealias', 'off')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Clim'), ml.ml_horzcat(0, 10)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dataplot'), 'abs'), 2)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dealias'), 'off'), 3)
    pref = spinprefsphere('iterplot', 10)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'iterplot'), 10), 4)
    pref = spinprefsphere('Nplot', 2, 'plot', 'movie')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Nplot'), 2), 5)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'plot'), 'movie'), 6)
    pref = spinprefsphere('view', ml.ml_horzcat(10, 20))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'view'), ml.ml_horzcat(10, 20)), 7)
    return pass_
