#!/usr/bin/env python3
"""Translate Chebfun classes, root functions, and test suites from a declarative YAML manifest."""

from __future__ import annotations

import argparse
from pathlib import Path

from matlab_backends import load_manifest, run_manifest


def main() -> None:
    repo_root = Path(__file__).resolve().parents[3]
    default_manifest = repo_root / "packages" / "matlab-backends" / "manifests" / "chebfun_m7.yaml"

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=default_manifest,
        help=f"Path to YAML/JSON translation manifest (default: {default_manifest})",
    )
    parser.add_argument(
        "--no-tests",
        action="store_true",
        help="Skip translating test suites listed in the manifest.",
    )
    args = parser.parse_args()

    manifest = load_manifest(args.manifest, repo_root=repo_root)
    print(f"Running translation manifest '{manifest.name}' from {args.manifest} ...")
    report = run_manifest(manifest, translate_tests=not args.no_tests, verbose=True)
    print(
        f"Done: {report.classes_translated} classes, "
        f"{report.root_functions_translated} root functions, "
        f"{report.tests_translated} tests ({report.files_written} files written)."
    )


if __name__ == "__main__":
    main()
