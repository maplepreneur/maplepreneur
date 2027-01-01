"""Each four-second animation owns the timing of its individual parts."""
import numpy as np
from . import cloud
from . import arcade, business, evie_faces, evie_cozy, evie_outdoor, dots, drinks, fun, pastimes, reactions, web_controls
from . import code_files, git_ops, git_actions, git_work, ship_it
from . import grok_lab, superwhisper, grok_roles, grok_lake

# Use the artists' catalogues directly so adding a new drawing does not
# require another list of names in the GIF and video exporters.
_RENDER = {name: pastimes.draw for name in pastimes.ROWS}
for module, items in (
    (cloud, cloud.ITEMS),
    (reactions, reactions.items),
    (fun, fun.ITEMS),
    (web_controls, web_controls.ITEMS),
    (code_files, code_files.ITEMS),
    (grok_lab, grok_lab.ITEMS),
    (superwhisper, superwhisper.ITEMS),
    (grok_roles, grok_roles.ITEMS),
    (grok_lake, grok_lake.ITEMS),
    (git_ops, git_ops.ITEMS),
    (git_actions, git_actions.ITEMS),
    (git_work, git_work.ITEMS),
    (ship_it, ship_it.ITEMS),
    (dots, dots.ITEMS),
    (drinks, drinks.ITEMS),
    (arcade, arcade.ITEMS),
    (evie_faces, evie_faces.ITEMS),
    (evie_cozy, evie_cozy.ITEMS),
    (evie_outdoor, evie_outdoor.ITEMS),
    (business, business.items),
):
    for name, _ in items:
        if name in _RENDER:
            raise ValueError(f"Duplicate animation for {name}")
        _RENDER[name] = module.draw
NAMES = frozenset(_RENDER)


def frame(name, seconds):
    art = np.array(_RENDER[name](name, seconds % 4))
    art[art[:, :, 3] == 0] = 0
    return art
