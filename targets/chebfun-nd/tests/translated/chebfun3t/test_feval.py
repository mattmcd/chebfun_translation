"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3t/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    seedRNG(42)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_get(f, 0, 0, 0)), ml.ml_mtimes(tol, ml.ml_getfield(f, 'vscale'))), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 12), ml.ml_neg(1)), ml.ml_mrdivide(ml.pi, 6))), ml.ml_mtimes(tol, ml.ml_getfield(f, 'vscale'))), 2)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_get(f, 0, 0, 0)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 12), ml.ml_neg(1)), ml.ml_mrdivide(ml.pi, 12))), ml.ml_mtimes(tol, ml.ml_getfield(f, 'vscale'))), 4)
    f = chebfun3t(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_mrdivide(ml.ml_neg(ml.pi), 2), ml.pi, ml.ml_neg(3), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_get(f, 0, 0, 0)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(f, ml.ml_mrdivide(ml.pi, 6), ml.ml_mrdivide(ml.pi, 12), ml.ml_neg(1)), 1)), ml.ml_mtimes(tol, ml.ml_getfield(f, 'vscale'))), 6)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.cos(x), ml.sin(ml.ml_times(x, y))), ml.sin(ml.ml_times(z, x)))), '@(x,y,z)cos(x)+sin(x.*y)+sin(z.*x)')
    g = chebfun3t(f)
    pts = ml.ml_sub(ml.ml_mtimes(2, ml.rand(3, 1)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_get(pts, 1), ml.ml_get(pts, 2), ml.ml_get(pts, 3)), ml.ml_get(g, ml.ml_get(pts, 1), ml.ml_get(pts, 2), ml.ml_get(pts, 3)))), ml.ml_mtimes(tol, ml.ml_getfield(g, 'vscale'))), 7)
    r = ml.rand(10, 1)
    s = ml.rand(10, 1)
    t = ml.rand(10, 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, r, s, t)
    rr = _out_0
    ss = _out_1
    tt = _out_2
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, r, s, t), ml.ml_get(g, r, s, t)))), ml.ml_mtimes(tol, ml.ml_getfield(g, 'vscale'))), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, rr, ss, tt), ml.ml_get(g, rr, ss, tt)))))), ml.ml_mtimes(tol, ml.ml_getfield(g, 'vscale'))), 9)
    g = chebfun3t(f, ml.ml_horzcat(ml.ml_mrdivide(ml.ml_neg(ml.pi), 6), ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.ml_neg(ml.pi), 12), ml.sqrt(3), ml.ml_neg(3), 1))
    r = 0.126986816293506
    s = 0.632359246225410
    t = 0.351283361405006
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, r, s, t), ml.ml_get(g, r, s, t))), ml.ml_mtimes(tol, ml.ml_getfield(g, 'vscale'))), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, r, s, t), ml.ml_get(g, r, s, t))), ml.ml_mtimes(tol, ml.ml_getfield(g, 'vscale'))), 11)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.max(ml.max(ml.max(ml.abs(ml.ml_sub(ml.ml_get(f, rr, ss, tt), ml.ml_get(g, rr, ss, tt)))))), ml.ml_mtimes(tol, ml.ml_getfield(g, 'vscale'))), 12)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3t(ff)
    xx = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 100))
    yy = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 100))
    zz = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 100))
    F = ml.ml_get(f, xx, yy, zz)
    FF = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(FF, ml.ML_COLON))), ml.ml_mtimes(100, tol)), 13)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3t(ff)
    xx = ml.rand(100, 1)
    yy = ml.rand(100, 1)
    zz = ml.rand(100, 1)
    F = ml.ml_get(f, xx, yy, zz)
    FF = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, FF)), ml.ml_mtimes(100, tol)), 14)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3t(ff)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, ml.linspace(ml.ml_neg(1), 1, 100))
    xx = _out_0
    yy = _out_1
    zz = _out_2
    F = ml.ml_get(f, xx, yy, zz)
    FF = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(FF, ml.ML_COLON))), ml.ml_mtimes(100, tol)), 15)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3t(ff)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ndgrid, ml.linspace(ml.ml_neg(1), 1, 100))
    xx = _out_0
    yy = _out_1
    zz = _out_2
    F = ml.ml_get(f, xx, yy, zz)
    FF = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(FF, ml.ML_COLON))), ml.ml_mtimes(100, tol)), 16)
    ff = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))), '@(x,y,z)sin(pi*(x+y+z))')
    f = chebfun3t(ff)
    xx = ml.rand(10, 20, 30)
    yy = ml.rand(10, 20, 30)
    zz = ml.rand(10, 20, 30)
    F = ml.ml_get(f, xx, yy, zz)
    FF = ml.ml_get(ff, xx, yy, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(FF, ml.ML_COLON))), ml.ml_mtimes(100, tol)), 17)
    return pass_
