import math
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "block_textures"
OUT = ROOT / "docs" / "assets" / "items"

SIZE = 32
PX = 2 * 0.625
SHADE = {"up": 1.0, "left": 0.80, "right": 0.62, "down": 0.5}

WOOLS = ["white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray",
         "light_gray", "cyan", "purple", "blue", "brown", "green", "red", "black"]
WOODS = ["acacia", "bamboo", "birch", "cherry", "crimson", "dark_oak", "jungle", "mangrove",
         "oak", "spruce", "warped"]
NORMALS = {"up": (0, 1, 0), "down": (0, -1, 0), "north": (0, 0, -1), "south": (0, 0, 1),
           "west": (-1, 0, 0), "east": (1, 0, 0)}


def _rotation():
    a, b = math.radians(-30), math.radians(225)
    rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    return rx @ ry


ROT = _rotation()


def _faces(lo, hi):
    (x1, y1, z1), (x2, y2, z2) = lo, hi
    dx, dy, dz = x2 - x1, y2 - y1, z2 - z1
    return [
        ("up",    (x1, y2, z1), (dx, 0, 0),  (0, 0, dz),  (x1, z1, x2, z2)),
        ("down",  (x1, y1, z2), (dx, 0, 0),  (0, 0, -dz), (x1, 16 - z2, x2, 16 - z1)),
        ("north", (x2, y2, z1), (-dx, 0, 0), (0, -dy, 0), (16 - x2, 16 - y2, 16 - x1, 16 - y1)),
        ("south", (x1, y2, z2), (dx, 0, 0),  (0, -dy, 0), (x1, 16 - y2, x2, 16 - y1)),
        ("west",  (x1, y2, z1), (0, 0, dz),  (0, -dy, 0), (z1, 16 - y2, z2, 16 - y1)),
        ("east",  (x2, y2, z2), (0, 0, -dz), (0, -dy, 0), (16 - z2, 16 - y2, 16 - z1, 16 - y1)),
    ]


def render(boxes):
    color = np.zeros((SIZE, SIZE, 4), np.uint8)
    depth = np.full((SIZE, SIZE), np.inf)
    ys, xs = np.mgrid[0:SIZE, 0:SIZE] + 0.5
    for lo, hi, textures in boxes:
        for name, origin, u, v, default_uv in _faces(lo, hi):
            if name not in textures:
                continue
            tex, uv = textures[name] if isinstance(textures[name], tuple) else (textures[name], default_uv)
            o = ROT @ (np.array(origin, float) - 8)
            eu, ev = ROT @ np.array(u, float), ROT @ np.array(v, float)
            normal = ROT @ np.array(NORMALS[name], float)
            if normal[2] >= -1e-9:
                continue
            inv = np.linalg.inv(np.array([[eu[0], ev[0]], [-eu[1], -ev[1]]]) * PX)
            px, py = xs - (SIZE / 2 + o[0] * PX), ys - (SIZE / 2 - o[1] * PX)
            s = inv[0, 0] * px + inv[0, 1] * py
            t = inv[1, 0] * px + inv[1, 1] * py
            z = o[2] + s * eu[2] + t * ev[2]
            eps = 1e-6
            hit = (s >= -eps) & (s <= 1 + eps) & (t >= -eps) & (t <= 1 + eps) & (z < depth)
            arr = np.asarray(tex)
            h, w = arr.shape[:2]
            u1, v1, u2, v2 = uv
            tu = np.clip(np.floor((u1 + s * (u2 - u1)) * w / 16).astype(int), 0, w - 1)
            tv = np.clip(np.floor((v1 + t * (v2 - v1)) * h / 16).astype(int), 0, h - 1)
            texel = arr[tv, tu].astype(float)
            hit &= texel[..., 3] > 0
            light = name if name in ("up", "down") else "left" if normal[0] < 0 else "right"
            texel[..., :3] *= SHADE[light]
            color[hit] = texel[hit].astype(np.uint8)
            depth[hit] = z[hit]
    return Image.fromarray(color, "RGBA")


def block(texture, height=16):
    return render([((0, 0, 0), (16, height, 16), {f: texture for f in NORMALS})])


def table(cloth, planks):
    sides = {f: planks for f in ("north", "east", "south", "west", "down")}
    legs = [((x, 0, z), (x + 2, 13, z + 2), sides) for x in (0, 14) for z in (0, 14)]
    return render(legs + [((0, 13, 0), (16, 16, 16), dict(sides, up=(cloth, (2, 12, 0, 8))))])


def load(name):
    return Image.open(SRC / name).convert("RGBA")


def frames(name, names):
    src = load(name)
    small = src.resize((src.width // 2, 16), Image.NEAREST)
    assert small.width == 16 * len(names), name
    return {n: small.crop((i * 16, 0, i * 16 + 16, 16)) for i, n in enumerate(names)}


def save_strip(icons, out):
    strip = Image.new("RGBA", (len(icons) * SIZE, SIZE), (0, 0, 0, 0))
    for i, icon in enumerate(icons):
        strip.paste(icon, (i * SIZE, 0))
    strip.save(OUT / "strips" / out)


def main():
    for name in ("oak_planks", "apricorn_planks", "sponge", "wet_sponge", "white_wool"):
        block(load(f"{name}.png")).save(OUT / f"{name}.png")
    block(load("oak_planks.png"), height=8).save(OUT / "oak_slab.png")

    wool = frames("wool_strip.png", WOOLS)
    planks = frames("planks_strip.png", WOODS)
    save_strip([block(wool[c]) for c in WOOLS], "wool.png")
    save_strip([block(planks[w]) for w in WOODS], "planks.png")
    save_strip([block(planks[w], height=8) for w in WOODS], "slab.png")
    cloths = {c: load(f"table/{c}.png") for c in WOOLS}
    pairs = [(WOOLS[i % 16], WOODS[i % 11]) for i in range(len(WOOLS) * len(WOODS))]
    save_strip([table(cloths[c], planks[w]) for c, w in pairs], "table.png")


if __name__ == "__main__":
    main()
