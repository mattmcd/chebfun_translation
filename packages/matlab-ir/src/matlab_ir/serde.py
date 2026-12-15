"""Lossless JSON serialization and deserialization for ``matlab-ir`` nodes."""

from __future__ import annotations

import json
from dataclasses import fields, is_dataclass
from typing import Any

from matlab_ir.nodes import NODE_TYPES, Module

TYPE_KEY = "$type"


def ir_to_dict(value: Any) -> Any:
    """Convert an IR node (or nested tuple/primitive) into a JSON-compatible object."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, tuple):
        return [ir_to_dict(item) for item in value]
    if is_dataclass(value) and not isinstance(value, type):
        out: dict[str, Any] = {TYPE_KEY: type(value).__name__}
        for field in fields(value):
            out[field.name] = ir_to_dict(getattr(value, field.name))
        return out
    msg = f"Unsupported value for IR serialization: {type(value).__name__}"
    raise TypeError(msg)


def ir_from_dict(value: Any) -> Any:
    """Reconstruct immutable IR nodes from a JSON-compatible object produced by ``ir_to_dict``."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, list):
        return tuple(ir_from_dict(item) for item in value)
    if isinstance(value, dict):
        type_name = value.get(TYPE_KEY)
        if not isinstance(type_name, str) or type_name not in NODE_TYPES:
            msg = f"Unknown or missing IR node {TYPE_KEY!r}: {type_name!r}"
            raise ValueError(msg)
        cls = NODE_TYPES[type_name]
        kwargs = {k: ir_from_dict(v) for k, v in value.items() if k != TYPE_KEY}
        return cls(**kwargs)
    msg = f"Unsupported JSON value during IR deserialization: {type(value).__name__}"
    raise TypeError(msg)


def ir_to_json(node: Any, *, indent: int | None = None) -> str:
    """Serialize any IR node to a JSON string."""
    return json.dumps(ir_to_dict(node), indent=indent)


def ir_from_json(payload: str) -> Any:
    """Deserialize a JSON string back into immutable IR nodes."""
    return ir_from_dict(json.loads(payload))


def module_from_json(payload: str) -> Module:
    """Deserialize a JSON string and verify the root node is a ``Module``."""
    node = ir_from_json(payload)
    if not isinstance(node, Module):
        msg = f"Expected root Module node, got {type(node).__name__}"
        raise TypeError(msg)
    return node
