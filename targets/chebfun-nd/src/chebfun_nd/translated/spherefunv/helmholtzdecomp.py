"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/helmholtzdecomp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def helmholtzdecomp(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        u = ml.ml_empty()
        v = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            u = spherefun()
            v = spherefun()
            return ml.ml_return_n(_nargout, u, v)
        tangentf = ml.ml_dispatch('tangent', f)
        tol1 = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 1))), ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
        tol2 = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 2))), ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
        tol3 = ml.ml_mtimes(ml.ml_mtimes(100, ml.ml_dispatch('vscale', ml.ml_cell_get(ml.ml_getfield(f, 'components', False), 3))), ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
        if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(f, tangentf)), ml.ml_add(ml.ml_add(tol1, tol2), tol3))):
            ml.warning('SPHEREFUNV:HELMHOLTZDECOMPOSITON:TANGENT', ml.ml_horzcat('The vector field needs to be tangent to the surface of the', 'sphere, taking f = tangent(f).'))
        divf = ml.ml_dispatch('div', tangentf)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, divf)
        m = _out_0
        n = _out_1
        u = spherefun.poisson(divf, 0, ml.max(ml.ml_mtimes(2, m), 50), ml.max(ml.ml_mtimes(2, n), 50))
        vortf = ml.ml_dispatch('vort', tangentf)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, vortf)
        m = _out_0
        n = _out_1
        v = spherefun.poisson(vortf, 0, ml.max(ml.ml_mtimes(2, m), 50), ml.max(ml.ml_mtimes(2, n), 50))
        return ml.ml_return_n(_nargout, u, v)
