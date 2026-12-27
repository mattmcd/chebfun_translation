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
  if (!ex.allow_empty_plot) {
    if (!Array.isArray(mRes.figures) || mRes.figures.length === 0) {
      throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' produced no figures`);
    }
    const traces = mRes.figures[0].data || [];
    if (traces.length === 0 || !traces[0].x || traces[0].x.length === 0) {
      throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' produced empty plot trace`);
    }
    console.log(
      `[Pyodide ${tag.padEnd(6)} MATLAB] ${ex.id.padEnd(26)} OK  traces=${traces.length}  elapsed=${mRes.elapsed_ms}ms`,
    );
  } else {
    console.log(
      `[Pyodide ${tag.padEnd(6)} MATLAB] ${ex.id.padEnd(26)} OK  (scratchpad)  elapsed=${mRes.elapsed_ms}ms`,
    );
  }
  if (!mRes.generated_python || mRes.generated_python.length < 20) {
    throw new Error(`[${tag}] Pyodide MATLAB example '${ex.id}' missing generated Python`);
  }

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

  // Phase 1b: Verify lite free-variable chebfun('t',[0,1]) and auto-upgrade signal for piecewise ops
  pyodide.globals.set("_code", "t = chebfun('t', [0 1]); plot(sin(2*pi*t))");
  const liteTRes = JSON.parse(await pyodide.runPythonAsync("_playground.run_matlab(_code)"));
  if (!liteTRes.ok || !liteTRes.figures?.length) {
    throw new Error(`[lite] chebfun('t',[0 1]) failed:\n${liteTRes.error}`);
  }
  pyodide.globals.set(
    "_code",
    "t = chebfun('t', [0 4]); g = 10*(abs((t+1)/2 - round((t+1)/2)) < 0.05); plot(g)",
  );
  const liteNeedsRes = JSON.parse(await pyodide.runPythonAsync("_playground.run_matlab(_code)"));
  if (liteNeedsRes.ok || !liteNeedsRes.needs_full1d) {
    throw new Error(
      `[lite] Expected needs_full1d=true for piecewise round/< snippet, got: ${JSON.stringify(liteNeedsRes)}`,
    );
  }
  pyodide.globals.set(
    "_code",
    "N = chebop(0,40); N.lbc = [3; 0];\nN.op = @(t,y) diff(y,2) - 0.2*t*(1-y^2)*diff(y) + y;\ny = N\\0; plot(y)",
  );
  const liteIvpRes = JSON.parse(await pyodide.runPythonAsync("_playground.run_matlab(_code)"));
  if (liteIvpRes.ok || !liteIvpRes.needs_full1d) {
    throw new Error(
      `[lite] Expected needs_full1d=true for time-varying van der Pol IVP, got: ${JSON.stringify(liteIvpRes)}`,
    );
  }
  console.log(
    "[Pyodide lite   AUTO  ] chebfun('t',[0 1]) OK + piecewise & IVP needs_full1d=true verified",
  );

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

  // Phase 4: Verify custom textbook ODE / discontinuous / phase-plane snippets on full1d WASM
  const customChecks = [
    {
      name: "pulsed_ivp_ch2",
      code:
        "L = chebop(0,16); L.op = @(t,y) diff(y) - cos(t) + 10*(y - sin(t));\n" +
        "L.lbc = 0; t = chebfun('t', [0 16]);\n" +
        "g = 10*(abs((t+1)/2 - round((t+1)/2)) < .05);\n" +
        "y = L\\g; plot(y)",
      expectNullJump: false,
    },
    {
      name: "sign_piecewise_jump",
      code: "t = chebfun('t', [0 4]); f = sign(sin(t.^2)); plot(f)",
      expectNullJump: true,
    },
    {
      name: "phase_plane_parametric",
      code:
        "N = chebop(0, 10); N.op = @(t,u) diff(u,2) + u;\n" +
        "N.lbc = [1; 0]; u = N\\0; plot(u, diff(u))",
      expectNullJump: false,
    },
    {
      name: "vdp_time_varying_fig_a9",
      code:
        "N = chebop(0,40); N.lbc = [3; 0];\n" +
        "N.op = @(t,y) diff(y,2) - 0.2*t*(1-y^2)*diff(y) + y;\n" +
        "y = N\\0; plot(y)\n" +
        "fprintf('CHECK %.6f %.6f %.6f %.6f\\n', y(0), y(3), y(10), y(40))",
      expectNullJump: false,
      expectedValues: [3.0, -2.276768, -1.96503, 1.431588],
    },
  ];
  for (const chk of customChecks) {
    pyodide.globals.set("_code", chk.code);
    const cRes = JSON.parse(await pyodide.runPythonAsync("_playground.run_matlab(_code)"));
    if (!cRes.ok || !cRes.figures?.length || !cRes.figures[0].data?.length) {
      throw new Error(`[full1d] Custom check '${chk.name}' failed:\n${cRes.error}`);
    }
    const yVals = cRes.figures[0].data[0].y || [];
    if (chk.expectNullJump && !yVals.includes(null)) {
      throw new Error(`[full1d] Custom check '${chk.name}' missing null jump separator in Plotly y`);
    }
    if (chk.expectedValues) {
      const m = (cRes.stdout || "").match(/CHECK\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)/);
      if (!m) {
        throw new Error(`[full1d] Custom check '${chk.name}' missing CHECK output: ${cRes.stdout}`);
      }
      const got = m.slice(1).map(Number);
      for (let i = 0; i < chk.expectedValues.length; i += 1) {
        if (Math.abs(got[i] - chk.expectedValues[i]) > 1e-4) {
          throw new Error(
            `[full1d] Custom check '${chk.name}' mismatch at [${i}]: got ${got[i]} vs expected ${chk.expectedValues[i]}`,
          );
        }
      }
    }
    console.log(
      `[Pyodide full1d CUSTOM] ${chk.name.padEnd(26)} OK  pts=${yVals.length}  elapsed=${cRes.elapsed_ms}ms`,
    );
  }

  console.log(
    `Pyodide playground verification PASSED (${liteMatlabCount} lite + ${fullMatlabCount} full1d MATLAB + ${yamlCount} YAML examples).`,
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
