#!/usr/bin/env python3
"""Generate the make.fun news-image entry.

Bounty: Sum up 29 November's world news in one image
Output: output/entry.png (1024x1024, <=1 MiB)
All news below were verified against the original reporting on
29 November 2026. No AI-generated images, no invented news.
Run: python3 generate.py
Requires: Pillow
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
# The grader runs this as /bot/main.py on a read-only filesystem and
# mounts a writable output directory at $MAKEFUN_OUTPUT_DIR (/output).
# Write there when it is set (or /output exists); otherwise write next
# to this file, so `python3 main.py` still works locally.
_OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
    "/output" if os.path.isdir("/output")
    else os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
)
OUT = os.path.join(_OUT_DIR, "entry.png")

NEWS = [
    {
        "n": "01",
        "cat": "EUROPE  •  POLITICS",
        "color": (15, 42, 68),
        "headline": "Spain's PM Sanchez concedes defeat in election",
        "summary": "People's Party wins 134 of 350 seats; Socialists 115, far-right Vox 53. PP + Vox hold a majority. Sanchez called PP leader Feijoo to congratulate him.",
        "source": "Reuters",
        "date": "29 Nov 2026",
        "url": "reuters.com/world/europe/spains-pm-sanchez-concedes-defeat-election-efe-reports-2026-11-29/",
    },
    {
        "n": "02",
        "cat": "CHINA  •  SPACE",
        "color": (176, 42, 42),
        "headline": "China's Shenzhou-23 begins journey back to Earth",
        "summary": "The spacecraft separated from the space station at 15:42 GMT, carrying three astronauts, including the first Pakistani and first Hong Kong astronauts to visit the station.",
        "source": "Reuters (via Xinhua)",
        "date": "29 Nov 2026",
        "url": "reuters.com/science/chinas-shenzhou-23-spacecraft-carrying-pakistani-astronaut-begins-journey-back-2026-11-29/",
    },
    {
        "n": "03",
        "cat": "HONG KONG",
        "color": (0, 110, 110),
        "headline": "Interpol assembly opens in Hong Kong",
        "summary": "The 94th Interpol General Assembly opens in Hong Kong for four days, with about 740 delegates from about 160 countries. Agenda: making the Silver Notice permanent and fighting telecom fraud and cybercrime.",
        "source": "China Daily Asia",
        "date": "29 Nov 2026",
        "url": "chinadailyasia.com/hk/article/643382",
    },
    {
        "n": "04",
        "cat": "SPORT  •  RUGBY",
        "color": (34, 110, 45),
        "headline": "France beat South Africa to win Nations Championship",
        "summary": "France beat world champions South Africa 40-34 at Twickenham to win the inaugural Nations Championship.",
        "source": "Reuters",
        "date": "29 Nov 2026",
        "url": "reuters.com/world/france-beat-south-africa-win-inaugural-nations-championship-2026-11-29/",
    },
    {
        "n": "05",
        "cat": "SPORT  •  TENNIS",
        "color": (120, 70, 160),
        "headline": "Italy beat Spain to win Davis Cup for a fourth straight year",
        "summary": "Italy won 2-1 in the final. Musetti and Vavassori beat Alcaraz and Granollers 6-2, 7-5 in the deciding doubles, extending Italy's record winning run to 17.",
        "source": "Reuters",
        "date": "29 Nov 2026",
        "url": "reuters.com/sports/tennis/italy-beat-spain-win-davis-cup-fourth-successive-year-2026-11-29/",
    },
    {
        "n": "06",
        "cat": "TECH  •  ROBOTICS",
        "color": (180, 110, 0),
        "headline": "Samsung showed a humanoid robot prototype to its board",
        "summary": "Samsung presented a humanoid robot prototype focused on full-body control, and plans to showcase it publicly at CES in January.",
        "source": "Reuters, via Techmeme",
        "date": "29 Nov 2026",
        "url": "techmeme.com/261129/h1455",
    },
]


def find_font(bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc" if bold else "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return None


def font(size, bold=False):
    p = find_font(bold)
    if p:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap_url(draw, url, fnt, max_w):
    # Break long URLs at '/' boundaries so they stay readable.
    parts = url.split("/")
    lines, cur = [], ""
    for part in parts:
        trial = cur + part + "/" if cur else part + "/"
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur.rstrip("/"))
            cur = part + "/"
    if cur:
        lines.append(cur.rstrip("/"))
    # If a single segment is still too long, hard-break it.
    out = []
    for line in lines:
        while draw.textlength(line, font=fnt) > max_w and len(line) > 10:
            cut = len(line) // 2
            out.append(line[:cut])
            line = line[cut:]
        out.append(line)
    return out


def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 112], fill=(15, 42, 68))
    d.text((32, 18), "WORLD NEWS", font=font(44, True), fill="white")
    d.text((32, 70), "29 November 2026  •  Sunday  •  6 stories  •  Sources cited below",
           font=font(20), fill=(180, 200, 220))

    y = 112
    card_h = 140
    for i, item in enumerate(NEWS):
        top = y + i * card_h
        bg = (247, 249, 252) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([0, top, W, top + card_h], fill=bg)
        # left accent bar + number
        d.rectangle([0, top, 8, top + card_h], fill=item["color"])
        d.text((28, top + 14), item["n"], font=font(26, True), fill=item["color"])
        _cy = top + 48
        for _cl in wrap(d, item["cat"], font(12, True), 155)[:2]:
            d.text((28, _cy), _cl, font=font(12, True), fill=item["color"])
            _cy += 16
        x = 200
        max_w = W - x - 28
        # headline (up to 2 lines)
        hl = wrap(d, item["headline"], font(23, True), max_w)
        hy = top + 12
        for line in hl[:2]:
            d.text((x, hy), line, font=font(23, True), fill=(15, 25, 35))
            hy += 28
        # summary (up to 2 lines)
        sy = hy + 4
        for line in wrap(d, item["summary"], font(17), max_w)[:2]:
            d.text((x, sy), line, font=font(17), fill=(55, 65, 75))
            sy += 22
        # source line
        src = f"Source: {item['source']}  •  {item['date']}"
        d.text((x, top + card_h - 42), src, font=font(15, True), fill=(40, 60, 80))
        # url (small, wrapped)
        uy = top + card_h - 22
        for line in wrap_url(d, item["url"], font(12), max_w)[:1]:
            d.text((x, uy), line, font=font(12), fill=(70, 110, 160))
        # divider
        d.line([(0, top + card_h), (W, top + card_h)], fill=(220, 225, 230), width=1)

    # Footer
    fy = y + 6 * card_h
    d.rectangle([0, fy, W, H], fill=(15, 42, 68))
    d.text((32, fy + 14), "All stories verified against the original reporting on 29 Nov 2026. No AI-generated images.",
           font=font(15), fill="white")
    d.text((32, fy + 38), "Full source links are listed in README.md in the submission repository.",
           font=font(15), fill=(180, 200, 220))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"Wrote {OUT}  {W}x{H}  {size} bytes ({size/1024:.0f} KiB)")


if __name__ == "__main__":
    main()
