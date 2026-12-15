#!/usr/bin/env python3
"""Compile MatlabLexer.g4 and MatlabParser.g4 into src/matlab_antlr/generated/."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ANTLR_VERSION = "4.13.2"
ANTLR_JAR_NAME = f"antlr-{ANTLR_VERSION}-complete.jar"
ANTLR_DOWNLOAD_URL = f"https://www.antlr.org/download/{ANTLR_JAR_NAME}"


def find_or_download_antlr_jar() -> Path:
    """Locate the ANTLR4 complete jar, downloading it to the user cache if absent."""
    env_jar = os.environ.get("ANTLR4_JAR")
    if env_jar:
        jar_path = Path(env_jar).expanduser().resolve()
        if not jar_path.is_file():
            msg = f"ANTLR4_JAR points to a non-existent file: {jar_path}"
            raise FileNotFoundError(msg)
        return jar_path

    cache_dir = Path.home() / ".cache" / "matlab-antlr"
    jar_path = cache_dir / ANTLR_JAR_NAME
    if jar_path.is_file():
        return jar_path

    cache_dir.mkdir(parents=True, exist_ok=True)
    tmp_path = jar_path.with_suffix(".jar.tmp")
    print(f"Downloading {ANTLR_DOWNLOAD_URL} -> {jar_path}")
    urllib.request.urlretrieve(ANTLR_DOWNLOAD_URL, tmp_path)
    tmp_path.replace(jar_path)
    return jar_path


def generate_parser() -> None:
    """Invoke ANTLR4 to generate Python3 lexer, parser, listener, and visitor."""
    package_dir = Path(__file__).resolve().parents[1]
    grammar_dir = package_dir / "grammar"
    out_dir = package_dir / "src" / "matlab_antlr" / "generated"

    lexer_g4 = grammar_dir / "MatlabLexer.g4"
    parser_g4 = grammar_dir / "MatlabParser.g4"
    for grammar_file in (lexer_g4, parser_g4):
        if not grammar_file.is_file():
            msg = f"Missing grammar file: {grammar_file}"
            raise FileNotFoundError(msg)

    java_bin = shutil.which("java")
    if java_bin is None:
        msg = "Java runtime ('java') not found on PATH; required to run ANTLR4 code generation."
        raise RuntimeError(msg)

    jar_path = find_or_download_antlr_jar()

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        java_bin,
        "-Xmx1024m",
        "-jar",
        str(jar_path),
        "-Dlanguage=Python3",
        "-visitor",
        "-listener",
        "-encoding",
        "UTF-8",
        "-o",
        str(out_dir),
        str(lexer_g4),
        str(parser_g4),
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)

    # ANTLR4 writes output mirroring the input path when given absolute paths; flatten if needed.
    generated_files = [
        *out_dir.rglob("Matlab*.py"),
        *out_dir.rglob("Matlab*.tokens"),
        *out_dir.rglob("Matlab*.interp"),
    ]
    for gen_file in generated_files:
        target = out_dir / gen_file.name
        if gen_file != target:
            shutil.move(str(gen_file), str(target))

    # Remove any empty nested directories created by ANTLR4 path mirroring.
    for child in list(out_dir.iterdir()):
        if child.is_dir():
            shutil.rmtree(child)

    init_file = out_dir / "__init__.py"
    init_file.write_text(
        '"""ANTLR4-generated MATLAB lexer, parser, listener, and visitor."""\n',
        encoding="utf-8",
    )
    base_shim = out_dir / "MatlabLexerBase.py"
    base_shim.write_text(
        '"""Re-export MatlabLexerBase for ANTLR4-generated relative imports."""\n'
        "\n"
        "from matlab_antlr.lexer_base import MatlabLexerBase\n"
        "\n"
        '__all__ = ["MatlabLexerBase"]\n',
        encoding="utf-8",
    )
    print(f"Generated ANTLR4 Python parser in {out_dir}")


if __name__ == "__main__":
    try:
        generate_parser()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
