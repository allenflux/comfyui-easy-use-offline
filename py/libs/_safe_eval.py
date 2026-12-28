"""Strict AST-based safe expression evaluator (no eval/exec/attribute access)."""

from __future__ import annotations

import ast
import math
import operator as _op
from typing import Any, Mapping

_MAX_EXPR_LEN = 1024
_MAX_AST_NODES = 256
_MAX_EXPONENT = 1000
_MAX_STR_RESULT = 65536

_BIN_OPS = {
    ast.Add: _op.add,
    ast.Sub: _op.sub,
    ast.Mult: _op.mul,
    ast.Div: _op.truediv,
    ast.FloorDiv: _op.floordiv,
    ast.Mod: _op.mod,
    ast.Pow: _op.pow,
}

_UNARY_OPS = {
    ast.UAdd: _op.pos,
    ast.USub: _op.neg,
    ast.Not: _op.not_,
}

_CMP_OPS = {
    ast.Eq: _op.eq,
    ast.NotEq: _op.ne,
    ast.Lt: _op.lt,
    ast.LtE: _op.le,
    ast.Gt: _op.gt,
    ast.GtE: _op.ge,
    ast.In: lambda a, b: a in b,
    ast.NotIn: lambda a, b: a not in b,
}

DEFAULT_SAFE_FUNCS = {
    "abs": abs,
    "min": min,
    "max": max,
    "round": round,
    "int": int,
    "float": float,
    "str": str,
    "bool": bool,
    "len": len,
    "pow": pow,
    "ceil": math.ceil,
    "floor": math.floor,
    "sqrt": math.sqrt,
    "exp": math.exp,
    "log": math.log,
    "log10": math.log10,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "asin": math.asin,
    "acos": math.acos,
    "atan": math.atan,
}

DEFAULT_SAFE_CONSTS = {
    "pi": math.pi,
    "e": math.e,
    "True": True,
    "False": False,
    "None": None,
}

_SAFE_STR_METHODS = frozenset({
    "lower", "upper", "strip", "lstrip", "rstrip", "replace",
    "split", "rsplit", "join", "startswith", "endswith",
    "find", "rfind", "count", "title", "capitalize", "zfill",
    "isdigit", "isalpha", "isalnum", "isspace",
})


def _checked_pow(base: Any, exp: Any) -> Any:
    if isinstance(exp, (int, float)) and abs(exp) > _MAX_EXPONENT:
        raise ValueError(f"Exponent magnitude exceeds safe limit ({_MAX_EXPONENT})")
    if isinstance(base, (int, float)) and isinstance(exp, (int, float)):
        if abs(base) > 1e6 and exp > 20:
            raise ValueError("Power base/exponent exceeds safe numeric limit")
    return _op.pow(base, exp)


def _checked_mul(left: Any, right: Any) -> Any:
    if isinstance(left, (str, bytes, list, tuple)) and isinstance(right, int):
        if len(left) * max(right, 0) > _MAX_STR_RESULT:
            raise ValueError("Sequence repetition exceeds safe limit")
    elif isinstance(right, (str, bytes, list, tuple)) and isinstance(left, int):
        if len(right) * max(left, 0) > _MAX_STR_RESULT:
            raise ValueError("Sequence repetition exceeds safe limit")
    return _op.mul(left, right)


