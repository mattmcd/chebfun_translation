"""End-to-end MATLAB lowering pipeline: ANTLR4 Parse Tree -> Raw IR -> Resolved & Tagged IR."""

from __future__ import annotations

from pathlib import Path

from matlab_antlr import parse_file, parse_source
from matlab_ir.lowering import lower_parse_tree
from matlab_ir.nodes import Module
from matlab_ir.resolve import resolve_symbols
from matlab_ir.semantics import tag_semantics
from matlab_ir.symbol_table import MatlabSymbolTable


class MatlabSyntaxError(ValueError):
    """Raised when ``matlab-antlr`` reports syntax errors during IR lowering."""


def lower_source(
    source: str,
    *,
    module_name: str = "<anonymous>",
    source_path: Path | str | None = None,
    symbol_table: MatlabSymbolTable | None = None,
    resolve: bool = True,
    tag: bool = True,
) -> Module:
    """Parse MATLAB source text and lower it through the full ``matlab-ir`` pipeline."""
    parsed = parse_source(source, source_path=Path(source_path) if source_path else None)
    if not parsed.ok:
        raise MatlabSyntaxError(parsed.format_errors())

    module = lower_parse_tree(parsed.tree, module_name=module_name, source_path=source_path)
    if resolve:
        module = resolve_symbols(module, symbol_table=symbol_table)
    if tag:
        module = tag_semantics(module)
    return module


def lower_file(
    path: Path | str,
    *,
    symbol_table: MatlabSymbolTable | None = None,
    resolve: bool = True,
    tag: bool = True,
) -> Module:
    """Parse a MATLAB ``.m`` file from disk and lower it into a normalized ``Module`` IR."""
    file_path = Path(path)
    parsed = parse_file(file_path)
    if not parsed.ok:
        raise MatlabSyntaxError(parsed.format_errors())

    module = lower_parse_tree(parsed.tree, module_name=file_path.stem, source_path=file_path)
    if resolve:
        module = resolve_symbols(module, symbol_table=symbol_table)
    if tag:
        module = tag_semantics(module)
    return module
