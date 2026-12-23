# Makes the Android and iPhone app icons and splash screens from the website's icons.
import os, glob
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); app = os.path.dirname(here); site = os.path.dirname(app)
icon = Image.open(os.path.join(site, "icons/icon-512.png")).convert("RGBA")
mask = Image.open(os.path.join(site, "icons/maskable-512.png")).convert("RGBA")
BG = (11, 58, 50)
res = os.path.join(app, "android/app/src/main/res")
for d, s in {"mdpi":48, "hdpi":72, "xhdpi":96, "xxhdpi":144, "xxxhdpi":192}.items():
    f = s * 108 // 48
    mask.resize((f, f), Image.LANCZOS).save(f"{res}/mipmap-{d}/ic_launcher_foreground.png")
    mask.resize((s, s), Image.LANCZOS).save(f"{res}/mipmap-{d}/ic_launcher.png")
    r = mask.resize((s, s), Image.LANCZOS); m = Image.new("L", (s, s), 0)
    from PIL import ImageDraw; ImageDraw.Draw(m).ellipse((0, 0, s-1, s-1), fill=255); r.putalpha(m); r.save(f"{res}/mipmap-{d}/ic_launcher_round.png")
open(f"{res}/values/ic_launcher_background.xml", "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0B3A32</color>\n</resources>\n')
def splash(path):
    w, h = Image.open(path).size; im = Image.new("RGB", (w, h), BG); s = int(min(w, h) * 0.32)
    ic = icon.resize((s, s), Image.LANCZOS); im.paste(ic, ((w-s)//2, (h-s)//2), ic); im.save(path)
for p in glob.glob(f"{res}/drawable*/splash.png"): splash(p)
ios = os.path.join(app, "ios/App/App/Assets.xcassets")
for p in glob.glob(f"{ios}/AppIcon.appiconset/*.png"):
    w, h = Image.open(p).size; Image.alpha_composite(Image.new("RGBA", icon.size, BG + (255,)), icon).convert("RGB").resize((w, h), Image.LANCZOS).save(p)
for p in glob.glob(f"{ios}/Splash.imageset/*.png"): splash(p)
print("icons and splash screens done")
