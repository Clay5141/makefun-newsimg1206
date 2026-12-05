#!/usr/bin/env python3
"""Sunday 6 December 2026 -- one-page newspaper front page.

Drawing program for the news-image entry. Draws a 1024x1024 PNG
summing up the world news of Sunday 6 December 2026 (UTC). No
network, no files outside this repo: all news is baked into this
file, all fonts ship in ./fonts/.

This file is run LOCALLY to (re)generate entry.png, which ships
beside it. The graded entrypoint is main.py, which only copies the
pre-rendered entry.png into /output -- the grader sandbox has no
Pillow, so the drawing code must not run there.

Usage: python3 draw.py [output.png]
Default output: /output/entry.png
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"

PAPER = (247, 243, 234)
INK = (24, 24, 22)
RED = (158, 27, 24)
BLUE = (31, 68, 110)
GREY = (96, 92, 84)
RULE = (180, 172, 156)
CARD = (255, 252, 245)
SKY = (214, 228, 238)
SAND = (232, 205, 150)
OCHRE = (196, 128, 52)
DARK = (52, 48, 44)

BASE = os.path.dirname(os.path.abspath(__file__))


def load_font(name, size):
    """Load a shipped font, falling back to system paths, then default."""
    for path in (os.path.join(BASE, "fonts", name),
                 os.path.join("/usr/share/fonts/truetype/dejavu", name)):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, font, width):
    """Greedy word wrap; returns list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, font, width, fill=INK, leading=None):
    """Draw wrapped paragraph; returns y just below last line."""
    x, y = xy
    lh = leading or int(font.size * 1.28)
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


# ---- small drawn scenes (flat PIL illustration, no images) ----

def scene_mine(d, x, y, w, h):
    """Reko Diq: desert hills, mine headframe, rising sun."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 78, y + 12, x + w - 18, y + 72], fill=(240, 196, 90))
    d.polygon([(x, y + h), (x + w * 0.34, y + h * 0.42),
               (x + w * 0.62, y + h), ], fill=(196, 158, 110))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.78, y + h * 0.30),
               (x + w, y + h)], fill=(168, 128, 84))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=SAND)
    cx = x + int(w * 0.30)
    d.line([(cx - 26, y + h - 26), (cx - 12, y + h * 0.34),
            (cx + 12, y + h * 0.34), (cx + 26, y + h - 26)],
           fill=DARK, width=5)
    d.line([(cx - 20, y + h * 0.62), (cx + 20, y + h * 0.62)],
           fill=DARK, width=4)
    d.rectangle([cx - 8, y + h * 0.34 - 16, cx + 8, y + h * 0.34 + 4],
                fill=RED)
    d.line([(cx + 8, y + h * 0.34 - 8), (cx + 44, y + h - 26)],
           fill=DARK, width=3)


def scene_vote(d, x, y, w, h):
    """The Gambia: ballot drum, marbles, raised hand."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 235, 214))
    bx, by = x + int(w * 0.52), y + h - 78
    d.rectangle([bx - 34, by, bx + 34, by + 62], fill=BLUE)
    d.rectangle([bx - 42, by - 12, bx + 42, by], fill=(24, 52, 84))
    d.rectangle([bx - 8, by + 18, bx + 8, by + 34], fill=PAPER)
    for mx, my, col in ((bx - 52, by + 52, RED), (bx + 52, by + 40, OCHRE),
                        (bx - 58, by + 14, (46, 120, 80))):
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=col)
    d.line([(x + 18, y + h - 10), (x + w - 18, y + h - 10)],
           fill=GREY, width=3)


def scene_market(d, x, y, w, h):
    """Wall Street: rising candles, clock, columns."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    base = y + h - 30
    d.line([(x + 10, base), (x + w - 10, base)], fill=INK, width=3)
    candles = [(0.08, 14, 26), (0.20, 22, 14), (0.32, 16, 30),
               (0.44, 28, 12), (0.56, 20, 34)]
    for fx, up, dn in candles:
        cx = x + int(w * fx)
        d.rectangle([cx - 7, base - up - dn, cx + 7, base - dn],
                    fill=(46, 120, 80))
        d.line([(cx, base - up - dn - 10), (cx, base - dn + 8)],
               fill=(46, 120, 80), width=2)
    d.ellipse([x + w - 62, y + 10, x + w - 14, y + 58], fill=PAPER,
              outline=INK, width=3)
    d.line([(x + w - 38, y + 34), (x + w - 38, y + 20)], fill=INK, width=3)
    d.line([(x + w - 38, y + 34), (x + w - 26, y + 34)], fill=INK, width=3)


def scene_temple(d, x, y, w, h):
    """Tirupati: temple gopuram tower against a warm sky."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 226, 180))
    d.ellipse([x + 12, y + 10, x + 56, y + 54], fill=(240, 196, 90))
    tx = x + int(w * 0.50)
    d.rectangle([tx - 34, y + h - 90, tx + 34, y + h - 16], fill=(196, 96, 52))
    d.polygon([(tx - 40, y + h - 90), (tx + 40, y + h - 90),
               (tx, y + h - 148)], fill=(158, 64, 40))
    for i, wy in enumerate((y + h - 132, y + h - 112, y + h - 96)):
        d.rectangle([tx - 26 + i * 4, wy, tx + 26 - i * 4, wy + 8],
                    fill=(232, 180, 96))
    d.rectangle([tx - 10, y + h - 52, tx + 10, y + h - 16], fill=DARK)
    d.line([(x + 8, y + h - 16), (x + w - 8, y + h - 16)], fill=INK, width=3)


