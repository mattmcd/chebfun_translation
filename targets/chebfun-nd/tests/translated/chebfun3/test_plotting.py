"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_plotting.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plotting() -> Any:
    pass_ = ml.ml_empty()
    f1 = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(1), 2, ml.ml_neg(1), 2))
    f2 = chebfun3(ml.ml_anon((lambda x, y, z: ml.exp(ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(1j, x), y), z)))), '@(x,y,z)exp(cos(1i*x.*y.*z))'))
    hfig = ml.figure('Visible', 'off')
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.plot(f1)), '@()plot(f1)'))()), 1)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('slice', f1, 'noslider')), "@()slice(f1,'noslider')"))()), 2)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('slice', f1, 0.5, ml.ml_neg(0.3), 0.9)), '@()slice(f1,0.5,-0.3,0.9)'))()), 3)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('isosurface', f1, 'noslider')), "@()isosurface(f1,'noslider')"))()), 4)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('isosurface', f1, ml.ml_horzcat(0.5, ml.ml_neg(0.6)))), '@()isosurface(f1,[0.5,-0.6])'))()), 5)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('scan', f1)), '@()scan(f1)'))()), 6)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('scan', f1, 1)), '@()scan(f1,1)'))()), 6)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('scan', f1, 1, 'hold')), "@()scan(f1,1,'hold')"))()), 7)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('scan', f1, 3)), '@()scan(f1,3)'))()), 8)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('isosurface', f1)), '@()isosurface(f1)'))()), 9)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.ml_dispatch('slice', f1)), '@()slice(f1)'))()), 10)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f1=f1: ml.ml_anon((lambda : ml.surf(f1)), '@()surf(f1)'))()), 11)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.plot(f2)), '@()plot(f2)'))()), 12)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('slice', f2, 'noslider')), "@()slice(f2,'noslider')"))()), 13)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('slice', f2, 0.5, ml.ml_neg(0.3), 0.9)), '@()slice(f2,0.5,-0.3,0.9)'))()), 14)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('isosurface', f2, 'noslider')), "@()isosurface(f2,'noslider')"))()), 15)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('isosurface', f2, ml.ml_horzcat(0.5, ml.ml_neg(0.6)))), '@()isosurface(f2,[0.5,-0.6])'))()), 16)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('scan', f2)), '@()scan(f2)'))()), 17)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('scan', f2, 'hold')), "@()scan(f2,'hold')"))()), 18)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('scan', f2, 2, 'hold')), "@()scan(f2,2,'hold')"))()), 19)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('isosurface', f2)), '@()isosurface(f2)'))()), 20)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.ml_dispatch('slice', f2)), '@()slice(f2)'))()), 21)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda f2=f2: ml.ml_anon((lambda : ml.surf(f2)), '@()surf(f2)'))()), 22)
    r = chebfun3(ml.ml_anon((lambda r, t, p: r), '@(r,t,p)r'), ml.ml_horzcat(0, 1, 0, ml.ml_mtimes(2, ml.pi), ml.ml_mrdivide(ml.pi, 4), ml.ml_mrdivide(ml.pi, 2)))
    t = chebfun3(ml.ml_anon((lambda r, t, p: t), '@(r,t,p)t'), ml.ml_horzcat(0, 1, 0, ml.ml_mtimes(2, ml.pi), ml.ml_mrdivide(ml.pi, 4), ml.ml_mrdivide(ml.pi, 2)))
    p = chebfun3(ml.ml_anon((lambda r, t, p: p), '@(r,t,p)p'), ml.ml_horzcat(0, 1, 0, ml.ml_mtimes(2, ml.pi), ml.ml_mrdivide(ml.pi, 4), ml.ml_mrdivide(ml.pi, 2)))
    x = ml.ml_times(ml.ml_times(r, ml.cos(t)), ml.cos(p))
    y = ml.ml_times(ml.ml_times(r, ml.sin(t)), ml.cos(p))
    z = ml.ml_times(r, ml.sin(p))
    density = ml.ml_add(ml.ml_times(ml.sin(ml.ml_mtimes(10, t)), ml.cos(ml.ml_mtimes(10, r))), 1)
    pass_ = ml.ml_set_cow(pass_, doesNotCrash((lambda density=density, x=x, y=y, z=z: ml.ml_anon((lambda : ml.plot(x, y, z, density)), '@()plot(x,y,z,density)'))()), 23)
    ml.close(hfig)
    return pass_

def doesNotCrash(fn: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    try:
        fn()
        pass_ = ml.true
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.false
    return pass_
