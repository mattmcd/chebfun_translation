import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadPyodide } from "pyodide";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..", "..");
const htmlPath = path.join(repoRoot, "demo", "chebfun_nd_playground.html");
const full1dPath = path.join(repoRoot, "demo", "chebfun_full1d.zip");
const ndPath = path.join(repoRoot, "demo", "chebfun_nd.zip");

function extractNdPayloads(html) {
  const zipMatch = html.match(/const WORKSPACE_ZIP_B64 = "([A-Za-z0-9+/=]+)";/);
  if (!zipMatch) {
    throw new Error("Could not extract WORKSPACE_ZIP_B64 from demo/chebfun_nd_playground.html");
  }
  const exMatch = html.match(/const EXAMPLES = (\[.*?\]);\n/s);
  if (!exMatch) {
    throw new Error("Could not extract EXAMPLES JSON from demo/chebfun_nd_playground.html");
  }
  return {
    zipB64: zipMatch[1],
    examples: JSON.parse(exMatch[1]),
  };
}

function renderTemplate(tpl, sliders) {
  const values = {};
  for (const s of sliders || []) {
    values[s.name] = s.value;
  }
  return tpl.replace(/\{\{(\w+)\}\}/g, (_, k) => String(values[k] ?? ""));
}

async function main() {
  for (const p of [htmlPath, full1dPath, ndPath]) {
    if (!fs.existsSync(p)) {
      throw new Error(`Missing built ND playground artifact: ${p}`);
    }
  }

  const html = fs.readFileSync(htmlPath, "utf8");
  for (const ph of ["__WORKSPACE_ZIP_B64__", "__EXAMPLES_JSON__", "__FULL1D_ASSET__", "__ND_ASSET__"]) {
    if (html.includes(ph)) {
      throw new Error(`Unreplaced template placeholder ${ph} in demo/chebfun_nd_playground.html`);
    }
  }

  const { zipB64, examples } = extractNdPayloads(html);
  if (examples.length < 10) {
    throw new Error(`Expected at least 10 curated ND examples, found ${examples.length}`);
  }
  console.log(
    `[Bundle] chebfun_nd_playground.html (${(fs.statSync(htmlPath).size / 1024).toFixed(1)} KB), ` +
      `chebfun_nd.zip (${(fs.statSync(ndPath).size / 1024).toFixed(1)} KB), examples=${examples.length}`,
  );

  const pyodide = await loadPyodide();
  await pyodide.loadPackage(["numpy", "scipy", "pyyaml"]);

  pyodide.globals.set("zip_b64", zipB64);
  pyodide.globals.set("full1d_b64", fs.readFileSync(full1dPath).toString("base64"));
  pyodide.globals.set("nd_b64", fs.readFileSync(ndPath).toString("base64"));

  const mountRaw = await pyodide.runPythonAsync(`
import base64, io, sys, zipfile
raw = base64.b64decode(zip_b64)
with zipfile.ZipFile(io.BytesIO(raw)) as zf:
    zf.extractall("/workspace")
if "/workspace" not in sys.path:
    sys.path.insert(0, "/workspace")
import chebfun_playground_runtime as _playground
r1 = _playground.load_full1d_overlay(full1d_b64)
r2 = _playground.load_nd_overlay(nd_b64)
r2
`);
  const mountRes = JSON.parse(mountRaw);
  if (!mountRes.ok || !mountRes.nd_loaded) {
    throw new Error(`Failed to mount ND overlay in Pyodide WASM: ${mountRaw}`);
  }
  const versions = mountRes.versions || {};
  for (const pkg of ["chebfun-pyodide-runner", "chebfun-target", "chebfun-nd", "matlab-runtime-numpy"]) {
    if (!versions[pkg]) {
      throw new Error(`Missing version entry for '${pkg}' in get_component_versions()`);
    }
  }
  console.log(`[Pyodide ND Mount] OK versions=${JSON.stringify(versions)}`);

  let passed = 0;
  for (const ex of examples) {
    const code = renderTemplate(ex.matlab, ex.sliders);
    pyodide.globals.set("_code", code);
    const raw = await pyodide.runPythonAsync("_playground.run_matlab(_code, enable_3d=True)");
    const res = JSON.parse(raw);
    if (!res.ok) {
      throw new Error(`[ND WASM] Example '${ex.id}' failed:\n${res.error}`);
    }
    if (!res.generated_python || res.generated_python.length < 20) {
      throw new Error(`[ND WASM] Example '${ex.id}' missing generated Python`);
    }
    if (!ex.allow_empty_plot) {
      if (!Array.isArray(res.figures) || res.figures.length === 0) {
        throw new Error(`[ND WASM] Example '${ex.id}' produced no figures`);
      }
      const traces = res.figures[0].data || [];
      if (traces.length === 0) {
        throw new Error(`[ND WASM] Example '${ex.id}' produced empty traces`);
      }
      const traceTypes = traces.map((t) => t.type).join(",");
      console.log(
        `[Pyodide ND] ${ex.id.padEnd(26)} OK  traces=[${traceTypes}]  elapsed=${res.elapsed_ms}ms`,
      );
    } else {
      console.log(
        `[Pyodide ND] ${ex.id.padEnd(26)} OK  (scratchpad)  elapsed=${res.elapsed_ms}ms`,
      );
    }
    passed += 1;
  }

  console.log(`All ${passed}/${examples.length} ND Pyodide WASM examples PASSED.`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