def safe_eval_expr(
    expression: str,
    names: Mapping[str, Any] | None = None,
    functions: Mapping[str, Any] | None = None,
    *,
    allow_str_methods: bool = False,
) -> Any:
    if not isinstance(expression, str):
        raise ValueError("Expression must be a string")
    expr = expression.strip()
    if not expr:
        raise ValueError("Expression must not be empty")
    if len(expr) > _MAX_EXPR_LEN:
        raise ValueError(f"Expression length exceeds limit ({_MAX_EXPR_LEN})")

    tree = ast.parse(expr, mode="eval")
    node_count = sum(1 for _ in ast.walk(tree))
    if node_count > _MAX_AST_NODES:
        raise ValueError(f"Expression complexity exceeds limit ({_MAX_AST_NODES} AST nodes)")

    env = dict(DEFAULT_SAFE_CONSTS)
    if names:
        env.update(names)
    funcs = dict(DEFAULT_SAFE_FUNCS)
    if functions is not None:
        funcs = dict(functions)

    def _eval(node: ast.AST) -> Any:
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float, str, bool, type(None))):
                return node.value
            raise ValueError(f"Disallowed literal type: {type(node.value).__name__}")
        if isinstance(node, ast.Name):
            if node.id.startswith("_"):
                raise ValueError(f"Disallowed identifier: {node.id}")
            if node.id in env:
                return env[node.id]
            raise ValueError(f"Unknown variable: {node.id}")
        if isinstance(node, ast.UnaryOp):
            fn = _UNARY_OPS.get(type(node.op))
            if fn is None:
                raise ValueError(f"Disallowed unary operator: {type(node.op).__name__}")
            return fn(_eval(node.operand))
        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type is ast.Pow:
                return _checked_pow(_eval(node.left), _eval(node.right))
            if op_type is ast.Mult:
                return _checked_mul(_eval(node.left), _eval(node.right))
            fn = _BIN_OPS.get(op_type)
            if fn is None:
                raise ValueError(f"Disallowed binary operator: {op_type.__name__}")
            res = fn(_eval(node.left), _eval(node.right))
            if isinstance(res, str) and len(res) > _MAX_STR_RESULT:
                raise ValueError("String result exceeds safe length limit")
            return res
        if isinstance(node, ast.BoolOp):
            if isinstance(node.op, ast.And):
                val: Any = True
                for v in node.values:
                    val = _eval(v)
                    if not val:
                        return val
                return val
            if isinstance(node.op, ast.Or):
                val = False
                for v in node.values:
                    val = _eval(v)
                    if val:
                        return val
                return val
            raise ValueError(f"Disallowed boolean operator: {type(node.op).__name__}")
        if isinstance(node, ast.Compare):
            left = _eval(node.left)
            for op, comp in zip(node.ops, node.comparators):
                fn = _CMP_OPS.get(type(op))
                if fn is None:
                    raise ValueError(f"Disallowed comparison operator: {type(op).__name__}")
                right = _eval(comp)
                if not fn(left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.IfExp):
            return _eval(node.body) if _eval(node.test) else _eval(node.orelse)
        if isinstance(node, ast.Tuple):
            return tuple(_eval(e) for e in node.elts)
        if isinstance(node, ast.List):
            return [_eval(e) for e in node.elts]
        if isinstance(node, ast.Subscript):
            target = _eval(node.value)
            if not isinstance(target, (str, list, tuple, dict)):
                raise ValueError(f"Subscript not allowed on {type(target).__name__}")
            if isinstance(node.slice, ast.Slice):
                sl = slice(
                    _eval(node.slice.lower) if node.slice.lower is not None else None,
                    _eval(node.slice.upper) if node.slice.upper is not None else None,
                    _eval(node.slice.step) if node.slice.step is not None else None,
                )
                return target[sl]
            return target[_eval(node.slice)]
        if isinstance(node, ast.Call):
            if node.keywords:
                raise ValueError("Keyword arguments are not allowed in expressions")
            args = [_eval(a) for a in node.args]
            if isinstance(node.func, ast.Name):
                fname = node.func.id
                if fname.startswith("_") or fname not in funcs:
                    raise ValueError(f"Disallowed function call: {fname}")
                if fname == "pow" and len(args) >= 2:
                    return _checked_pow(args[0], args[1])
                res = funcs[fname](*args)
                if isinstance(res, str) and len(res) > _MAX_STR_RESULT:
                    raise ValueError("String result exceeds safe length limit")
                return res
            if allow_str_methods and isinstance(node.func, ast.Attribute):
                attr = node.func.attr
                if attr.startswith("_") or attr not in _SAFE_STR_METHODS:
                    raise ValueError(f"Disallowed method call: .{attr}")
                obj = _eval(node.func.value)
                if not isinstance(obj, str):
                    raise ValueError("Method calls are only permitted on str values")
                res = getattr(obj, attr)(*args)
                if isinstance(res, str) and len(res) > _MAX_STR_RESULT:
                    raise ValueError("String result exceeds safe length limit")
                return res
            raise ValueError("Unsupported call target in expression")
        raise ValueError(f"Disallowed expression syntax: {type(node).__name__}")

    return _eval(tree)
