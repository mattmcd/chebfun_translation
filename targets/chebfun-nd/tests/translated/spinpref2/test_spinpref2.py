"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spinpref2/test_spinpref2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref2 = LazySymbol('chebfun_nd.translated.spinpref2._class', 'spinpref2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spinpref2() -> Any:
    pass_ = ml.ml_empty()
    pref = spinpref2('Clim', ml.ml_horzcat(0, 10), 'dataplot', 'abs', 'dealias', 'off')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Clim'), ml.ml_horzcat(0, 10)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dataplot'), 'abs'), 2)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'dealias'), 'off'), 3)
    pref = spinpref2('iterplot', 10, 'M', 100)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'iterplot'), 10), 4)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'M'), 100), 5)
    pref = spinpref2('Nplot', 2, 'plot', 'movie', 'scheme', 'lawson4')
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'Nplot'), 2), 6)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'plot'), 'movie'), 7)
    pass_ = ml.ml_set_cow(pass_, ml.strcmpi(ml.ml_getfield(pref, 'scheme'), 'lawson4'), 8)
    pref = spinpref2('view', ml.ml_horzcat(10, 20))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(ml.ml_getfield(pref, 'view'), ml.ml_horzcat(10, 20)), 9)
    return pass_
