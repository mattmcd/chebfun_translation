import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadPyodide } from "pyodide";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..", "..");
const htmlPath = path.join(repoRoot, "demo", "chebfun_playground.html");
const overlayPath = path.join(repoRoot, "demo", "chebfun_full1d.zip");

function extractPlaygroundPayloads(html) {
  const zipMatch = html.match(/const WORKSPACE_ZIP_B64 = "([A-Za-z0-9+/=]+)";/);
  if (!zipMatch) {
    throw new Error("Could not extract WORKSPACE_ZIP_B64 from demo/chebfun_playground.html");
  }
  const exMatch = html.match(/const EXAMPLES = (\[.*?\]);\n/s);
  if (!exMatch) {
    throw new Error("Could not extract EXAMPLES JSON from demo/chebfun_playground.html");
  }
  const profMatch = html.match(/const BUNDLE_PROFILE = "([^"]+)";/);
  return {
    zipB64: zipMatch[1],
    examples: JSON.parse(exMatch[1]),
    profile: profMatch ? profMatch[1] : "lite",
  };
}

function renderTemplate(tpl, sliders) {
  const values = {};
  for (const s of sliders || []) {
    values[s.name] = s.value;
  }
  return tpl.replace(/\{\{(\w+)\}\}/g, (_, k) => String(values[k] ?? ""));
}

async function verifyExample(pyodide, ex, tag) {
  const matlabCode = renderTemplate(ex.matlab, ex.sliders);
  pyodide.globals.set("_code", matlabCode);
  const mRaw = await pyodide.runPythonAsync("_playground.run_matlab(_code)");
  const mRes = JSON.parse(mRaw);
  if (!mRes.ok) {
    throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' failed:\n${mRes.error}`);
  }
  if (!Array.isArray(mRes.figures) || mRes.figures.length === 0) {
    throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' produced no figures`);
  }
  const traces = mRes.figures[0].data || [];
  if (traces.length === 0 || !traces[0].x || traces[0].x.length === 0) {
    throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' produced empty plot trace`);
  }
  if (!mRes.generated_python || mRes.generated_python.length < 20) {
    throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' missing generated Python`);
  }
  console.log(
    `[Pyodide ${tag.padEnd(6)} MATLAB] ${ex.id.padEnd(26)} OK  traces=${traces.length}  elapsed=${mRes.elapsed_ms}ms`,
  );

  let yamlRan = 0;
  if (ex.yaml) {
    const yamlText = renderTemplate(ex.yaml, ex.sliders);
    pyodide.globals.set("_yaml", yamlText);
    const yRaw = await pyodide.runPythonAsync("_playground.run_yaml_ode(_yaml)");
    const yRes = JSON.parse(yRaw);
    if (!yRes.ok) {
      throw new Error(`[${tag}] Pyodide YAML example '${ex.id}' failed:\n${yRes.error}`);
    }
    if (!Array.isArray(yRes.figures) || yRes.figures.length === 0) {
      throw new Error(`[${tag}] Pyodide YAML example '${ex.id}' produced no figures`);
    }
    yamlRan = 1;
    console.log(
      `[Pyodide ${tag.padEnd(6)} YAML  ] ${ex.id.padEnd(26)} OK  elapsed=${yRes.elapsed_ms}ms`,
    );
  }
  return yamlRan;
}

async function main() {
  if (!fs.existsSync(htmlPath)) {
    throw new Error(`Missing built demo HTML at ${htmlPath}`);
  }
  if (!fs.existsSync(overlayPath)) {
    throw new Error(`Missing built full1d overlay archive at ${overlayPath}`);
  }

  const htmlBytes = fs.statSync(htmlPath).size;
  const htmlKb = htmlBytes / 1024;
  if (htmlKb >= 600) {
    throw new Error(`Lite HTML exceeded 600 KB budget: ${htmlKb.toFixed(1)} KB`);
  }
  console.log(`[Bundle] demo/chebfun_playground.html = ${htmlKb.toFixed(1)} KB (< 600 KB budget)`);

  const html = fs.readFileSync(htmlPath, "utf8");
  for (const ph of ["__WORKSPACE_ZIP_B64__", "__EXAMPLES_JSON__", "__BUNDLE_PROFILE__", "__FULL1D_ASSET__"]) {
    if (html.includes(ph)) {
      throw new Error(`Unreplaced template placeholder ${ph} in demo/chebfun_playground.html`);
    }
  }

  const { zipB64, examples, profile } = extractPlaygroundPayloads(html);
  if (profile !== "lite") {
    throw new Error(`Expected default playground profile 'lite', got '${profile}'`);
  }

  const liteExamples = examples.filter((e) => (e.profile || "lite") === "lite");
  const fullExamples = examples.filter((e) => e.profile === "full1d");
  if (liteExamples.length < 11) {
    throw new Error(`Expected at least 11 lite examples, found ${liteExamples.length}`);
  }
  if (fullExamples.length < 4) {
    throw new Error(`Expected at least 4 full1d examples, found ${fullExamples.length}`);
  }

  const pyodide = await loadPyodide();
  await pyodide.loadPackage(["numpy", "scipy", "pyyaml"]);

  pyodide.globals.set("zip_b64", zipB64);
  const initialProfile = await pyodide.runPythonAsync(`
import base64, io, sys, zipfile
raw = base64.b64decode(zip_b64)
with zipfile.ZipFile(io.BytesIO(raw)) as zf:
    zf.extractall("/workspace")
if "/workspace" not in sys.path:
    sys.path.insert(0, "/workspace")
import chebfun_playground_runtime as _playground
_playground.get_loaded_profile()
`);
  if (initialProfile !== "lite") {
    throw new Error(`Expected initial Pyodide profile 'lite', got '${initialProfile}'`);
  }

  // Phase 1: Verify ALL lite curated examples run purely on the < 600 KB lite bundle
  let liteMatlabCount = 0;
  let yamlCount = 0;
  for (const ex of liteExamples) {
    yamlCount += await verifyExample(pyodide, ex, "lite");
    liteMatlabCount += 1;
  }

  // Phase 2: Lazy-load demo/chebfun_full1d.zip on top of lite (exact browser path)
  const overlayB64 = fs.readFileSync(overlayPath).toString("base64");
  pyodide.globals.set("overlay_b64", overlayB64);
  const overlayRaw = await pyodide.runPythonAsync("_playground.load_full1d_overlay(overlay_b64)");
  const overlayRes = JSON.parse(overlayRaw);
  if (!overlayRes.ok || overlayRes.profile !== "full1d") {
    throw new Error(`Failed to mount full1d overlay: ${overlayRaw}`);
  }
  console.log(
    `[Bundle] Mounted chebfun_full1d.zip overlay (${overlayRes.files_extracted} files -> profile=${overlayRes.profile})`,
  );

  // Phase 3: Verify ALL full1d examples + hot-upgraded nonlinear/eigs on full translated v5 stack
  let fullMatlabCount = 0;
  for (const ex of fullExamples) {
    yamlCount += await verifyExample(pyodide, ex, "full1d");
    fullMatlabCount += 1;
  }
  for (const id of ["ode_bratu_nonlinear", "ode_qho_eigs"]) {
    const ex = examples.find((e) => e.id === id);
    if (ex) {
      await verifyExample(pyodide, ex, "v5-upg");
    }
  }

  console.log(
    `Pyodide playground verification PASSED (${liteMatlabCount} lite + ${fullMatlabCount} full1d MATLAB + ${yamlCount} YAML examples).`,
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
