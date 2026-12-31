#!/usr/bin/env bash
set -euo pipefail
src=$(dirname "$(realpath -- "$0")")
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
"$src/runtime/build" "$build" >&2
OMARCHY_THEME_WAIT=1 "$build/maple-desktop" install "$src" "$@"
