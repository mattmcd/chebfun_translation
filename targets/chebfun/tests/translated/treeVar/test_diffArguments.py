"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/treeVar/test_diffArguments.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diffArguments(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_neg(1), 4)
    x = chebfun((lambda x: x), dom)
    try:
        treeVar.toFirstOrder((lambda u: ml.ml_add(ml.diff(ml.ml_neg(u)), u)), 0, dom)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:diff:diffArguments'), 1)
    try:
        treeVar.toFirstOrder((lambda u: ml.ml_add(ml.diff(ml.ml_mtimes(2, u)), u)), 0, dom)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:diff:diffArguments'), 2)
    try:
        treeVar.toFirstOrder((lambda u: ml.ml_add(ml.diff(ml.ml_mtimes(2, u), 2), u)), 0, dom)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:diff:diffArguments'), 3)
    try:
        treeVar.toFirstOrder((lambda x=x: (lambda u: ml.ml_add(ml.diff(ml.ml_times(x, u)), u)))(), 0, dom)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:diff:diffArguments'), 4)
    try:
        treeVar.toFirstOrder((lambda u: ml.ml_add(ml.diff(ml.ml_add(u, 5), 2), u)), 0, dom)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:diff:diffArguments'), 5)
    return pass_
