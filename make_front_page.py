"""Draw the 3 December 2026 front page as a 1024x1024 PNG.

The page is a newspaper front: a masthead with the date, one lead
story, four smaller stories in a two-by-two grid, and a black band
across the bottom. Everything is drawn with Pillow; the same input
always produces the same bytes. Run it with no arguments and it
writes entry.png next to this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 44
INK = (12, 12, 12)
PAPER = (250, 248, 242)
RULE = (12, 12, 12)
GREY = (90, 88, 84)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


MASTHEAD = font("DejaVuSans-Bold.ttf", 74)
DATE_FONT = font("DejaVuSans.ttf", 24)
LEAD_HEAD = font("DejaVuSans-Bold.ttf", 58)
LEAD_DECK = font("DejaVuSans.ttf", 27)
BODY = font("DejaVuSans.ttf", 23)
SMALL_HEAD = font("DejaVuSans-Bold.ttf", 30)
SMALL_BODY = font("DejaVuSans.ttf", 21)
BAND_FONT = font("DejaVuSans-Bold.ttf", 26)


def wrap(draw, text, face, width):
    """Split text into lines that fit inside width pixels."""
    lines = []
    for piece in text.split("\n"):
        words = piece.split()
        current = ""
        for word in words:
            trial = f"{current} {word}".strip()
            if draw.textlength(trial, font=face) <= width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def paragraph(draw, text, face, x, y, width, leading):
    for line in wrap(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=INK)
        y += leading
    return y


def story(draw, x, y, width, headline, body_text):
    y = paragraph(draw, headline, SMALL_HEAD, x, y, width, 36)
    y += 6
    y = paragraph(draw, body_text, SMALL_BODY, x, y, width, 27)
    return y


def main():
    page = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(page)
    width = PAGE - 2 * MARGIN

    # Masthead.
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=MASTHEAD)
    draw.text(((PAGE - tw) / 2, 26), title, font=MASTHEAD, fill=INK)
    date = "Thursday, 3 December 2026"
    dw = draw.textlength(date, font=DATE_FONT)
    draw.text(((PAGE - dw) / 2, 118), date, font=DATE_FONT, fill=GREY)
    draw.line([(MARGIN, 158), (PAGE - MARGIN, 158)], fill=RULE, width=4)
    draw.line([(MARGIN, 166), (PAGE - MARGIN, 166)], fill=RULE, width=1)

    # Lead story.
    y = 186
    y = paragraph(
        draw,
        "KIM VISITS BEIJING",
        LEAD_HEAD,
        MARGIN,
        y,
        width,
        66,
    )
    y += 8
    y = paragraph(
        draw,
        "First state visit in 15 years as neighbours reset ties",
        LEAD_DECK,
        MARGIN,
        y,
        width,
        34,
    )
    y += 10
    y = paragraph(
        draw,
        "North Korea's leader arrived in Beijing for his first state "
        "visit in fifteen years, a trip read as a careful reset of "
        "ties with China after years of distance. The two sides "
        "talked trade, security and the region, and the visit was "
        "given the full ceremonial treatment.",
        BODY,
        MARGIN,
        y,
        width,
        30,
    )
    y += 18
    draw.line([(MARGIN, y), (PAGE - MARGIN, y)], fill=RULE, width=2)
    y += 22

    # Four smaller stories, two by two.
    gap = 28
    col = (width - gap) // 2
    left = MARGIN
    right = MARGIN + col + gap
    top = y
    y_left = story(
        draw,
        left,
        top,
        col,
        "INDIA PLANS 850-SEAT PARLIAMENT",
        "A bigger house for the world's largest democracy, "
        "with seats to match a population past 1.4 billion.",
    )
    y_right = story(
        draw,
        right,
        top,
        col,
        "PENTAGON WARNS OF CHINA SPACE WEAPONS",
        "Washington says Beijing is testing arms that could "
        "blind satellites in a conflict.",
    )
    y = max(y_left, y_right) + 26
    draw.line([(MARGIN, y - 12), (PAGE - MARGIN, y - 12)], fill=GREY, width=1)
    y_left = story(
        draw,
        left,
        y,
        col,
        "EPSTEIN FILES BILL PASSES",
        "Congress votes to force the release of the files, "
        "ending years of delay.",
    )
    y_right = story(
        draw,
        right,
        y,
        col,
        "BUFFETT, 96; CAINE, 93",
        "Two long lives come to an end: the investor who "
        "built Berkshire Hathaway, and the film star.",
    )
    y = max(y_left, y_right) + 30

    # Bottom band.
    band_top = PAGE - 74
    draw.rectangle([(0, band_top), (PAGE, PAGE)], fill=INK)
    band = "THE WORLD TODAY  —  3 DECEMBER 2026"
    bw = draw.textlength(band, font=BAND_FONT)
    draw.text(
        ((PAGE - bw) / 2, band_top + 20),
        band,
        font=BAND_FONT,
        fill=PAPER,
    )

    out = Path(__file__).resolve().parent / "entry.png"
    page.save(out, "PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
