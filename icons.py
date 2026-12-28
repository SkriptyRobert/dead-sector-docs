"""Icons of the items: python icons.py <DEAD-SECTOR project>. Small webp copies of the inventory icons, and their ids and the medicine in items.json."""
import json, os, sys
from PIL import Image
game = sys.argv[1]; src = os.path.join(game, "Assets/DeadSector/Resources/Icons"); out = "docs/public/img/items"; os.makedirs(out, exist_ok=True); path = "docs/.vitepress/theme/items.json"
items = json.load(open(os.path.join(game, "Assets/DeadSector/Resources/Items.json"), encoding="utf8"))["items"]; ids = {i["en"]: i["id"] for i in items} | {"12/70 buckshot": "12_buck"}; web = json.load(open(path, encoding="utf8"))
PL = dict(bandage="Bandaż", tourniquet="Opaska uciskowa", gauze="Gaza hemostatyczna", medkit="Apteczka", splint="Szyna", surgery="Zestaw chirurgiczny", painkiller="Leki przeciwbólowe", adrenaline="Zastrzyk adrenaliny")
USE = dict(
    bandage=["light bleeding", "slabé krvácení", "słabe krwawienie", "leichte Blutung"], tourniquet=["heavy bleeding of an arm or a leg, which stays weaker", "silné krvácení z paže nebo nohy, končetina zůstane slabší", "silne krwawienie z ręki lub nogi, kończyna pozostaje słabsza", "starke Blutung an Arm oder Bein, das Glied bleibt schwächer"],
    gauze=["any bleeding, chest and head too", "jakékoli krvácení, i hruď a hlava", "każde krwawienie, także klatka i głowa", "jede Blutung, auch Brust und Kopf"], medkit=["health and light bleeding", "zdraví a slabé krvácení", "zdrowie i słabe krwawienie", "Gesundheit und leichte Blutung"], splint=["a broken bone", "zlomenina", "złamanie", "Knochenbruch"],
    surgery=["splinters out, a destroyed limb back to 60%", "vyndá střepiny, zničenou končetinu vrátí na 60 %", "usuwa odłamki, zniszczona kończyna wraca do 60%", "Splitter heraus, ein zerstörtes Glied zurück auf 60 %"], painkiller=["three minutes without pain, heals nothing", "tři minuty bez bolesti, nic neléčí", "trzy minuty bez bólu, niczego nie leczy", "drei Minuten ohne Schmerz, heilt nichts"], adrenaline=["one minute without pain and more breath", "minuta bez bolesti a víc dechu", "minuta bez bólu i więcej tchu", "eine Minute ohne Schmerz und mehr Atem"])
L = ("en", "cs", "pl", "de")
web["meds"] = [dict(id=i["id"], cs=i["cs"], en=i["en"], de=i["de"], pl=PL[i["id"]], seconds=i["seconds"], price=i["price"], use=dict(zip(L, USE[i["id"]]))) for i in items if i["kind"] == "med"]
lost = []
def mark(i): i["id"] = ids.get(i["en"]) or lost.append(i["en"]) or ""; return i["id"]
used = {mark(i) for g in (*[s["parts"] for s in web["slots"]], *[p["loot"] for p in web["places"]], web["ammo"]) for i in g} | {m["id"] for m in web["meds"]} | {"grenade"}; used.discard("")
wide = {i["id"]: (i["w"], i["h"]) for i in items}
for n in sorted(used):
    p = Image.open(f"{src}/{n}.png").convert("RGBA"); p = p.crop(p.getbbox()); p.thumbnail((240, 180), Image.LANCZOS); p.save(f"{out}/{n}.webp", quality=84, method=6)
json.dump(web, open(path, "w", encoding="utf8", newline="\n"), ensure_ascii=False, indent=1); print(len(used), "icons", sum(os.path.getsize(f"{out}/{f}") for f in os.listdir(out)) // 1024, "KB, without id:", lost)
