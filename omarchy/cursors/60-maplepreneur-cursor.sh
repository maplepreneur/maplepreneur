# UWSM reads this before the compositor starts. Never source the selection as code.
if [ "$(cat "$HOME/.local/state/omarchy/current/theme.name" 2>/dev/null)" = maplepreneur ]; then
    maple_cursor=$(cat "$HOME/.local/state/omarchy/maplepreneur-cursor/theme" 2>/dev/null || :)
    case "$maple_cursor" in
        Maplepreneur-Cursors|Voxel-North|Maplepreneur-Noir)
            if [ -s "$HOME/.local/share/icons/$maple_cursor/manifest.hl" ]; then
                export HYPRCURSOR_THEME="$maple_cursor"
                export XCURSOR_THEME="$maple_cursor"
            fi ;;
    esac
    unset maple_cursor
fi
