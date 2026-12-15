#!/usr/bin/env python3
"""Translate the Phase 4 1D Chebyshev vertical slice of Chebfun to Python/NumPy."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from matlab_backends import translate_file
from matlab_ir import MatlabSymbolTable


@dataclass(frozen=True, slots=True)
class TranslationTarget:
    src_rel: str
    dst_rel: str
    extra_imports: tuple[str, ...] = ()
    symbol_aliases: tuple[tuple[str, str], ...] = ()


VERTICAL_SLICE_SOURCES: tuple[TranslationTarget, ...] = (
    TranslationTarget(
        src_rel="@chebtech2/quadwts.m",
        dst_rel="src/chebfun_target/translated/chebtech2/quadwts.py",
    ),
    TranslationTarget(
        src_rel="@chebtech2/barywts.m",
        dst_rel="src/chebfun_target/translated/chebtech2/barywts.py",
    ),
    TranslationTarget(
        src_rel="@chebtech2/angles.m",
        dst_rel="src/chebfun_target/translated/chebtech2/angles.py",
    ),
    TranslationTarget(
        src_rel="@chebtech2/chebpts.m",
        dst_rel="src/chebfun_target/translated/chebtech2/chebpts.py",
        extra_imports=(
            "from chebfun_target.translated.chebtech2.angles import angles as _angles",
            "from chebfun_target.translated.chebtech2.barywts import barywts as _barywts",
            "from chebfun_target.translated.chebtech2.quadwts import quadwts as _quadwts",
        ),
        symbol_aliases=(
            ("chebtech2.quadwts", "_quadwts"),
            ("chebtech2.barywts", "_barywts"),
            ("chebtech2.angles", "_angles"),
        ),
    ),
    TranslationTarget(
        src_rel="@chebtech2/vals2coeffs.m",
        dst_rel="src/chebfun_target/translated/chebtech2/vals2coeffs.py",
    ),
    TranslationTarget(
        src_rel="@chebtech2/coeffs2vals.m",
        dst_rel="src/chebfun_target/translated/chebtech2/coeffs2vals.py",
    ),
    TranslationTarget(
        src_rel="@chebtech2/alias.m",
        dst_rel="src/chebfun_target/translated/chebtech2/alias.py",
    ),
    TranslationTarget(
        src_rel="bary.m",
        dst_rel="src/chebfun_target/translated/bary.py",
        extra_imports=(
            "from chebfun_target.translated.chebtech2.barywts import barywts as _barywts",
            "from chebfun_target.translated.chebtech2.chebpts import chebpts as _chebpts",
        ),
        symbol_aliases=(
            ("chebtech2.chebpts", "_chebpts"),
            ("chebtech2.barywts", "_barywts"),
        ),
    ),
    TranslationTarget(
        src_rel="@chebtech2/bary.m",
        dst_rel="src/chebfun_target/translated/chebtech2/bary.py",
        extra_imports=(
            "from chebfun_target.translated.bary import bary as _bary_core",
            "from chebfun_target.translated.chebtech2.barywts import barywts as _barywts",
            "from chebfun_target.translated.chebtech2.chebpts import chebpts as _chebpts",
        ),
        symbol_aliases=(
            ("chebtech2.chebpts", "_chebpts"),
            ("chebtech2.barywts", "_barywts"),
            ("bary", "_bary_core"),
        ),
    ),
    TranslationTarget(
        src_rel="standardChop.m",
        dst_rel="src/chebfun_target/translated/standardChop.py",
        extra_imports=(
            "def _default_chebfunpref() -> Any:",
            "    return ml.MatlabStruct(chebfuneps=ml.eps)",
        ),
        symbol_aliases=(("chebfunpref", "_default_chebfunpref()"),),
    ),
    TranslationTarget(
        src_rel="@chebtech/clenshaw.m",
        dst_rel="src/chebfun_target/translated/chebtech/clenshaw.py",
    ),
    TranslationTarget(
        src_rel="@chebtech/prolong.m",
        dst_rel="src/chebfun_target/translated/chebtech/prolong.py",
    ),
    TranslationTarget(
        src_rel="@chebtech/diff.m",
        dst_rel="src/chebfun_target/translated/chebtech/diff.py",
    ),
    TranslationTarget(
        src_rel="@chebtech/cumsum.m",
        dst_rel="src/chebfun_target/translated/chebtech/cumsum.py",
        extra_imports=(
            "def simplify(obj: Any) -> Any:",
            "    return obj.simplify()",
            "def get(obj: Any, prop: Any) -> Any:",
            "    return obj.get(prop)",
        ),
    ),
    TranslationTarget(
        src_rel="@chebtech/sum.m",
        dst_rel="src/chebfun_target/translated/chebtech/sum.py",
    ),
    TranslationTarget(
        src_rel="@chebtech/plus.m",
        dst_rel="src/chebfun_target/translated/chebtech/plus.py",
        extra_imports=(
            "from chebfun_target.translated.chebtech.prolong import prolong",
            "def vscale(obj: Any) -> Any:",
            "    return obj.vscale()",
        ),
    ),
    TranslationTarget(
        src_rel="@chebtech/minus.m",
        dst_rel="src/chebfun_target/translated/chebtech/minus.py",
        extra_imports=(
            "from chebfun_target.translated.chebtech.plus import plus",
            "def uminus(obj: Any) -> Any:",
            "    return ml.ml_neg(obj)",
        ),
    ),
    TranslationTarget(
        src_rel="@chebtech/times.m",
        dst_rel="src/chebfun_target/translated/chebtech/times.py",
        extra_imports=(
            "def simplify(obj: Any) -> Any:",
            "    return obj.simplify()",
        ),
    ),
)

VERTICAL_SLICE_TESTS: tuple[TranslationTarget, ...] = (
    TranslationTarget(
        src_rel="tests/chebtech2/test_chebpts.m",
        dst_rel="tests/translated/test_chebpts.py",
        extra_imports=("from chebfun_target import chebtech2",),
    ),
    TranslationTarget(
        src_rel="tests/chebtech2/test_vals2coeffs.m",
        dst_rel="tests/translated/test_vals2coeffs.py",
        extra_imports=("from chebfun_target import chebtech2",),
    ),
    TranslationTarget(
        src_rel="tests/chebtech2/test_alias.m",
        dst_rel="tests/translated/test_alias.py",
        extra_imports=("from chebfun_target import chebtech, chebtech2",),
    ),
)


def main() -> None:
    repo_root = Path(__file__).resolve().parents[3]
    chebfun_root = repo_root / "vendor" / "chebfun"
    target_root = repo_root / "targets" / "chebfun"

    print(f"Building symbol table from {chebfun_root} ...")
    symbol_table = MatlabSymbolTable.from_directories([chebfun_root])

    for spec in (*VERTICAL_SLICE_SOURCES, *VERTICAL_SLICE_TESTS):
        src_path = chebfun_root / spec.src_rel
        dst_path = target_root / spec.dst_rel
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        code = translate_file(
            src_path,
            symbol_table=symbol_table,
            extra_imports=spec.extra_imports,
            symbol_aliases=dict(spec.symbol_aliases),
        )
        dst_path.write_text(code, encoding="utf-8")
        print(f"  Translated {spec.src_rel} -> {dst_path.relative_to(repo_root)}")

    # Ensure package __init__.py files exist in translated subpackages
    for pkg_dir in (
        target_root / "src" / "chebfun_target" / "translated",
        target_root / "src" / "chebfun_target" / "translated" / "chebtech",
        target_root / "src" / "chebfun_target" / "translated" / "chebtech2",
        target_root / "tests" / "translated",
    ):
        init_file = pkg_dir / "__init__.py"
        if not init_file.exists():
            init_file.write_text('"""Auto-translated Chebfun modules."""\n', encoding="utf-8")


if __name__ == "__main__":
    main()
