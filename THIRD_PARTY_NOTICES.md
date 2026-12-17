# Third-Party Notices, Attributions, and Trademarks

## Trademarks & Non-Affiliation Disclaimer

- **MATLAB** is a registered trademark of **The MathWorks, Inc.**
- **Chebfun** is copyright **The Chancellor, Masters and Scholars of the University of Oxford, and the Chebfun Developers** and is distributed under the 3-Clause BSD License (see below).
- **Non-Affiliation:** This project has no current association with **The MathWorks, Inc.** or the **University of Oxford**, and is not endorsed by, sponsored by, or affiliated with either entity.

---

## Chebfun (3-Clause BSD License)

This repository includes the upstream Chebfun MATLAB codebase as an unmodified git submodule under `vendor/chebfun/` (source: https://github.com/chebfun/chebfun) and contains mechanically translated Python source code derived from Chebfun MATLAB files under `targets/chebfun/src/chebfun_target/translated/` (and bundled in `demo/chebfun_playground.html` and `demo/chebfun_full1d.zip`).

In accordance with `vendor/chebfun/LICENSE.txt`, the Chebfun copyright notice, conditions, and disclaimer are reproduced verbatim below:

```text
Copyright (c) 2017, The Chancellor, Masters and Scholars of the University 
of Oxford, and the Chebfun Developers. All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:
    * Redistributions of source code must retain the above copyright
      notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
    * Neither the name of the University of Oxford nor the names of its 
      contributors may be used to endorse or promote products derived from 
      this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR 
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

---

## ANTLR4 MATLAB Grammar Note

The ANTLR4 MATLAB lexer and parser grammars in `packages/matlab-antlr/grammar/MatlabLexer.g4` and `packages/matlab-antlr/grammar/MatlabParser.g4` were written fresh as a fast, SLL-friendly ANTLR4 grammar for this project, initially inspired by the community ANTLR4 MATLAB grammar at https://github.com/antlr/grammars-v4/tree/master/matlab (BSD-licensed).

Key extensions implemented beyond the community `grammars-v4` MATLAB grammar include:
- Full modern MATLAB OOP syntax (`classdef`, `properties`, `methods`, `events`, `enumeration` blocks, class and member attribute lists, and multiple inheritance via `< Super1 & Super2`).
- Superclass method dispatch (`method@Superclass(obj, ...)`), package/meta-class references (`?pkg.Class`), and dotted function handles (`@class.method`).
- Anonymous function handles (`@(x, u) ...`), cell arrays (`{...}`), cell indexing, and `~` ignored outputs.
- Context-sensitive lexer handling for conjugate transpose (`'`) vs. single-quoted character vectors, `...` line continuations, and command-syntax statements (`hold on`, `grid on`, `warning off`).

Together these achieve a **100% parse rate across all 3,435 `.m` files** in `vendor/chebfun`.

---

## Browser Playground Runtime Dependencies

The standalone browser playground (`demo/chebfun_playground.html`) loads the following open-source libraries at runtime via CDN:
- **Pyodide** (Mozilla Public License 2.0) — Python/NumPy/SciPy/PyYAML in WebAssembly (https://pyodide.org)
- **Plotly.js** (MIT License) — interactive client-side plotting (https://plotly.com/javascript/)
- **ANTLR4 Python Runtime** (3-Clause BSD License) — bundled in the workspace archive (https://www.antlr.org)
