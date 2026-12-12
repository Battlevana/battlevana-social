"""Heavy Hitter Reel: the most expensive card sold at Emjati last month (monthly, start of the month).
Usage: python3 kit/build_reel_heavyhitter.py <spec.json> <out-dir>

18 s, 1080x1920, 30 fps. The card rotates over its Y axis (front and official card back), the price rolls in,
then the CTA. Accent platinum #C9D1DC; a glow colour per card (e.g. emerald for Mox Emerald).
spec.json:
{
  "month": "NOVEMBER 2026",
  "front": "/tmp/spoilers/extra/mox-emerald-2ed.jpg",
  "back":  "/tmp/spoilers/extra/back-<card_back_id>.jpg",
  "name": "MOX EMERALD", "edition": "Unlimited Edition · 1993",
  "price": "€3,699",                       # exactly as Tim gave it, formatted €1,234
  "glow": "#1FBF72"                        # colour of the card (green, blue, red, ...); optional
}
Writes reel.mp4, cover.jpg (frame at 7.5 s, card facing front), story.jpg, frames/."""
import sys, json, html, pathlib, shutil, subprocess
from PIL import Image
from playwright.sync_api import sync_playwright

K = pathlib.Path(__file__).resolve().parent
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
e = html.escape
FPS, DUR = 30, 18.0
A = K / "assets"
glow = spec.get("glow", "#C9D1DC")
uri = lambda p: pathlib.Path(p).resolve().as_uri()

# price: static characters + rolling digit strips
DH = 150  # digit height px
digits_html, i = "", 0
for ch in spec["price"]:
    if ch.isdigit():
        strip = "".join(f"<b>{n}</b>" for n in range(10))
        d = int(ch)
        digits_html += (f'<span class="dg"><span class="strip" style="--to:-{d*DH}px;animation-delay:{3.0 + i*0.18:.2f}s">{strip}</span></span>')
        i += 1
    else:
        digits_html += f'<span class="st">{e(ch)}</span>'

