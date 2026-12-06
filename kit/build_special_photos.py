"""Special post with photos (copy of build_event.py: format special, tag EXHIBITION, accent #F24624). Based on: Event post ("Live tonight" style, chosen by Tim on 4 Dec 2026).
Usage: python3 kit/build_event.py <spec.json> <out-dir>
spec.json:
{
  "title": "COMMANDER NIGHT",            # Cinzel, keep it short
  "subtitle": "THE GAME VAULT",          # optional, venue or organiser, shown in the event colour
  "bar": [["When","Fri 4 Dec · 19:30"], ["Where","Ghent"], ["Format","Commander"]],   # 1–3 items
  "photos": [                            # first = cover; max 9 (cover + 8 photo slides)
    {"path": "/tmp/media/a.jpg", "caption": "", "focus": "50% 40%"},
    {"path": "/tmp/media/b.jpg", "caption": "Round 1"}
  ]
}
Writes NN_*.png slides (cover, one per extra photo, outro) and story.png to <out-dir>.
Always dark theme (photos carry the post). Accent #A64DFF."""
import sys, os, json, pathlib, subprocess
from PIL import Image, ImageOps

spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
work = out / "_photos"; work.mkdir(exist_ok=True)
photos = spec["photos"][:9]
assert photos, "at least one photo"
for i, ph in enumerate(photos):   # fix rotation, convert to JPEG, cap size
    try:
        from pillow_heif import register_heif_opener; register_heif_opener()
    except Exception: pass
    im = ImageOps.exif_transpose(Image.open(ph["path"])).convert("RGB")
    im.thumbnail((2400, 2400)); im.save(work / f"p{i}.jpg", quality=92)
# alias for the outro background
(work / "cover_art.jpg").write_bytes((work / "p0.jpg").read_bytes())

os.environ.update(BV_DIR=str(work), BV_OUT=str(out / "_r"), BV_THEME="dark", BV_FORMAT="special")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from bvpost import page, e, cta, render, OUT   # noqa: E402

def clean(t): return e(t.upper())

STYLE = """<style>
.ph{position:absolute;inset:0;background-size:cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,27,46,.55) 0%,rgba(0,27,46,0) 26%,rgba(0,27,46,.12) 50%,rgba(0,27,46,.96) 80%)}
.sh2{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,27,46,.5) 0%,rgba(0,27,46,0) 20%,rgba(0,27,46,0) 75%,rgba(0,27,46,.85) 100%)}
.etag{position:absolute;top:64px;left:64px;background:#F14624;color:#fff;font-family:Cinzel;font-weight:700;font-size:40px;letter-spacing:2px;padding:10px 24px;border-radius:8px}
.eh1{position:absolute;left:64px;right:240px;bottom:260px;font-family:Cinzel;font-weight:700;font-size:SIZEpx;line-height:1.02}
.eh1 em{display:block;font-style:normal;color:#F14624;font-size:SUBpx;margin-top:10px}
.ebar{position:absolute;left:64px;right:64px;bottom:96px;display:flex;gap:16px}
.ebar div{flex:1;border-top:3px solid #F14624;padding-top:16px;font-size:22px;color:#cfd6dd}
.ebar b{display:block;color:#fff;font-size:30px;margin-top:4px}
.elogo{position:absolute;right:64px;bottom:262px;width:130px}
.ecap{position:absolute;left:64px;right:240px;bottom:84px;font-size:34px;font-weight:700}
.elogo2{position:absolute;right:64px;bottom:72px;width:110px}
</style>"""
title = clean(spec["title"]); size = 118 if len(title) <= 16 else 96 if len(title) <= 24 else 80
sub = f'<em>{clean(spec["subtitle"])}</em>' if spec.get("subtitle") else ""
subsize = 60 if len(spec.get("subtitle", "")) <= 12 else 46 if len(spec.get("subtitle", "")) <= 18 else 38
bar = "".join(f'<div>{e(k)}<b>{e(v)}</b></div>' for k, v in spec.get("bar", [])[:3])
def bgp(i): return f'background-image:url({work}/p{i}.jpg);background-position:{photos[i].get("focus","center")}'
slides = []
slides.append(("01_cover", page(STYLE.replace("SUB", str(subsize)).replace("SIZE", str(size)) + f'<div class="ph" style="{bgp(0)}"></div><div class="sh"></div><span class="etag">EXHIBITION</span>'
               f'<h1 class="eh1">{title}{sub}</h1><div class="ebar">{bar}</div><img class="elogo" src="assets/logo_white_crop.png">')))
for i in range(1, len(photos)):
    cap = f'<div class="ecap">{e(photos[i]["caption"])}</div>' if photos[i].get("caption") else ""
    slides.append((f"{i+1:02d}_photo", page(STYLE.replace("SUB", str(subsize)).replace("SIZE", str(size)) + f'<div class="ph" style="{bgp(i)}"></div><div class="sh2"></div><span class="etag">EXHIBITION</span>{cap}'
                   '<img class="elogo2" src="assets/logo_white_crop.png">')))
slides.append((f"{len(photos)+1:02d}_outro", cta(["cover"])))
# page() wraps with .bg/.shade; full-bleed slides hide them
slides = [(n, h.replace('<div class="shade"></div>', '' if n != slides[-1][0] else '<div class="shade"></div>')) for n, h in slides]
render(slides)
for f in OUT.glob("*.png"): f.rename(out / f.name)
subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve().parent / "build_story.py"), str(out / "01_cover.png"), "special", "dark", str(out / "story.png")], check=True)
print("done", sorted(p.name for p in out.glob("*.png")))
