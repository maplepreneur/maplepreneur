"""Four-second loops. Each renderer controls its own timing and registration."""
import numpy as np
from . import reactions

REACTIONS = {name for name, _ in reactions.items}
FUN = {bot+prop for bot in ('Kimi', 'GrokBot') for prop in (
    'Poker', 'Chess', 'MagicCards', 'Hearthstone', 'Beer', 'Wine',
    'Sceptres', 'BlueJays', 'Spurs', 'Raptors', 'TorontoFC')}
PASTIMES = {'KimiCoffee', 'GrokBotMorning', 'KimiTims', 'GrokBotTims',
            'KimiHockey', 'GrokBotHockey', 'KimiSkates', 'GrokBotGoalie'}
NAMES = REACTIONS | FUN | PASTIMES


def frame(name, seconds):
    if name in REACTIONS:
        renderer = reactions
    elif name in FUN:
        from . import fun as renderer
    else:
        from . import pastimes as renderer
    art = np.array(renderer.draw(name, seconds % 4))
    art[art[:, :, 3] == 0] = 0
    return art
