"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/printTree.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def printTree(tree: Any = _UNSET, varNames: Any = _UNSET, indentStr: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (tree, varNames, indentStr) if _a is not _UNSET])
    if varNames is not _UNSET:
        varNames = ml.ml_copy(varNames)
    if indentStr is not _UNSET:
        indentStr = ml.ml_copy(indentStr)
    s = ml.ml_empty()
    indStrTemp = ml.ml_empty()
    numVars = ml.length(ml.ml_getfield(tree, 'ID'))
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        varNames = ml.cell(1, ml.ml_add(numVars, 1))
        varNames = ml.ml_cell_set(varNames, 't', 1)
        if ml.ml_bool(ml.ml_eq(numVars, 1)):
            varNames = ml.ml_cell_set(varNames, 'u', 2)
        else:
            for varCounter in ml.ml_iter(ml.ml_colon(1, numVars)):
                varNames = ml.ml_cell_set(varNames, ml.sprintf('u%i', varCounter), ml.ml_add(varCounter, 1))
    if ml.ml_bool(ml.isempty(tree)):
        s = ml.sprintf('(empty tree)\\n')
        return s
    s = ''
    varString = ml.ml_getfield(tree, 'method')
    if ml.ml_bool(ml.strcmp(varString, 'constr')):
        varID = ml.find(ml.ml_eq(ml.ml_getfield(tree, 'ID'), 1))
        if ml.ml_bool(ml.isempty(varID)):
            varString = ml.ml_cell_get(varNames, 1)
        else:
            varString = ml.ml_cell_get(varNames, ml.ml_add(varID, 1))
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        indentStr = ''
        s = ml.ml_horzcat(s, ml.sprintf('%s%s\\tdiffOrder: [%s]\\n', indentStr, varString, ml.num2str(ml.ml_getfield(tree, 'diffOrder'))))
    else:
        if ml.ml_bool(ml.ml_ne(ml.ml_get(indentStr, ml.ml_end(indentStr, 0, 1)), '|')):
            indStrTemp = indentStr
            indStrTemp = ml.ml_set_cow(indStrTemp, '|', ml.ml_end(indStrTemp, 0, 1))
        else:
            indStrTemp = indentStr
        s = ml.ml_horzcat(s, ml.sprintf('%s--%s\\tdiffOrder: [%s]\\n', indStrTemp, varString, ml.num2str(ml.ml_getfield(tree, 'diffOrder'))))
    indentStr = ml.ml_horzcat(indentStr, '  ')
    _switch_val = ml.ml_getfield(tree, 'numArgs')
    if ml.ml_switch_match(_switch_val, 1):
        s = ml.ml_horzcat(s, treeVar.printTree(ml.ml_getfield(tree, 'center'), varNames, ml.ml_horzcat(indentStr, ' ')))
    elif ml.ml_switch_match(_switch_val, 2):
        if ml.ml_bool(ml.isstruct(ml.ml_getfield(tree, 'left'))):
            s = ml.ml_horzcat(s, treeVar.printTree(ml.ml_getfield(tree, 'left'), varNames, ml.ml_horzcat(indentStr, '|')))
        elif ml.ml_bool(ml.isnumeric(ml.ml_getfield(tree, 'left'))):
            s = ml.ml_horzcat(s, ml.sprintf('%s|--numerical \\tValue: %s\\n', indentStr, ml.num2str(ml.ml_getfield(tree, 'left'), '%2.2f')))
        else:
            s = ml.ml_horzcat(s, ml.fprintf('%s|--chebfun\\n', indentStr))
        if ml.ml_bool(ml.isstruct(ml.ml_getfield(tree, 'right'))):
            s = ml.ml_horzcat(s, treeVar.printTree(ml.ml_getfield(tree, 'right'), varNames, ml.ml_horzcat(indentStr, ' ')))
        elif ml.ml_bool(ml.isnumeric(ml.ml_getfield(tree, 'right'))):
            s = ml.ml_horzcat(s, ml.sprintf('%s|--numerical \\tValue: %s\\n', indentStr, ml.num2str(ml.ml_getfield(tree, 'right'), '%2.2f')))
        else:
            s = ml.ml_horzcat(s, ml.fprintf('%s|--chebfun\\n', indentStr))
    return s
