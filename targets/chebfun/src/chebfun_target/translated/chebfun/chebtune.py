"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/chebtune.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebtune(f: Any = _UNSET, d: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, d) if _a is not _UNSET])
        varargout = ml.ml_cell()
        s = ml.ml_empty()
        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            d = 2
        d = ml.max(d, 0.5)
        Fc = 22050
        df = 75
        dom = ml.ml_getfield(f, 'domain')
        t = ml.ml_transpose(ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_mrdivide(ml.ml_mtimes(d, Fc), df)))
        s = ml.real(ml.feval(f, t))
        s = ml.ml_set_cow(s, ml.ml_neg(ml.Inf), ml.ml_or(ml.ml_gt(ml.abs(s), 60), ml.isnan(s)))
        tone0 = 523.25
        s = ml.ml_mtimes(tone0, ml.ml_power(2, ml.ml_mrdivide(s, 12)))
        s = ml.kron(s, ml.ones(df, 1))
        s = ml.ml_mtimes(0.5, ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.cumsum(s)), Fc)))
        ch = ml.size(s, 2)
        fl = 500
        fade = ml.repmat(ml.ml_transpose(ml.linspace(1, 0, fl)), 1, ch)
        s = ml.ml_set_cow(s, ml.ml_times(ml.ml_get(s, ml.ml_colon(1, fl), ml.ML_COLON), ml.ml_get(fade, ml.ml_colon(ml.ml_end(fade, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)), ml.ml_colon(1, fl), ml.ML_COLON)
        s = ml.ml_set_cow(s, ml.ml_times(ml.ml_get(s, ml.ml_colon(ml.ml_sub(ml.ml_add(ml.ml_end(s, 0, 2), 1), fl), ml.ml_end(s, 0, 2)), ml.ML_COLON), fade), ml.ml_colon(ml.ml_sub(ml.ml_add(ml.ml_end(s, 0, 2), 1), fl), ml.ml_end(s, 0, 2)), ml.ML_COLON)
        s = ml.ml_vertcat(s, ml.zeros(5000, ch))
        if ml.ml_bool(ml.ml_gt(ch, 1)):
            chv = ml.ml_transpose(ml.linspace(0.1, 0.9, ch))
            chv = ml.ml_mrdivide(chv, ml.sum(chv))
            s = ml.ml_mtimes(s, ml.ml_horzcat(chv, ml.ml_get(chv, ml.ml_colon(ml.ml_end(chv, 0, 1), 1, ml.ml_neg(1)))))
        else:
            s = ml.ml_horzcat(s, s)
        if ml.ml_bool(usejava('jvm')):
            ap = _PERSIST.get('chebtune:ap', ml.ml_empty())
            ap = audioplayer(s, Fc)
            _PERSIST['chebtune:ap'] = ap
            play(ap)
        else:
            ml.warning('CHEBFUN:CHEBFUN:chebtune:unsupportedPlatform', ml.ml_horzcat('This platform does not support specifying FS or BITS when not ', 'using Java.'))
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_set_cow(varargout, ml.ml_cell((s,)), 1)
        if ml.ml_bool(ml.ml_gt(_nargout, 1)):
            varargout = ml.ml_set_cow(varargout, ml.ml_cell((Fc,)), 2)
        return ml.ml_unpack_varargout(varargout, _nargout)
