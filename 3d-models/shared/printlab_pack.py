"""Build the Print Lab's data from the real STLs.

1. Packs every bot and gear STL into a small web mesh: assets/print-lab-model-<key>.js
   (base64 of: uint32 nverts, uint32 ntris, int16 xyz at 0.01 mm, uint16 indices). Print size, z up.
2. Solves where each bot goes in each piece of gear, using the meshes themselves:
   standing seats (boot pockets): the bot is lowered at the seat until it touches; it fits if it
   comes to rest in the pockets with no overlap. Beds (sleep pod, repair bay): the bot lies on its
   back and slides along the bed until nothing overlaps.
3. Writes assets/print-lab-catalog.js (window.PL_CATALOG): names, kinds, sizes, grams, minutes,
   layers, seats and fits. Product links, prices and photos come from the store in the section.

Run: python3 3d-models/shared/printlab_pack.py   (needs numpy, trimesh, manifold3d, fast_simplification)
"""
import base64, json, struct
from pathlib import Path
import numpy as np, trimesh, fast_simplification
from manifold3d import Manifold, Mesh

ROOT = Path(__file__).resolve().parents[2]
M = ROOT / "3d-models"
ASSETS = ROOT / "assets"

# key: (stl, kind, name, series/group, handle, triangle budget)
ITEMS = {
    "melvin":   ("mini-melvin/mini_melvin.stl", "bot", "Melvin", "Series One", "plastic-melvin-the-prototype", 14000),
    "mk2":      ("crew/mk2_tiny.stl", "bot", "Mk. II", "Series One", "plastic-melvin-mk-ii", 9000),
    "marvella": ("mini-marvella/mini_marvella_v3.stl", "bot", "Marvella", "Series Two", "plastic-marvella-the-merry-bot", 14000),
    "mindi":    ("crew/mindi.stl", "bot", "Mindi", "Series Two", "plastic-mindi-the-anxious-bot", 14000),
    "murt":     ("crew/murt.stl", "bot", "Murt", "Series Two", "plastic-murt-the-mad-bot", 14000),
    "zed":      ("crew/zed.stl", "bot", "Zed", "Series Two", "plastic-zed-the-sleepy-bot", 14000),
    "luma":     ("crew/luma.stl", "bot", "Luma", "Series Two", "plastic-luma-the-loving-bot", 14000),
    "pro":      ("crew/pro.stl", "bot", "Melvin Pro", "Series Three", "plastic-melvin-pro", 14000),
    "mega":     ("crew/mega_melvin.stl", "bot", "Mega Melvin", "Series Three", "plastic-mega-melvin", 20000),
    "yida":     ("mini-yida/yida.stl", "bot", "Yida", "Series Three", "plastic-yida-the-cool-bot", 14000),
    "mew":      ("mini-mew-sitting/mini_mew_sitting.stl", "bot", "Mew", "Series Three", "plastic-mew-the-cheese-lover", 14000),
    "miao":     ("mini-miao-sleeping/mini_miao_sleeping.stl", "bot", "Miao", "Series Three", "plastic-miao-the-napping-cat", 12000),
    "blip":     ("alien-blip/blip.stl", "bot", "Blip", "Series Three", "plastic-gablaxy-alien-pet-blip", 9000),
    "pip":      ("alien-pip/pip.stl", "bot", "Pip", "Series Three", "gablaxy-alien-pet-pip", 6000),
    "gloop":    ("alien-gloop/gloop.stl", "bot", "Gloop", "Series Three", "gablaxy-alien-pet-gloop", 12000),
    "sprocket": ("robot-dog/sprocket.stl", "bot", "Sprocket", "Series Three", "gablaxy-robot-dog-sprocket", 9000),
    "chomp":    ("cube-croc/chomp.stl", "bot", "Chomp", "Series Three", "gablaxy-cube-croc-chomp", 9000),
    "hopper":   ("box-bunny/hopper.stl", "bot", "Hopper", "Series Three", "gablaxy-box-bunny-hopper", 9000),
    "turtle":   ("turtle-bot/tank.stl", "bot", "Tank the Turtle-Bot", "Series Three", "gablaxy-turtle-bot-tank", 9000),
    "waddle":   ("penguin-unit/waddle.stl", "bot", "Waddle", "Series Three", "gablaxy-penguin-unit-waddle", 9000),
    "oinky":    ("pixel-pig/oinky.stl", "bot", "Oinky", "Series Three", "gablaxy-pixel-pig-oinky", 9000),
    "slugger":  ("snail-bot/slugger.stl", "bot", "Slugger", "Series Three", "gablaxy-snail-bot-slugger", 9000),
    "helmet":   ("mini-helmet-mecha/mecha_helmet_C.stl", "hat", "Mecha Helmet", "Wear", "plastic-mecha-helmet", 7000),
    "pilot":    ("mini-helmet-pilot/pilot_helmet.stl", "hat", "Pilot Helmet", "Wear", "plastic-space-pilot-helmet", 7000),
    "jetpack":  ("jetpack/jetpack.stl", "pack", "Jetpack", "Wear", "plastic-gablaxy-jetpack-j-1", 5000),
    "saucer":   ("melvins-saucer/melvin_saucer.stl", "ride", "Saucer", "Ride", "plastic-melvins-saucer", 10000),
    "shuttle":  ("gablaxy-shuttle/gablaxy_shuttle.stl", "ride", "Shuttle", "Ride", "plastic-gablaxy-shuttle-g-01", 12000),
    "tank":     ("war-tank/war_tank.stl", "ride", "War Tank", "Ride", "plastic-gablaxy-war-tank-t-1", 14000),
    "mech":     ("battle-mech/mech.stl", "ride", "Battle Mech MX-1", "Ride", "gablaxy-battle-mech-mx-1", 16000),
    "warship":  ("omega-warship/omega_warship.stl", "ride", "Omega Warship", "Ride", "plastic-gablaxy-omega-warship-o-1", 20000),
    "hornet":   ("battle-vehicles/hornet.stl", "ride", "Hornet Drone", "Ride", "gablaxy-battle-drone-hornet-h-2", 14000),
    "fang":     ("battle-vehicles/fang.stl", "ride", "Fang Fighter", "Ride", "gablaxy-strike-fighter-fang-f-2", 12000),
    "stomper":  ("battle-vehicles/stomper.stl", "ride", "Stomper Walker", "Ride", "gablaxy-battle-walker-stomper-w-2", 12000),
    "pod":      ("escape-pod/escape_pod.stl", "base", "Escape Pod", "Base", "plastic-gablaxy-escape-pod-e-1", 12000),
    "moonbase": ("moon-base/moon_base.stl", "base", "Moon Base", "Base", "plastic-gablaxy-moon-base-m-1", 14000),
    "pad":      ("launch-pad/launch_pad.stl", "base", "Launch Pad", "Base", "plastic-gablaxy-launch-pad-l-1", 12000),
    "sleeppod": ("sleep-pod/sleep_pod.stl", "bed", "Sleep Pod", "Base", "plastic-gablaxy-sleep-pod-z-1", 12000),
    "bay":      ("repair-bay/repair_bay.stl", "bed", "Repair Bay", "Base", "plastic-gablaxy-repair-bay-r-1", 14000),
    "planets":  ("planet-pals/planet_pals.stl", "extra", "Planet Pals", "Extra", "plastic-gablaxy-planet-pals", 9000),
}
# parts that come with an item and are drawn with it in their own colour (not sold or picked on their own)
PARTS = {"mech": [("mechshield", "battle-mech/shield_in_place.stl", "#2e3036", 3000)]}
# bots whose boots fit the pockets and whose heads fit the helmets (from the product pages, all checked in the models)
STANDERS = ["melvin", "marvella", "mindi", "murt", "zed", "luma", "pro", "yida"]
HAT_FITS = {"helmet": ["melvin", "marvella", "mindi", "murt", "zed", "luma", "yida"],
            "pilot": ["melvin", "marvella", "mindi", "murt", "zed", "luma"]}
