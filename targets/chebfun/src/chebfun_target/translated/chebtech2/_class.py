"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/chebtech2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech._class import chebtech as chebtech
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class chebtech2(chebtech):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        _arg0_cls = ml.ml_object_class(args[0]) if args else None
        if _arg0_cls is not None and not issubclass(_arg0_cls, cls) and hasattr(_arg0_cls, 'chebtech2'):
            return getattr(_arg0_cls, 'chebtech2')(*args)
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return cls._matlab_ctor(obj, *args, **kwargs)

    @staticmethod
    def _matlab_ctor(obj: Any, op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
        _nargin = len([_a for _a in (op, data, pref) if _a is not _UNSET])
        valuesTemp = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isempty(op)))):
            return obj
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(data)))):
            data = ml.struct()
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(pref)))):
            pref = chebtech.techPref()
        else:
            pref = chebtech.techPref(pref)
        data = chebtech.parseDataInputs(data, pref)
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not((ml.ml_bool(ml.isnumeric(op)) or ml.ml_bool(ml.iscell(op))))) and ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_getfield(pref, 'fixedLength')))))) and ml.ml_bool(ml.ml_not(ml.ml_getfield(pref, 'useTurbo'))))):
            op = ml.feval(op, chebtech2.chebpts(ml.ml_getfield(pref, 'fixedLength')))
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'populate', obj, op, data, pref)
        obj = _out_0
        values = _out_1
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(op)) or ml.ml_bool(ml.iscell(op)))):
            if ml.ml_bool(ml.ml_not(ml.isnan(ml.ml_getfield(pref, 'fixedLength')))):
                obj = ml.ml_dispatch('prolong', obj, ml.ml_getfield(pref, 'fixedLength'))
            return obj
        elif ml.ml_bool(ml.ml_getfield(obj, 'ishappy')):
            if ml.ml_bool(ml.ml_getfield(pref, 'useTurbo')):
                obj = ml.ml_dispatch('constructorTurbo', obj, op, pref)
            return obj
        if ml.ml_bool(ml.ml_getfield(pref, 'extrapolate')):
            if ml.ml_bool(ml.any(ml.any(ml.isnan(ml.ml_get(ml.ml_getfield(obj, 'coeffs', False), ml.ml_colon(2, ml.ml_sub(ml.ml_end(ml.ml_getfield(obj, 'coeffs', False), 0, 2), 1)), ml.ML_COLON))))):
                ml.error('CHEBFUN:CHEBTECH2:chebtech2:nanEval', 'Function returned NaN when evaluated.')
            valuesTemp = ml.ml_dispatch('extrapolate', obj, values)
            valuesTemp = ml.ml_set_cow(valuesTemp, ml.ml_get(valuesTemp, ml.ml_horzcat(1, ml.ml_end(valuesTemp, 0, 2)), ml.ML_COLON), ml.ml_horzcat(1, ml.ml_end(valuesTemp, 0, 2)), ml.ML_COLON)
            obj = ml.ml_setfield(obj, 'coeffs', obj.vals2coeffs(valuesTemp))
        elif ml.ml_bool(ml.any(ml.isnan(ml.ml_get(ml.ml_getfield(obj, 'coeffs', False), ml.ML_COLON)))):
            ml.error('CHEBFUN:CHEBTECH2:chebtech2:nanEval2', 'Function returned NaN when evaluated.')
        return obj

    @staticmethod
    def returnValsDisc() -> Any:
        disc = ml.ml_empty()
        disc = chebcolloc2
        return disc

# --- Bound standalone @ClassName/*.m methods ---
from . import alias as _m_alias
chebtech2.alias = staticmethod(_m_alias.alias)
from . import angles as _m_angles
chebtech2.angles = staticmethod(_m_angles.angles)
from . import bary as _m_bary
chebtech2.bary = staticmethod(_m_bary.bary)
from . import barywts as _m_barywts
chebtech2.barywts = staticmethod(_m_barywts.barywts)
from . import chebpts as _m_chebpts
chebtech2.chebpts = staticmethod(_m_chebpts.chebpts)
from . import coeffs2vals as _m_coeffs2vals
chebtech2.coeffs2vals = staticmethod(_m_coeffs2vals.coeffs2vals)
from . import compose as _m_compose
chebtech2.compose = _m_compose.compose
from . import get as _m_get
chebtech2.get = _m_get.get
from . import make as _m_make
chebtech2.make = staticmethod(_m_make.make)
from . import quadwts as _m_quadwts
chebtech2.quadwts = staticmethod(_m_quadwts.quadwts)
from . import refine as _m_refine
chebtech2.refine = staticmethod(_m_refine.refine)
from . import tensorGrid as _m_tensorGrid
chebtech2.tensorGrid = staticmethod(_m_tensorGrid.tensorGrid)
from . import vals2coeffs as _m_vals2coeffs
chebtech2.vals2coeffs = staticmethod(_m_vals2coeffs.vals2coeffs)
