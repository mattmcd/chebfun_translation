"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/sphere.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sphere(r: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargout = ml.ml_cell()
        dom = ml.ml_horzcat(0, ml.pi, 0, ml.ml_mtimes(2, ml.pi))
        th = chebfun2(ml.ml_anon((lambda th, phi: th), '@(th,phi)th'), dom)
        phi = chebfun2(ml.ml_anon((lambda th, phi: phi), '@(th,phi)phi'), dom)
        x = ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.cos(phi))
        y = ml.ml_times(ml.ml_times(r, ml.sin(th)), ml.sin(phi))
        z = ml.ml_times(r, ml.cos(th))
        if ml.ml_bool(ml.ml_eq(_nargout, 0)):
            ml.surf(x, y, z)
            # command: axis equal
        elif ml.ml_bool(ml.ml_eq(_nargout, 1)):
            varargout = ml.ml_cell((ml.ml_vertcat(x, y, z),))
        else:
            varargout = ml.ml_cell((x, y, z))
        return ml.ml_unpack_varargout(varargout, _nargout)
