"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_plot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plot(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    fsr1 = chebfun(ml.sin, ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    fsr2 = chebfun(ml.cos, ml.ml_horzcat(ml.ml_neg(1), 0.5, 1), pref)
    fsr3 = chebfun(ml.exp, ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 1), pref)
    far1 = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.cos(x), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    far2 = chebfun((lambda x: ml.ml_horzcat(ml.sin(x), ml.ml_mtimes(2, ml.cos(x)), ml.ml_mtimes(3, ml.exp(x)))), ml.ml_horzcat(ml.ml_neg(1), ml.ml_neg(0.5), 1), pref)
    far3 = chebfun((lambda x: ml.ml_horzcat(ml.ml_mtimes(3, ml.sin(x)), ml.ml_mtimes(2, ml.cos(x)), ml.exp(x))), ml.ml_horzcat(ml.ml_neg(1), 0.5, 1), pref)
    fqr1 = ml.ml_dispatch('cheb2quasi', far1)
    fqr2 = ml.ml_dispatch('cheb2quasi', far2)
    fqr3 = ml.ml_dispatch('cheb2quasi', far3)
    fsc = chebfun((lambda x: ml.exp(ml.ml_mtimes(1j, x))), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    fac = chebfun((lambda x: ml.ml_horzcat(ml.exp(ml.ml_mtimes(1j, x)), ml.ml_mtimes(2, ml.exp(ml.ml_mtimes(1j, x))), ml.ml_mtimes(3, ml.exp(ml.ml_mtimes(1j, x))))), ml.ml_horzcat(ml.ml_neg(1), 0.5, 1), pref)
    fqc = ml.ml_dispatch('cheb2quasi', fac)
    fsing = chebfun((lambda x: ml.ml_rdivide(1, x)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), 'exps', ml.ml_horzcat(0, ml.ml_neg(1), ml.ml_neg(1), 0))
    fdc = chebfun(ml.ml_cell((ml.sin, ml.exp)), ml.ml_horzcat(ml.ml_neg(1), 0, 1), pref)
    fub1 = chebfun((lambda x: ml.ml_times(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.ml_horzcat(0, ml.Inf))
    fub2 = chebfun((lambda x: ml.ml_times(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.ml_horzcat(0, ml.Inf))
    fub3 = chebfun((lambda x: ml.ml_times(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), x)), ml.ml_horzcat(0, ml.Inf))
    x = chebfun((lambda x: x))
    fdel = ml.ml_add(ml.ml_sub(ml.ml_dispatch('dirac', x), ml.ml_dispatch('dirac', ml.ml_sub(x, 0.5))), ml.ml_dispatch('dirac', ml.ml_add(x, 0.5)))
    hfig = ml.figure('Visible', 'off')
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1: (lambda : ml.plot(fsr1)))()), 1)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1, fsr2=fsr2: (lambda : ml.plot(fsr1, fsr2)))()), 2)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1, fsr2=fsr2, fsr3=fsr3: (lambda : ml.plot3(fsr1, fsr2, fsr3)))()), 3)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1: (lambda : ml.plot(far1)))()), 4)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, far2=far2: (lambda : ml.plot(far1, far2)))()), 5)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, far2=far2, far3=far3: (lambda : ml.plot3(far1, far2, far3)))()), 6)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.plot(fqr1)))()), 7)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1, fqr2=fqr2: (lambda : ml.plot(fqr1, fqr2)))()), 8)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1, fqr2=fqr2, fqr3=fqr3: (lambda : ml.plot3(fqr1, fqr2, fqr3)))()), 9)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, fqr2=fqr2: (lambda : ml.plot(far1, fqr2)))()), 10)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far2=far2, fqr1=fqr1: (lambda : ml.plot(fqr1, far2)))()), 11)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, far2=far2, fqr3=fqr3: (lambda : ml.plot3(far1, far2, fqr3)))()), 12)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, far3=far3, fqr2=fqr2: (lambda : ml.plot3(far1, fqr2, far3)))()), 13)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far2=far2, far3=far3, fqr1=fqr1: (lambda : ml.plot3(fqr1, far2, far3)))()), 14)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far3=far3, fqr1=fqr1, fqr2=fqr2: (lambda : ml.plot3(fqr1, fqr2, far3)))()), 15)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far2=far2, fqr1=fqr1, fqr3=fqr3: (lambda : ml.plot3(fqr1, far2, fqr3)))()), 16)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, fqr2=fqr2, fqr3=fqr3: (lambda : ml.plot3(far1, fqr2, fqr3)))()), 17)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr2=fqr2, fsr1=fsr1: (lambda : ml.plot(fsr1, fqr2)))()), 18)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1, fsr2=fsr2: (lambda : ml.plot(fqr1, fsr2)))()), 19)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far2=far2, fsr1=fsr1: (lambda : ml.plot(fsr1, far2)))()), 20)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, fsr2=fsr2: (lambda : ml.plot(far1, fsr2)))()), 21)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsc=fsc: (lambda : ml.plot(fsc)))()), 22)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fac=fac: (lambda : ml.plot(fac)))()), 23)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqc=fqc: (lambda : ml.plot(fqc)))()), 24)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsing=fsing: (lambda : ml.plot(fsing)))()), 25)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fub1=fub1: (lambda : ml.plot(fub1)))()), 26)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fub1=fub1, fub2=fub2: (lambda : ml.plot(fub1, fub2)))()), 27)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fub1=fub1, fub2=fub2, fub3=fub3: (lambda : ml.plot3(fub1, fub2, fub3)))()), 28)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1: (lambda : ml.plot(fsr1, 'numpts', 100)))()), 29)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr2=fsr2: (lambda : ml.plot(fsr2, 'interval', ml.ml_horzcat(ml.ml_neg(0.5), 0.5))))()), 30)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr2=fsr2: (lambda : ml.plot(fsr2, ml.ml_horzcat(ml.ml_neg(0.5), 0.5))))()), 31)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdc=fdc: (lambda : ml.plot(fdc, 'jumpline', 'r-')))()), 32)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdc=fdc: (lambda : ml.plot(fdc, 'jumpline', 'none')))()), 33)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdc=fdc: (lambda : ml.plot(fdc, 'jumpline', ml.ml_cell(('LineStyle', '--')))))()), 34)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdc=fdc, fsr1=fsr1, fsr2=fsr2: (lambda : ml.plot3(fdc, fsr1, fsr2, 'jumpline', 'r-')))()), 35)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdel=fdel: (lambda : ml.plot(fdel, 'r')))()), 36)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdel=fdel: (lambda : ml.plot(fdel, 'deltaline', '--ro')))()), 37)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fdel=fdel, x=x: (lambda : ml.plot(x, fdel)))()), 38)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.plot(fqr1, 'linewidth', 2)))()), 39)
    x = ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 10))
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1, far2=far2, far3=far3, x=x: (lambda : ml.plot(far1, 'b', far2, 'r', x, ml.ml_get(far1, x), 'om', x, ml.ml_get(far3, x), '-ok')))()), 40)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1: (lambda : ml.surf(far1)))()), 41)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.surf(fqr1)))()), 42)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.ml_dispatch('surface', fqr1)))()), 43)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1: (lambda : ml.surfc(far1)))()), 44)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.surfc(fqr1)))()), 45)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda far1=far1: (lambda : ml.mesh(far1)))()), 46)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fqr1=fqr1: (lambda : ml.mesh(fqr1)))()), 47)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1: (lambda : ml.plot(fsr1, 'linew', 15)))()), 48)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1: (lambda : ml.plot(fsr1, 'lines', '--')))()), 49)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fsr1=fsr1: (lambda : ml.plot(fsr1, 'markers', 10)))()), 50)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda : ml.plot(chebfun(1j)))), 51)
    f = (lambda x: ml.exp(x))
    x = ml.linspace(ml.ml_neg(1), 1, 5)
    fx = ml.ml_get(f, x)
    fc = chebfun(f)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fc=fc, fx=fx, x=x: (lambda : ml.plot(fc, 'b', x, fx, 'or')))()), 52)
    pass_ = ml.ml_set(pass_, doesNotCrash((lambda fc=fc, fx=fx, x=x: (lambda : ml.plot(x, fx, 'or', fc)))()), 53)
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
