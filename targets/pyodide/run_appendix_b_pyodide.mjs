import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadPyodide } from "pyodide";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..", "..");
const htmlPath = path.join(repoRoot, "demo", "chebfun_playground.html");
const overlayPath = path.join(repoRoot, "demo", "chebfun_full1d.zip");
const scoreboardPath = path.join(repoRoot, "doc", "llm", "appendix_b_scoreboard.json");

// Representative 14-example Appendix B subset covering all 7 Exploring ODEs categories
const SUBSET_IDS = [
  "ex001", "ex003", // 1. Linear BVPs & ultraS
  "ex020", "ex021", // 2. Piecewise, Jumps & Splitting
  "ex031", "ex034", // 3. Periodic BVPs & trigspec
  "ex041", "ex043", // 4. Nonlinear BVPs (@adchebfun Newton)
  "ex062", "ex064", // 5. IVPs (@treeVar + solve_ivp)
  "ex077", "ex078", // 6. Eigenvalues (eigs)
  "ex091", "ex094", // 7. Integral constraints & Volterra integro-differential
];

function extractLiteZip(html) {
  const zipMatch = html.match(/const WORKSPACE_ZIP_B64 = "([A-Za-z0-9+/=]+)";/);
  if (!zipMatch) {
    throw new Error("Could not extract WORKSPACE_ZIP_B64 from demo/chebfun_playground.html");
  }
  return zipMatch[1];
}

