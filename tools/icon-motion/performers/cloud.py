"""Expose the 10 Hz Blood sprite sheet to the existing GIF/video exporters."""
from pathlib import Path
from PIL import Image

ITEMS = [
    ("VampiricCloudSiteBuilder", "Vampiric Site"),
    ("VampiricCloudHosting", "Vampiric Hosting"),
    ("VampiricCloudBackend", "Vampiric Backend"),
    ("VampiricCloudStorage", "Vampiric Storage"),
]
ROWS = {name: row for row, (name, _) in enumerate(ITEMS)}
with Image.open(Path(__file__).with_suffix(".png")) as sheet:
    if sheet.size != (40 * 32, len(ROWS) * 32):
        raise ValueError("Rebuild the 40-pose Cloud service sheet")
    ATLAS = sheet.convert("RGBA")


def draw(name, t):
    x = int(t * 10) % 40 * 32
    y = ROWS[name] * 32
    return ATLAS.crop((x, y, x + 32, y + 32))
