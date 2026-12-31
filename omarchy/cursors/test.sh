#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
case "${1:-}" in
    --native) set -- ;;
    "") set -- -k 'cursor installation' ;;
    *) echo 'Usage  test.sh [--native]' >&2; exit 2 ;;
esac
export BLOOD_NO_VERDICT_CACHE=1
exec blood test --offline --release --engine native --timeout 180 "$@"
