"""Corpus-wide parser test over every ``.m`` file in ``vendor/chebfun``."""

from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pytest

from matlab_antlr import parse_file


def _find_chebfun_root() -> Path:
    origin = Path(__file__).resolve()
    for candidate in (origin, *origin.parents):
        chebfun_dir = candidate / "vendor" / "chebfun"
        if chebfun_dir.is_dir():
            return chebfun_dir
    msg = f"Could not locate vendor/chebfun from {origin}"
    raise FileNotFoundError(msg)


def _parse_one(path_str: str) -> tuple[str, list[str]]:
    result = parse_file(path_str)
    if result.ok:
        return (path_str, [])
    return (path_str, [err.format() for err in result.errors])


def test_chebfun_corpus_parses_100_percent() -> None:
    chebfun_root = _find_chebfun_root()
    m_files = sorted(chebfun_root.rglob("*.m"))
    assert len(m_files) > 3000, f"Expected full Chebfun corpus, found only {len(m_files)} .m files"

    max_workers = min(os.cpu_count() or 4, 8)
    failures: list[tuple[str, list[str]]] = []

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        for path_str, errors in executor.map(_parse_one, (str(p) for p in m_files), chunksize=32):
            if errors:
                rel = str(Path(path_str).relative_to(chebfun_root))
                failures.append((rel, errors))

    if failures:
        total = len(m_files)
        passed = total - len(failures)
        rate = 100.0 * passed / total
        preview_lines = [
            f"Chebfun corpus parse rate: {passed}/{total} ({rate:.2f}%), "
            f"{len(failures)} file(s) failed:"
        ]
        for rel, errs in failures[:40]:
            preview_lines.append(f"  - {rel}: {errs[0]}")
        if len(failures) > 40:
            preview_lines.append(f"  ... and {len(failures) - 40} more failing file(s)")
        pytest.fail("\n".join(preview_lines))
