#!/usr/bin/env bash
# Install from the tracked files in a disposable home, using mock desktop services.
set -euo pipefail
cd -- "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export HOME="$tmp/home" XDG_DATA_HOME="$tmp/home/.local/share" HYPRLAND_INSTANCE_SIGNATURE=test
export PYTHONDONTWRITEBYTECODE=1
unset HYPRCURSOR_THEME XCURSOR_THEME XCURSOR_PATH
current="$HOME/.local/state/omarchy/current"
mkdir -p "$tmp/bin" "$current"
echo maplepreneur > "$current/theme.name"
echo "'default'" > "$HOME/gtk"
cat > "$tmp/bin/shim" <<'EOF'
#!/bin/bash
set -eu
case "${0##*/} $*" in
  "gsettings get "*" cursor-size") echo 24 ;;
  "gsettings get "*" cursor-theme") cat "$HOME/gtk" ;;
  "gsettings set "*) echo "'${4//\'/}'" > "$HOME/gtk" ;;
  "omarchy hook install "*) install -Dm755 "$4" "$HOME/.config/omarchy/hooks/$3.d/${4##*/}" ;;
  "hyprctl setcursor "*) printf '%s %s\n' "$2" "$3" > "$HOME/live" ;;
  "systemctl --user show-environment") echo XCURSOR_THEME=Adwaita ;;
  "systemctl --user "*environment*) echo "$*" >> "$HOME/changes" ;;
  *) echo "Unexpected test command  $0 $*" >&2; exit 1 ;;
esac
EOF
chmod 755 "$tmp/bin/shim"
for name in gsettings omarchy hyprctl systemctl; do ln -s shim "$tmp/bin/$name"; done
export PATH="$tmp/bin:$PATH"
python3 install.py noir
cli="$HOME/.local/bin/maple-cursor"
hook="$HOME/.config/omarchy/hooks/theme-set.d/21-maplepreneur-cursor"
login="$HOME/.config/uwsm/env.d/60-maplepreneur-cursor.sh"
if [[ ${1:-} == --native ]]; then
    # Compare native files with a clean build. Hyprcursor archives timestamp each entry.
    python3 - "$tmp/rebuild" <<'PYTHON'
from pathlib import Path
import sys
from zipfile import ZipFile
from build import THEMES, compile_theme
from sprites import family

out = Path(sys.argv[1])
for variant, name in THEMES.items():
    compile_theme(out, variant)
    for saved in (Path("packs") / name).rglob("*"):
        if not saved.is_file():
            continue
        fresh = out / saved.relative_to("packs")
        if saved.suffix == ".hlc":
            with ZipFile(saved) as a, ZipFile(fresh) as b:
                assert set(a.namelist()) == set(b.namelist()), saved
                assert all(a.read(f) == b.read(f) for f in a.namelist()), saved
        else:
            assert saved.read_bytes() == fresh.read_bytes(), saved
    for svg in (out / variant).glob("*.svg"):
        assert svg.read_bytes() == (Path("artwork") / svg.name).read_bytes(), svg
dusk, noir, voxel = (family(v) for v in ("dusk", "noir", "voxel"))
for name in dusk:
    assert dusk[name][1] == noir[name][1] == voxel[name][1]
    for a, b in zip(dusk[name][0], noir[name][0], strict=True):
        assert a.keys() == b.keys(), name
assert dusk["left_ptr"][0][0].keys() != voxel["left_ptr"][0][0].keys()
PYTHON
    gcc -Wall -Wextra -Werror verify.c -o "$tmp/check" $(pkg-config --cflags --libs hyprcursor cairo xcursor)
fi
verify() {
    local theme=$1
    [[ $(<"$HOME/live") == "$theme 24" && $(<"$HOME/gtk") == "'$theme'" ]]
    [[ $(readlink "$HOME/.icons/default") == "$XDG_DATA_HOME/icons/$theme/fallback" ]]
    (source "$login"; [[ $XCURSOR_THEME == "$theme" && $HYPRCURSOR_THEME == "$theme" ]])
    if [[ -x $tmp/check ]]; then
        (cd "$XDG_DATA_HOME/icons/$theme/cursors"; CHECK_FALLBACK=1 "$tmp/check" "$theme" *)
    fi
}
verify Maplepreneur-Noir
"$cli" voxel
verify Voxel-North
"$cli" dusk
verify Maplepreneur-Cursors
"$cli" noir
echo other > "$current/theme.name"
"$hook" other
[[ $(<"$HOME/gtk") == "'default'" && ! -L "$HOME/.icons/default" ]]
grep -q 'set-environment XCURSOR_THEME=Adwaita' "$HOME/changes"
(source "$login"; [[ -z ${XCURSOR_THEME:-}${HYPRCURSOR_THEME:-} ]])
echo maplepreneur > "$current/theme.name"
"$hook" maplepreneur
verify Maplepreneur-Noir
"$cli" restore
"$hook" maplepreneur
[[ $(<"$HOME/gtk") == "'default'" && ! -L "$HOME/.icons/default" ]]
ln -s "$HOME/user-theme" "$HOME/.icons/default"
"$cli" dusk
"$cli" restore
[[ $(readlink "$HOME/.icons/default") == "$HOME/user-theme" ]]
echo '# user changes' >> "$hook"
if python3 install.py noir 2>"$tmp/error"; then exit 1; fi
grep -q 'Existing or edited file' "$tmp/error"
grep -q 'user changes' "$hook"
echo 'Cursor install, switching, login, restore and conflict checks passed.'
