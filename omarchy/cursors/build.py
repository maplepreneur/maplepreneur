#!/usr/bin/env python3
"""Compile both Linux cursor formats from the original Maplepreneur pixel grids."""

import itertools
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

from sprites import family, palette, pointer

THEMES = {
    "dusk": "Maplepreneur-Cursors",
    "voxel": "Voxel-North",
    "noir": "Maplepreneur-Noir",
}
TITLES = {
    "dusk": "Maplepreneur Dusk",
    "voxel": "Voxel North",
    "noir": "Maplepreneur Noir",
}
SIZES = (24, 32, 36, 40, 48, 60, 64, 72, 96)

ALIASES = {
    "left_ptr": "default arrow top_left_arrow left_arrow bd_arrow draft_small draft_large",
    "right_ptr": "right_arrow top_right_arrow",
    "center_ptr": "up_arrow",
    "pointer": "hand hand2 pointing_hand pointing-hand link 9d800788f1b08800ae810202380a0822 e29285e634086352946a0e7090d73106",
    "grab": "hand1 openhand open_hand 9141b49c8149039304290b508d208c40",
    "grabbing": "closedhand closed_hand dnd-none 05e88622050804100c20044008402080 208530c400c041818281048008011002",
    "wait": "watch clock busy 0426c94ea35c87780ff01dc239897213",
    "progress": "left_ptr_watch half-busy 08e8e1c95fe2fc01f976f1e063a24ccd 3ecb610c1bf2410f44200f48c40d3599",
    "text": "xterm ibeam beam",
    "crosshair": "cross cross_reverse diamond_cross tcross plus crosshair-ring target",
    "not-allowed": "crossed_circle forbidden circle pirate 03b6e0fcb3499374a867c041f52298f0",
    "no-drop": "dnd-no-drop dnd_no_drop dnd-nodrop",
    "move": "dnd-move all-resize all-scroll size_all size-all fleur sizing scroll 4498f0e0c1937ffe01fd06f973665830 9081237383d90e509aa00f00170e968f",
    "alias": "dnd-link link_arrow 6407b0e94181790501fd1e167b474872 3085a0e285430894940527032f8b26df",
    "help": "whats_this left_ptr_help question_arrow dnd-ask 5c6cd98b3f3ebcb1f9c7f1c204630408 d9ce0ab605698f320427677b458ad60b",
    "copy": "dnd-copy copy_arrow 1081e37283d90000800003c07f3ef6bf 640fb0e74195791501fd1ed57b41487f",
    "nw-resize": "top_left_corner ul_angle size_ul",
    "se-resize": "bottom_right_corner lr_angle size_lr",
    "ne-resize": "top_right_corner ur_angle size_ur",
    "sw-resize": "bottom_left_corner ll_angle size_ll",
    "n-resize": "top_side top_tee sb_up_arrow",
    "s-resize": "bottom_side bottom_tee sb_down_arrow",
    "e-resize": "right_side right_tee sb_right_arrow",
    "w-resize": "left_side left_tee sb_left_arrow",
    "nwse-resize": "bd_double_arrow size_fdiag c7088f0f3e6c8088236ef8e1e3e70000",
    "nesw-resize": "fd_double_arrow size_bdiag fcf1c3c7cd4491d801f1e1c78f100000",
    "ns-resize": "sb_v_double_arrow size_ver double_arrow 00008160000006810000408080010102",
    "ew-resize": "sb_h_double_arrow size_hor h_double_arrow 028006030e0e7ebffc7f7070c0600040",
    "col-resize": "split_h hsplit 14fef782d02440884392942c11205230",
    "row-resize": "split_v vsplit 2870a09082c103050810ffdffffe0204",
    "zoom-in": "zoom_in 3b4c2071a97144214280090150090000",
    "zoom-out": "zoom_out 3b4c2071a97144214280090150090001",
    "X_cursor": "x-cursor",
}


def aliases(name):
    a = ALIASES.get(name, "").split()
    return sorted(set(a + [s.replace("-", "_") for s in [name, *a] if "-" in s]))


def colours(palette):
    return {
        c: bytes.fromhex(v + "ff" if len(v) == 6 else v) for c, v in palette.items()
    }


def chunk(tag, body):
    return (
        struct.pack(">I", len(body))
        + tag
        + body
        + struct.pack(">I", zlib.crc32(tag + body))
    )


def png(rows, rgba):
    n = len(rows)
    assert all(len(r) == n for r in rows)
    content = b"".join(b"\x00" + b"".join(rgba[k] for k in row) for row in rows)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(content, 9))
        + chunk(b"IEND", b"")
    )


