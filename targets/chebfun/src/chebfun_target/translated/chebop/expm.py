"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/expm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def expm(N: Any = _UNSET, t: Any = _UNSET, u0: Any = _UNSET, prefs: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, t, u0, prefs) if _a is not _UNSET])
        varargout = ml.ml_cell()
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            prefs = cheboppref()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, linop, N)
        L = _out_0
        fail = _out_2
        if ml.ml_bool(fail):
            ml.error('CHEBFUN:CHEBOP:expm:nonlin', ml.ml_horzcat('The operator appears to be nonlinear.\\n', 'EXPM() supports only linear CHEBOP instances.'))
        prefs = ml.ml_dispatch('determineDiscretization', N, ml.length(ml.ml_getfield(L, 'domain')), prefs)
        disc = prefs.discretization()
        tech = disc.returnTech()
        if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', tech())):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'clearPeriodicBCs', N, L)
            N = _out_0
            L = _out_1
        if ml.ml_bool(ml.ml_ge(_nargin, 3)):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.expm, L, t, u0, prefs), _cell_idx)
        else:
            ml.warning('CHEBFUN:CHEBOP:expm:deprecated', ml.ml_horzcat('The E = expm(L) syntax is deprecated and may not behave as expected.\\n', 'Please review EXPM documentation for details.'))
            varargout = ml.ml_cell_set(varargout, chebop((lambda L=L, prefs=prefs: (lambda u: ml.expm(L, 1, u, prefs)))(), ml.ml_getfield(N, 'domain')), 1)
        return ml.ml_unpack_varargout(varargout, _nargout)
