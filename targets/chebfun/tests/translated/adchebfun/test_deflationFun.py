"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_deflationFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_deflationFun(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    x = chebfun('x')
    Nop = (lambda u: ml.ml_add(ml.diff(u, 2), ml.sin(u)))
    r = ml.sin(x)
    defFun1 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, r, 2, 0.5, 'L2')))()
    defFun2 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r)), 2, 0.5, 'L2')))()
    defFun3 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r), ml.sin(r)), 2, 0.5, 'L2')))()
    defFun4 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r), ml.sin(r)), 3, 2, 'L2')))()
    defFun5 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r)), 1, 0, 'L2')))()
    defFun6 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r)), 1, 4, 'L2')))()
    defFun7 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, r, 2, 0.5, 'H1')))()
    defFun8 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r)), 2, 0.5, 'H1')))()
    defFun9 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r), ml.sin(r)), 2, 0.5, 'H1')))()
    defFun10 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r), ml.sin(r)), 3, 2, 'H1')))()
    defFun11 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r)), 1, 0, 'H1')))()
    defFun12 = (lambda Nop=Nop, r=r: (lambda u: ml.ml_dispatch('deflationFun', ml.ml_get(Nop, u), u, ml.ml_horzcat(r, ml.exp(r)), 1, 4, 'H1')))()
    funcList = ml.ml_cell((defFun1, defFun2, defFun3, defFun4, defFun5, defFun6, defFun7, defFun8, defFun9, defFun10, defFun11, defFun12))
    pass_ = adchebfun.testUnary(funcList)
    return pass_
