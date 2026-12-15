"""Unit tests for MATLAB Symbol Resolution (a(i) disambiguation into Call vs IndexAccess)."""

from __future__ import annotations

from dataclasses import fields, is_dataclass
from pathlib import Path
from typing import Any

from matlab_ir import (
    AmbiguousAccess,
    Call,
    FieldAccess,
    Identifier,
    IndexAccess,
    MatlabSymbolTable,
    lower_file,
    lower_source,
)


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


def test_symbol_table_indexes_chebfun_tree(chebfun_symbol_table: MatlabSymbolTable) -> None:
    assert chebfun_symbol_table.is_class("chebfun")
    assert chebfun_symbol_table.is_class("chebtech")
    assert chebfun_symbol_table.is_class("chebtech2")
    assert chebfun_symbol_table.is_package("cheb")
    assert chebfun_symbol_table.is_package_member("cheb.gallery")
    assert chebfun_symbol_table.is_workspace_function("standardChop")
    # Inherited method lookup across chebtech2 < chebtech
    assert chebfun_symbol_table.is_class_method("chebtech2", "prolong")
    assert chebfun_symbol_table.is_class_method("chebtech2", "chebpts")
    assert chebfun_symbol_table.is_class_property("chebtech2", "coeffs")


def test_disambiguate_calls_vs_indexing_synthetic(
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    source = """
    function y = disambig_test(arr, idx)
        f = @(t) sin(t);
        a = zeros(1, 5);
        a(idx) = arr(idx) + f(idx) + helper(idx) + chebtech2.chebpts(5) + cheb.gallery('airy');
        y = a(1:end);
    end

    function z = helper(k)
        z = k * 2;
    end
    """
    mod = lower_source(source, symbol_table=chebfun_symbol_table)
    all_nodes = _walk_nodes(mod)

    # Zero AmbiguousAccess should remain after symbol resolution.
    assert not any(isinstance(n, AmbiguousAccess) for n in all_nodes)

    calls = [n for n in all_nodes if isinstance(n, Call)]
    indexes = [n for n in all_nodes if isinstance(n, IndexAccess)]

    call_targets: dict[str, str | None] = {}
    for c in calls:
        if isinstance(c.target, Identifier):
            call_targets[c.target.name] = c.resolution
        elif isinstance(c.target, FieldAccess) and isinstance(c.target.target, Identifier):
            call_targets[f"{c.target.target.name}.{c.target.field}"] = c.resolution

    assert call_targets["sin"] == "builtin"
    assert call_targets["zeros"] == "builtin"
    assert call_targets["f"] == "function_handle"
    assert call_targets["helper"] == "local_function"
    assert call_targets["chebtech2.chebpts"] == "class_static_method"
    assert call_targets["cheb.gallery"] == "package_function"

    index_targets = {idx.target.name for idx in indexes if isinstance(idx.target, Identifier)}
    assert {"a", "arr"} <= index_targets


def test_disambiguate_chebtech2_vals2coeffs(
    chebfun_root: Path,
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    mod = lower_file(
        chebfun_root / "@chebtech2" / "vals2coeffs.m",
        symbol_table=chebfun_symbol_table,
    )
    all_nodes = _walk_nodes(mod)
    assert not any(isinstance(n, AmbiguousAccess) for n in all_nodes)

    calls = {
        n.target.name: n.resolution
        for n in all_nodes
        if isinstance(n, Call) and isinstance(n.target, Identifier)
    }
    indexes = {
        n.target.name
        for n in all_nodes
        if isinstance(n, IndexAccess) and isinstance(n.target, Identifier)
    }

    assert calls["size"] == "builtin"
    assert calls["ifft"] == "builtin"
    assert calls["flipud"] == "builtin"
    assert calls["isreal"] == "builtin"
    assert "values" in indexes
    assert "coeffs" in indexes
    assert "values" not in calls
    assert "coeffs" not in calls


def test_disambiguate_chebtech2_chebpts_static_calls(
    chebfun_root: Path,
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    mod = lower_file(
        chebfun_root / "@chebtech2" / "chebpts.m",
        symbol_table=chebfun_symbol_table,
    )
    all_nodes = _walk_nodes(mod)
    assert not any(isinstance(n, AmbiguousAccess) for n in all_nodes)

    dotted_calls = {
        f"{n.target.target.name}.{n.target.field}": n.resolution
        for n in all_nodes
        if isinstance(n, Call)
        and isinstance(n.target, FieldAccess)
        and isinstance(n.target.target, Identifier)
    }
    assert dotted_calls["chebtech2.quadwts"] == "class_static_method"
    assert dotted_calls["chebtech2.barywts"] == "class_static_method"
    assert dotted_calls["chebtech2.angles"] == "class_static_method"
