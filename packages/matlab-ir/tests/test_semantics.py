"""Unit tests for Semantics Tagging (CoW mutated args, end indexing, nargout/varargin)."""

from __future__ import annotations

from dataclasses import fields, is_dataclass
from pathlib import Path
from typing import Any

from matlab_ir import EndIndex, IndexAccess, MatlabSymbolTable, lower_file, lower_source


def _walk_nodes(node: Any) -> list[Any]:
    found: list[Any] = []
    if isinstance(node, tuple):
        for item in node:
            found.extend(_walk_nodes(item))
    elif is_dataclass(node) and not isinstance(node, type):
        found.append(node)
        for f in fields(node):
            found.extend(_walk_nodes(getattr(node, f.name)))
    return found


def test_nargout_and_varargin_detection_on_chebfun_files(
    chebfun_root: Path,
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    chebpts_mod = lower_file(
        chebfun_root / "@chebtech2" / "chebpts.m",
        symbol_table=chebfun_symbol_table,
    )
    chebpts_fn = chebpts_mod.functions[0]
    assert chebpts_fn.uses_nargout is True
    assert chebpts_fn.uses_varargin is False

    v2c_mod = lower_file(
        chebfun_root / "@chebtech2" / "vals2coeffs.m",
        symbol_table=chebfun_symbol_table,
    )
    v2c_fn = v2c_mod.functions[0]
    assert v2c_fn.uses_nargout is False
    assert v2c_fn.uses_varargin is False

    chebfun_mod = lower_file(
        chebfun_root / "@chebfun" / "chebfun.m",
        symbol_table=chebfun_symbol_table,
    )
    ctor = next(
        fn
        for mb in chebfun_mod.classes[0].method_blocks
        for fn in mb.functions
        if fn.name == "chebfun"
    )
    assert ctor.uses_varargin is True


def test_nargout_introspection_and_nested_isolation() -> None:
    source = """
    function y = outer(f)
        k = nargout(f);
        y = inner(k);
        function z = inner(a)
            if nargout > 1
                z = a;
            else
                z = a + 1;
            end
        end
    end
    """
    mod = lower_source(source)
    outer_fn = mod.functions[0]
    inner_fn = outer_fn.nested_functions[0]
    assert outer_fn.uses_nargout is False
    assert inner_fn.uses_nargout is True


def test_mutated_array_arguments_cow_tagging() -> None:
    source = """
    function [a, b, c, d] = mutate_demo(a, b, c, d)
        a(1) = 42;
        tmp = b;
        tmp(2:end) = 0;
        c.field = 99;
        d = d + 1;
    end
    """
    mod = lower_source(source)
    fn = mod.functions[0]
    # a (direct index write), b (aliased index write), c (field write) require CoW guards;
    # d is only rebound (`d = d + 1`), not mutated in-place.
    assert fn.mutated_params == ("a", "b", "c")


def test_mutated_params_on_chebtech_populate(
    chebfun_root: Path,
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    mod = lower_file(
        chebfun_root / "@chebtech" / "populate.m",
        symbol_table=chebfun_symbol_table,
    )
    fn = mod.functions[0]
    assert "f" in fn.mutated_params
    assert "data" in fn.mutated_params
    assert "op" not in fn.mutated_params


def test_end_index_dimension_tagging_nested_and_chebfun(
    chebfun_root: Path,
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    source = """
    function y = slice_nested(a, b)
        y = a(b(1:end), 2:end-1);
    end
    """
    mod = lower_source(source)
    fn = mod.functions[0]
    assert fn.uses_end_index is True

    indexes = [n for n in _walk_nodes(fn) if isinstance(n, IndexAccess)]
    by_target = {idx.target.name: idx for idx in indexes if hasattr(idx.target, "name")}
    assert by_target["a"].uses_end is True
    assert by_target["b"].uses_end is True

    # b(1:end) -> dim=0, total_dims=1
    b_ends = [n for n in _walk_nodes(by_target["b"].indices) if isinstance(n, EndIndex)]
    assert [(e.dim, e.total_dims) for e in b_ends] == [(0, 1)]

    # a(..., 2:end-1) -> outer end is in second index: dim=1, total_dims=2
    a_second_ends = [n for n in _walk_nodes(by_target["a"].indices[1]) if isinstance(n, EndIndex)]
    assert [(e.dim, e.total_dims) for e in a_second_ends] == [(1, 2)]

    # Real Chebfun file: vals2coeffs.m has `coeffs(2:2:end, isEven) = 0` -> dim=0, total_dims=2
    v2c = lower_file(
        chebfun_root / "@chebtech2" / "vals2coeffs.m",
        symbol_table=chebfun_symbol_table,
    )
    assert v2c.functions[0].uses_end_index is True
    v2c_ends = [n for n in _walk_nodes(v2c) if isinstance(n, EndIndex)]
    assert len(v2c_ends) >= 2
    assert all((e.dim, e.total_dims) == (0, 2) for e in v2c_ends)
