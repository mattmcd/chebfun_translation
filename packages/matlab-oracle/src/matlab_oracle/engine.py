"""MATLAB R2026a Engine session management for the Chebfun oracle."""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
from types import TracebackType
from typing import Any

from matlab_oracle.discovery import ChebfunTestSpec
from matlab_oracle.paths import get_chebfun_root, get_matlab_scripts_dir
from matlab_oracle.runner import ChebfunTestResult, result_from_matlab_struct

MATLAB_STARTUP_OPTIONS = "-nodesktop -nosplash"


class MatlabEngineUnavailableError(RuntimeError):
    """Raised when ``matlabengine`` is not installed or cannot start MATLAB."""


class MatlabOracleSession:
    """Managed MATLAB Engine session configured with ``vendor/chebfun`` on path."""

    def __init__(
        self,
        *,
        chebfun_root: Path | None = None,
        scripts_dir: Path | None = None,
        startup_options: str = MATLAB_STARTUP_OPTIONS,
    ) -> None:
        self._chebfun_root = (chebfun_root or get_chebfun_root()).resolve()
        self._scripts_dir = (scripts_dir or get_matlab_scripts_dir()).resolve()
        self._startup_options = startup_options
        self._eng: Any | None = None
        self._matlab_version: str | None = None

    def start(self) -> MatlabOracleSession:
        """Start MATLAB Engine and prepend ``vendor/chebfun`` and helper scripts to path."""
        if self._eng is not None:
            return self

        try:
            import matlab.engine
        except ImportError as exc:
            msg = (
                "matlabengine is not installed. Sync with the matlab group "
                "(`uv sync --all-packages`) on a machine with MATLAB R2026a installed."
            )
            raise MatlabEngineUnavailableError(msg) from exc

        try:
            eng: Any = matlab.engine.start_matlab(self._startup_options)
        except Exception as exc:
            msg = f"Failed to start MATLAB Engine with options {self._startup_options!r}: {exc}"
            raise MatlabEngineUnavailableError(msg) from exc

        try:
            # Always prepend vendor/chebfun so it takes precedence over any MATLAB Add-On install.
            eng.addpath(str(self._chebfun_root), "-begin", nargout=0)
            eng.addpath(str(self._scripts_dir), "-begin", nargout=0)

            active_root = Path(str(eng.chebfunroot())).resolve()
            if active_root != self._chebfun_root:
                msg = (
                    f"chebfunroot() resolved to {active_root}, expected submodule "
                    f"{self._chebfun_root}"
                )
                raise RuntimeError(msg)

            self._matlab_version = str(eng.version())
        except Exception:
            eng.quit()
            raise

        self._eng = eng
        return self

    @property
    def eng(self) -> Any:
        """Return the underlying MATLAB Engine handle."""
        if self._eng is None:
            msg = "MATLAB Engine session has not been started. Call start() first."
            raise RuntimeError(msg)
        return self._eng

    @property
    def chebfun_root(self) -> Path:
        return self._chebfun_root

    @property
    def matlab_version(self) -> str:
        if self._matlab_version is None:
            msg = "MATLAB Engine session has not been started. Call start() first."
            raise RuntimeError(msg)
        return self._matlab_version

    def run_test(self, spec: ChebfunTestSpec) -> ChebfunTestResult:
        """Invoke a single Chebfun test file in MATLAB and return its structured result."""
        raw: Mapping[str, Any] = self.eng.run_chebfun_test(str(spec.path), nargout=1)
        return result_from_matlab_struct(spec, raw)

    def run_smoke(self) -> dict[str, Any]:
        """Run the baseline ``smoke_chebfun.m`` script via the MATLAB Engine."""
        raw: Mapping[str, Any] = self.eng.smoke_chebfun(str(self._chebfun_root), nargout=1)
        return dict(raw)

    def close(self) -> None:
        """Shut down the MATLAB Engine session cleanly."""
        if self._eng is not None:
            try:
                self._eng.quit()
            finally:
                self._eng = None

    def __enter__(self) -> MatlabOracleSession:
        return self.start()

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.close()
