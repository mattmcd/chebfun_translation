import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadPyodide } from "pyodide";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..", "..");

async function main() {
  const pyodide = await loadPyodide();
  await pyodide.loadPackage(["numpy", "scipy", "pytest"]);

  const runtimeSrc = path.join(repoRoot, "packages", "matlab-runtime-numpy", "src");
  const targetSrc = path.join(repoRoot, "targets", "chebfun", "src");
  const targetTests = path.join(repoRoot, "targets", "chebfun", "tests");

  pyodide.FS.mkdirTree("/workspace/runtime_src");
  pyodide.FS.mkdirTree("/workspace/target_src");
  pyodide.FS.mkdirTree("/workspace/target_tests");

  pyodide.FS.mount(pyodide.FS.filesystems.NODEFS, { root: runtimeSrc }, "/workspace/runtime_src");
  pyodide.FS.mount(pyodide.FS.filesystems.NODEFS, { root: targetSrc }, "/workspace/target_src");
  pyodide.FS.mount(pyodide.FS.filesystems.NODEFS, { root: targetTests }, "/workspace/target_tests");

  const exitCode = await pyodide.runPythonAsync(`
import sys
import pytest

sys.path.insert(0, "/workspace/runtime_src")
sys.path.insert(0, "/workspace/target_src")

code = pytest.main([
    "-v",
    "-o", "addopts=",
    "-o", "cache_dir=/tmp/.pytest_cache",
    "/workspace/target_tests/test_translated_pure_python.py",
])
int(code)
`);

  if (exitCode !== 0) {
    console.error(`Pyodide pytest exited with code ${exitCode}`);
    process.exit(exitCode);
  }
  console.log("Pyodide Phase 4 vertical-slice test suite PASSED.");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
