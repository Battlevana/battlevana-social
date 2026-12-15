import os
os.environ.setdefault("BV_DIR", "/tmp/bv-cards-ring"); os.environ.setdefault("BV_OUT", "/tmp/bv-out/btc_ring")
os.environ.setdefault("BV_FORMAT", "btc")
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from bvpost import *  # Behind the Card: The One Ring 1/1 (Tales of Middle-earth, 2023, art Veli Nystrom)

CARD, ART = f"{DIR}/the-one-ring.jpg", f"{DIR}/the-one-ring_art.jpg"
ACC = "#8FFE07" if THEME == "dark" else "#2372C8"

def head():
    return ('<div class="top"><div class="tag">BEHIND THE CARD</div>'
            '<div class="set">The One Ring<small>Tales of Middle-earth · 2023</small></div></div>')

def story(title, paras, visual, top=680):
    ps = "".join(f'<p style="margin:0 0 22px;font-size:29px;line-height:1.42">{p}</p>' for p in paras)
    body = (head() + f'<div style="position:absolute;top:150px;left:64px;right:64px">{visual}</div>'
            f'<div style="position:absolute;left:64px;right:64px;top:{top}px">'
            f'<div class="name" style="font-size:52px;margin-bottom:26px">{title}</div>{ps}</div>'
            f'<div style="position:absolute;right:64px;bottom:56px">{LOGO}</div>')
    return page(body, bg=ART)

cover = page(head() +
    f'<img class="card" src="{CARD}" style="position:absolute;left:50%;top:150px;transform:translateX(-50%) rotate(3deg);width:610px">'
    '<div class="bottom"><div><div class="name" style="font-size:72px">THE ONE RING</div>'
    '<div class="hook" style="font-size:27px;max-width:720px">One copy. Ever. Hidden in a single booster pack.</div></div>'
    f'{LOGO}</div>', bg=ART)

art_panel = f'<div style="width:100%;height:470px;border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.6);background:url({ART}) center/cover no-repeat"></div>'

text_panel = ('<div style="display:flex;gap:40px;align-items:center;height:470px">'
              f'<img class="card" src="{CARD}" style="width:300px;transform:rotate(-2deg)">'
              '<div style="font-size:28px;line-height:1.4;font-weight:600">Indestructible. Cast it and you gain protection from everything until your next turn. '
              'Tap: add a burden counter, then draw a card for each burden counter. Each upkeep you lose 1 life per burden counter.'
              f'<div style="font-size:19px;font-weight:700;letter-spacing:2px;color:{ACC};margin-top:20px">REGULAR PRINTING SHOWN · LEGENDARY ARTIFACT · 4 MANA</div></div></div>')

def row(label, big, note):
    return ('<div style="display:flex;align-items:center;gap:26px;background:rgba(0,27,46,.82);color:#F6F6F6;border-radius:14px;padding:16px 30px;border-left:8px solid '
            f'{ACC}"><div style="font-family:Cinzel;font-weight:700;font-size:28px;width:150px">{label}</div>'
            f'<div style="font-size:38px;font-weight:800;width:250px">{big}</div>'
            f'<div style="font-size:21px;line-height:1.3;opacity:.9">{note}</div></div>')
hunt = ('<div style="height:470px;display:flex;flex-direction:column;justify-content:space-between">'
        + row("MAR 2023", "Announced", "Only one copy will ever be printed")
        + row("JUN 2023", "$1 million", "Bounty from a New York game store")
        + row("JUN 2023", "€2 million", "A Spanish game store raises the bounty")
        + row("23 JUN", "Release", "Tales of Middle-earth hits stores")
        + '</div>')

sale = ('<div style="height:470px;display:flex;flex-direction:column;justify-content:space-between">'
        + row("REPORTED", "$2,000,000", "Figure given by the seller's agency")
        + row("SELLER", "$2,640,000", "What he told CBC Toronto")
        + row("BUYER", "Post Malone", "Musician and well known Magic collector")
        + '</div>')

slides = [
 ("01_cover", cover),
 ("02_one-copy-ever", story("ONE COPY, EVER", [
   "In March 2023 Wizards announced that a single serialized copy of The One Ring would be printed, foil, with its text in the Black Speech of Sauron. It could only be found in one English-language Collector Booster.",
   "In play it works exactly like every other The One Ring. Only the finish, the language and the serial number are unique.",
 ], text_panel)),
 ("03_the-hunt", story("THE HUNT", [
   "The Lord of the Rings: Tales of Middle-earth was released on 23 June 2023. Game stores had already put up bounties in the millions for whoever found it.",
 ], hunt, top=680)),
 ("04_found", story("THE RING IS FOUND", [
   "On 30 June 2023 the official Magic account said it was thrilled to hear tale of a new Ring-bearer. The card had already been graded PSA Mint 9, one step below Gem Mint 10.",
   "The finder was Brook Trafton, a retail worker from Toronto according to CBC. Art by Veli Nyström.",
 ], art_panel)),
 ("05_the-sale", story("THE SALE", [
   "In early August 2023 Trafton sold the card to Post Malone. The price was reported as 2 million dollars; Trafton told CBC it was 2.64 million.",
   "Either way, the sale of a four-mana artifact made headlines around the world.",
 ], sale)),
 ("06_outro-emjati", cta(["the-one-ring"])),
]
render(slides)
