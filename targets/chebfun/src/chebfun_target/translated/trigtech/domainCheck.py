"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/domainCheck.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def domainCheck(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    fIsEmpty = ml.isempty(f)
    gIsEmpty = ml.isempty(g)
    if ml.ml_bool((ml.ml_bool(fIsEmpty) and ml.ml_bool(gIsEmpty))):
        pass_ = ml.true
    elif ml.ml_bool(ml.xor(fIsEmpty, gIsEmpty)):
        pass_ = ml.false
    elif ml.ml_bool(ml.ml_not(ml.isa(g, 'trigtech'))):
        hs = ml.ml_dispatch('hscale', f)
        pass_ = ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1))), ml.ml_get(g, ml.ml_horzcat(1, ml.ml_end(g, 0, 1)))), ml.inf), ml.ml_mtimes(1e-15, hs))
    elif ml.ml_bool(ml.ml_not(ml.isa(f, 'trigtech'))):
        hs = ml.ml_dispatch('hscale', g)
        pass_ = ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_horzcat(1, ml.ml_end(f, 0, 1))), ml.ml_get(ml.ml_getfield(ml.ml_get(g, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(g, 1), 'domain', False), 0, 1)))), ml.inf), ml.ml_mtimes(1e-15, hs))
    else:
        hs = 1
        pass_ = ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1))), ml.ml_get(ml.ml_getfield(ml.ml_get(g, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(g, 1), 'domain', False), 0, 1)))), ml.inf), ml.ml_mtimes(1e-15, hs))
    return pass_
