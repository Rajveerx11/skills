#!/usr/bin/env bash
set -euo pipefail
if (( $# > 1 )) || [[ $# == 1 && $1 != --render ]]; then
  echo "Usage: check.sh [--render]" >&2
  exit 2
fi
cli=./node_modules/.bin/hyperframes
if [[ ! -x $cli || ! -f index.html ]]; then
  echo "Run from the composition root with index.html and a local HyperFrames installation." >&2
  exit 1
fi
"$cli" --version
"$cli" lint
"$cli" inspect
if [[ ${1-} == --render ]]; then
  "$cli" render
fi
