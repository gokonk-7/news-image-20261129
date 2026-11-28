#!/usr/bin/env python3
"""Render entry.png for news-image-20261129.

One image summing up Sunday 29 November 2026 world news: a newspaper
front page built from flat pictograms. Six lead stories in a grid, plus a
ticker strip with four more stories from the day. Every story was reported
on 29 November 2026 (AP / Reuters / El Pais / PredictIt coverage checked
the morning of the build); nothing here is invented.

Run:  python3 draw.py            (writes entry.png next to this file)
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 233)      # newsprint cream
INK = (20, 33, 61)           # deep navy
NAVY = (20, 33, 61)
GOLD = (198, 142, 34)
RED = (178, 34, 34)
TEAL = (15, 118, 110)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
GREY = (90, 90, 90)
LIGHT_LINE = (210, 204, 190)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit `width` pixels, using measured word widths."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- pictograms
# Each draws a simple flat pictogram inside box (x0, y0, x1, y1), in the
# panel's accent colour. Deliberately geometric: no garbled detail.

def pic_ballot(d, box, c):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    # box first, then the ballot paper sliding into its slot
    d.rectangle([x0 + 12, y0 + 66, x1 - 12, y1 - 8], fill=c)
    d.polygon([(cx - 26, y0 + 8), (cx + 26, y0 + 8), (cx + 26, y0 + 72),
               (cx - 26, y0 + 72)], fill=WHITE, outline=c, width=4)
    d.line([(cx - 14, y0 + 26), (cx - 4, y0 + 38), (cx + 16, y0 + 16)],
           fill=RED, width=6)
    # slot bar drawn over the paper so it reads as going inside
    d.rectangle([cx - 34, y0 + 62, cx + 34, y0 + 74], fill=INK)


def pic_ship(d, box, c):
    x0, y0, x1, y1 = box
    # hull
    d.polygon([(x0 + 8, y0 + 78), (x1 - 8, y0 + 78), (x1 - 26, y1 - 14),
               (x0 + 26, y1 - 14)], fill=c)
    # containers
    d.rectangle([x0 + 30, y0 + 44, x0 + 62, y0 + 76], fill=RED)
    d.rectangle([x0 + 66, y0 + 44, x0 + 98, y0 + 76], fill=GOLD)
    d.rectangle([x0 + 102, y0 + 52, x0 + 130, y0 + 76], fill=TEAL)
    # bridge + mast
    d.rectangle([x1 - 52, y0 + 22, x1 - 22, y0 + 76], fill=INK)
    d.line([(x1 - 37, y0 + 22), (x1 - 37, y0 + 6)], fill=INK, width=4)
    # blockade: dashed line above the ship
    for xx in range(x0 + 4, x1 - 4, 18):
        d.line([(xx, y0 + 2), (xx + 10, y0 + 2)], fill=RED, width=5)
    # waves
    for xx in range(x0 + 10, x1 - 10, 34):
        d.arc([xx, y1 - 12, xx + 26, y1 + 6], 0, 180, fill=c, width=4)


def pic_medics(d, box, c):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    # clinic building
    d.rectangle([x0 + 18, y0 + 58, x1 - 18, y1 - 8], fill=c)
    d.polygon([(x0 + 8, y0 + 60), (cx, y0 + 26), (x1 - 8, y0 + 60)], fill=INK)
    d.rectangle([cx - 12, y1 - 44, cx + 12, y1 - 8], fill=WHITE)
    # medical cross in a circle above the roof
    d.ellipse([cx - 26, y0 + 2, cx + 26, y0 + 54], fill=WHITE, outline=RED, width=4)
    d.rectangle([cx - 5, y0 + 12, cx + 5, y0 + 44], fill=RED)
    d.rectangle([cx - 16, y0 + 23, cx + 16, y0 + 33], fill=RED)


def pic_school(d, box, c):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    # schoolhouse
    d.rectangle([x0 + 22, y0 + 62, x1 - 22, y1 - 8], fill=c)
    d.polygon([(x0 + 12, y0 + 64), (cx, y0 + 28), (x1 - 12, y0 + 64)], fill=INK)
    d.rectangle([cx - 11, y1 - 40, cx + 11, y1 - 8], fill=WHITE)
    d.rectangle([x0 + 36, y0 + 78, x0 + 58, y0 + 98], fill=WHITE)
    d.rectangle([x1 - 58, y0 + 78, x1 - 36, y0 + 98], fill=WHITE)
    # flagpole + flag
    d.line([(x1 - 16, y0 + 30), (x1 - 16, y0 + 62)], fill=INK, width=4)
    d.polygon([(x1 - 16, y0 + 30), (x1 + 12, y0 + 38), (x1 - 16, y0 + 46)],
              fill=RED)
    # bell
    d.ellipse([cx - 12, y0 + 4, cx + 12, y0 + 24], outline=GOLD, width=4)


def pic_vote(d, box, c):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    # ballot slip
    d.polygon([(cx - 40, y0 + 10), (cx + 40, y0 + 10), (cx + 40, y1 - 30),
               (cx - 40, y1 - 30)], fill=WHITE, outline=c, width=4)
    d.line([(cx - 28, y0 + 30), (cx + 28, y0 + 30)], fill=LIGHT_LINE, width=4)
    d.line([(cx - 28, y0 + 46), (cx + 28, y0 + 46)], fill=LIGHT_LINE, width=4)
    d.line([(cx - 18, y0 + 66), (cx - 6, y0 + 80), (cx + 26, y0 + 58)],
           fill=TEAL, width=7)
    # hand holding it: a narrow cuff under the slip
    d.rectangle([cx - 34, y1 - 22, cx + 34, y1 - 6], fill=c)


def pic_gate(d, box, c):
    x0, y0, x1, y1 = box
    # border gate posts
    d.rectangle([x0 + 16, y0 + 30, x0 + 32, y1 - 8], fill=INK)
    d.rectangle([x1 - 32, y0 + 30, x1 - 16, y1 - 8], fill=INK)
    # lowered bar
    d.rectangle([x0 + 16, y0 + 34, x1 - 16, y0 + 48], fill=RED)
    # passport
    d.rectangle([x0 + 52, y0 + 62, x0 + 104, y1 - 8], fill=c)
    d.ellipse([x0 + 66, y0 + 72, x0 + 90, y0 + 96], outline=WHITE, width=3)
    d.line([(x0 + 60, y1 - 18), (x0 + 96, y1 - 18)], fill=WHITE, width=3)
    # down arrow
    d.line([(x1 - 52, y0 + 62), (x1 - 52, y1 - 22)], fill=TEAL, width=7)
    d.polygon([(x1 - 64, y1 - 34), (x1 - 40, y1 - 34), (x1 - 52, y1 - 12)],
              fill=TEAL)


STORIES = [
    dict(tag="EUROPE", accent=NAVY, pic=pic_ballot,
         head="SPAIN VOTES",
         body="Snap election could end S\u00e1nchez's eight years in power; the PP leads the polls and Vox holds the balance."),
    dict(tag="MIDDLE EAST", accent=RED, pic=pic_ship,
         head="BLOCKADE AT SEA",
         body="The US disables another ship trying to breach its naval blockade of Iran's ports in the Gulf of Oman."),
    dict(tag="MIDDLE EAST", accent=TEAL, pic=pic_medics,
         head="MEDICS KILLED IN GAZA",
         body="An Israeli strike on a clinic in Gaza City kills two M\u00e9decins Sans Fronti\u00e8res aid workers."),
    dict(tag="ASIA", accent=GOLD, pic=pic_school,
         head="SCHOOL BLAST IN AFGHANISTAN",
         body="An explosion at a school in Kunar kills seven people and wounds more than ninety."),
    dict(tag="ASIA\u2013PACIFIC", accent=NAVY, pic=pic_vote,
         head="TAIWAN COUNTS ITS VOTES",
         body="Local elections are counted as China watches \u2014 and drills new Taiwan landing tactics off its coast."),
    dict(tag="EUROPE", accent=RED, pic=pic_gate,
         head="UK MIGRATION AT 29-YEAR LOW",
         body="Net migration to Britain falls to its lowest level since 1997, new figures show."),
]

TICKER_ITEMS = [
    "Japan \u00a556.3tr defence plan",
    "NZ coalition short of majority",
    "Wall St's best week in a year",
    "US storm clean-up",
]


def ticker_lines(draw, fnt, max_width):
    """Split the ticker items across two lines that both fit the strip
    (never clipped mid-word); the first line carries the ALSO TODAY label."""
    lines, cur = [], "ALSO TODAY"
    for item in TICKER_ITEMS:
        trial = cur + "  \u2022  " + item
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = item
    lines.append(cur)
    return lines[:2]


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((28, 14), "THE WORLD IN ONE DAY",
           font=font(FONT_BOLD, 58), fill=WHITE)
    d.text((28, 78), "SUNDAY, 29 NOVEMBER 2026",
           font=font(FONT_BOLD, 26), fill=(232, 196, 106))
    d.text((W - 28, 82), "ONE DAY \u00b7 ONE IMAGE",
           font=font(FONT_BOLD, 20), fill=(180, 190, 210), anchor="ra")

    # ---- date strip ----------------------------------------------------
    d.rectangle([0, 116, W, 150], fill=(232, 196, 106))
    d.text((W // 2, 124), "SIX STORIES  \u00b7  FOUR CONTINENTS  \u00b7  AS REPORTED ON 29 NOVEMBER 2026",
           font=font(FONT_BOLD, 17), fill=NAVY, anchor="ma")

    # ---- story grid ----------------------------------------------------
    margin, gap = 28, 16
    pw = (W - 2 * margin - 2 * gap) // 3
    ph = 356
    top0 = 164
    for i, s in enumerate(STORIES):
        col, row = i % 3, i // 3
        x0 = margin + col * (pw + gap)
        y0 = top0 + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], fill=PANEL, outline=LIGHT_LINE, width=2)
        d.rectangle([x0, y0, x1, y0 + 8], fill=s["accent"])
        # region tag
        d.text((x0 + 16, y0 + 20), s["tag"], font=font(FONT_BOLD, 13),
               fill=s["accent"])
        d.text((x1 - 16, y0 + 20), f"{i + 1} / 6", font=font(FONT_BOLD, 13),
               fill=GREY, anchor="ra")
        # pictogram
        s["pic"](d, (x0 + 66, y0 + 46, x1 - 66, y0 + 176), s["accent"])
        # headline
        head_lines = wrap(d, s["head"], font(FONT_BOLD, 23), pw - 32)
        y = draw_text_block(d, (x0 + 16, y0 + 190), head_lines,
                            font(FONT_BOLD, 23), INK, 28)
        # body
        body_lines = wrap(d, s["body"], font(FONT_REG, 15), pw - 32)[:4]
        draw_text_block(d, (x0 + 16, y + 8), body_lines,
                        font(FONT_REG, 15), (60, 60, 60), 20)

    # ---- ticker --------------------------------------------------------
    ty0 = top0 + 2 * ph + gap + 14
    d.rectangle([0, ty0, W, ty0 + 52], fill=INK)
    for j, line in enumerate(ticker_lines(d, font(FONT_BOLD, 15), W - 56)):
        d.text((28, ty0 + 8 + j * 21), line, font=font(FONT_BOLD, 15),
               fill=WHITE)

    # ---- footer --------------------------------------------------------
    d.text((28, ty0 + 64),
           "Every story above happened, or was first reported, on 29 November 2026.",
           font=font(FONT_REG, 14), fill=GREY)
    d.text((W - 28, ty0 + 64), "Sources: AP \u00b7 Reuters \u00b7 El Pa\u00eds",
           font=font(FONT_REG, 14), fill=GREY, anchor="ra")

    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    import os
    print(render(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "entry.png")))
