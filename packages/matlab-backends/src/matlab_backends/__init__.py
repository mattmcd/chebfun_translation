"""Target code-generation backends for ``matlab-ir``."""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Any

from matlab_backends._version import __version__
from matlab_backends.numpy_visitor import (
    NumpyBackendVisitor,
    emit_module,
    translate_file,
    translate_source,
)

if TYPE_CHECKING:
    from matlab_backends.class_emitter import emit_class_package, ensure_lazy_helper
    from matlab_backends.jax_visitor import (
        JaxBackendVisitor,
        emit_jax_module,
        translate_file_jax,
        translate_source_jax,
    )
    from matlab_backends.manifest import (
        ManifestReport,
        TranslationManifest,
        load_manifest,
        run_manifest,
    )

_LAZY_ATTRS: dict[str, tuple[str, str]] = {
    "JaxBackendVisitor": ("matlab_backends.jax_visitor", "JaxBackendVisitor"),
    "ManifestReport": ("matlab_backends.manifest", "ManifestReport"),
    "TranslationManifest": ("matlab_backends.manifest", "TranslationManifest"),
    "emit_class_package": ("matlab_backends.class_emitter", "emit_class_package"),
    "emit_jax_module": ("matlab_backends.jax_visitor", "emit_jax_module"),
    "ensure_lazy_helper": ("matlab_backends.class_emitter", "ensure_lazy_helper"),
    "load_manifest": ("matlab_backends.manifest", "load_manifest"),
    "run_manifest": ("matlab_backends.manifest", "run_manifest"),
    "translate_file_jax": ("matlab_backends.jax_visitor", "translate_file_jax"),
    "translate_source_jax": ("matlab_backends.jax_visitor", "translate_source_jax"),
}


def __getattr__(name: str) -> Any:
    if name in _LAZY_ATTRS:
        mod_name, attr_name = _LAZY_ATTRS[name]
        mod = importlib.import_module(mod_name)
        val = getattr(mod, attr_name)
        globals()[name] = val
        return val
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)


__all__ = [
    "JaxBackendVisitor",
    "ManifestReport",
    "NumpyBackendVisitor",
    "TranslationManifest",
    "__version__",
    "emit_class_package",
    "emit_jax_module",
    "emit_module",
    "ensure_lazy_helper",
    "load_manifest",
    "run_manifest",
    "translate_file",
    "translate_file_jax",
    "translate_source",
    "translate_source_jax",
]