page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cinzel;src:url({uri(A/'cinzel.ttf')});font-weight:400 900}}
@font-face{{font-family:OS;src:url({uri(A/'opensans.ttf')});font-weight:300 800}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#001B2E;font-family:OS;color:#F6F6F6}}
:root{{--a:#C9D1DC;--g:{glow}}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse 70% 42% at 50% 38%, color-mix(in srgb, var(--g) 38%, transparent), transparent 70%),
  radial-gradient(ellipse 50% 30% at 50% 0%, rgba(255,255,255,.10), transparent 70%), #001B2E;animation:bgpulse 18s ease-in-out both}}
@keyframes bgpulse{{0%{{opacity:.0}}8%{{opacity:1}}50%{{opacity:.85}}100%{{opacity:1}}}}
.beam{{position:absolute;left:50%;top:-200px;width:900px;height:1500px;margin-left:-450px;background:linear-gradient(180deg,rgba(255,255,255,.10),transparent 75%);
  clip-path:polygon(40% 0,60% 0,100% 100%,0 100%);animation:fadein 1.2s ease .2s both}}
@keyframes fadein{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes in-up{{from{{opacity:0;transform:translateY(50px)}}to{{opacity:1;transform:none}}}}
@keyframes in-left{{from{{opacity:0;transform:translateX(-70px)}}to{{opacity:1;transform:none}}}}
@keyframes out{{to{{opacity:0;transform:translateY(-30px)}}}}
.tag{{position:absolute;left:90px;top:262px;background:var(--a);color:#001B2E;font-family:Cinzel;font-weight:700;font-size:42px;letter-spacing:3px;padding:12px 28px;border-radius:10px;animation:in-left .5s cubic-bezier(.2,.8,.2,1) .2s both}}
.month{{position:absolute;right:90px;top:280px;font-weight:800;letter-spacing:5px;font-size:28px;color:var(--a);animation:fadein .6s ease .5s both}}
.sub{{position:absolute;left:90px;right:90px;top:356px;font-size:32px;font-weight:600;color:#cfd6dd;animation:in-up .5s ease .7s both}}
.stage{{position:absolute;left:0;right:0;top:440px;height:880px;perspective:2200px;perspective-origin:50% 50%;animation:fadein .6s ease .1s both}}
.wrap{{position:absolute;left:0;right:0;top:0;height:880px;transform-style:preserve-3d;animation:drop .9s cubic-bezier(.2,.8,.2,1) .1s both}}
.card{{position:absolute;left:50%;top:0;width:610px;height:852px;margin-left:-305px;transform-style:preserve-3d;
  animation:spin 13s cubic-bezier(.45,0,.55,1) 1.0s both}}
@keyframes drop{{from{{transform:translateY(-140px)}}to{{transform:none}}}}
@keyframes spin{{0%{{transform:rotateY(0deg)}}100%{{transform:rotateY(720deg)}}}}
.face{{position:absolute;inset:0;border-radius:30px;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden;box-shadow:0 0 70px color-mix(in srgb, var(--g) 55%, transparent)}}
.face img{{width:100%;height:100%;display:block}}
.back{{transform:rotateY(180deg)}}
.sheen{{position:absolute;inset:0;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.35) 48%,transparent 60%);background-size:250% 100%;animation:sheen 3s ease-in-out 1s infinite}}
@keyframes sheen{{from{{background-position:120% 0}}to{{background-position:-120% 0}}}}
.floor{{position:absolute;left:50%;top:1300px;width:560px;height:60px;margin-left:-280px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),transparent);animation:fadein 1s ease .6s both}}
.price{{position:absolute;left:0;right:0;top:1350px;text-align:center;animation:out .4s ease 14.6s both}}
.price small{{display:block;font-size:30px;font-weight:800;letter-spacing:8px;color:var(--a);animation:fadein .4s ease 2.7s both}}
.num{{display:inline-flex;align-items:flex-start;height:{DH}px;overflow:hidden;font-family:Cinzel;font-weight:700;font-size:{int(DH*0.92)}px;line-height:{DH}px;margin-top:14px;
  text-shadow:0 0 40px color-mix(in srgb, var(--g) 60%, transparent);animation:fadein .3s ease 2.9s both}}
.dg{{display:inline-block;height:{DH}px;overflow:hidden}}
.strip{{display:flex;flex-direction:column;animation:roll 1.4s cubic-bezier(.15,.85,.25,1) both}}
.strip b{{display:block;height:{DH}px;font-weight:700}}
@keyframes roll{{from{{transform:translateY(0)}}to{{transform:translateY(var(--to))}}}}
.st{{display:inline-block}}
.nm{{font-family:Cinzel;font-weight:700;font-size:60px;margin-top:22px;animation:in-up .5s ease 4.6s both}}
.ed{{font-size:28px;color:#cfd6dd;margin-top:6px;animation:in-up .5s ease 4.9s both}}
.cta{{position:absolute;left:90px;right:90px;top:1350px;text-align:center;animation:in-up .5s ease 15.0s both}}
.cta .q{{font-family:Cinzel;font-weight:700;font-size:50px;line-height:1.15}}
.cta .p{{font-size:30px;font-weight:700;margin-top:18px}}
.cta img{{width:380px;margin-top:16px;filter:brightness(0) invert(1)}}
.cta span{{display:block;margin-top:10px;font-weight:800;letter-spacing:4px;color:var(--a);font-size:24px}}
.shield{{position:absolute;left:50%;bottom:70px;width:64px;margin-left:-32px;opacity:.9;animation:fadein .6s ease .6s both}}
</style></head><body>
<div class="bg"></div><div class="beam"></div>
<span class="tag">HEAVY HITTER</span><span class="month">{e(spec["month"])}</span>
<div class="sub">{e(spec.get("sub", "The most expensive card sold at Emjati"))}</div>
<div class="stage"><div class="wrap"><div class="card"><div class="face front"><img src="{uri(spec['front'])}"><div class="sheen"></div></div>
<div class="face back"><img src="{uri(spec['back'])}"></div></div></div></div>
<div class="floor"></div>
<div class="price"><small>SOLD FOR</small><div class="num">{digits_html}</div>
 <div class="nm">{e(spec["name"])}</div><div class="ed">{e(spec["edition"])}</div></div>
<div class="cta"><div class="q">Looking for a heavy hitter<br>of your own?</div><div class="p">Check out our partner</div>
 <img src="{uri(A/'emjati-logo.svg')}"><span>EMJATI.COM · FOLLOW @BATTLEVANA</span></div>
<img class="shield" src="{uri(A/'shield_white.png')}">
</body></html>"""
(out / "reel.html").write_text(page)

frames = out / "frames"; shutil.rmtree(frames, ignore_errors=True); frames.mkdir()
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto((out / "reel.html").as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
    pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
    only = [float(x) for x in sys.argv[3:]]          # optional: render only these seconds (for checking)
    ts = only or [i / FPS for i in range(int(DUR * FPS))]
    for i, t in enumerate(ts):
        pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={t * 1000})")
        pg.screenshot(path=str(frames / (f"key_{t:05.2f}.png" if only else f"f{i:05d}.jpg")), type="png" if only else "jpeg", **({} if only else {"quality": 92}))
    br.close()
if only: sys.exit(0)

audio = out / "audio.wav"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
  "aevalsrc='0.05*sin(2*PI*98*t)*(0.6+0.4*sin(2*PI*0.3*t))+0.03*sin(2*PI*146.8*t)+0.025*sin(2*PI*196*t)*(0.5+0.5*sin(2*PI*0.4*t))':s=44100:d=18",
  "-f", "lavfi", "-i", "anoisesrc=d=0.7:c=pink:a=0.5",
  "-f", "lavfi", "-i", "aevalsrc='0.35*(sin(2*PI*1318*t)+0.6*sin(2*PI*1975*t))*exp(-5*t)':s=44100:d=1.2",
  "-filter_complex", "[0]lowpass=f=900,afade=t=in:d=1,afade=t=out:st=16.5:d=1.5[pad];"
  "[1]bandpass=f=1100:w=900,afade=t=in:d=0.3,afade=t=out:st=0.3:d=0.4,volume=0.5,asplit=2[w1][w2];[w1]adelay=100|100[a1];[w2]adelay=14500|14500[a2];"
  "[2]asplit=2[c1][c2];[c1]adelay=3600|3600[b1];[c2]adelay=4400|4400,volume=0.6[b2];"
  "[pad][a1][a2][b1][b2]amix=inputs=5:normalize=0,alimiter=limit=0.8[o]", "-map", "[o]", "-t", "18", str(audio)], check=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", str(frames / "f%05d.jpg"), "-i", str(audio),
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", "-shortest", str(out / "reel.mp4")], check=True)
shutil.copy(frames / "f00225.jpg", out / "cover.jpg")
subprocess.run([sys.executable, str(K / "build_story.py"), str(out / "cover.jpg"), "heavy", "dark", str(out / "story.png")], check=True)
Image.open(out / "story.png").convert("RGB").save(out / "story.jpg", quality=90)
print("done", out)
