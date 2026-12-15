import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadPyodide } from "pyodide";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..", "..");
const htmlPath = path.join(repoRoot, "demo", "chebfun_playground.html");

function extractPlaygroundPayloads(html) {
  const zipMatch = html.match(/const WORKSPACE_ZIP_B64 = "([A-Za-z0-9+/=]+)";/);
  if (!zipMatch) {
    throw new Error("Could not extract WORKSPACE_ZIP_B64 from demo/chebfun_playground.html");
  }
  const exMatch = html.match(/const EXAMPLES = (\[.*?\]);\n/s);
  if (!exMatch) {
    throw new Error("Could not extract EXAMPLES JSON from demo/chebfun_playground.html");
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
  if (!fs.existsSync(htmlPath)) {
    throw new Error(`Missing built demo HTML at ${htmlPath}`);
  }
  const html = fs.readFileSync(htmlPath, "utf8");
  if (html.includes("__WORKSPACE_ZIP_B64__") || html.includes("__EXAMPLES_JSON__")) {
    throw new Error("Unreplaced template placeholders found in demo/chebfun_playground.html");
  }

  const { zipB64, examples } = extractPlaygroundPayloads(html);
  if (examples.length < 9) {
    throw new Error(`Expected at least 9 curated examples, found ${examples.length}`);
  }

  const pyodide = await loadPyodide();
  await pyodide.loadPackage(["numpy", "scipy", "pyyaml"]);

  pyodide.globals.set("zip_b64", zipB64);
  await pyodide.runPythonAsync(`
import base64, io, sys, zipfile
raw = base64.b64decode(zip_b64)
with zipfile.ZipFile(io.BytesIO(raw)) as zf:
    zf.extractall("/workspace")
if "/workspace" not in sys.path:
    sys.path.insert(0, "/workspace")
import chebfun_playground_runtime as _playground
`);

  let matlabCount = 0;
  let yamlCount = 0;

  for (const ex of examples) {
    const matlabCode = renderTemplate(ex.matlab, ex.sliders);
    pyodide.globals.set("_code", matlabCode);
    const mRaw = await pyodide.runPythonAsync("_playground.run_matlab(_code)");
    const mRes = JSON.parse(mRaw);
    if (!mRes.ok) {
      throw new Error(`Pyodide MATLAB example '${ex.id}' failed:\n${mRes.error}`);
    }
    if (!Array.isArray(mRes.figures) || mRes.figures.length === 0) {
      throw new Error(`Pyodide MATLAB example '${ex.id}' produced no figures`);
    }
    const traces = mRes.figures[0].data || [];
    if (traces.length === 0 || !traces[0].x || traces[0].x.length === 0) {
      throw new Error(`Pyodide MATLAB example '${ex.id}' produced empty plot trace`);
    }
    if (!mRes.generated_python || mRes.generated_python.length < 20) {
      throw new Error(`Pyodide MATLAB example '${ex.id}' missing generated Python`);
    }
    matlabCount += 1;
    console.log(
      `[Pyodide MATLAB] ${ex.id.padEnd(25)} OK  traces=${traces.length}  elapsed=${mRes.elapsed_ms}ms`,
    );

    if (ex.yaml) {
      const yamlText = renderTemplate(ex.yaml, ex.sliders);
      pyodide.globals.set("_yaml", yamlText);
      const yRaw = await pyodide.runPythonAsync("_playground.run_yaml_ode(_yaml)");
      const yRes = JSON.parse(yRaw);
      if (!yRes.ok) {
        throw new Error(`Pyodide YAML example '${ex.id}' failed:\n${yRes.error}`);
      }
      if (!Array.isArray(yRes.figures) || yRes.figures.length === 0) {
        throw new Error(`Pyodide YAML example '${ex.id}' produced no figures`);
      }
      yamlCount += 1;
      console.log(
        `[Pyodide YAML  ] ${ex.id.padEnd(25)} OK  elapsed=${yRes.elapsed_ms}ms`,
      );
    }
  }

  console.log(
    `Pyodide playground verification PASSED (${matlabCount} MATLAB + ${yamlCount} YAML examples).`,
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
