"""Filesystem path resolution helpers for the MATLAB oracle."""

from __future__ import annotations

from pathlib import Path


def find_repo_root(start: Path | None = None) -> Path:
    """Walk upwards from *start* to locate the monorepo root containing ``vendor/chebfun``."""
    origin = (start or Path(__file__)).resolve()
    candidates = [origin, *origin.parents]
    for candidate in candidates:
        if (candidate / "vendor" / "chebfun").is_dir() and (candidate / "pyproject.toml").is_file():
            return candidate
    msg = f"Could not locate repository root containing vendor/chebfun from {origin}"
    raise FileNotFoundError(msg)


def get_chebfun_root(repo_root: Path | None = None) -> Path:
    """Return the resolved path to the ``vendor/chebfun`` git submodule."""
    root = repo_root.resolve() if repo_root is not None else find_repo_root()
    chebfun_dir = root / "vendor" / "chebfun"
    if not chebfun_dir.is_dir():
        msg = f"Chebfun submodule directory not found at {chebfun_dir}"
        raise FileNotFoundError(msg)
    return chebfun_dir


def get_matlab_scripts_dir() -> Path:
    """Return the path to bundled MATLAB helper scripts in ``packages/matlab-oracle/matlab``."""
    # packages/matlab-oracle/src/matlab_oracle/paths.py -> packages/matlab-oracle/matlab
    package_root = Path(__file__).resolve().parents[2]
    matlab_dir = package_root / "matlab"
    if not matlab_dir.is_dir():
        msg = f"MATLAB helper script directory not found at {matlab_dir}"
        raise FileNotFoundError(msg)
    return matlab_dir
