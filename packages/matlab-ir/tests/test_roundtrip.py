"""IR -> JSON -> IR round-trip verification over the Phase 3 Chebfun vertical slice."""

from __future__ import annotations

from dataclasses import fields, is_dataclass
from pathlib import Path
from typing import Any

from matlab_ir import (
    AmbiguousAccess,
    MatlabSymbolTable,
    ir_to_json,
    lower_file,
    module_from_json,
)

CORE_CHEBFUN_FILES: tuple[str, ...] = (
    "chebfun.m",
    "constructor.m",
    "diff.m",
    "sum.m",
    "plus.m",
    "minus.m",
    "times.m",
    "feval.m",
)


def _has_ambiguous_access(node: Any) -> bool:
    if isinstance(node, AmbiguousAccess):
        return True
    if isinstance(node, tuple):
        return any(_has_ambiguous_access(item) for item in node)
    if is_dataclass(node) and not isinstance(node, type):
        return any(_has_ambiguous_access(getattr(node, f.name)) for f in fields(node))
    return False


def _vertical_slice_files(chebfun_root: Path) -> list[Path]:
    chebtech_files = sorted((chebfun_root / "@chebtech").glob("*.m"))
    chebtech2_files = sorted((chebfun_root / "@chebtech2").glob("*.m"))
    chebfun_core = [chebfun_root / "@chebfun" / name for name in CORE_CHEBFUN_FILES]
    return [*chebtech_files, *chebtech2_files, *chebfun_core]


def test_vertical_slice_ir_json_roundtrip(
    chebfun_root: Path,
    chebfun_symbol_table: MatlabSymbolTable,
) -> None:
    files = _vertical_slice_files(chebfun_root)
    assert len(files) >= 100

    for path in files:
        assert path.is_file(), f"Missing vertical slice file: {path}"
        mod = lower_file(path, symbol_table=chebfun_symbol_table)
        assert not _has_ambiguous_access(mod), f"Unresolved AmbiguousAccess in {path}"

        payload = ir_to_json(mod)
        reconstructed = module_from_json(payload)
        assert reconstructed == mod, f"JSON round-trip mismatch for {path}"
