"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/treeVar/test_plotTree.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotTree(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    hfig = ml.figure('Visible', 'off')
    u = treeVar()
    v = ml.cos(u)
    w = ml.sin(u)
    t = ml.ml_add(v, w)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda t=t: (lambda : treeVar.plotTree(ml.ml_getfield(t, 'tree'))))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda t=t: (lambda : ml.plot(t)))()), 2)
    u = treeVar()
    myfun = (lambda u: ml.ml_add(2, ml.diff(u, 2)))
    s = ml.ml_get(myfun, u)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda s=s: (lambda : treeVar.plotTree(ml.ml_getfield(s, 'tree'))))()), 3)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda s=s: (lambda : ml.plot(s)))()), 4)
    return pass_

def doesNotCrash(fn: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    try:
        fn()
        pass_ = ml.true
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.false
    return pass_
