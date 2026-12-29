"""Pure-Python Chebfun preferences layer (``chebpref``, ``chebfunpref``, ``cheboppref``)."""

from __future__ import annotations

import copy
from typing import Any

import numpy as np

import matlab_runtime_numpy as ml

_TECH_PREF_FACTORY: dict[str, Any] = {
    "chebfuneps": float(2.0**-52),
    "minSamples": 17,
    "maxLength": 2**16 + 1,
    "fixedLength": float("nan"),
    "extrapolate": False,
    "sampleTest": True,
    "refinementFunction": "nested",
    "happinessCheck": "standard",
    "useTurbo": False,
}


def _resolve_tech(val: Any) -> Any:
    if isinstance(val, str):
        low = val.lower()
        if low == "chebtech2":
            from chebfun_target.translated.chebtech2._class import chebtech2

            return chebtech2
        if low == "chebtech1":
            from chebfun_target.translated.chebtech1._class import chebtech1

            return chebtech1
        if low == "trigtech":
            from chebfun_target.translated.trigtech._class import trigtech

            return trigtech
    return val


def _normalize_pref_value(key: str, val: Any) -> Any:
    if key == "tech":
        return _resolve_tech(val)
    if key in ("splitting", "blowup", "enableDeltaFunctions", "extrapolate", "sampleTest"):
        if isinstance(val, str):
            low = val.lower()
            if low == "on":
                return True
            if low == "off":
                return False
        if isinstance(val, np.ndarray) and val.size == 1:
            return bool(val.reshape(-1)[0])
    return val


def _default_tech_cls() -> Any:
    from chebfun_target.translated.chebtech2._class import chebtech2

    return chebtech2


def _default_happiness_check() -> Any:
    from chebfun_target.translated.chebtech._class import chebtech

    cls: Any = chebtech
    return cls.standardCheck


def _default_ivp_solver() -> Any:
    from chebfun_target.translated.chebfun._class import chebfun

    cls: Any = chebfun
    return cls.ode113


def _resolve_discretization(val: Any) -> Any:
    if isinstance(val, str):
        low = val.lower()
        if low in ("ultraspherical", "ultras"):
            from chebfun_target.translated.ultraS._class import ultraS

            return ultraS
        if low in ("chebcolloc2", "collocation", "colloc2"):
            from chebfun_target.translated.chebcolloc2._class import chebcolloc2

            return chebcolloc2
        if low in ("chebcolloc1", "colloc1"):
            from chebfun_target.translated.chebcolloc1._class import chebcolloc1

            return chebcolloc1
        if low in ("trigcolloc", "periodic"):
            from chebfun_target.translated.trigcolloc._class import trigcolloc

            return trigcolloc
        if low == "trigspec":
            from chebfun_target.translated.trigspec._class import trigspec

            return trigspec
    return val


def _resolve_ivp_solver(val: Any) -> Any:
    name: str | None = None
    if isinstance(val, str):
        low = val.lower()
        if low in ("ode113", "ode15s", "ode45", "ode78", "ode89"):
            name = low
    elif callable(val):
        fn_name = getattr(val, "__name__", "")
        if fn_name in ("ode113", "ode15s", "ode45", "ode78", "ode89"):
            # Only remap bare runtime ode* handles (not already chebfun.ode*)
            mod = getattr(val, "__module__", "")
            if "chebfun_target.translated.chebfun" not in mod:
                name = fn_name
    if name is not None:
        from chebfun_target.translated.chebfun._class import chebfun

        return getattr(chebfun, name)
    return val


def _resolve_happiness_check(val: Any) -> Any:
    if isinstance(val, str):
        low = val.lower()
        mapping = {
            "standard": "standardCheck",
            "standardcheck": "standardCheck",
            "classic": "classicCheck",
            "classiccheck": "classicCheck",
            "plateau": "plateauCheck",
            "plateaucheck": "plateauCheck",
            "strict": "strictCheck",
            "strictcheck": "strictCheck",
            "loose": "looseCheck",
            "loosecheck": "looseCheck",
            "happiness": "happinessCheck",
            "happinesscheck": "happinessCheck",
            "linopv4": "linopV4Check",
            "linopv4check": "linopV4Check",
        }
        if low in mapping:
            from chebfun_target.translated.chebtech._class import chebtech

            return getattr(chebtech, mapping[low])
    return val


