"""Build Your Own Bot: one crew bot with any name and the options from the store's Build Your Own page.

Usage:
  python3 custom_bot.py NAME MOOD [--antennae pair|single] [--ears disc|headphones]
                                  [--arms down|up] [--cheeks] [-o out.stl]

  NAME    up to 8 Latin, Cyrillic or Greek letters/numbers ("" for a blank chest plate)
  MOOD    morose, anxious, sleepy, mad or merry

The file is written at print size (85%, 77.7 mm tall): load it at 100%.
Every option is a part already printed on a crew bot (Mk. II's single antenna, Melvin Pro's headphones,
Luma's waving arms, Marvella's cheeks), so every combination prints upright with no supports.

  python3 custom_bot.py --parts   writes the preview meshes for the store (assets/build-bot-part-*.js)
"""
import argparse, base64, struct, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crew
from manifold3d import Manifold
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

MOODS = {"morose": "melvin", "anxious": "mindi", "sleepy": "zed", "mad": "murt", "merry": "marvella"}
PANEL_W = 27.0      # usable width inside the 30 mm chest panel (full-size model)
SCALE = 0.85


def fit_size(name):
    """Largest text size (max 6.6, like the crew) that keeps the name inside the panel."""
    size = min(6.6, 34.0 / max(len(name), 1))
    ext = TextPath((0, 0), name, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold")).get_extents()
    if ext.width > PANEL_W:
        size *= PANEL_W / ext.width
    return size


_text = crew.text_on_front
crew.text_on_front = lambda text, *a, **k: Manifold() if not text.strip() else _text(text, *a, **k)


def recipe(name, mood, antennae="pair", ears="disc", arms="down", cheeks=False):
    r = dict(crew.CREW[MOODS[mood]])
    r.update(name=name.upper(), antennae=antennae, ears=ears, arms=arms, cheeks=cheeks)
    r.pop("text_size", None)
    if name.strip():
        r["text_size"] = fit_size(r["name"])
    return r


def build(name, mood, **opts):
    return crew.build(recipe(name, mood, **opts)).scale([SCALE] * 3)


# ---------- preview parts for the store ----------

def core(mood):
    """Everything that never changes for a mood: legs, body with a blank plate, collar, head and face."""
    crew.BIG = crew.TINY = False
    r = recipe("", mood)
    parts = crew.feet_and_legs()
    parts.append(crew.body("", None, False, None))
    parts.append(Manifold.cylinder(4, 8, 8).translate([0, 0, crew.BODY_Z1 - 1]))
    head = crew.head_shell()
    e_add, e_cut = crew.eyes(r["eyes"])
    m_add, m_cut = crew.mouth(r["mouth"])
    for c in e_cut + m_cut:
        head = head - c
    return crew.union([head] + parts + e_add + m_add)


def parts():
    import numpy as np, trimesh, fast_simplification
    out = Path(__file__).resolve().parents[2] / "assets"
    crew.BIG = crew.TINY = False
    items = {f"core-{m}": (core(m), 12000) for m in MOODS}
    items.update({
        "antennae-pair": (crew.union(crew.antennae("pair")), 4000),
        "antennae-single": (crew.union(crew.antennae("single")), 2500),
        "ears-disc": (crew.union(crew.ears("disc")), 2500),
        "ears-headphones": (crew.union(crew.ears("headphones")), 3500),
        "arms-down": (crew.union(crew.arms("down")), 6000),
        "arms-up": (crew.union(crew.arms("up")), 6000),
        "cheeks": (crew.union(crew.cheeks()), 800),
    })
    for key, (m, budget) in items.items():
        mesh = m.scale([SCALE] * 3).to_mesh()
        v, f = mesh.vert_properties[:, :3].astype(np.float32), mesh.tri_verts.astype(np.int32)
        t = trimesh.Trimesh(v, f, process=True)
        t.merge_vertices()
        red = max(0.0, 1 - budget / len(t.faces))
        v, f = fast_simplification.simplify(t.vertices.astype(np.float32), t.faces.astype(np.int32), target_reduction=red)
        q = np.round(v * 100).astype(np.int16)
        raw = struct.pack("<II", len(v), len(f)) + q.tobytes() + f.astype(np.uint16).tobytes()
        (out / f"build-bot-part-{key}.js").write_text(
            f'/* Gablaxy Build Your Own part: {key} (base64 mesh, made by 3d-models/crew/custom_bot.py --parts) */\n'
            f'"{base64.b64encode(raw).decode()}"\n')
        print(f"{key:18s} {len(f):6d} triangles")


if __name__ == "__main__":
    if "--parts" in sys.argv:
        parts()
        sys.exit()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("mood", choices=list(MOODS))
    ap.add_argument("--antennae", choices=["pair", "single"], default="pair")
    ap.add_argument("--ears", choices=["disc", "headphones"], default="disc")
    ap.add_argument("--arms", choices=["down", "up"], default="down")
    ap.add_argument("--cheeks", action="store_true")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    m = build(a.name, a.mood, antennae=a.antennae, ears=a.ears, arms=a.arms, cheeks=a.cheeks)
    out = Path(a.out or f"{(a.name or 'blank').lower()}_{a.mood}.stl")
    crew.OUT = out.resolve().parent
    crew.report(out.stem, m)
