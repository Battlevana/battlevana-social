"""Glossary Reel ("Magic Slang"), design approved by Tim on 6 Dec 2026 (Tutor reel v6).
Usage: python3 kit/build_reel_glossary.py <spec.json> <out-dir>

24 s, 1080x1920, 30 fps, Cinzel + Open Sans, accent teal #19C3B1, generated soft sound bed.
Scenes: 1 hook (full-bleed card art, gradient, particles, MAGIC SLANG + term)  2 definition
        3 origin / classic card with spotlight on its text box  4 comparison of two cards + tip
        5 outro (logo, "More magic slang? Make sure to follow BattleVana", Emjati). Small shield bottom centre in 1-4.

spec.json:
{
  "term": "MILL", "pos": "VERB / NOUN",
  "art": "/path/opening_art_crop.jpg", "art_pos": "center 40%",
  "definition": "Putting cards from the top of a library into the *graveyard*.",   # *word* = highlighted
  "note": "\\"Mill them out\\" = empty their library so they can't draw.",
  "s3_kicker": "Named after", "s3_title": "MILLSTONE", "s3_card": "/path/card.jpg",
  "s3_meta": "<b>Antiquities, 1994.</b> Two at a time, every turn.",              # trusted HTML (b only)
  "s4_head": ["TWO SIDES", "OF MILL"],
  "s4_cards": [["/path/a.jpg", "Glimpse the Unthinkable", "MILL YOUR OPPONENT"], ["/path/b.jpg", "Stitcher's Supplier", "MILL YOURSELF"]],
  "s4_tip": "..."
}
Writes reel.mp4, cover.jpg (frame at 2.2 s), story.jpg (cover in the story frame) and frames to <out-dir>.
Facts on the slides must be checked against sources and Oracle text before building (RUNBOOK section 11)."""
import sys, json, html, random, pathlib, shutil, subprocess
from PIL import Image, ImageFilter, ImageEnhance
from playwright.sync_api import sync_playwright

K = pathlib.Path(__file__).resolve().parent
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
e = html.escape
FPS, DUR = 30, 24.0

