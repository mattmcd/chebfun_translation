"""Target code-generation backends for ``matlab-ir``."""

from matlab_backends.jax_visitor import (
    JaxBackendVisitor,
    emit_jax_module,
    translate_file_jax,
    translate_source_jax,
)
from matlab_backends.numpy_visitor import (
    NumpyBackendVisitor,
    emit_module,
    translate_file,
    translate_source,
)

__all__ = [
    "JaxBackendVisitor",
    "NumpyBackendVisitor",
    "emit_jax_module",
    "emit_module",
    "translate_file",
    "translate_file_jax",
    "translate_source",
    "translate_source_jax",
]
