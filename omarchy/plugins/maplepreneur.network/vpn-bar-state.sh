#!/usr/bin/bash
# Bar-icon snapshot while the network panel is closed.
# TSV: ExpressVPN connection state, Windscribe state (on or off).
# Either field is "unavailable" when that VPN cannot be queried.
# Windscribe is read from the tunnel device. windscribe-cli status is a
# fresh process, so the 3s bar poll does not call it.

set -u

dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT

if command -v expressvpnctl >/dev/null 2>&1; then
  timeout --kill-after=1s 3 expressvpnctl get connectionstate >"$dir/express" 2>/dev/null &
else
  echo unavailable >"$dir/express"
fi

# The engine names its tunnel utun<NNN>, and the interface only exists
# while the tunnel is up, so its presence is the state.
windscribe_state() {
  if ! command -v windscribe-cli >/dev/null 2>&1; then
    printf '%s' unavailable
    return
  fi
  if ls -1 /sys/class/net 2>/dev/null | grep -Eq '^utun[0-9]+$'; then
    printf '%s' on
    return
  fi
  printf '%s' off
}

printf '%s' "$(windscribe_state)" >"$dir/windscribe" &

wait

clean() {
  printf '%s' "$1" | tr -d '\t\r' | head -n 1
}

express=$(clean "$(head -n 1 "$dir/express" 2>/dev/null || true)")
windscribe=$(clean "$(head -n 1 "$dir/windscribe" 2>/dev/null || true)")

[[ -n $express ]] || express=unavailable
[[ -n $windscribe ]] || windscribe=unavailable

printf '%s\t%s\n' "$express" "$windscribe"