async function main() {
  if (!fs.existsSync(htmlPath) || !fs.existsSync(overlayPath)) {
    throw new Error("Build demo/chebfun_playground.html and demo/chebfun_full1d.zip first");
  }
  const scoreboard = JSON.parse(fs.readFileSync(scoreboardPath, "utf8"));
  const refById = new Map(scoreboard.results.map((r) => [r.ex_id, r]));

  const pyodide = await loadPyodide();
  await pyodide.loadPackage(["numpy", "scipy", "pyyaml"]);

  // Mount lite + full1d overlay (exact shipped full1d bundle, zero vendor/chebfun access)
  const liteZipB64 = extractLiteZip(fs.readFileSync(htmlPath, "utf8"));
  const overlayB64 = fs.readFileSync(overlayPath).toString("base64");
  pyodide.globals.set("lite_b64", liteZipB64);
  pyodide.globals.set("overlay_b64", overlayB64);

  const corpusDir = path.join(repoRoot, "targets", "chebfun", "tests", "exploring_odes");
  pyodide.FS.mkdirTree("/corpus_pkg/exploring_odes");
  pyodide.FS.mount(
    pyodide.FS.filesystems.NODEFS,
    { root: corpusDir },
    "/corpus_pkg/exploring_odes",
  );

  await pyodide.runPythonAsync(`
import base64, io, json, sys, time, zipfile
from pathlib import Path
import numpy as np

for b64 in (lite_b64, overlay_b64):
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(b64))) as zf:
        zf.extractall("/workspace")
if "/workspace" not in sys.path:
    sys.path.insert(0, "/workspace")
if "/corpus_pkg" not in sys.path:
    sys.path.insert(0, "/corpus_pkg")

import chebfun_playground_runtime as _playground
assert _playground.get_loaded_profile() == "full1d"

import matlab_runtime_numpy as ml
import chebfun_target.prefs as prefs
import chebfun_target.translated as tr
from matlab_ir import MatlabClassInfo, MatlabSymbolTable, lower_source
from matlab_backends.numpy_visitor import NumpyBackendVisitor
from exploring_odes.corpus import APPENDIX_B_EXAMPLES

_EX_MAP = {ex.ex_id: ex for ex in APPENDIX_B_EXAMPLES}

# Build self-contained translated Chebfun v5 execution context purely from /workspace
_tr_dir = Path("/workspace/chebfun_target/translated")
_class_names = frozenset(tr._CLASSES) | frozenset({"chebpref", "chebfunpref", "cheboppref"})
_root_funcs = frozenset(
    p.stem for p in _tr_dir.glob("*.py") if not p.name.startswith("_")
)
_base_ns = {
    "ml": ml,
    "chebpref": prefs.chebpref,
    "chebfunpref": prefs.chebfunpref,
    "cheboppref": prefs.cheboppref,
}
_class_infos = {}
_class_methods = set()
for _c in sorted(tr._CLASSES):
    _cmod = __import__(f"chebfun_target.translated.{_c}", fromlist=[_c])
    _cls = getattr(_cmod, _c)
    _base_ns[_c] = _cls
    _mset = frozenset(a for a in dir(_cls) if not a.startswith("_"))
    _class_methods.update(_mset)
    _class_infos[_c] = MatlabClassInfo(name=_c, methods=_mset)
for _c_pref in ("chebpref", "chebfunpref", "cheboppref"):
    _cls_p = _base_ns[_c_pref]
    _mset = frozenset(a for a in dir(_cls_p) if not a.startswith("_"))
    _class_methods.update(_mset)
    _class_infos[_c_pref] = MatlabClassInfo(name=_c_pref, methods=_mset)
for _f in sorted(_root_funcs):
    _mod = __import__(f"chebfun_target.translated.{_f}", fromlist=[_f])
    if hasattr(_mod, _f):
        _base_ns[_f] = getattr(_mod, _f)

_sym_table = MatlabSymbolTable(classes=_class_infos, workspace_functions=set(_root_funcs))

def _run_pyodide_appendix_b(ex_id):
    ex = _EX_MAP[ex_id]
    prefs.chebfunpref.setDefaults("factory")
    prefs.cheboppref.setDefaults("factory")
    t0 = time.perf_counter()
    try:
        wrapped = f"function out = run_{ex.ex_id}()\\n{ex.matlab_code}\\nend\\n"
        mod = lower_source(wrapped, symbol_table=_sym_table, source_path=f"{ex.ex_id}.m")
        py_src = NumpyBackendVisitor(
            class_names=_class_names,
            class_method_names=frozenset(_class_methods),
            external_func_names=_root_funcs,
        ).emit(mod)
        ns = dict(_base_ns)
        exec(compile(py_src, f"<{ex.ex_id}>", "exec"), ns)
        raw = ns[f"run_{ex.ex_id}"]()
        arr = np.asarray(ml.ml_array(raw)).ravel(order="F")
        if np.iscomplexobj(arr):
            if np.all(np.abs(arr.imag) < 1e-10):
                arr = arr.real
            else:
                vals = []
                for z in arr:
                    vals.append(float(np.real(z)))
                    vals.append(float(np.imag(z)))
                return json.dumps({"status": "pass", "values": vals, "duration": time.perf_counter() - t0, "error": "", "title": ex.title})
        vals = [float(v) for v in arr.astype(np.float64)]
        return json.dumps({"status": "pass", "values": vals, "duration": time.perf_counter() - t0, "error": "", "title": ex.title})
    except Exception as exc:
        import traceback
        return json.dumps({"status": "error", "values": [], "duration": time.perf_counter() - t0, "error": f"{type(exc).__name__}: {exc}\\n{traceback.format_exc()}", "title": ex.title})
`);

  let passed = 0;
  for (const exId of SUBSET_IDS) {
    const ref = refById.get(exId);
    if (!ref || !Array.isArray(ref.matlab_values)) {
      throw new Error(`Missing MATLAB reference values for ${exId} in appendix_b_scoreboard.json`);
    }
    pyodide.globals.set("_ex_id", exId);
    const outJson = await pyodide.runPythonAsync("_run_pyodide_appendix_b(_ex_id)");
    const res = JSON.parse(outJson);
    if (res.status !== "pass") {
      throw new Error(`Pyodide Appendix B ${exId} (${res.title}) failed:\n${res.error}`);
    }
    const refVals = ref.matlab_values;
    if (res.values.length !== refVals.length) {
      throw new Error(`Length mismatch on ${exId}: got ${res.values.length}, expected ${refVals.length}`);
    }
    let maxErr = 0;
    for (let i = 0; i < refVals.length; i += 1) {
      const diff = Math.abs(res.values[i] - refVals[i]);
      const tol = 1e-4 + 1e-4 * Math.abs(refVals[i]);
      if (diff > maxErr) maxErr = diff;
      if (!Number.isFinite(diff) || diff > tol) {
        throw new Error(
          `Numerical mismatch on ${exId}[${i}]: Pyodide=${res.values[i]} vs MATLAB=${refVals[i]} (diff=${diff})`,
        );
      }
    }
    passed += 1;
    console.log(
      `[Pyodide Appendix B] ${exId}  PASS  max_err=${maxErr.toExponential(2)}  time=${res.duration.toFixed(2)}s  ${res.title}`,
    );
  }

  console.log(
    `Pyodide Appendix B full1d verification PASSED (${passed}/${SUBSET_IDS.length} across all 7 categories).`,
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
