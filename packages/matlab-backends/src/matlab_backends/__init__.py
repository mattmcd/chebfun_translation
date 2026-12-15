"""Target code-generation backends for ``matlab-ir``."""

from matlab_backends.numpy_visitor import (
    NumpyBackendVisitor,
    emit_module,
    translate_file,
    translate_source,
)

__all__ = [
    "NumpyBackendVisitor",
    "emit_module",
    "translate_file",
    "translate_source",
]
