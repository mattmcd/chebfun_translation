"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/why.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def why(f: Any = _UNSET, r: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, r) if _a is not _UNSET])
        varargout = ml.ml_cell()
        n = 12
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            r = ml.ceil(ml.ml_mtimes(n, ml.rand()))
        if ml.ml_bool(ml.verLessThan('matlab', '7.9')):
            simpleText = ml.true
        else:
            simpleText = ml.false
        _switch_val = r
        if ml.ml_switch_match(_switch_val, 1):
            s = 'Because Nick said so!'
        elif ml.ml_switch_match(_switch_val, 2):
            s = '!Porque Nick lo dice!'
        elif ml.ml_switch_match(_switch_val, 3):
            s = 'Porque o Nick disse!'
        elif ml.ml_switch_match(_switch_val, 4):
            if ml.ml_bool(ml.ml_not(simpleText)):
                s = 'Því Nick mælti svo!'
            else:
                s = 'Thvi Nick maelti svo!'
        elif ml.ml_switch_match(_switch_val, 5):
            if ml.ml_bool(ml.ml_not(simpleText)):
                s = 'Omdat Nick so sê!'
            else:
                s = 'Omdat Nick so se!'
        elif ml.ml_switch_match(_switch_val, 6):
            s = 'Omdat Nick het zegt!'
        elif ml.ml_switch_match(_switch_val, 7):
            s = 'Wills dr Nick gseit hett!'
        elif ml.ml_switch_match(_switch_val, 8):
            s = 'Parce-que Nick le dit !'
        elif ml.ml_switch_match(_switch_val, 9):
            s = 'Kiyon ke Nick ne kaha tha!'
        elif ml.ml_switch_match(_switch_val, 10):
            s = 'Well den Nick et gesot huet!'
        elif ml.ml_switch_match(_switch_val, 11):
            s = 'Weil es Nick so gesagt hat!'
        elif ml.ml_switch_match(_switch_val, 12):
            if ml.ml_bool(ml.ml_not(simpleText)):
                s = '因为尼克是这么说的！'
            else:
                s = 'Yin Wei Ni Ke Shi Zhe Me Shuo De!'
        else:
            s = 'Good question!'
        if ml.ml_bool(ml.ml_lt(_nargout, 1)):
            ml.disp(s)
        else:
            varargout = ml.ml_cell_set(varargout, scribble(s), 1)
        return ml.ml_unpack_varargout(varargout, _nargout)
