"""Pure-Python shim for MATLAB Chebfun ``+cheb`` namespace utilities (``cheb.xyz``, etc.)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml


class _ChebNamespace:
    """MATLAB ``+cheb`` package shim exposing coordinate constructors and gallery functions."""

    @property
    def x(self) -> Any:
        from chebfun_target.translated.chebfun._class import chebfun

        return chebfun(lambda x: x)

    @property
    def xy(self) -> Any:
        from chebfun_nd.translated.chebfun2._class import chebfun2

        return (chebfun2(lambda x, y: x), chebfun2(lambda x, y: y))

    @property
    def xyz(self) -> Any:
        from chebfun_nd.translated.chebfun3._class import chebfun3

        return (
            chebfun3(lambda x, y, z: x),
            chebfun3(lambda x, y, z: y),
            chebfun3(lambda x, y, z: z),
        )

    @property
    def xydisk(self) -> Any:
        from chebfun_nd.translated.diskfun._class import diskfun

        return (diskfun(lambda x, y: x), diskfun(lambda x, y: y))

    @property
    def xyzsphere(self) -> Any:
        from chebfun_nd.translated.spherefun._class import spherefun

        return (
            spherefun(lambda x, y, z: x),
            spherefun(lambda x, y, z: y),
            spherefun(lambda x, y, z: z),
        )

    @staticmethod
    def gallery3(name: str = "runge") -> Any:
        """Return selected ``cheb.gallery3(name)`` 3D benchmark functions."""
        from chebfun_nd.translated.chebfun3._class import chebfun3

        key = str(name).lower()
        if key == "runge":

            def fa_runge(x: Any, y: Any, z: Any) -> Any:
                return ml.ml_rdivide(
                    1.0,
                    ml.ml_add(
                        1.0,
                        ml.ml_add(
                            ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)),
                            ml.ml_power(z, 2),
                        ),
                    ),
                )

            f = chebfun3(fa_runge)
            return ml.ml_return(f, fa_runge)
        if key == "aurentz":
            r = 0.6

            def fa_aurentz(x: Any, y: Any, t: Any) -> Any:
                dx = ml.ml_sub(x, ml.ml_mtimes(r, ml.cos(ml.ml_mtimes(ml.pi, t))))
                dy = ml.ml_sub(y, ml.ml_mtimes(r, ml.sin(ml.ml_mtimes(ml.pi, t))))
                return ml.exp(
                    ml.ml_rdivide(
                        ml.ml_neg(ml.ml_add(ml.ml_power(dx, 2), ml.ml_power(dy, 2))),
                        0.1,
                    )
                )

            f = chebfun3(fa_aurentz)
            return ml.ml_return(f, fa_aurentz)
        if key == "rosenbrock":

            def fa_rosenbrock(x: Any, y: Any, z: Any) -> Any:
                return ml.ml_add(
                    ml.ml_add(
                        ml.ml_power(ml.ml_sub(1.0, x), 2),
                        ml.ml_mtimes(100.0, ml.ml_power(ml.ml_sub(y, ml.ml_power(x, 2)), 2)),
                    ),
                    ml.ml_add(
                        ml.ml_power(ml.ml_sub(1.0, y), 2),
                        ml.ml_mtimes(100.0, ml.ml_power(ml.ml_sub(z, ml.ml_power(y, 2)), 2)),
                    ),
                )

            f = chebfun3(fa_rosenbrock)
            return ml.ml_return(f, fa_rosenbrock)
        msg = f"Unsupported cheb.gallery3 function {name!r}"
        raise ml.MatlabError("CHEBFUN:gallery3:unknown", msg)


cheb = _ChebNamespace()
