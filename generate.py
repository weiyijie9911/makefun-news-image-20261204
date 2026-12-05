#!/usr/bin/env python3
"""Local generator for the 4 Dec 2026 world-news image (NOT the entry program).

Renders three candidate 1024x1024 PNGs from the same verified story data.
Uses Pillow locally only; the entry program (main.py) is stdlib-only and
just copies assets/entry.png to /output/entry.png.
Run:  python3 generate.py
Layout rule: every block is measured before it is placed; nothing is drawn
past y=1005 and no text line is drawn over another block.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (tag, headline, body-wide, body-narrow, source)
STORIES = [
    ("RUSSIA", "Blast at Sarov nuclear centre kills five",
     "Fire at Russia's top nuclear-arms research site; officials say a powder charge "
     "self-detonated at a non-nuclear workshop. Radiation levels are normal.",
     "Fire at Russia's top nuclear-arms site; a powder charge self-detonated "
     "at a non-nuclear workshop. Radiation normal.",
     "Reuters / AP / BBC"),
    ("EUROPE", "Kremlin airs 'bogus' Macron-Burnham call transcript",
     "London and Paris denounce the purported call as fake; Moscow summons envoys "
     "as the row over Ukraine deepens.",
     "London and Paris denounce the purported call as fake; Moscow summons envoys.",
     "Politico / AP"),
    ("MIDDLE EAST", "Houthi strike on Saudi base kills Syrian navy chief",
     "Attack on a military base in Saudi Arabia also kills three other Syrian "
     "officers, officials tell AP.",
     "Attack on a Saudi military base also kills three other Syrian officers. (AP)",
     "AP"),
    ("VENEZUELA", "Gonzalez returns after two years in exile",
     "Opposition leader Edmundo Gonzalez lands near Caracas on a flight from Spain; "
     "crowds greet him at the airport.",
     "Opposition leader Edmundo Gonzalez lands near Caracas on a flight from Spain.",
     "AP / Al Jazeera"),
    ("UNITED STATES", "US sheds 6,000 jobs in November",
     "Payrolls fall by 6,000 in November, missing expectations, in the latest "
     "monthly jobs report.",
     "Payrolls fall by 6,000 in November, missing expectations.",
     "SCMP"),
    ("ASIA", "Kim's first state visit to China ends",
     "North Korea's Kim Jong Un travels by armoured train for a 1-3 Dec state visit "
     "marked by pomp and symbolism.",
     "Kim Jong Un travels by armoured train for a 1-3 Dec state visit.",
     "Reuters, 4 Dec"),
]
ALSO = ("ALSO: Papua unrest death toll rises to 62  \u2022  Nobel Peace Prize panel "
        "chief ousted  \u2022  Canada concedes it will miss climate targets")
FOOTER = "Sources: Reuters, AP, BBC, Politico, SCMP, Al Jazeera \u2022 Just Security Early Edition, 4 Dec 2026"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para_h(d, text, fnt, width, leading):
    return len(wrap(d, text, fnt, width)) * leading


def draw_para(d, x, y, text, fnt, fill, width, leading):
    for ln in wrap(d, text, fnt, width):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- variant A
def variant_a(path):
    img = Image.new("RGB", (W, H), "#fdfdf7")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 46], fill="#111111")
    d.text((32, 10), "WORLD NEWS  \u2022  FRIDAY 4 DECEMBER 2026",
           font=font(SANS_B, 24), fill="white")
    d.text((W - 32, 10), "ONE PAGE", font=font(SANS_B, 24), fill="#e8b400", anchor="ra")
    d.text((32, 62), "The World in One Page", font=font(SERIF_B, 58), fill="#111111")
    d.text((32, 132), "Six stories that defined Friday, 4 December 2026 \u2014 in one image.",
           font=font(SANS, 23), fill="#444444")
    d.line([(32, 168), (W - 32, 168)], fill="#c0392b", width=5)
    # six stories in a uniform 2-col x 3-row ruled grid (lead = story 1, top-left)
    y = 190
    idx = 0
    while idx < len(STORIES):
        row = STORIES[idx:idx + 2]
        cells = []
        for (tag_, head, body, _bn, src) in row:
            hh = 24 + para_h(d, head, font(SANS_B, 23), 460, 28) + 4 \
                + para_h(d, body, font(SANS, 18), 460, 23) + 22
            cells.append(hh)
        rh = max(cells)
        for j, (tag_, head, body, _bn, src) in enumerate(row):
            x = 32 + j * 490
            yy = y
            d.text((x, yy), f"{idx + j + 1}.  {tag_}", font=font(SANS_B, 19),
                   fill="#c0392b")
            yy = draw_para(d, x, yy + 24, head, font(SANS_B, 23), "#111111",
                           460, 28)
            yy = draw_para(d, x, yy + 4, body, font(SANS, 18), "#444444",
                           460, 23)
            d.text((x, yy + 2), f"Source: {src}", font=font(SANS, 16),
                   fill="#888888")
        y += rh + 12
        idx += 2
    # ALSO box, wrapped, then footer
    box_y = 906
    d.rectangle([32, box_y, W - 32, box_y + 56], fill="#eeeee6")
    draw_para(d, 48, box_y + 6, ALSO, font(SANS, 18), "#333333", W - 96, 23)
    d.text((32, 978), FOOTER, font=font(SANS, 15), fill="#999999")
    assert y < box_y, f"A grid overflow: y={y}"
    img.save(path)


# ---------------------------------------------------------------- variant B
def variant_b(path):
    img = Image.new("RGB", (W, H), "#0d1b2e")
    d = ImageDraw.Draw(img)
    d.text((36, 28), "WORLD NEWS", font=font(SANS_B, 52), fill="white")
    d.text((36, 92), "Friday 4 December 2026  \u2022  Six stories, one picture",
           font=font(SANS, 24), fill="#9fb3cc")
    d.ellipse([898, 22, 986, 110], outline="#e8b400", width=5)
    d.ellipse([914, 38, 970, 94], outline="#274b7a", width=4)
    d.line([(36, 132), (W - 36, 132)], fill="#e8b400", width=4)
    tag_cols = ["#e74c3c", "#e67e22", "#e8b400", "#2ecc71", "#3498db", "#9b59b6"]
    x0, y0, cw, ch, gap = 36, 150, 466, 246, 20
    for i, (tag, head, _bw, body, src) in enumerate(STORIES):
        x = x0 + (i % 2) * (cw + gap)
        y = y0 + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=16, fill="#16283f",
                            outline="#2a4361", width=2)
        d.text((x + 22, y + 14), f"{i + 1:02d}", font=font(SANS_B, 28),
               fill=tag_cols[i])
        tw = d.textlength(tag, font=font(SANS_B, 17))
        d.rectangle([x + 76, y + 18, x + 76 + tw + 16, y + 44], fill=tag_cols[i])
        d.text((x + 84, y + 21), tag, font=font(SANS_B, 17), fill="#0d1b2e")
        yy = draw_para(d, x + 22, y + 56, head, font(SANS_B, 24), "white",
                       cw - 44, 29)
        yy = draw_para(d, x + 22, yy + 6, body, font(SANS, 19), "#c3d0e0",
                       cw - 44, 24)
        assert yy + 26 <= y + ch, f"B card {i+1} overflow: yy={yy}, card bottom={y+ch}"
        d.text((x + 22, y + ch - 30), f"Source: {src}", font=font(SANS, 16),
               fill="#7f93ab")
    ay = y0 + 3 * ch + 2 * gap + 14
    ay = draw_para(d, 36, ay, ALSO, font(SANS, 17), "#9fb3cc", W - 72, 22)
    d.text((36, ay + 8), FOOTER, font=font(SANS, 14), fill="#6b7f98")
    assert ay + 30 <= H, "B footer overflow"
    img.save(path)


# ---------------------------------------------------------------- variant C
def variant_c(path):
    img = Image.new("RGB", (W, H), "#f7f1e3")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 138], fill="#1f3a5f")
    d.text((40, 18), "THE WORLD TODAY", font=font(SERIF_B, 48), fill="white")
    d.text((40, 80), "Friday, 4 December 2026 \u2014 the day's world news at a glance",
           font=font(SANS, 22), fill="#cdd9e8")
    d.text((W - 40, 26), "6 STORIES", font=font(SANS_B, 27), fill="#e8b400", anchor="ra")
    d.text((W - 40, 68), "ONE IMAGE", font=font(SANS_B, 27), fill="white", anchor="ra")
    x_line = 72
    y = 160
    d.line([(x_line, y + 10), (x_line, 884)], fill="#1f3a5f", width=4)
    for i, (tag, head, body, _bn, src) in enumerate(STORIES):
        d.ellipse([x_line - 16, y + 2, x_line + 16, y + 34], fill="#c0392b")
        d.text((x_line, y + 5), str(i + 1), font=font(SANS_B, 20), fill="white",
               anchor="ma")
        d.text((112, y), tag, font=font(SANS_B, 18), fill="#c0392b")
        yy = draw_para(d, 112, y + 26, head, font(SANS_B, 24), "#1a1a1a",
                       W - 112 - 36, 29)
        yy = draw_para(d, 112, yy + 3, body, font(SANS, 19), "#444444",
                       W - 112 - 36, 23)
        d.text((112, yy + 1), f"Source: {src}", font=font(SANS, 16),
               fill="#888888")
        y = yy + 16
        if i < len(STORIES) - 1:
            d.line([(112, y - 6), (W - 36, y - 6)], fill="#d8cdb4", width=2)
    assert y < 900, f"C timeline overflow: y={y}"
    d.rectangle([36, 908, W - 36, 968], fill="#1f3a5f")
    draw_para(d, 52, 916, ALSO, font(SANS, 17), "white", W - 104, 22)
    d.text((36, 978), FOOTER, font=font(SANS, 14), fill="#999999")
    img.save(path)


# ---------------------------------------------------------------- variant D
# Dense newspaper front page (QA rebuild, 2026-12-05): the 6-story card format
# cannot compete with 40+ story entries in this bounty (cf. Nov 21 winner:
# 50 stories; Nov 24 top entry: 40 stories). D keeps every verified story
# from B and adds ~34 more, all sourced 4 Dec 2026 (see README source table).
# Layout: masthead, numbers strip, 2 lead stories, 3 columns x 10 briefs in
# 6 region sections, ALSO ticker, sources footer. Every block is measured
# before drawing; asserts fail loudly instead of overflowing.
LEAD = [
    ("LEAD  \u2022  RUSSIA",
     "Blast at Sarov nuclear centre kills five",
     "Fire at Russia's top nuclear-arms research site; officials blame a powder "
     "charge that self-detonated at a non-nuclear workshop. Radiation normal.",
     "Reuters / BBC"),
    ("LEAD  \u2022  UNITED STATES",
     "US sheds 6,000 jobs in November",
     "Payrolls fall unexpectedly days before the Fed meets; the jobless rate dips "
     "to 4.0%. Revisions cut 78,000 more jobs from September and October.",
     "BBC / Al Jazeera"),
]
# (section, colour, [(headline, summary)]) -- 5 items per section, 30 total
SECTIONS = [
    ("EUROPE & RUSSIA", "#b03a2e", [
        ("Kremlin airs 'bogus' Macron-Burnham call",
         "London and Paris call it fake; envoys summoned."),
        ("Rubio: Russia 'not serious' on peace deal",
         "Doubts Putin's intent in closed NATO talks."),
        ("Kyiv holds day of mourning after strikes",
         "Strikes hit a shopping centre; four killed."),
        ("Russia builds up sites on NATO's flank",
         "Rapid expansion at five sites since 2023."),
        ("Poland warns NATO lacks air defences",
         "Appeals for help after missiles crossed in."),
    ]),
    ("MIDDLE EAST", "#b7791f", [
        ("Houthi strike on Saudi base kills navy chief",
         "Navy chief and three officers killed, AP told."),
        ("Gaza force 'within 60 days', 500 troops",
         "Pilot in Rafah first; job is security."),
        ("Iran claims more tankers hit by mines",
         "Tehran claims new mine strikes in Hormuz."),
        ("Tens of thousands fill Baghdad square",
         "Sadr backs PM's anti-corruption drive."),
        ("Bessent hails Iran sanctions campaign",
         "Tehran cut state salaries 30%, Bessent says."),
    ]),
    ("ASIA & PACIFIC", "#1e8449", [
        ("Kim's first state visit to China ends",
         "Kim returns by armoured train after 1-3 Dec visit."),
        ("Yoon's sentence cut from 30 to 23 years",
         "Drone incursions counted as a single offence."),
        ("Sara Duterte testifies at her trial",
         "Grilled over alleged $13m undisclosed wealth."),
        ("PNG votes down Bougainville independence",
         "2019 vote rejected; 15 years' self-rule offered."),
        ("India hikes rates to 6.00% in surprise",
         "Central bank surprises markets with rate rise."),
    ]),
    ("AMERICAS", "#2471a3", [
        ("Gonzalez returns after two years in exile",
         "Lands near Caracas from Spain; crowds greet him."),
        ("Democrats take 260th House seat",
         "Largest House majority since 1990."),
        ("Jeffries and Trump hold first post-vote call",
         "Called 'positive'; healthcare, immigration focus."),
        ("Trump signs 63 pardons, commutations",
         "Latest clemency grants announced Friday."),
        ("Bolton sentenced to six months in prison",
         "Ex-Trump adviser turned critic is jailed."),
    ]),
    ("UNITED STATES", "#6c3483", [
        ("Storm kills at least 3 in California",
         "Southern California-Tijuana storm batters border."),
        ("Judge frees Princeton student held by ICE",
         "Detention without review violated rights."),
        ("California AG won't defend death penalty",
         "Calls the system racially biased."),
        ("Judge blocks trans athletes sports ban",
         "Ban halted on the day it took effect."),
        ("Trump golf-course plan advances 8-4",
         "Panel backs overhaul; work halted to 12 Dec."),
    ]),
    ("MARKETS, TECH & WORLD", "#7d6608", [
        ("Nvidia chief grilled in Senate hearing",
         "Admits affair with alleged spy went on."),
        ("Gates: big cyberattacks 'every week'",
         "AI-era attacks will make headlines weekly."),
        ("TikTok removes Senegal migration posts",
         "Police say it promoted deadly boat crossings."),
        ("Iran-linked hackers 'stole US jail data'",
         "Claims inmate data theft, bomb threats."),
        ("Shipping climate talks fail again",
         "No carbon price; regime pushed to 2029."),
    ]),
]
# 8 ALSO items, rendered on 3 lines
TICKER = ("ALSO: Nepal flood toll past 5,300 as missing are declared dead  \u2022  "
          "Sydney bakes at 39\u00b0C in first summer heatwave  \u2022  Italy general strike "
          "halts trains  \u2022  Two US soldiers killed in Jordan rollover  \u2022  "
          "Woolworths discloses customer data incident  \u2022  Nobel Peace Prize panel "
          "chief ousted  \u2022  UN leadership vote deadlocked after 10 rounds  \u2022  "
          "Hong Kong court convicts in Abby Choi murder case")
FOOTER_D = ("Sources: Reuters, AP, BBC, Politico, WSJ, NYT, Al Jazeera, France 24, RNZ, "
            "Axios, SCMP  \u2022  Just Security Early Edition, 4 Dec 2026")
COMING_UP = ("COMING UP:  Gambia votes Sat 5 Dec  \u2022  Eisenkot deadline Sun 6 Dec  "
             "\u2022  Fed meets 8-9 Dec  \u2022  Nobel ceremony 10 Dec")


def variant_d(path):
    img = Image.new("RGB", (W, H), "#f8f5ee")
    d = ImageDraw.Draw(img)
    # ---- masthead
    d.rectangle([0, 0, W, 96], fill="#14263f")
    d.text((32, 12), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 50), fill="white")
    d.text((32, 68), "Friday, 4 December 2026  \u2014  the day's world news at a glance",
           font=font(SANS, 19), fill="#cdd9e8")
    n_briefs = sum(len(items) for _, _, items in SECTIONS)
    n_total = len(LEAD) + n_briefs + 8  # 8 ALSO ticker items
    d.text((W - 32, 14), f"{n_total} STORIES", font=font(SANS_B, 26),
           fill="#e8b400", anchor="ra")
    d.text((W - 32, 50), "6 SECTIONS", font=font(SANS_B, 26), fill="white",
           anchor="ra")
    # ---- numbers strip
    d.rectangle([0, 96, W, 126], fill="#e8b400")
    strip = ("THE DAY IN NUMBERS:  5 dead at Sarov  \u2022  6,000 jobs lost  "
             "\u2022  62 dead in Papua  \u2022  500 troops for Gaza")
    assert d.textlength(strip, font=font(SANS_B, 16)) <= W - 64, \
        "D numbers strip too long"
    d.text((32, 103), strip, font=font(SANS_B, 16), fill="#14263f")
    # ---- lead row: two stories side by side
    ly = 140
    lead_w = (W - 64 - 20) // 2
    max_lead_bottom = ly
    for j, (kicker, head, body, src) in enumerate(LEAD):
        x = 32 + j * (lead_w + 20)
        d.text((x, ly), kicker, font=font(SANS_B, 14), fill="#b03a2e")
        yy = draw_para(d, x, ly + 22, head, font(SANS_B, 25), "#111111",
                       lead_w, 30)
        yy = draw_para(d, x, yy + 4, body, font(SANS, 15), "#333333",
                       lead_w, 20)
        d.text((x, yy + 3), f"Source: {src}", font=font(SANS, 12),
               fill="#888888")
        max_lead_bottom = max(max_lead_bottom, yy + 22)
    d.line([(32, max_lead_bottom + 2), (W - 32, max_lead_bottom + 2)],
           fill="#14263f", width=3)
    # ---- three columns of sections (2 sections per column)
    col_w = (W - 64 - 2 * 24) // 3
    col_x = [32, 32 + col_w + 24, 32 + 2 * (col_w + 24)]
    y = max_lead_bottom + 12
    col_items = [SECTIONS[0:2], SECTIONS[2:4], SECTIONS[4:6]]
    col_bottom = y
    for ci, secs in enumerate(col_items):
        yy = y
        for (sec, col, items) in secs:
            d.rectangle([col_x[ci], yy, col_x[ci] + col_w, yy + 25], fill=col)
            d.text((col_x[ci] + 8, yy + 4), sec, font=font(SANS_B, 15),
                   fill="white")
            yy += 31
            for (head, body) in items:
                assert len(wrap(d, head, font(SANS_B, 14), col_w)) <= 2, \
                    f"D headline too long: {head}"
                assert len(wrap(d, body, font(SANS, 12), col_w)) == 1, \
                    f"D body wraps: {body}"
                hy = draw_para(d, col_x[ci], yy, head, font(SANS_B, 14),
                               "#111111", col_w, 17)
                by = draw_para(d, col_x[ci], hy + 1, body, font(SANS, 12),
                               "#444444", col_w, 15)
                yy = by + 6
                d.line([(col_x[ci], yy - 3), (col_x[ci] + col_w, yy - 3)],
                       fill="#ddd5c2", width=1)
            yy += 2
        col_bottom = max(col_bottom, yy)
    # ---- COMING UP strip fills the gap between columns and ticker
    cu_y = col_bottom + 6
    assert d.textlength(COMING_UP, font=font(SANS_B, 14)) <= W - 64, \
        "D coming-up strip too long"
    d.text((32, cu_y), COMING_UP, font=font(SANS_B, 14), fill="#b03a2e")
    # ---- ALSO ticker + footer (fixed zone at the bottom)
    ty = 920
    assert cu_y + 20 <= ty, f"D coming-up collides with ticker: {cu_y}"
    d.rectangle([0, ty, W, ty + 66], fill="#14263f")
    t_end = draw_para(d, 32, ty + 5, TICKER, font(SANS, 14), "white",
                      W - 64, 19)
    assert t_end <= ty + 66, f"D ticker overflow: {t_end} > {ty + 66}"
    assert d.textlength(FOOTER_D, font=font(SANS, 12)) <= W - 64, \
        "D footer too long"
    d.text((32, 996), FOOTER_D, font=font(SANS, 12), fill="#888888")
    assert 996 + 16 <= H, "D footer overflow"
    print(f"D: {n_total} stories ({len(LEAD)} lead + {n_briefs} briefs + 8 also), "
          f"lead bottom={max_lead_bottom}, columns end y={col_bottom}, "
          f"ticker ends y={t_end}")
    img.save(path)


if __name__ == "__main__":
    os.makedirs("candidates", exist_ok=True)
    for fn, name in ((variant_a, "A_newspaper"),
                     (variant_b, "B_darkboard"),
                     (variant_c, "C_timeline"),
                     (variant_d, "D_frontpage")):
        fn(f"candidates/{name}.png")
        print("wrote", f"candidates/{name}.png")
