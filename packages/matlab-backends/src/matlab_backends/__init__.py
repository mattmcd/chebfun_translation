"""Target code-generation backends for ``matlab-ir``."""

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
from matlab_backends.numpy_visitor import (
    NumpyBackendVisitor,
    emit_module,
    translate_file,
    translate_source,
)

__all__ = [
    "JaxBackendVisitor",
    "ManifestReport",
    "NumpyBackendVisitor",
    "TranslationManifest",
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