class chebpref(ml.MatlabObject):
    """Base preferences container matching MATLAB ``@chebpref`` semantics."""

    _defaults: dict[str, Any] = {}

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        data = copy.deepcopy(self._factory_dict())
        for k, v in self._defaults.items():
            data[k] = copy.deepcopy(v)
        self._apply_args(data, args, kwargs)
        object.__setattr__(self, "_pref_dict", data)

    @classmethod
    def _factory_dict(cls) -> dict[str, Any]:
        return {}

    def _apply_args(
        self,
        data: dict[str, Any],
        args: tuple[Any, ...],
        kwargs: dict[str, Any],
    ) -> None:
        i = 0
        while i < len(args):
            arg = args[i]
            if isinstance(arg, chebpref):
                data.update(copy.deepcopy(arg.to_dict()))
                i += 1
            elif isinstance(arg, ml.MatlabStruct):
                data.update(copy.deepcopy(arg.to_dict()))
                i += 1
            elif isinstance(arg, dict):
                data.update(copy.deepcopy(arg))
                i += 1
            elif isinstance(arg, str) and i + 1 < len(args):
                key = arg
                val = _normalize_pref_value(key, args[i + 1])
                if key in data or key not in _TECH_PREF_FACTORY:
                    data[key] = val
                elif isinstance(data.get("techPrefs"), ml.MatlabStruct):
                    setattr(data["techPrefs"], key, val)
                else:
                    data[key] = val
                i += 2
            else:
                i += 1
        for k, v in kwargs.items():
            val = _normalize_pref_value(k, v)
            if k in data or k not in _TECH_PREF_FACTORY:
                data[k] = val
            elif isinstance(data.get("techPrefs"), ml.MatlabStruct):
                setattr(data["techPrefs"], k, val)
            else:
                data[k] = val

    def to_dict(self) -> dict[str, Any]:
        d: dict[str, Any] = object.__getattribute__(self, "_pref_dict")
        return d

    def __getattr__(self, name: str) -> Any:
        d: dict[str, Any] = object.__getattribute__(self, "_pref_dict")
        if name in d:
            return d[name]
        tp = d.get("techPrefs")
        if isinstance(tp, ml.MatlabStruct) and name in tp:
            return getattr(tp, name)
        if name in _TECH_PREF_FACTORY:
            return _TECH_PREF_FACTORY[name]
        msg = f"{type(self).__name__} has no preference {name!r}"
        raise AttributeError(msg)

    def __setattr__(self, name: str, value: Any) -> None:
        d: dict[str, Any] = object.__getattribute__(self, "_pref_dict")
        val = _normalize_pref_value(name, value)
        if name in d or name not in _TECH_PREF_FACTORY:
            d[name] = val
        else:
            tp = d.get("techPrefs")
            if isinstance(tp, ml.MatlabStruct):
                setattr(tp, name, val)
            else:
                d[name] = val

    def copy(self) -> Any:
        cls = type(self)
        new_obj = object.__new__(cls)
        object.__setattr__(new_obj, "_pref_dict", copy.deepcopy(self.to_dict()))
        return new_obj

    @classmethod
    def getFactoryDefaults(cls) -> Any:
        return cls()

    @classmethod
    def setDefaults(cls, *args: Any, **kwargs: Any) -> None:
        if len(args) == 1 and isinstance(args[0], str) and args[0].lower() == "factory":
            cls._defaults = {}
            return
        cur = cls(*args, **kwargs)
        cls._defaults = copy.deepcopy(cur.to_dict())


