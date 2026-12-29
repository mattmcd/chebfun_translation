"""Automated verification of per-component Semantic Versioning consistency."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]


def test_all_component_versions_are_valid_and_synchronized() -> None:
    scripts_dir = str(REPO_ROOT / "scripts")
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import check_versions

    components, errors = check_versions.validate_component_versions(REPO_ROOT)
    assert not errors, "Version check errors:\n" + "\n".join(errors)
    names = {c.name for c in components}
    expected = {
        "matlab-antlr",
        "matlab-ir",
        "matlab-backends",
        "matlab-runtime-numpy",
        "matlab-oracle",
        "chebfun-dsl",
        "chebfun-target",
        "chebfun-nd",
        "chebfun-pyodide-runner",
    }
    assert expected.issubset(names), f"Missing expected components: {expected - names}"

    # Verify live Python imports match declared manifest versions
    for comp in components:
        if comp.import_name is None:
            continue
        mod = importlib.import_module(comp.import_name)
        assert getattr(mod, "__version__", None) == comp.manifest_version, (
            f"{comp.import_name}.__version__ does not match {comp.manifest_relpath}"
        )


def test_semver_validator_rejects_malformed_strings() -> None:
    scripts_dir = str(REPO_ROOT / "scripts")
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import check_versions

    assert check_versions.is_valid_semver("1.0.0")
    assert check_versions.is_valid_semver("0.9.0")
    assert check_versions.is_valid_semver("0.1.0-alpha.1+build.42")
    assert not check_versions.is_valid_semver("0.1")
    assert not check_versions.is_valid_semver("v1.0.0")
    assert not check_versions.is_valid_semver("01.0.0")
    assert not check_versions.is_valid_semver("1.0.0.0")
