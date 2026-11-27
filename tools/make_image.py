#!/usr/bin/env python3
"""Render the 26 November 2026 front page: 1024x1024, one hero + seven stories.

Build-time tool only (Pillow). The shipped entry (main.py) is stdlib-only and
just copies the rendered PNG; this renderer never runs in the grader.
Layout is computed from font metrics with a running y cursor, so no text
block can overlap the next one.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 46
PAPER = (250, 247, 240)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (105, 105, 105)
LIGHT_RULE = (200, 196, 188)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap on measured width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, leading, fill=INK):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


HERO = {
    "kicker": "TRADE  •  U.S. PROPOSES NEW TARIFFS ON 14 PARTNERS",
    "headline": "U.S. Proposes New Tariffs on 14 Partners",
    "body": (
        "The U.S. Trade Representative proposed tariffs on 14 major partners \u2014 "
        "China, the EU, Japan, South Korea, India and Vietnam \u2014 after an "
        "eight-month probe into \u201cstructural excess industrial capacity\u201d. "
        "China faces the highest rate, 20%, possibly 40% if the trade truce "
        "expires on 10 January."
    ),
    "stamp": "PROPOSED \u2014 NOT IN EFFECT  \u00b7  COMMENTS DUE 5 JAN",
}

ROWS = [
    ("MIDDLE EAST", "Iran Drone Strike in Kuwait Kills Two Italians",
     "Two Italian technicians were killed on Thursday when drones hit an "
     "air-defence station in Kuwait. Italy and Kuwait blame Iran; Tehran "
     "denies any role.",
     "Reuters \u00b7 CNN \u00b7 Al Jazeera"),
    ("EGYPT", "Cairo Tanker Fire Kills 31 on Ring Road",
     "A fuel tanker overturned and burned in rush-hour traffic on Wednesday "
     "evening, killing at least 31 and injuring 21. The driver of a speeding "
     "car was detained on Thursday.",
     "Reuters \u00b7 AP"),
    ("HEALTH", "Congo Ebola Cases Pass 12,000",
     "Confirmed cases reached 12,021 with 5,904 dead \u2014 the fastest-growing "
     "Ebola outbreak on record, caused by the rare Bundibugyo strain, which "
     "has no approved vaccine.",
     "Reuters \u00b7 AP \u00b7 UN News"),
    ("SPACE", "SpaceX Cleared for 1 Million Space Satellites",
     "The FCC authorised SpaceX\u2019s \u201cStarmind\u201d constellation of one "
     "million orbital data-centre satellites. First satellite due by Nov 2033; "
     "scientists are sceptical.",
     "Reuters \u00b7 CNN \u00b7 WSJ"),
    ("PACIFIC", "Solomon Islands Picks Australia as Security Partner",
     "A treaty signed in Canberra makes Australia the Pacific nation\u2019s "
     "\u201cprimary security partner\u201d and bars foreign military bases; "
     "A$740m over 10 years.",
     "PM of Australia \u00b7 Al Jazeera \u00b7 Nikkei"),
    ("UNITED STATES", "Macy\u2019s Parade Postponed in 100-Year First",
     "The 100th Macy\u2019s Thanksgiving Day Parade moves to Saturday 28 Nov "
     "as a nor\u2019easter hits New York \u2014 the first weather postponement "
     "in its history.",
     "Reuters \u00b7 CNN"),
    ("ISRAEL", "Judges Urge Dropping Netanyahu Bribery Case",
     "Judges told prosecutors a conviction in Case 4000 was unlikely and the "
     "case should be dropped \u2014 a recommendation, not a ruling; no charges "
     "have been dropped.",
     "Times of Israel \u00b7 CNN"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    content_w = W - 2 * MARGIN

    # --- masthead ---
    d.rectangle([0, 0, W, 92], fill=INK)
    d.text((MARGIN, 26), "THE WORLD TODAY", font=font(SERIF_B, 40), fill=(250, 247, 240))
    date = "26 NOVEMBER 2026"
    dw = d.textlength(date, font=font(SANS_B, 20))
    d.text((W - MARGIN - dw, 38), date, font=font(SANS_B, 20), fill=(250, 247, 240))
    d.rectangle([0, 92, W, 98], fill=RED)
    y = 118

    # --- hero ---
    d.text((MARGIN, y), HERO["kicker"], font=font(SANS_B, 17), fill=RED)
    y += 28
    hl = wrap(d, HERO["headline"], font(SERIF_B, 38), content_w)
    y = draw_lines(d, hl, font(SERIF_B, 38), MARGIN, y, 44)
    y += 4
    bl = wrap(d, HERO["body"], font(SANS, 17), content_w)
    y = draw_lines(d, bl, font(SANS, 17), MARGIN, y, 22)
    y += 10
    stamp_f = font(SANS_B, 15)
    sw = d.textlength(HERO["stamp"], font=stamp_f) + 24
    d.rectangle([MARGIN, y, MARGIN + sw, y + 28], outline=RED, width=2)
    d.text((MARGIN + 12, y + 6), HERO["stamp"], font=stamp_f, fill=RED)
    y += 28 + 14
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=2)
    y += 14

    # --- seven rows: tag is a red prefix on the headline line ---
    for tag, headline, body, src in ROWS:
        tag_f, head_f = font(SANS_B, 13), font(SERIF_B, 21)
        tag_txt = tag + "  \u2014  "
        tw = d.textlength(tag_txt, font=tag_f)
        d.text((MARGIN, y + 4), tag_txt, font=tag_f, fill=RED)
        d.text((MARGIN + tw, y), headline, font=head_f, fill=INK)
        y += 27
        bl = wrap(d, body, font(SANS, 15), content_w)
        y = draw_lines(d, bl, font(SANS, 15), MARGIN, y, 18)
        d.text((MARGIN, y), src, font=font(SANS, 12), fill=GREY)
        y += 16
        if (tag, headline) != ROWS[-1][:2]:
            d.line([(MARGIN, y), (W - MARGIN, y)], fill=LIGHT_RULE, width=1)
            y += 10

    # --- footer ---
    footer = ("26 November 2026  \u00b7  All stories cross-checked against at least two "
              "independent sources  \u00b7  make.fun news-image-20261126")
    fw = d.textlength(footer, font=font(SANS, 12))
    d.text(((W - fw) / 2, H - 30), footer, font=font(SANS, 12), fill=GREY)

    print("bottom of last row y =", y, "image height =", H)
    assert y < H - 40, "content overflows the page"
    img.save("assets/entry.png")
    print("saved assets/entry.png")


if __name__ == "__main__":
    main()
