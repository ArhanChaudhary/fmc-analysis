#!/bin/bash
# Build the web app (DESIGN.md) into OUTPUT_DIRECTORY: static files only, to be served from any web server.
#   the page:   web/index.html, app.css, app.js, worker.js, pipeline.mjs
#   the solver: solver/ built for wasm32-unknown-unknown (svm_solver.wasm) and its loader (solver.mjs)
#   Python:     py/annotate.py and py/fmccube.py as they are in the repository, py/shim.py
#   vendored:   Pyodide (pyodide/) and marked (marked.esm.js), at the versions package-lock.json pins
# Needs cargo with the wasm32-unknown-unknown target, and npm.
# usage: skeleton-variant-meta/app/build.sh OUTPUT_DIRECTORY
set -euo pipefail
app=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$app/../.." && pwd)
out=${1:?usage: build.sh OUTPUT_DIRECTORY}
mkdir -p "$out"
out=$(cd "$out" && pwd)

(cd "$app/solver" && cargo build --release --target wasm32-unknown-unknown --quiet)
[ -d "$app/node_modules/pyodide" ] && [ -d "$app/node_modules/marked" ] || (cd "$app" && npm ci --no-audit --no-fund --silent)

cp "$app"/web/{index.html,app.css,app.js,worker.js,pipeline.mjs} "$out/"
cp "$app/solver/solver.mjs" "$app/solver/target/wasm32-unknown-unknown/release/svm_solver.wasm" "$out/"
mkdir -p "$out/py" "$out/pyodide"
cp "$root/skeleton-variant-meta/examples/annotate.py" "$root/judging-a-dr/research/tool/fmccube.py" "$app/pyodide/shim.py" "$out/py/"
py="$app/node_modules/pyodide"
cp "$py"/{pyodide.mjs,pyodide.asm.mjs,pyodide.asm.wasm,python_stdlib.zip,pyodide-lock.json} "$out/pyodide/"
cp "$app/node_modules/marked/lib/marked.esm.js" "$out/"
echo "built the app in $out ($(du -sh "$out" | cut -f1))"
