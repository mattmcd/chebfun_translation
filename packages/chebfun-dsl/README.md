# chebfun-dsl

Declarative Python & YAML Mathematical DSL inspired by Disciplined Convex Programming (DCP) and Nick Trefethen's *Exploring ODEs*.

Decouples mathematical intent (`Domain`, `ChebFun`, `DiffOp`, `BoundaryCondition`, `ODEProblem`, `SpectralSolve`) from target execution backends (`numpy` via translated Chebfun kernels and `jax` with end-to-end `jax.grad` sensitivity differentiation).
