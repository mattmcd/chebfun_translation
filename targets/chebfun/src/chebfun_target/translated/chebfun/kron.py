"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/kron.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def kron(f: Any = _UNSET, g: Any = _UNSET, *_varargin: Any) -> Any:
    _nargin = len([_a for _a in (f, g) if _a is not _UNSET]) + len(_varargin)
    varargin = [list(_varargin)] if _varargin else []
    h = ml.ml_empty()
    ml.assert_((ml.ml_bool(ml.isa(f, 'chebfun')) and ml.ml_bool(ml.isa(g, 'chebfun'))), 'CHEBFUN:CHEBFUN:kron:inputs', 'Both inputs should be CHEBFUNs.')
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun2()
        return h
    fDom = ml.ml_getfield(f, 'domain')
    gDom = ml.ml_getfield(g, 'domain')
    ml.assert_((ml.ml_bool(ml.ml_le(ml.length(fDom), 2)) and ml.ml_bool(ml.ml_le(ml.length(gDom), 2))), 'CHEBFUN:CHEBFUN:kron:breakpts', 'The two CHEBFUNs must be smooth and contain no break points.')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    mf = _out_0
    nf = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, g)
    mg = _out_0
    ng = _out_1
    ml.assert_((ml.ml_bool(ml.ml_eq(mf, ng)) and ml.ml_bool(ml.ml_eq(nf, mg))), 'CHEBFUN:CHEBFUN:kron:sizes', 'Inconsistent sizes for the Kronecker product of CHEBFUNs.')
    if ml.ml_bool(ml.ml_le(_nargin, 2)):
        if ml.ml_bool(ml.isinf(nf)):
            h = chebfun2.outerProduct(g, f)
        else:
            h = chebfun2.outerProduct(f, g)
    elif ml.ml_bool(ml.ml_eq(_nargin, 3)):
        ml.assert_((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'op')) or ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, 1), 'operator'))), 'CHEBFUN:CHEBFUN:kron:opts', 'Unrecognized optional parameter.')
        ml.assert_(ml.all(ml.ml_eq(fDom, gDom)), 'CHEBFUN:CHEBFUN:kron:domain', 'Domains must be identical for Kronecker products returning operators.')
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.numel(f), 1)) and ml.ml_bool(ml.ml_eq(ml.numel(g), 1))), 'CHEBFUN:CHEBFUN:kron:quasimatrix', ml.ml_horzcat('chebfun/kron with an operator output currently only supports ', 'array-valued chebfuns, not quasimatrices.'))
        ml.assert_((ml.ml_bool(ml.isinf(mf)) and ml.ml_bool(ml.isinf(ng))), 'CHEBFUN:CHEBFUN:kron:columnsAndRows', ml.ml_horzcat('chebfun/kron with an operator output only supports inputs such ', 'that the first input is a column chebfun, and the second is a ', 'row chebfun.'))
        h = operatorBlock.outer(f, g, fDom)
    else:
        ml.error('CHEBFUN:CHEBFUN:kron:nargin', 'Too many input arguments.')
    return h