class chebfunpref(chebpref):
    """Chebfun preferences matching Chebfun v5 ``@chebfunpref`` defaults."""

    _defaults: dict[str, Any] = {}

    @classmethod
    def _factory_dict(cls) -> dict[str, Any]:
        return {
            "domain": np.array([[-1.0, 1.0]], dtype=np.float64),
            "splitting": False,
            "splitPrefs": ml.MatlabStruct(
                splitLength=160,
                splitMaxLength=6000,
            ),
            "blowup": False,
            "blowupPrefs": ml.MatlabStruct(
                exponentTol=1.1e-11,
                maxPoleOrder=20,
                defaultSingType="pole",
            ),
            "enableDeltaFunctions": False,
            "deltaPrefs": ml.MatlabStruct(
                deltaTol=1e-11,
                proximityTol=1e-11,
            ),
            "enableFunqui": False,
            "tech": _default_tech_cls(),
            "techPrefs": ml.MatlabStruct(**_TECH_PREF_FACTORY),
            "cheb2Prefs": ml.MatlabStruct(
                chebfun2eps=float(2.0**-52),
                maxRank=513,
                sampleTest=1,
            ),
            "cheb3Prefs": ml.MatlabStruct(
                constructor="chebfun3f",
                chebfun3eps=float(2.0**-52),
                maxRank=128,
                sampleTest=1,
            ),
        }

    @staticmethod
    def mergePrefs(pref1: Any, pref2: Any) -> ml.MatlabStruct:
        """Merge two preference structs (``pref2`` overrides ``pref1``)."""
        return chebfunpref.mergeTechPrefs(pref1, pref2)

    @staticmethod
    def mergeTechPrefs(pref1: Any, pref2: Any) -> ml.MatlabStruct:
        """Merge two tech-preference structs (``pref2`` overrides ``pref1``)."""
        out = pref1.copy() if isinstance(pref1, ml.MatlabStruct) else ml.MatlabStruct()
        if isinstance(pref2, ml.MatlabStruct):
            for k in pref2.keys():
                setattr(out, k, getattr(pref2, k))
        elif isinstance(pref2, chebpref):
            for k, v in pref2.to_dict().items():
                setattr(out, k, v)
        elif isinstance(pref2, dict):
            for k, v in pref2.items():
                setattr(out, str(k), v)
        return out


class cheboppref(chebpref):
    """Chebop ODE solver preferences matching Chebfun v5 ``@cheboppref`` defaults."""

    _defaults: dict[str, Any] = {}

    @classmethod
    def _factory_dict(cls) -> dict[str, Any]:
        eps = float(2.0**-52)
        return {
            "bvpTol": 5e-13,
            "domain": np.array([[-1.0, 1.0]], dtype=np.float64),
            "discretization": "values",
            "scale": float("nan"),
            "damping": 1,
            "display": "off",
            "happinessCheck": _default_happiness_check(),
            "ivpAbsTol": 1e5 * eps,
            "ivpRelTol": 100.0 * eps,
            "ivpRestartSolver": True,
            "ivpSolver": _default_ivp_solver(),
            "lambdaMin": 1e-6,
            "maxDimension": 4096,
            "maxIter": 25,
            "minDimension": 32,
            "plotting": "off",
            "vectorize": True,
        }

    def __setattr__(self, name: str, value: Any) -> None:
        if name == "discretization":
            value = _resolve_discretization(value)
        elif name == "ivpSolver":
            value = _resolve_ivp_solver(value)
        elif name == "happinessCheck":
            value = _resolve_happiness_check(value)
        super().__setattr__(name, value)

    def _apply_args(
        self,
        data: dict[str, Any],
        args: tuple[Any, ...],
        kwargs: dict[str, Any],
    ) -> None:
        super()._apply_args(data, args, kwargs)
        if "discretization" in data:
            data["discretization"] = _resolve_discretization(data["discretization"])
        if "ivpSolver" in data:
            data["ivpSolver"] = _resolve_ivp_solver(data["ivpSolver"])
        if "happinessCheck" in data:
            data["happinessCheck"] = _resolve_happiness_check(data["happinessCheck"])

    @staticmethod
    def parseDiscretization(val: Any) -> Any:
        return _resolve_discretization(val)

    @staticmethod
    def parseIVPsolver(val: Any) -> Any:
        return _resolve_ivp_solver(val)

    @staticmethod
    def parseHappinessCheck(val: Any) -> Any:
        return _resolve_happiness_check(val)
