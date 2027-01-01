import os
os.environ.setdefault("BV_DIR", "/tmp/bv-cards-dragon"); os.environ.setdefault("BV_OUT", "/tmp/bv-out/btc_dragon")
os.environ.setdefault("BV_FORMAT", "btc")
import sys, pathlib; sys.path.insert(0, "/home/claude/battlevana-social/kit")
from bvpost import *  # Behind the Card: Shichifukujin Dragon (Celebration Cards, 1996, art Christopher Rush)

CARD, ART = f"{DIR}/shichifukujin-dragon.jpg", f"{DIR}/shichifukujin-dragon_art.jpg"
ACC = "#8FFE07" if THEME == "dark" else "#2372C8"

def head():
    return ('<div class="top"><div class="tag">BEHIND THE CARD</div>'
            '<div class="set">Shichifukujin Dragon<small>Celebration Cards · 1996</small></div></div>')

def story(title, paras, visual, top=680):
    ps = "".join(f'<p style="margin:0 0 22px;font-size:29px;line-height:1.42">{p}</p>' for p in paras)
    body = (head() + f'<div style="position:absolute;top:150px;left:64px;right:64px">{visual}</div>'
            f'<div style="position:absolute;left:64px;right:64px;top:{top}px">'
            f'<div class="name" style="font-size:52px;margin-bottom:26px">{title}</div>{ps}</div>'
            f'<div style="position:absolute;right:64px;bottom:56px">{LOGO}</div>')
    return page(body, bg=ART)

cover = page(head() +
    f'<img class="card" src="{CARD}" style="position:absolute;left:50%;top:150px;transform:translateX(-50%) rotate(-3deg);width:610px">'
    '<div class="bottom"><div><div class="name" style="font-size:66px">SHICHIFUKUJIN DRAGON</div>'
    '<div class="hook" style="font-size:27px;max-width:760px">One card. One copy. Made for a single room in Tokyo.</div></div>'
    f'{LOGO}</div>', bg=ART)

art_panel = f'<div style="width:100%;height:470px;border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.6);background:url({ART}) center/cover no-repeat"></div>'

text_panel = ('<div style="display:flex;gap:40px;align-items:center;height:470px">'
              f'<img class="card" src="{CARD}" style="width:300px;transform:rotate(2deg)">'
              '<div style="font-size:28px;line-height:1.4;font-weight:600">It enters with seven +1/+1 counters. '
              'For RRR you can sacrifice two counters and get three back at end of turn, as a sorcery.'
              f'<div style="font-size:19px;font-weight:700;letter-spacing:2px;color:{ACC};margin-top:20px">SUMMON DRAGON · 6RRR · ART CHRISTOPHER RUSH</div></div></div>')

def row(label, big, note):
    return ('<div style="display:flex;align-items:center;gap:26px;background:rgba(0,27,46,.82);color:#F6F6F6;border-radius:14px;padding:16px 30px;border-left:8px solid '
            f'{ACC}"><div style="font-family:Cinzel;font-weight:700;font-size:28px;width:150px">{label}</div>'
            f'<div style="font-size:38px;font-weight:800;width:250px">{big}</div>'
            f'<div style="font-size:21px;line-height:1.3;opacity:.9">{note}</div></div>')
rare = ('<div style="height:470px;display:flex;flex-direction:column;justify-content:space-between">'
        + row("1996", "Made", "For the opening of the DCI Tournament Center in Tokyo")
        + row("COPIES", "One", "A unique Magic card")
        + row("SHARED", "With 1996 World Champion", "Both are listed by Guinness as rarest trading card")
        + '</div>')

slides = [
 ("01_cover", cover),
 ("02_a-gift-for-tokyo", story("A GIFT FOR TOKYO", [
   "In 1996 the DCI Tournament Center opened in Tokyo. To mark the occasion, Wizards of the Coast made a card for it: one single copy, meant as a good-luck charm.",
   "The name comes from the Shichifukujin, the Seven Deities of Good Fortune in Japanese mythology.",
 ], art_panel)),
 ("03_seven-heads", story("SEVEN HEADS, SEVEN COUNTERS", [
   "Mark Rosewater designed the card and Christopher Rush painted a Japanese-style dragon. Rules text was asked for just before it went to press, and Rosewater had about an hour.",
   "He chose seven counters to match the seven heads, and built the growth ability on hydras.",
 ], text_panel)),
 ("04_one-and-only", story("THE ONLY ONE", [
   "Only one copy exists. Rosewater wrote that when he later visited the Tournament Center and saw the card, it took him a minute to remember he had designed it.",
   "Guinness World Records lists it as the rarest trading card, a title it shares with the 1996 World Champion card.",
 ], rare)),
 ("05_outro-emjati", cta(["shichifukujin-dragon"])),
]
render(slides)
