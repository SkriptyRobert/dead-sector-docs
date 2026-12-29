"""Copies pictures from the game and the models into docs/public/img. python pictures.py <game project> <fps-assets>. Needs Pillow."""
import os, sys
from PIL import Image
G, A = sys.argv[1:3]; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs/public/img"); os.makedirs(O, exist_ok=True)
def put(src, name, w=1440, box=None, q=86, lift=1.):
    if not os.path.exists(src): return print("NO", src)
    i = Image.open(src).convert("RGB"); i = i.crop([round(a * b) for a, b in zip(box, i.size * 2)]) if box else i; i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) if i.width > w else i; i = i.point([round(255 * (v / 255) ** lift) for v in range(256)] * 3) if lift != 1 else i; i.save(os.path.join(O, name + ".jpg"), quality=q, optimize=True, progressive=True)
C = lambda n: f"{G}/Captures/{n}.png"; K = lambda n: f"{G}/Local/operator/{n}.png"
# night, wet concrete, light only from lamps. The views are taken by Tools/web_views.cs of the game
put(C("web_pier"), "hero", 2400); put(C("web_sea"), "wide_story", 2000); put(f"{G}/Assets/DeadSector/Resources/HarborMap.jpg", "map_paper", 1800)
for n in ("bow", "alley", "customs", "hold", "engine", "bridge"): put(C("web_" + n), n, 1200)
for w in "carbine smg ak shotgun sniper pistol rpg".split(): put(f"{A}/weapons/guns/{w}/pictures/hero.jpg", "gun_" + w, 1800)
put(C("web_bow"), "log_bow"); put(f"{A}/weapons/guns/ak/pictures/near_left.jpg", "log_ak"); put(f"{A}/weapons/guns/ak/pictures/hero.jpg", "go_arsenal", 1400, (.42, 0, .9, 1)); put(C("web_quay"), "go_devlog")
# taken in the running game: Editor/GunTourShots.cs and Editor/MatchStills.cs
for n in "quay nvg2 nvg4 ir customs dot sniper_quay walls swing".split(): put(C("play_" + {"nvg4": "nvg4_yard", "ir": "nvg4", "dot": "dot"}.get(n, n)), "play_" + n, 1800 if n in "quay nvg2 nvg4 walls swing" else 1200)
for n, m, b in (("2_3", "stairs", (0, .05, .95, 1)), ("2_0", "team", (0, .05, .95, 1)), ("1_2", "sniper", (.28, .26, 1, .98))): put(C("team_" + n), "match_" + m, 1200, b, lift=.85)
put(C("play_knife_alley"), "play_knife", 1800)
for n in ("grip_hold", "grip_eye", "glove_knife"): put(C("pro_" + n), n, 1800)
put(C("pro_grip_grip"), "grip_side", 1200)                                      # rendered in Blender, not a view of the game
GROUND = (34, 38, 43)
def man(src, name, size, tall, at=.5, top=.04, flip=False):
    """A figure without a ground on the grey of the page. tall: height of the figure against the picture, over 1 cuts the legs"""
    if not os.path.exists(src): return print("NO", src)
    i = Image.open(src).convert("RGBA"); i = i.crop(i.getchannel("A").point(lambda a: 255 * (a > 20)).getbbox()); r = size[1] * tall / i.height; i = i.resize((round(i.width * r), round(i.height * r)), Image.LANCZOS); g = Image.new("RGBA", size, GROUND + (255,)); layer = Image.new("RGBA", size); layer.paste(i, (round(size[0] * at - i.width / 2), round(size[1] * top))); g.alpha_composite(layer); g.convert("RGB").save(os.path.join(O, name + ".jpg"), quality=90, optimize=True, progressive=True)
def group(srcs, name, size=(1440, 960)):
    if not all(map(os.path.exists, srcs)): return print("NO group")
    g = Image.new("RGBA", size, GROUND + (255,)); n = len(srcs)
    for k, p in enumerate(srcs): i = Image.open(p).convert("RGBA"); i = i.crop(i.getchannel("A").point(lambda a: 255 * (a > 20)).getbbox()); r = size[1] * .9 / i.height; i = i.resize((round(i.width * r), round(i.height * r)), Image.LANCZOS); g.alpha_composite(i, (max(0, min(size[0] - i.width, round(size[0] * (k + .5) / n - i.width / 2))), size[1] - i.height - 30))
    g.convert("RGB").save(os.path.join(O, name + ".jpg"), quality=90, optimize=True, progressive=True)
A_ = lambda s: K("art_" + s)
for s, at in (("ops", .47), ("pmc", .54), ("pir", .52)): man(A_(s), "side_" + s, (1200, 1240), 1.42, at)
man(A_("ops"), "go_factions", (800, 1000), 1.75, .52); group([A_(s) for s in ("ops", "pmc", "pir")], "log_soldiers", (1500, 1000)); put(f"{G}/Local/forge/look/new_near.jpg", "log_hands")
