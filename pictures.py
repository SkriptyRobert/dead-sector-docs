"""Copies pictures from the game and the models into docs/public/img. python pictures.py <game project> <fps-assets>. Needs Pillow."""
import os, sys
from PIL import Image
G, A = sys.argv[1:3]; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs/public/img"); os.makedirs(O, exist_ok=True)
def put(src, name, w=1440, box=None, q=86):
    if not os.path.exists(src): return print("NO", src)
    i = Image.open(src).convert("RGB"); i = i.crop([round(a * b) for a, b in zip(box, i.size * 2)]) if box else i; i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) if i.width > w else i; i.save(os.path.join(O, name + ".jpg"), quality=q, optimize=True, progressive=True)
C = lambda n: f"{G}/Captures/{n}.png"; K = lambda n: f"{G}/Local/operator/{n}.png"
put(C("web_bow") if os.path.exists(C("web_bow")) else C("bow"), "hero", 2400); put(C("above"), "wide_story", 1800); put(C("plan"), "plan", 2000)
for n in ("bow", "alley", "hold", "engine", "helm", "POST_customs"): put(C(n), n, 1000)
for w in "carbine smg ak shotgun sniper rpg".split(): put(f"{A}/weapons/guns/{w}/pictures/hero.jpg", "gun_" + w, 1800)
put(C("bow"), "log_bow"); put(f"{A}/weapons/guns/ak/pictures/near_left.jpg", "log_ak"); put(f"{A}/weapons/guns/ak/pictures/hero.jpg", "go_arsenal", 1400, (.42, 0, .9, 1)); put(C("POST_crane_level"), "go_devlog")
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
