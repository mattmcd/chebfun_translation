"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/testConvergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def testConvergence(disc: Any = _UNSET, values: Any = _UNSET, vscale: Any = _UNSET, pref: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (disc, values, vscale, pref) if _a is not _UNSET])
        isDone = ml.ml_empty()
        cutoff = ml.ml_empty()
        data = ml.ml_empty()
        prefTech = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            vscale = 0
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            pref = cheboppref()
        u = ml.ml_dispatch('toFunctionOut', disc, ml.cat(2, *ml.ml_cell_expand(values)))
        numCol = ml.size(u, 2)
        coeffs = ml.get(u, 'coeffs', 1)
        d = ml.ml_getfield(disc, 'domain')
        numInt = ml.ml_sub(ml.numel(d), 1)
        isDone = ml.ml_false(numInt, 1)
        cutoff = ml.zeros(numInt, numCol)
        discPreference = pref.discretization()
        tech = discPreference.returnTech()
        tech = tech()
        vscale = ml.max(ml.ml_getfield(u, 'vscale'), vscale)
        data = ml.ml_setfield(data, 'vscale', vscale)
        prefTech = tech.techPref()
        prefTech = ml.ml_setfield(prefTech, 'chebfuneps', ml.ml_getfield(pref, 'bvpTol'))
        prefTech = ml.ml_setfield(prefTech, 'happinessCheck', ml.ml_getfield(pref, 'happinessCheck'))
        for i in ml.ml_iter(ml.ml_colon(1, numInt)):
            c = ml.cat(2, *ml.ml_as_csl(ml.ml_cell_get(coeffs, i, ml.ML_COLON)))
            f = tech.make(ml.ml_cell((ml.ml_empty(), c)))
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'happinessCheck', f, ml.ml_empty(), ml.ml_empty(), data, prefTech)
            isDone = ml.ml_set_cow(isDone, _out_0, i)
            cutoff = ml.ml_set_cow(cutoff, _out_1, i, ml.ML_COLON)
        isDone = ml.all(isDone, 2)
        return ml.ml_return_n(_nargout, isDone, cutoff, vscale)
