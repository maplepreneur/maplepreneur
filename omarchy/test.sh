#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(realpath -- "$0")")/tests"
export BLOOD_NO_VERDICT_CACHE=1
exec blood run --offline --release -- check
