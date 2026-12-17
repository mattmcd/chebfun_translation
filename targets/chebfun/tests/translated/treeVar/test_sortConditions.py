"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/treeVar/test_sortConditions.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sortConditions(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    errorPass = ml.ml_empty()
    dom = ml.ml_horzcat(0.4, 2)
    icFun = (lambda u: u)
    correct = 1
    idx = treeVar.sortConditions(icFun, dom, 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(idx, correct), 1)
    icFun = (lambda u: ml.ml_vertcat(u, ml.diff(u)))
    correct = ml.ml_horzcat(1, 2)
    idx = treeVar.sortConditions(icFun, dom, 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 2)
    icFun = (lambda u: ml.ml_vertcat(ml.diff(u), u))
    correct = ml.ml_horzcat(2, 1)
    idx = treeVar.sortConditions(icFun, dom, 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 3)
    icFun = (lambda u: ml.ml_vertcat(ml.diff(u, 0), ml.diff(u, 1), ml.diff(u, 2), ml.diff(u, 3), ml.diff(u, 4), ml.diff(u, 5)))
    correct = ml.ml_colon(1, 6)
    idx = treeVar.sortConditions(icFun, dom, 6)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 4)
    icFun = (lambda u: ml.ml_vertcat(ml.diff(u, 2), ml.diff(u, 4), ml.diff(u, 5), ml.diff(u, 0), ml.diff(u, 1), ml.diff(u, 3)))
    correct = ml.ml_horzcat(4, 5, 1, 6, 2, 3)
    idx = treeVar.sortConditions(icFun, dom, 6)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 5)
    icFun = (lambda u, v: ml.ml_vertcat(u, v))
    correct = ml.ml_horzcat(1, 2)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(1, 1))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 6)
    icFun = (lambda u, v: ml.ml_vertcat(v, u))
    correct = ml.ml_horzcat(2, 1)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(1, 1))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 7)
    icFun = (lambda u, v: ml.ml_vertcat(u, ml.diff(u), v, ml.diff(v)))
    correct = ml.ml_horzcat(1, 2, 3, 4)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 8)
    icFun = (lambda u, v: ml.ml_vertcat(u, ml.diff(v), ml.diff(u), v))
    correct = ml.ml_horzcat(1, 3, 4, 2)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 9)
    icFun = (lambda u, v, w, y: ml.ml_vertcat(ml.diff(u, 3), ml.diff(w, 3), w, ml.diff(u, 2), ml.diff(v, 3), ml.diff(v, 2), ml.diff(w), y, ml.diff(u), ml.diff(y, 2), ml.diff(v), v, ml.diff(y, 1), ml.diff(y, 3), u, ml.diff(w, 2)))
    correct = ml.ml_horzcat(15, 9, 4, 1, 12, 11, 6, 5, 3, 7, 16, 2, 8, 13, 10, 14)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(4, 4, 4, 4))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 10)
    icFun = (lambda u: ml.ml_vertcat(ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 2)), ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 2)))
    correct = ml.ml_horzcat(1, 3, 4, 2)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(2, 2))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 11)
    icFun = (lambda u: ml.ml_vertcat(ml.diff(ml.ml_cell_get(u, 1), 3), ml.diff(ml.ml_cell_get(u, 3), 3), ml.ml_cell_get(u, 3), ml.diff(ml.ml_cell_get(u, 1), 2), ml.diff(ml.ml_cell_get(u, 2), 3), ml.diff(ml.ml_cell_get(u, 2), 2), ml.diff(ml.ml_cell_get(u, 3)), ml.ml_cell_get(u, 4), ml.diff(ml.ml_cell_get(u, 1)), ml.diff(ml.ml_cell_get(u, 4), 2), ml.diff(ml.ml_cell_get(u, 2)), ml.ml_cell_get(u, 2), ml.diff(ml.ml_cell_get(u, 4), 1), ml.diff(ml.ml_cell_get(u, 4), 3), ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 3), 2)))
    correct = ml.ml_horzcat(15, 9, 4, 1, 12, 11, 6, 5, 3, 7, 16, 2, 8, 13, 10, 14)
    idx = treeVar.sortConditions(icFun, dom, ml.ml_horzcat(4, 4, 4, 4))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(idx, correct)), 12)
    icFun = (lambda x, u: ml.ml_sub(ml.ml_mtimes(5, u), 1))
    try:
        treeVar.sortConditions(icFun, dom, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:unsupportedCondition'), 1)
    icFun = (lambda x, u: ml.ml_sub(ml.ml_mtimes(5, ml.diff(u)), 1))
    try:
        treeVar.sortConditions(icFun, dom, 1)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:unsupportedCondition'), 2)
    icFun = (lambda x, u: ml.ml_add(u, ml.diff(u)))
    try:
        treeVar.sortConditions(icFun, dom, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:unsupportedCondition'), 3)
    icFun = (lambda x, u, v: ml.ml_add(u, ml.diff(u)))
    try:
        treeVar.sortConditions(icFun, dom, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:unsupportedCondition'), 4)
    icFun = (lambda x, u, v: ml.ml_add(u, ml.diff(v)))
    try:
        treeVar.sortConditions(icFun, dom, ml.ml_horzcat(1, 2))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:nonSeparated'), 5)
    icFun = (lambda u: ml.ml_vertcat(ml.ml_sub(u, 1), ml.ml_sub(u, 2)))
    try:
        treeVar.sortConditions(icFun, dom, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:multipleConditionsSameVariable'), 6)
    icFun = (lambda y: ml.ml_vertcat(ml.ml_sub(y, 1), ml.diff(y, 2)))
    try:
        treeVar.sortConditions(icFun, dom, 2)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:tooHighOrderCondition'), 7)
    icFun = (lambda y: ml.ml_vertcat(ml.ml_sub(y, 1), ml.diff(y, 2)))
    try:
        treeVar.sortConditions(icFun, dom, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:missingConditions'), 8)
    icFun = (lambda y: ml.ml_vertcat(ml.ml_sub(y, 1), ml.diff(y)))
    try:
        treeVar.sortConditions(icFun, dom, 3)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:missingConditions'), 9)
    icFun = (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 1), ml.ml_sub(v, 2), ml.ml_sub(ml.diff(u), 2), ml.ml_sub(v, 3)))
    try:
        treeVar.sortConditions(icFun, dom, ml.ml_horzcat(2, 1))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:multipleConditionsSameVariable'), 10)
    icFun = (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 1), ml.diff(v, 2), ml.diff(u), ml.ml_sub(v, 3)))
    try:
        treeVar.sortConditions(icFun, dom, ml.ml_horzcat(2, 2))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:tooHighOrderCondition'), 11)
    icFun = (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 1), ml.diff(v, 2), ml.diff(v), ml.diff(u, 2)))
    try:
        treeVar.sortConditions(icFun, dom, ml.ml_horzcat(3, 3))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:missingConditions'), 12)
    icFun = (lambda u, v: ml.ml_vertcat(ml.ml_sub(u, 1), ml.diff(u), ml.diff(v), ml.ml_sub(v, 3)))
    try:
        treeVar.sortConditions(icFun, dom, ml.ml_horzcat(3, 3))
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        errorPass = ml.ml_set(errorPass, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:sortConditions:missingConditions'), 13)
    pass_ = ml.ml_horzcat(pass_, errorPass)
    return pass_
