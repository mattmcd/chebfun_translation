"""Declarative YAML loader for External Mathematical DSL ODE specifications."""

from __future__ import annotations

import ast
import math
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any, Literal, cast

import numpy as np
import yaml

from chebfun_dsl.ast_nodes import (
    BoundaryCondition,
    DiffOp,
    DiffTerm,
    Domain,
    EigenvalueProblem,
    NonlinearODEProblem,
    ODEProblem,
)

_ALLOWED_FUNCS: frozenset[str] = frozenset(
    {"sin", "cos", "tan", "exp", "log", "sqrt", "abs", "sinh", "cosh", "tanh"}
)


def _eval_math_ast(node: ast.AST, env: Mapping[str, Any], xp: Any) -> Any:
    if isinstance(node, ast.Expression):
        return _eval_math_ast(node.body, env, xp)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.Name):
        if node.id in env:
            return env[node.id]
        if node.id == "pi":
            return math.pi
        msg = f"Unknown symbol in YAML math expression: {node.id!r}"
        raise ValueError(msg)
    if isinstance(node, ast.UnaryOp):
        val = _eval_math_ast(node.operand, env, xp)
        if isinstance(node.op, ast.UAdd):
            return +val
        if isinstance(node.op, ast.USub):
            return -val
        msg = f"Unsupported unary operator in YAML expression: {type(node.op).__name__}"
        raise ValueError(msg)
    if isinstance(node, ast.BinOp):
        left = _eval_math_ast(node.left, env, xp)
        right = _eval_math_ast(node.right, env, xp)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            return left / right
        if isinstance(node.op, ast.Pow):
            return left**right
        msg = f"Unsupported binary operator in YAML expression: {type(node.op).__name__}"
        raise ValueError(msg)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        fn_name = node.func.id
        if fn_name not in _ALLOWED_FUNCS:
            msg = f"Disallowed function in YAML math expression: {fn_name!r}"
            raise ValueError(msg)
        args = [_eval_math_ast(a, env, xp) for a in node.args]
        return getattr(xp, fn_name)(*args)
    msg = f"Unsupported syntax in YAML math expression: {ast.dump(node)}"
    raise ValueError(msg)


def _compile_expr(expr: Any, params: Mapping[str, Any]) -> Any:
    """Compile a YAML scalar or math expression string into a constant or callable ``f(x)``."""
    if isinstance(expr, (int, float)):
        return float(expr)
    if not isinstance(expr, str):
        return expr

    tree = ast.parse(expr.strip(), mode="eval")
    used_names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    if "x" not in used_names:
        return _eval_math_ast(tree, params, np)

    def _fn(x: Any) -> Any:
        # Use jax.numpy automatically when x is a JAX tracer/array
        xp: Any = np
        if type(x).__module__.startswith("jax"):
            import jax.numpy as jnp

            xp = jnp
        env = dict(params)
        env["x"] = x
        return _eval_math_ast(tree, env, xp)

    return _fn


def _compile_nonlinear_residual(
    expr: str, params: Mapping[str, Any]
) -> Callable[[Any, Any, Any, Any, Any], Any]:
    """Compile a YAML nonlinear ODE residual expression in ``(x, u, du, d2u)``."""
    tree = ast.parse(expr.strip(), mode="eval")

    def _res_fn(x: Any, u: Any, du: Any, d2u: Any, xp: Any = np) -> Any:
        env: dict[str, Any] = dict(params)
        env["x"] = x
        env["u"] = u
        env["du"] = du
        env["d2u"] = d2u
        return _eval_math_ast(tree, env, xp)

    return _res_fn


def _parse_bcs(
    raw_bcs: Any, merged_params: Mapping[str, Any]
) -> tuple[BoundaryCondition, ...]:
    bcs: list[BoundaryCondition] = []
    for bc in raw_bcs or []:
        at_raw = bc["at"]
        at: Literal["left", "right"] | float = (
            at_raw if at_raw in ("left", "right") else float(at_raw)
        )
        kind = str(bc.get("kind", "dirichlet")).lower()
        val = _compile_expr(bc.get("value", 0.0), merged_params)
        if kind == "dirichlet":
            bcs.append(BoundaryCondition.dirichlet(at, val))
        elif kind == "neumann":
            bcs.append(BoundaryCondition.neumann(at, val))
        elif kind == "robin":
            alpha = _compile_expr(bc.get("alpha", 1.0), merged_params)
            beta = _compile_expr(bc.get("beta", 0.0), merged_params)
            bcs.append(BoundaryCondition.robin(at, alpha=alpha, beta=beta, value=val))
        else:
            msg = f"Unsupported boundary condition kind: {kind!r}"
            raise ValueError(msg)
    return tuple(bcs)