PACK_FITS = STANDERS
HELMET_Z = 40.29
# standing seats: bot centre (x, y) and the expected resting z (pocket floor)
SEATS = {
    "saucer": [(0, 0, 12.5)],
    "shuttle": [(0, -16.5, 26.5), (0, 30.0, 26.5)],
    "tank": [(0, 16.0, 28.5)],
    "mech": [(0, 0, 82.5)],   # FLOOR + LIFT - POCKET in battle-mech/mech.py
    "warship": [(sx * 31.0, y, z - 3.5) for (y, z) in [(-12, 20.0), (30, 29.0), (70, 38.0)] for sx in (-1, 1)],
    "hornet": [(-28, 0, 18.5), (28, 0, 18.5)],       # DECK - POCKET in battle-vehicles/vehicles.py
    "fang": [(0, -12, 16.5), (0, 30, 16.5)],
    "stomper": [(-28, -10, 74.5), (28, -10, 74.5)],
    "pod": [(0, 0, 1.5)],
    "moonbase": [(0, 0, 1.5)],
    "pad": [(0, 0, 3.5)],
}
BEDS = {"sleeppod": 10.0, "bay": 18.0}
LYERS = STANDERS + ["mk2"]
# real numbers from PrusaSlicer where we have them (grams, minutes); the rest are estimated from volume
REAL = {"melvin": (22.8, 160), "marvella": (22.4, 157), "mindi": (22.8, 160), "murt": (22.8, 160), "zed": (22.6, 158),
        "luma": (22.8, 160), "pro": (23.9, 167), "mk2": (4.3, 35), "mega": (150.4, 420), "helmet": (19, 133),
        "pilot": (27, 175), "saucer": (22.5, 150), "shuttle": (96.7, 420)}


def man(t):
    return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))


