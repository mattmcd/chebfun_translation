"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/sing.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sing(str_: Any = _UNSET, bpm: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (str_, bpm) if _a is not _UNSET])
    if str_ is not _UNSET:
        str_ = ml.ml_copy(str_)
    song = ml.ml_empty()
    strk = ml.ml_empty()
    def getNote(s: Any = _UNSET) -> Any:
        note = ml.ml_empty()
        _switch_val = s
        if ml.ml_switch_match(_switch_val, 'A'):
            note = A
        elif ml.ml_switch_match(_switch_val, 'B'):
            note = B
        elif ml.ml_switch_match(_switch_val, 'C'):
            note = C
        elif ml.ml_switch_match(_switch_val, 'D'):
            note = D
        elif ml.ml_switch_match(_switch_val, 'E'):
            note = E
        elif ml.ml_switch_match(_switch_val, 'F'):
            note = F
        elif ml.ml_switch_match(_switch_val, 'G'):
            note = G
        elif ml.ml_switch_match(_switch_val, 'a'):
            note = a
        elif ml.ml_switch_match(_switch_val, 'b'):
            note = b
        elif ml.ml_switch_match(_switch_val, 'c'):
            note = c
        elif ml.ml_switch_match(_switch_val, 'd'):
            note = d
        elif ml.ml_switch_match(_switch_val, 'e'):
            note = e
        elif ml.ml_switch_match(_switch_val, 'f'):
            note = f
        elif ml.ml_switch_match(_switch_val, 'g'):
            note = g
        elif ml.ml_switch_match(_switch_val, 'A-'):
            note = Am
        elif ml.ml_switch_match(_switch_val, 'B-'):
            note = Bm
        elif ml.ml_switch_match(_switch_val, 'C-'):
            note = Cm
        elif ml.ml_switch_match(_switch_val, 'D-'):
            note = Dm
        elif ml.ml_switch_match(_switch_val, 'E-'):
            note = Em
        elif ml.ml_switch_match(_switch_val, 'F-'):
            note = Fm
        elif ml.ml_switch_match(_switch_val, 'G-'):
            note = Gm
        elif ml.ml_switch_match(_switch_val, 'a-'):
            note = am
        elif ml.ml_switch_match(_switch_val, 'b-'):
            note = bm
        elif ml.ml_switch_match(_switch_val, 'c-'):
            note = cm
        elif ml.ml_switch_match(_switch_val, 'd-'):
            note = dm
        elif ml.ml_switch_match(_switch_val, 'e-'):
            note = em
        elif ml.ml_switch_match(_switch_val, 'f-'):
            note = fm
        elif ml.ml_switch_match(_switch_val, 'g-'):
            note = gm
        elif ml.ml_switch_match(_switch_val, 'A+'):
            note = Ap
        elif ml.ml_switch_match(_switch_val, 'B+'):
            note = Bp
        elif ml.ml_switch_match(_switch_val, 'C+'):
            note = Cp
        elif ml.ml_switch_match(_switch_val, 'D+'):
            note = Dp
        elif ml.ml_switch_match(_switch_val, 'E+'):
            note = Ep
        elif ml.ml_switch_match(_switch_val, 'F+'):
            note = Fp
        elif ml.ml_switch_match(_switch_val, 'G+'):
            note = Gp
        elif ml.ml_switch_match(_switch_val, 'a+'):
            note = ap
        elif ml.ml_switch_match(_switch_val, 'b+'):
            note = bp
        elif ml.ml_switch_match(_switch_val, 'c+'):
            note = cp
        elif ml.ml_switch_match(_switch_val, 'd+'):
            note = dp
        elif ml.ml_switch_match(_switch_val, 'e+'):
            note = ep
        elif ml.ml_switch_match(_switch_val, 'f+'):
            note = fp
        elif ml.ml_switch_match(_switch_val, 'g+'):
            note = gp
        elif ml.ml_switch_match(_switch_val, 'a#'):
            note = as_
        elif ml.ml_switch_match(_switch_val, 'c#'):
            note = cs
        elif ml.ml_switch_match(_switch_val, 'd#'):
            note = ds
        elif ml.ml_switch_match(_switch_val, 'f#'):
            note = fs
        elif ml.ml_switch_match(_switch_val, 'g#'):
            note = gs
        elif ml.ml_switch_match(_switch_val, 'A#'):
            note = As
        elif ml.ml_switch_match(_switch_val, 'C#'):
            note = Cs
        elif ml.ml_switch_match(_switch_val, 'D#'):
            note = Ds
        elif ml.ml_switch_match(_switch_val, 'F#'):
            note = Fs
        elif ml.ml_switch_match(_switch_val, 'G#'):
            note = Gs
        elif ml.ml_switch_match(_switch_val, 'a+#'):
            note = aps
        elif ml.ml_switch_match(_switch_val, 'c+#'):
            note = cps
        elif ml.ml_switch_match(_switch_val, 'd+#'):
            note = dps
        elif ml.ml_switch_match(_switch_val, 'f+#'):
            note = fps
        elif ml.ml_switch_match(_switch_val, 'g+#'):
            note = gps
        elif ml.ml_switch_match(_switch_val, 'A+#'):
            note = Aps
        elif ml.ml_switch_match(_switch_val, 'C+#'):
            note = Cps
        elif ml.ml_switch_match(_switch_val, 'D+#'):
            note = Dps
        elif ml.ml_switch_match(_switch_val, 'F+#'):
            note = Fps
        elif ml.ml_switch_match(_switch_val, 'G+#'):
            note = Gps
        elif ml.ml_switch_match(_switch_val, 'a-#'):
            note = ams
        elif ml.ml_switch_match(_switch_val, 'c-#'):
            note = cms
        elif ml.ml_switch_match(_switch_val, 'd-#'):
            note = dms
        elif ml.ml_switch_match(_switch_val, 'f-#'):
            note = fms
        elif ml.ml_switch_match(_switch_val, 'g-#'):
            note = gms
        elif ml.ml_switch_match(_switch_val, 'A-#'):
            note = Ams
        elif ml.ml_switch_match(_switch_val, 'C-#'):
            note = Cms
        elif ml.ml_switch_match(_switch_val, 'D-#'):
            note = Dms
        elif ml.ml_switch_match(_switch_val, 'F-#'):
            note = Fms
        elif ml.ml_switch_match(_switch_val, 'G-#'):
            note = Gms
        return note

    s0 = ml.ml_mpower(2, ml.ml_mrdivide(1, 12))
    f0 = ml.ml_mtimes(440, ml.pi)
    fp1 = ml.ml_mtimes(2, f0)
    fm1 = ml.ml_mtimes(0.5, f0)
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        bpm = 60
        t0 = ml.ml_mrdivide(1, 4)
    else:
        t0 = ml.ml_mrdivide(ml.ml_mrdivide(60, bpm), 4)
    q = chebfun('x', ml.ml_horzcat(0, t0))
    s = chebfun('x', ml.ml_horzcat(0, ml.ml_mrdivide(t0, 4)))
    A = ml.sin(ml.ml_mtimes(f0, q))
    As = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, s0), q))
    B = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 2)), q))
    C = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 3)), q))
    Cs = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 4)), q))
    D = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 5)), q))
    Ds = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 6)), q))
    E = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 7)), q))
    F = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 8)), q))
    Fs = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 9)), q))
    G = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 10)), q))
    Gs = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 11)), q))
    a = ml.sin(ml.ml_mtimes(f0, s))
    as_ = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, s0), s))
    b = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 2)), s))
    c = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 3)), s))
    cs = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 4)), s))
    d = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 5)), s))
    ds = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 6)), s))
    e = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 7)), s))
    f = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 8)), s))
    fs = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 9)), s))
    g = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 10)), s))
    gs = ml.sin(ml.ml_mtimes(ml.ml_mtimes(f0, ml.ml_mpower(s0, 11)), s))
    Am = ml.sin(ml.ml_mtimes(fm1, q))
    Ams = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, s0), q))
    Bm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 2)), q))
    Cm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 3)), q))
    Cms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 4)), q))
    Dm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 5)), q))
    Dms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 6)), q))
    Em = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 7)), q))
    Fm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 8)), q))
    Fms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 9)), q))
    Gm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 10)), q))
    Gms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 11)), q))
    am = ml.sin(ml.ml_mtimes(fm1, s))
    ams = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, s0), s))
    bm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 2)), s))
    cm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 3)), s))
    cms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 4)), s))
    dm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 5)), s))
    dms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 6)), s))
    em = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 7)), s))
    fm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 8)), s))
    fms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 9)), s))
    gm = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 10)), s))
    gms = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fm1, ml.ml_mpower(s0, 11)), s))
    Ap = ml.sin(ml.ml_mtimes(fp1, q))
    Aps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, s0), q))
    Bp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 2)), q))
    Cp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 3)), q))
    Cps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 4)), q))
    Dp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 5)), q))
    Dps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 6)), q))
    Ep = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 7)), q))
    Fp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 8)), q))
    Fps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 9)), q))
    Gp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 10)), q))
    Gps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 11)), q))
    ap = ml.sin(ml.ml_mtimes(fp1, s))
    aps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, s0), s))
    bp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 2)), s))
    cp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 3)), s))
    cps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 4)), s))
    dp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 5)), s))
    dps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 6)), s))
    ep = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 7)), s))
    fp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 8)), s))
    fps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 9)), s))
    gp = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 10)), s))
    gps = ml.sin(ml.ml_mtimes(ml.ml_mtimes(fp1, ml.ml_mpower(s0, 11)), s))
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 0)) or ml.ml_bool(ml.isnumeric(str_)))):
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            str_ = 1
        _switch_val = str_
        if ml.ml_switch_match(_switch_val, 1):
            str_ = 'BG- BG- CA DB DB CA BG- AD- G-B G-B AD- BG- BG- AD- AD-'
        elif ml.ml_switch_match(_switch_val, 2):
            str_ = 'CG CG DG BG CG DG EC EC FC EC DG CG DG CG BG CG'
    song = chebfun()
    l = 0
    while ml.ml_bool(ml.ml_not(ml.isempty(str_))):
        l = ml.ml_add(l, 1)
        k = 0
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(str_))):
            k = ml.ml_add(k, 1)
            if ml.ml_bool((ml.ml_bool(ml.strcmp(ml.ml_get(str_, k), ' ')) or ml.ml_bool(ml.strcmp(ml.ml_get(str_, k), ',')))):
                break
        strk = ml.ml_get(str_, ml.ml_colon(1, k))
        str_ = ml.ml_set_cow(str_, ml.ml_empty(), ml.ml_colon(1, k))
        if ml.ml_bool(isstrprop(ml.ml_get(strk, 1), 'upper')):
            strk = ml.upper(strk)
            songtmp = ml.ml_mtimes(0, A)
        else:
            strk = ml.lower(strk)
            songtmp = ml.ml_mtimes(0, a)
        j = 0
        while ml.ml_bool(ml.ml_not(ml.isempty(strk))):
            if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.length(strk), 1)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_get(strk, 2), ml.ml_cell(('+', '-', '#', '*'))))))):
                if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.length(strk), 2)) and ml.ml_bool(ml.any(ml.strcmpi(ml.ml_get(strk, 3), ml.ml_cell(('#', '*'))))))):
                    strjk = ml.ml_get(strk, ml.ml_colon(1, 3))
                    strk = ml.ml_set_cow(strk, ml.ml_empty(), ml.ml_colon(1, 3))
                else:
                    strjk = ml.ml_get(strk, ml.ml_colon(1, 2))
                    strk = ml.ml_set_cow(strk, ml.ml_empty(), ml.ml_colon(1, 2))
            else:
                strjk = ml.ml_get(strk, 1)
                strk = ml.ml_set_cow(strk, ml.ml_empty(), 1)
            j = ml.ml_add(j, 1)
            amp = ml.ml_mrdivide(0.4, j)
            if ml.ml_bool((ml.ml_bool(ml.strcmp(strjk, 'r')) or ml.ml_bool(ml.strcmp(strjk, ' ')))):
                songtmp = ml.join(songtmp, ml.ml_mtimes(0, s))
                break
            elif ml.ml_bool(ml.strcmp(strjk, 'R')):
                songtmp = ml.join(songtmp, ml.ml_mtimes(0, q))
                break
            else:
                songtmp = ml.ml_add(songtmp, ml.ml_mtimes(amp, getNote(strjk)))
        song = ml.join(song, songtmp)
    return song