def xcursor(entries, rgba):
    bgra = {c: b[2::-1] + b[3:] for c, b in rgba.items()}
    # Xcursor v1.0, ARGB8888 pixels and integer hotspots.
    table = struct.pack("<4sIII", b"Xcur", 16, 65536, len(entries))
    records = []
    pos = len(table) + len(entries) * 12
    for n, x, y, delay, rows in entries:
        table += struct.pack("<3I", 0xFFFD0002, n, pos)
        data = struct.pack("<9I", 36, 0xFFFD0002, n, 1, n, n, x, y, delay) + b"".join(
            bgra[p] for row in rows for p in row
        )
        records.append(data)
        pos += len(data)
    return table + b"".join(records)


def cells(name, g, n, variant):
    # Use whole-cell multiples for both 24 and 32 px screens.
    if name in ["left_ptr", "right_ptr"] and n % 32 == 0 and n % 24 != 0:
        rows = pointer(variant, 32).sample(n, 32)
        return rows if name == "left_ptr" else [r[::-1] for r in rows]
    return g.sample(n)


def logo(directory, variant):
    colours_used = palette(variant)
    title = TITLES[variant]
    stem = "Maple-Dusk" if variant == "dusk" else title.replace(" ", "-")
    directory.mkdir()
    g = pointer(variant, 32)
    rows = g.sample(32, 32)
    group = {}
    for y, row in enumerate(rows):
        x = 0
        for c, run in itertools.groupby(row):
            n = len(list(run))
            if c != ".":
                group.setdefault(c, []).append(f"M{x} {y}h{n}v1h-{n}z")
            x += n
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="512" height="512" shape-rendering="crispEdges">',
        f"<title>{title} Pointer</title>",
    ]
    for c, parts in group.items():
        svg.append(f'<path fill="#{colours_used[c]}" d="{"".join(parts)}"/>')
    svg.append("</svg>")
    (directory / f"{stem}-Pointer.svg").write_text("\n".join(svg) + "\n")
    for size in [24, 32, 48, 64, 128, 256, 512]:
        (directory / f"{stem}-Pointer-{size}.png").write_bytes(
            png(
                cells("left_ptr", pointer(variant), size, variant),
                colours(colours_used),
            )
        )


def compile_theme(out, variant):
    theme = THEMES[variant]
    shapes = family(variant)
    rgba = colours(palette(variant))
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    dst = out / theme
    if dst.exists() or (out / variant).exists():
        sys.exit("Choose a fresh output directory.")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "source"
        src.mkdir()
        (src / "manifest.hl").write_text(
            f"name = {theme}\ndescription = {TITLES[variant]}\nversion = 1.0\ncursors_directory = hyprcursors\n"
        )
        xc = Path(tmp) / "cursors"
        xc.mkdir()
        for name, (frames, (x, y)) in shapes.items():
            path = src / "hyprcursors" / name
            path.mkdir(parents=True)
            meta = [
                "resize_algorithm = nearest",
                f"hotspot_x = {x / 24:.10f}",
                f"hotspot_y = {y / 24:.10f}",
            ]
            for alias in aliases(name):
                meta.append("define_override = " + alias)
                (xc / alias).symlink_to(name)
            entries = []
            for n in SIZES:
                for i, g in enumerate(frames):
                    rows = cells(name, g, n, variant)
                    label = f"{n}-{i}.png"
                    (path / label).write_bytes(png(rows, rgba))
                    delay = 84 if len(frames) > 1 else 0
                    meta.append(
                        f"define_size = {n}, {label}" + (f", {delay}" if delay else "")
                    )
                    entries.append(
                        (n, int(x * n / 24 + 0.5), int(y * n / 24 + 0.5), delay, rows)
                    )
            (xc / name).write_bytes(xcursor(entries, rgba))
            (path / "meta.hl").write_text("\n".join(meta) + "\n")
        subprocess.run(
            ["hyprcursor-util", "--create", src, "--output", tmp],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        shutil.copytree(Path(tmp) / ("theme_" + theme), dst)
        shutil.copytree(xc, dst / "cursors", symlinks=True)
    (dst / "index.theme").write_text(
        f"[Icon Theme]\nName={TITLES[variant]}\nComment=Maplepreneur pixel cursors\nInherits=Adwaita\n"
    )
    (dst / "fallback").mkdir()
    (dst / "fallback" / "index.theme").write_text(f"[Icon Theme]\nInherits={theme}\n")
    logo(out / variant, variant)
    print(
        f"Built {theme} with {len(shapes)} shapes, {len(list((dst / 'cursors').iterdir()))} names, {len(SIZES)} sizes"
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 build.py OUTDIR")
    for variant in THEMES:
        compile_theme(Path(sys.argv[1]), variant)