# opening art: enlarge + gentle sharpen (art crops are small)
im = Image.open(spec["art"]).convert("RGB")
im = im.resize((1600, int(1600 * im.height / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
ImageEnhance.Color(im).enhance(1.15).save(out / "art_big.jpg", quality=93)
shield = K / "assets" / "shield_white.png"

css = (K / "reel" / "glossary.css.html").read_text().replace("ASSETS", (K / "assets").as_uri()).replace("ARTBIG", (out / "art_big.jpg").as_uri())
css = css.replace("center 40%/cover", spec.get("art_pos", "center 40%") + "/cover")

term = spec["term"].upper()
lines = term.split() if len(term) > 7 else [term]
big = 230 if len(lines) == 1 and len(term) <= 5 else 200 if len(lines) == 1 else 180
off = (len(lines) - 1) * int(big * 1.0)
css = css.replace("#s1 .tag{position:absolute;left:90px;top:1220px", f"#s1 .tag{{position:absolute;left:90px;top:{1220 - off}px")
css = css.replace("#s1 .big{position:absolute;left:80px;top:1340px", f"#s1 .big{{position:absolute;left:80px;top:{1340 - off}px;flex-direction:column")
css = css.replace("font-size:230px", f"font-size:{big}px")
t3 = spec["s3_title"].upper(); s3size = 96 if len(t3) <= 11 else 78 if len(t3) <= 14 else 66
css = css.replace("#s3 .head b{display:block;font-family:Cinzel;font-weight:700;font-size:96px", f"#s3 .head b{{display:block;font-family:Cinzel;font-weight:700;font-size:{s3size}px")
words = spec["definition"].split()
if len(words) > 10: css = css.replace("top:640px;font-size:76px", "top:640px;font-size:64px")

random.seed(term)
pts = "".join(f'<i class="pt" style="left:{random.randint(60,1000)}px;top:{random.randint(500,1150)}px;width:{(w:=random.choice([6,8,10,12]))}px;height:{w}px;'
              f'animation-duration:{random.uniform(2.2,3.4):.2f}s;animation-delay:{random.uniform(0,1.4):.2f}s"></i>' for _ in range(34))
d = 0.5; letters = ""
for ln in lines:
    row = ""
    for ch in ln:
        row += f'<span style="animation-delay:{d:.2f}s">{e(ch)}</span>'; d += 0.1
    letters += f'<div style="display:flex">{row}</div>'
dw, t, on = "", 3.6, False
for w in words:
    if w.startswith("*"): on = True
    hl = on
    if w.rstrip(".,!?").endswith("*"): on = False
    w2 = w.replace("*", "")
    dw += f'<span{" class=\"hl\"" if hl else ""} style="animation-delay:{t:.2f}s">{e(w2)}</span>'; t += 0.17
c3 = pathlib.Path(spec["s3_card"]).resolve().as_uri()
(a, an, al), (b, bn, bl) = spec["s4_cards"]
body = f"""<body>
<div class="bg"></div><div class="prog"></div>
<div class="sc" id="s1"><div class="art"></div><div class="tint"></div><div class="shade"></div><div class="sweep"></div>{pts}<span class="tag">MAGIC SLANG</span>
 <div class="big">{letters}</div>
 <div class="q">What does it <b>mean</b>?</div></div>
<div class="sc" id="s2"><div class="head"><small>{e(term)} · {e(spec.get("pos","NOUN"))}</small>{e(term)}</div>
 <div class="def">{dw}</div>
 <div class="note">{e(spec["note"])}</div></div>
<div class="sc" id="s3"><div class="head">{e(spec.get("s3_kicker","Named after"))}<b>{e(t3)}</b></div>
 <img class="card" src="{c3}"><div class="box"></div>
 <div class="meta">{spec["s3_meta"]}</div></div>
<div class="sc" id="s4"><div class="head">{e(spec["s4_head"][0])}<br><em>{e(spec["s4_head"][1])}</em></div>
 <div class="c c1"><img src="{pathlib.Path(a).resolve().as_uri()}"><div>{e(an)}<span>{e(al)}</span></div></div>
 <div class="c c2"><img src="{pathlib.Path(b).resolve().as_uri()}"><div>{e(bn)}<span>{e(bl)}</span></div></div>
 <div class="tip">{e(spec["s4_tip"])}</div></div>
<img class="shield" src="{shield.as_uri()}">
<div class="sc" id="s5"><img class="logo" src="{(K/'assets'/'logo_white_crop.png').as_uri()}">
 <div class="t">MORE MAGIC SLANG?<small>Make sure to follow</small><em>BATTLEVANA</em></div>
 <div class="p"><div>Looking for cards?</div><small>Check out our partner</small><img src="{(K/'assets'/'emjati-logo.svg').as_uri()}"><span>EMJATI.COM</span></div></div>
</body></html>"""
page = out / "reel.html"; page.write_text(css + body)

frames = out / "frames"; shutil.rmtree(frames, ignore_errors=True); frames.mkdir()
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(page.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
    pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
    for i in range(int(DUR * FPS)):
        pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={i * 1000 / FPS})")
        pg.screenshot(path=str(frames / f"f{i:05d}.jpg"), type="jpeg", quality=92)
    br.close()

audio = K / "reel" / "glossary_audio.wav"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", str(frames / "f%05d.jpg"), "-i", str(audio),
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", "-shortest", str(out / "reel.mp4")], check=True)
shutil.copy(frames / "f00066.jpg", out / "cover.jpg")
subprocess.run([sys.executable, str(K / "build_story.py"), str(out / "cover.jpg"), "glossary", "dark", str(out / "story.png")], check=True)
Image.open(out / "story.png").convert("RGB").save(out / "story.jpg", quality=90)
print("done", out)