def pack(key, t, budget):
    t = t.copy()
    t.merge_vertices()
    red = max(0.0, 1 - budget / len(t.faces))
    v, f = fast_simplification.simplify(t.vertices.astype(np.float32), t.faces.astype(np.int32), target_reduction=red)
    assert len(v) < 65536, key
    q = np.round(v * 100).astype(np.int16)
    raw = struct.pack("<II", len(v), len(f)) + q.tobytes() + f.astype(np.uint16).tobytes()
    b64 = base64.b64encode(raw).decode()
    (ASSETS / f"print-lab-model-{key}.js").write_text(f'/* Gablaxy Print Lab model: {key} (base64 mesh) */\n"{b64}"\n')
    return len(b64)


def rest_z(holder, bot, x, y, guess):
    """Lower the bot at (x, y) from above the guess; return the z where it first touches, or None."""
    z = guess + 4.0
    if (bot.translate([x, y, z]) ^ holder).volume() > 0.3:
        return None
    while z > guess - 4.0:
        if (bot.translate([x, y, z - 0.1]) ^ holder).volume() > 0.3:
            return round(z, 2)
        z -= 0.1
    return None


def lie(holder, bot, surface):
    """Lay the bot on its back on the bed; slide along y; return the placement or None."""
    best = None
    for rz in (0, 180):
        m = bot.rotate([-90, 0, rz])
        b = m.bounding_box()
        for yc in np.arange(-16, 16.01, 1.0):
            p = [-(b[0] + b[3]) / 2, yc - (b[1] + b[4]) / 2, surface - b[2] + 0.05]
            ov = (m.translate(p) ^ holder).volume()
            if best is None or ov < best[0] - 1e-6:
                best = (ov, [round(float(c), 2) for c in p], rz)
    if best[0] > 1.0:
        return None
    return {"p": best[1], "r": [-90, 0, best[2]]}


def main():
    meshes, mans, cat = {}, {}, {}
    known_g = []
    for key, (stl, kind, name, group, handle, budget) in ITEMS.items():
        t = trimesh.load(M / stl)
        meshes[key], mans[key] = t, man(t)
        size = pack(key, t, budget)
        b = t.bounds
        cat[key] = {"kind": kind, "name": name, "group": group, "handle": handle,
                    "size": [round(float(s), 1) for s in (b[1] - b[0])], "min": [round(float(s), 1) for s in b[0]],
                    "bytes": size, "vol": round(float(t.volume) / 1000, 1)}
        if key in REAL:
            known_g.append(REAL[key][0] / cat[key]["vol"])
        print(f"{key:9s} {kind:5s} {cat[key]['size']} vol {cat[key]['vol']} cm3  {size // 1024} kB")
    for key, parts in PARTS.items():
        cat[key]["parts"] = []
        for pk, stl, colour, budget in parts:
            size = pack(pk, trimesh.load(M / stl), budget)
            cat[key]["parts"].append({"key": pk, "color": colour, "bytes": size})
            print(f"{pk:9s} part of {key}  {size // 1024} kB")
    k = float(np.median(known_g))
    for key, c in cat.items():
        g, mins = REAL.get(key, (None, None))
        if g is None:
            g = round(c["vol"] * k, 1)
            mins = round(g * 7 if g < 30 else 90 + g * 3.6)
        c["grams"], c["minutes"], c["estimated"] = g, mins, key not in REAL
        c["layers"] = int(round(c["size"][2] / 0.15))
    # seats
    for h, seats in SEATS.items():
        cat[h]["seats"] = []
        for (x, y, guess) in seats:
            fits = {}
            for bk in STANDERS:
                z = rest_z(mans[h], mans[bk], x, y, guess)
                # the boots are exact size, so facet noise stops the mesh about 1 mm above the pocket floor:
                # a bot that comes to rest within 1.5 mm of the floor is in the pockets and fits
                if z is not None and guess - 0.5 <= z <= guess + 1.5:
                    fits[bk] = {"p": [x, y, guess], "r": [0, 0, 0]}
            # which helmets still fit when worn in this seat (the mech's cockpit is too tight for one)
            hats = [hk for hk in HAT_FITS if (mans[hk].translate([x, y, guess + HELMET_Z]) ^ mans[h]).volume() < 10.0]
            for f in fits.values():
                f["hats"] = hats
            cat[h]["seats"].append(fits)
            print(h, (x, y, guess), {b: f["p"][2] for b, f in fits.items()}, "helmets:", hats)
    for h, surf in BEDS.items():
        fits = {}
        for bk in LYERS:
            p = lie(mans[h], mans[bk], surf)
            if p:
                fits[bk] = p
        cat[h]["seats"] = [fits]
        print(h, list(fits))
    for hat, bots in HAT_FITS.items():
        cat[hat]["wornBy"] = bots
        cat[hat]["z"] = HELMET_Z
    cat["jetpack"]["wornBy"] = PACK_FITS
    out = "/* Gablaxy Print Lab catalog, written by 3d-models/shared/printlab_pack.py. Do not edit by hand. */\n"
    out += "window.PL_CATALOG = " + json.dumps(cat, separators=(",", ":")) + ";\n"
    (ASSETS / "print-lab-catalog.js").write_text(out)
    print("catalog", len(out) // 1024, "kB, grams per cm3", round(k, 3))


if __name__ == "__main__":
    main()
