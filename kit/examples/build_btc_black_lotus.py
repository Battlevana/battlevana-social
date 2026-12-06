import os
os.environ.setdefault("BV_DIR", "/tmp/bv-cards-lotus"); os.environ.setdefault("BV_OUT", "/tmp/bv-out/btc_lotus")
os.environ.setdefault("BV_FORMAT", "btc")
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from bvpost import *  # Behind the Card: Black Lotus (Alpha printing, art Christopher Rush)

CARD, ART = f"{DIR}/black-lotus.jpg", f"{DIR}/black-lotus_art.jpg"
ACC = "#8FFE07" if THEME == "dark" else "#2372C8"

def head():
    return ('<div class="top"><div class="tag">BEHIND THE CARD</div>'
            '<div class="set">Black Lotus<small>Limited Edition Alpha · 1993</small></div></div>')

def story(title, paras, visual, top=680):
    ps = "".join(f'<p style="margin:0 0 22px;font-size:29px;line-height:1.42">{p}</p>' for p in paras)
    body = (head() + f'<div style="position:absolute;top:150px;left:64px;right:64px">{visual}</div>'
            f'<div style="position:absolute;left:64px;right:64px;top:{top}px">'
            f'<div class="name" style="font-size:52px;margin-bottom:26px">{title}</div>{ps}</div>'
            f'<div style="position:absolute;right:64px;bottom:56px">{LOGO}</div>')
    return page(body, bg=ART)

cover = page(head() +
    f'<img class="card" src="{CARD}" style="position:absolute;left:50%;top:150px;transform:translateX(-50%) rotate(-3deg);width:610px">'
    '<div class="bottom"><div><div class="name" style="font-size:72px">BLACK LOTUS</div>'
    '<div class="hook" style="font-size:27px;max-width:720px">It costs nothing to cast. Today a perfect copy is worth millions.</div></div>'
    f'{LOGO}</div>', bg=ART)

art_panel = f'<div style="width:100%;height:470px;border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.6);background:url({ART}) center/cover no-repeat"></div>'

text_panel = ('<div style="display:flex;gap:40px;align-items:center;height:470px">'
              f'<img class="card" src="{CARD}" style="width:300px;transform:rotate(-2deg)">'
              '<div style="font-size:32px;line-height:1.45;font-weight:600">{T}, Sacrifice this artifact: Add three mana of any one color.'
              f'<div style="font-size:20px;font-weight:700;letter-spacing:2px;color:{ACC};margin-top:20px">CURRENT ORACLE TEXT · ARTIFACT · ZERO MANA</div></div></div>')

banned = ('<div style="height:470px;display:flex;flex-direction:column;justify-content:center;gap:20px">' + "".join(
    f'<div style="display:flex;justify-content:space-between;align-items:center;background:rgba(0,27,46,.82);color:#F6F6F6;border:2px solid {ACC};border-radius:16px;padding:26px 36px">'
    f'<div style="font-size:34px;font-weight:700">{f}</div><div style="font-family:Cinzel;font-weight:700;font-size:36px;letter-spacing:3px;color:{ACC}">{s}</div></div>'
    for f, s in [("Vintage", "RESTRICTED"), ("Legacy", "BANNED"), ("Commander", "BANNED")]) + '</div>')

def row(year, price, note):
    return ('<div style="display:flex;align-items:center;gap:28px;background:rgba(0,27,46,.82);color:#F6F6F6;border-radius:14px;padding:16px 30px;border-left:8px solid '
            f'{ACC}"><div style="font-family:Cinzel;font-weight:700;font-size:34px;width:120px">{year}</div>'
            f'<div style="font-size:42px;font-weight:800;width:250px">{price}</div>'
            f'<div style="font-size:21px;line-height:1.3;opacity:.9">{note}</div></div>')
ladder = ('<div style="height:470px;display:flex;flex-direction:column;justify-content:space-between">'
          + row("2013", "$27,302", "high quality copy, eBay")
          + row("2019", "$166,100", "Beckett Gem Mint 9.5, eBay")
          + row("2021", "$511,100", "Beckett Gem Mint 10")
          + row("2024", "$3,000,000", "CGC Pristine 10, private sale")
          + '</div>')

slides = [
 ("01_cover", cover),
 ("02_alpha-1993", story("ALPHA 1993", [
   "Black Lotus was printed in Limited Edition Alpha, Magic's very first set, released in August 1993. Christopher Rush painted the art.",
   "Alpha was a tiny print run. Estimates for Black Lotus itself are around 1,000 to 1,100 copies. Beta and Unlimited followed in 1993, then Revised Edition left it out.",
 ], art_panel)),
 ("03_three-mana-free", story("THREE MANA FOR FREE", [
   "It costs zero to cast. Tap it, sacrifice it, and add three mana of any one colour.",
   "Play a land and a Lotus on turn one and you have four mana. It is one of the Power Nine, the most powerful cards in Magic's history.",
 ], text_panel)),
 ("04_never-again", story("RESTRICTED AND BANNED", [
   "In Vintage it is restricted: one copy in your main deck and sideboard combined. It is banned in Legacy and in Commander.",
   "It sits on the Reserved List, so it will not be reprinted in a regular set. The 2023 30th Anniversary Edition included a version that is not tournament legal.",
 ], banned)),
 ("05_price-of-power", story("THE PRICE OF POWER", [
   "Rarity and fame did the rest. In April 2024 an Alpha copy graded CGC Pristine 10 sold privately for 3 million dollars, a Guinness World Record for a Magic card.",
   "The buyer stayed anonymous.",
 ], ladder)),
 ("06_outro-emjati", cta(["black-lotus"])),
]
render(slides)