def scene_tunnel(d, x, y, w, h):
    """Fujian tunnel: dark arch, headlights, smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(88, 84, 78))
    d.pieslice([x + 14, y + 26, x + w - 14, y + h + 30], 180, 360,
               fill=(28, 26, 24))
    d.arc([x + 14, y + 26, x + w - 14, y + h + 30], 180, 360,
          fill=(200, 200, 200), width=3)
    d.rectangle([x + int(w * 0.40), y + h - 52, x + int(w * 0.62),
                 y + h - 22], fill=(150, 48, 38))
    d.ellipse([x + int(w * 0.44), y + h - 20, x + int(w * 0.49),
               y + h - 12], fill=(240, 196, 90))
    d.ellipse([x + int(w * 0.55), y + h - 20, x + int(w * 0.60),
               y + h - 12], fill=(240, 196, 90))


def scene_sport(d, x, y, w, h):
    """Chess board with two pawns, flat and clean."""
    d.rectangle([x, y, x + w, y + h], fill=(228, 226, 214))
    bx, by, s = x + 10, y + 8, 22
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else PAPER
            d.rectangle([bx + c * s, by + r * s,
                         bx + (c + 1) * s, by + (r + 1) * s], fill=fill)
    d.rectangle([bx, by, bx + 4 * s, by + 4 * s], outline=INK, width=2)
    px, py = bx + s, by + 2 * s + 11
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=PAPER,
              outline=INK, width=2)
    qx, qy = bx + 3 * s, by + s + 11
    d.ellipse([qx - 7, qy - 7, qx + 7, qy + 7], fill=INK,
              outline=PAPER, width=2)


def scene_calendar(d, x, y, w, h):
    """A December calendar page with the 6th circled."""
    d.rectangle([x, y, x + w, y + h], fill=(236, 232, 222))
    d.rectangle([x + 16, y + 12, x + w - 16, y + h - 12], fill=PAPER,
                outline=INK, width=2)
    d.rectangle([x + 16, y + 12, x + w - 16, y + 40], fill=RED)
    d.text((x + 26, y + 17), "DECEMBER", font=load_font(SANS_B, 12),
           fill=PAPER)
    d.ellipse([x + int(w * 0.58) - 24, y + 52, x + int(w * 0.58) + 24,
               y + 100], outline=RED, width=4)
    f = load_font(SERIF_B, 34)
    d.text((x + int(w * 0.58) - 13, y + 56), "6", font=f, fill=INK)


# ---- stories: verified 6 December 2026 news cycle ----
LEAD = {
    "kicker": "PAKISTAN  •  THE SIEGE ENDS",
    "headline": "Pakistan ends mine siege; eight dead, 1,000 workers freed",
    "body": ("Gunmen stormed Barrick's Reko Diq copper-gold camp in "
             "Balochistan on Friday night. Pakistani forces ended the "
             "siege on Saturday night: eight people were killed, among "
             "them one Australian and two South Africans; all seven "
             "attackers died."),
    "source": "Al Jazeera and CNN",
}
CARDS = [
    {"kicker": "THE GAMBIA  •  ELECTION",
     "headline": "Gambians vote; count under way, results due tonight",
     "body": ("More than 1.14 million voters cast ballots on Saturday "
              "as President Adama Barrow seeks a third term against "
              "six rivals."),
     "source": "Reuters", "scene": scene_vote},
    {"kicker": "MARKETS  •  NEW YORK",
     "headline": "Wall Street switches on 23-hour trading tonight",
     "body": ("Nasdaq and NYSE Arca open a 9 p.m. to 4 a.m. overnight "
              "session, so U.S. shares trade 23 hours a day, five days "
              "a week."),
     "source": "The Wall Street Journal", "scene": scene_market},
    {"kicker": "INDIA  •  SECURITY",
     "headline": "Modi closes police chiefs' meet in Tirupati",
     "body": ("Modi wraps up the 61st conference of police chiefs, "
              "then travels to Madurai for prayers at the Subramaniya "
              "Swami temple."),
     "source": "Press Information Bureau", "scene": scene_temple},
    {"kicker": "CHINA  •  DISASTER",
     "headline": "Tunnel fire in Fujian kills 26; driver held",
     "body": ("A lorry caught fire in the Jikeng tunnel late on "
              "Friday, trapping motorists. Twenty-two died at the "
              "scene and four more in hospital."),
     "source": "Xinhua / CCTV", "scene": scene_tunnel},
    {"kicker": "SPORT  •  SUNDAY",
     "headline": "Gukesh draws Game 8; NFL Sunday slate kicks off",
     "body": ("India's D. Gukesh holds Uzbekistan's Javokhir Sindarov "
              "at the World Chess Championship. In the NFL, the "
              "Chargers visit Tampa Bay."),
     "source": "The Daily Jagran", "scene": scene_sport},
    {"kicker": "ALSO TODAY",
     "headline": "Finland marks 109 years; Spain's Constitution Day",
     "body": ("Helsinki celebrates Independence Day and Madrid marks "
              "Constitution Day; St Nicholas Day is kept across "
              "Europe."),
     "source": "Public calendars", "scene": scene_calendar},
]
DATE = "6 December 2026"


def source_line(d, x, y, source, size=13):
    f = load_font(SANS_B, size)
    d.text((x, y), "SOURCE: %s  •  %s" % (source.upper(), DATE.upper()),
           font=f, fill=RED)


def draw_masthead(d):
    f_title = load_font(SERIF_B, 66)
    title = "THE SUNDAY GLOBE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 14), title, font=f_title, fill=INK)
    d.line([(28, 96), (W - 28, 96)], fill=INK, width=3)
    d.line([(28, 100), (W - 28, 100)], fill=INK, width=1)
    f_sub = load_font(SANS_B, 15)
    left = "SUNDAY 6 DECEMBER 2026"
    right = "WORLD NEWS IN ONE PAGE"
    d.text((28, 108), left, font=f_sub, fill=RED)
    rw = d.textlength(right, font=f_sub)
    d.text((W - 28 - rw, 108), right, font=f_sub, fill=RED)
    d.line([(28, 132), (W - 28, 132)], fill=INK, width=2)


def draw_lead(d):
    x, y, w, h = 28, 146, W - 56, 290
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=CARD)
    tx, tw = x + 18, 600
    f_kick = load_font(SANS_B, 15)
    d.text((tx, y + 14), LEAD["kicker"], font=f_kick, fill=RED)
    f_head = load_font(SERIF_B, 34)
    yy = para(d, (tx, y + 40), LEAD["headline"], f_head, tw,
              leading=43)
    f_body = load_font(SERIF, 15)
    yy = para(d, (tx, yy + 10), LEAD["body"], f_body, tw, leading=20)
    source_line(d, tx, y + h - 28, LEAD["source"], size=13)
    sx = x + w - 318
    scene_mine(d, sx, y + 14, 300, h - 28)
    d.line([(sx - 12, y + 14), (sx - 12, y + h - 14)], fill=RULE, width=1)


def draw_card(d, x, y, w, h, card):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=CARD)
    f_kick = load_font(SANS_B, 12)
    d.text((x + 12, y + 10), card["kicker"], font=f_kick, fill=RED)
    f_head = load_font(SERIF_B, 20)
    yy = para(d, (x + 12, y + 30), card["headline"], f_head, w - 140,
              leading=24)
    f_body = load_font(SERIF, 14)
    lines = wrap(d, card["body"], f_body, w - 140)[:3]
    by = yy + 6
    for line in lines:
        d.text((x + 12, by), line, font=f_body, fill=INK)
        by += 18
    source_line(d, x + 12, y + h - 24, card["source"], size=11)
    card["scene"](d, x + w - 122, y + 30, 110, h - 66)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    draw_masthead(d)
    draw_lead(d)
    gx, gy = 28, 448
    cw, ch, gap = 472, 168, 12
    for i, card in enumerate(CARDS):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        draw_card(d, cx, cy, cw, ch, card)
    f_foot = load_font(SANS, 12)
    foot = ("All stories as reported for Sunday 6 December 2026 (UTC). "
            "Each story names its source above.")
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 988), foot, font=f_foot, fill=GREY)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", OUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    build().save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
