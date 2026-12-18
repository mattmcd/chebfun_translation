# Original Project Prompt — MATLAB and Chebfun

> This is the slightly modified original prompt given to Gemini 4 Neon within Google AI Pro in mid-December 2026, whose output became [IMPLEMENTATION_PLAN.md](../IMPLEMENTATION_PLAN.md). For the project overview and the tools built from this prompt, see [README.md](../README.md) and [SUMMARY.md](../SUMMARY.md).

---

# MATLAB and Chebfun
There is an extensive body of 3rd party MATLAB code for scientific and numerical computation. It would be useful
to create a tool chain for translating this into other languages such as Python using NumPy, JAX,
PyTorch etc to enable use online in Pyodide or as part of an AI model. 

Taking as a concrete example Nick Trefethen's group Chebfun www.chebfun.org we have:

* A MATLAB codebase including tests at https://github.com/chebfun/chebfun
* Extensive documentation https://www.chebfun.org/docs/guide/
* A book by Nick Trefethen 'Exploring ODEs' https://people.maths.ox.ac.uk/trefethen/Exploring.pdf that makes use of the
  chebfun library and documents the algorithm development in Appendix A
* A partial ANTLR4 parser for MATLAB https://github.com/antlr/grammars-v4/tree/master/matlab although this lacks the
  class syntax used in the chebfun library
* A local install of MATLAB 2026a that can be used to run the MATLAB code and tests
* The MATLAB Engine https://pypi.org/project/matlabengine/ to call MATLAB from within Python although some wrapping of
  code on the Python side is required

## Initial Thoughts on an Implementation

Proposed implementation: ANTLR4 translation of the codebase and tests, using multiple target tree visitors to target
different languages and deployment environments

* create a monorepo for the reference MATLAB code and tests, ANTLR4 code, visitor code and tests
* Start by checking that the MATLAB tests all parse when called from MATLAB R2026a
* Create a translator to wrap the test code so that all tests pass when calling the MATLAB tests from Python using the
  MATLAB Engine
* Create an ANTLR4 lexer and parser for the MATLAB code, iterating until it is able to parse the full reference codebase
  and tests. This may be useful enough to separate out as a PyPi install in its own right.
* Create Python visitor using NumPy that translates the MATLAB code into an internal Python DSL to output a python
  version of the codebase. The translated tests need to run against this in Python.
* Extract an external DSL representing the MATLAB codebase concepts, perhaps along the lines of Disciplined Convex
  Programming https://dcp.stanford.edu/rules. Reviewing 'Exploring ODEs' and coming up with a more natural mathematical
  notation may be useful.
* Create other visitors for either the MATLAB code or external DSL produced in previous point, targeting different
  deployment environments such as Pyodide or JAX.

## Initial Prompt

Taking the role of an experienced Python developer review the plan above and offer guidance on the repo structure and
package management needed to start. Also provide guidance on the feasibility of the plan and the proposed steps,
identifying any potential issues. You should not need to review the linked websites at this point, but they can be used
in output assuming this is a pattern we would want to repeat for other MATLAB codebases. Produce output plan in a form
that can be cut and paste into a Markdown file for use by an implementation AI agent, probably Gemini 4 Neon, or
multiple smaller independent Markdown files for use with Gemini 4 Hydrogen.