def load_ode_yaml(
    source: str | Path,
    *,
    params: Mapping[str, Any] | None = None,
) -> ODEProblem | NonlinearODEProblem | EigenvalueProblem:
    """Load an ``ODEProblem``, ``NonlinearODEProblem``, or ``EigenvalueProblem`` from YAML.

    Supported ``kind`` values:
      - ``linear`` (default): linear BVP ``L[u] = rhs`` with ``operator`` + ``rhs`` + ``bcs``.
      - ``nonlinear_bvp``: nonlinear BVP ``residual(x, u, du, d2u) = 0`` with ``residual``
        and ``bcs``.
      - ``eigenvalue``: differential eigenproblem ``L[u] = lambda * B[u]`` with ``operator``,
        optional ``rhs_operator``, ``bcs``, ``k``, and ``which``.
    """
    raw_text = source.read_text(encoding="utf-8") if isinstance(source, Path) else source
    doc = yaml.safe_load(raw_text)
    if not isinstance(doc, Mapping):
        msg = "Expected YAML mapping at root of ODE specification"
        raise ValueError(msg)

    merged_params: dict[str, Any] = {}
    for k_name, v_val in dict(doc.get("params", {}) or {}).items():
        merged_params[str(k_name)] = v_val
    if params:
        merged_params.update(params)

    dom_vals = doc["domain"]
    domain = Domain(float(dom_vals[0]), float(dom_vals[1]))
    bcs = _parse_bcs(doc.get("bcs", []), merged_params)
    name = str(doc.get("name", "ode"))
    kind = str(doc.get("kind", "linear")).lower()

    if kind in ("nonlinear", "nonlinear_bvp"):
        res_expr = str(doc["residual"])
        init_spec = _compile_expr(doc.get("init", 0.0), merged_params)
        return NonlinearODEProblem(
            domain=domain,
            residual=_compile_nonlinear_residual(res_expr, merged_params),
            bcs=bcs,
            init=init_spec,
            max_order=int(doc.get("max_order", 2)),
            name=name,
        )

    terms = tuple(
        DiffTerm(
            order=int(t["order"]),
            coeff=_compile_expr(t.get("coeff", 1.0), merged_params),
        )
        for t in doc["operator"]
    )
    operator = DiffOp(domain=domain, terms=terms)

    if kind in ("eigenvalue", "eigs"):
        rhs_op: DiffOp | None = None
        if doc.get("rhs_operator"):
            rhs_terms = tuple(
                DiffTerm(
                    order=int(t["order"]),
                    coeff=_compile_expr(t.get("coeff", 1.0), merged_params),
                )
                for t in doc["rhs_operator"]
            )
            rhs_op = DiffOp(domain=domain, terms=rhs_terms)
        which_raw = str(doc.get("which", "SM")).upper()
        if which_raw not in ("SM", "SR", "LR"):
            msg = f"Unsupported eigenvalue 'which' selector: {which_raw!r}"
            raise ValueError(msg)
        which = cast(Literal["SM", "SR", "LR"], which_raw)
        return EigenvalueProblem(
            domain=domain,
            operator=operator,
            bcs=bcs,
            rhs_operator=rhs_op,
            k=int(doc.get("k", 6)),
            which=which,
            name=name,
        )

    rhs = _compile_expr(doc.get("rhs", 0.0), merged_params)
    return ODEProblem(
        domain=domain,
        operator=operator,
        rhs=rhs,
        bcs=bcs,
        name=name,
    )


def _eval_coeff_at_nodes(coeff: Any, x: Any, xp: Any) -> Any:
    if callable(coeff):
        val = coeff(x)
        arr = xp.asarray(val)
        if arr.ndim == 0 or arr.size == 1:
            return xp.full_like(x, arr.reshape(-1)[0])
        return arr.reshape(x.shape)
    return xp.full(x.shape, coeff, dtype=xp.float64)


__all__: list[str] = ["Callable", "_eval_coeff_at_nodes", "load_ode_yaml"]
