#!/usr/bin/env python
"""
Renders assets/nameplate.png (header) and assets/footer.png in the "Sage Studio"
palette used by the portfolio. Committed PNGs render everywhere and never
rate-limit (unlike capsule-render / other SVG services).

Run from the project root:  python assets/make-banners.py
Requires: Pillow (already installed) + the two variable fonts in .fonts/:
    InterTight.ttf  ·  Inter.ttf
If .fonts/ is missing, fetch them from google/fonts:
    ofl/intertight/InterTight[wght].ttf   ->  .fonts/InterTight.ttf
    ofl/inter/Inter[opsz,wght].ttf        ->  .fonts/Inter.ttf
"""
from PIL import Image, ImageDraw, ImageFont

# ── Sage Studio palette ──────────────────────────────────────────────
CHARCOAL = (22, 22, 22)     # #161616 plane
SAGE     = (237, 239, 233)  # #edefe9 paper (text on dark)
MUTED_D  = (150, 154, 146)  # muted on dark
OUTLINE  = (120, 124, 116)  # #787c74
CHART    = (203, 226, 59)   # #cbe23b accent — used sparingly
FAINT    = (40, 41, 37)     # hairline on charcoal
DOT      = (52, 53, 48)     # dot-grid texture

# paper-mode (ink on sage) — for the spec sheet
INK      = (20, 21, 19)     # #141513
MUTED_L  = (74, 77, 71)     # #4a4d47
OUTLINE_V = (200, 204, 194) # #c8ccc2 outline-variant (hairlines on paper)
DOT_L    = (215, 219, 209)  # faint dot on paper

SCALE = 2  # supersample then downscale for crisp text
IT = ".fonts/InterTight.ttf"
IN = ".fonts/Inter.ttf"


def font(path, size, wght):
    f = ImageFont.truetype(path, size * SCALE)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def nameplate():
    W, H = 1200, 320
    img = Image.new("RGB", (W * SCALE, H * SCALE), CHARCOAL)
    d = ImageDraw.Draw(img)

    # dot-grid texture on the right half
    gx0 = int(W * 0.52) * SCALE
    step = 26 * SCALE
    for y in range(60 * SCALE, (H - 60) * SCALE, step):
        for x in range(gx0, (W - 52) * SCALE, step):
            d.ellipse([x, y, x + 2 * SCALE, y + 2 * SCALE], fill=DOT)

    m = 26 * SCALE
    d.rectangle([m, m, W * SCALE - m, H * SCALE - m], outline=FAINT, width=1 * SCALE)

    # eyebrow: chartreuse dot + label + index
    ex, ey = 60 * SCALE, 54 * SCALE
    d.ellipse([ex, ey + 3 * SCALE, ex + 9 * SCALE, ey + 12 * SCALE], fill=CHART)
    d.text((ex + 20 * SCALE, ey), "PROFILE", font=font(IN, 15, 600), fill=MUTED_D)
    idx = font(IN, 15, 500)
    d.text((W * SCALE - 60 * SCALE - d.textlength("README / v2", font=idx), ey),
           "README / v2", font=idx, fill=OUTLINE)

    # two-tone headline (light + black weights)
    hl, hb = font(IT, 98, 300), font(IT, 98, 860)
    hx, hy = 57 * SCALE, 104 * SCALE
    w1 = d.textlength("ABDUL ", font=hl)
    d.text((hx, hy), "ABDUL ", font=hl, fill=SAGE)
    d.text((hx + w1, hy), "KABIR", font=hb, fill=SAGE)

    d.text((60 * SCALE, 228 * SCALE), "Full-Stack  &  AI Agent Engineer",
           font=font(IN, 22, 500), fill=MUTED_D)

    # baseline rule + keyword row
    by = 272 * SCALE
    d.line([60 * SCALE, by, W * SCALE - 60 * SCALE, by], fill=FAINT, width=1 * SCALE)
    d.text((60 * SCALE, by + 14 * SCALE),
           "AGENTS  ·  RAG  ·  MCP  ·  WEB  ·  APP",
           font=font(IN, 14, 500), fill=OUTLINE)

    # right: AVAILABLE pill (the one big use of accent)
    pill = font(IN, 13, 600)
    pt = "● AVAILABLE — REMOTE & FREELANCE"
    ptw = d.textlength(pt, font=pill)
    px1 = W * SCALE - 60 * SCALE
    px0 = px1 - ptw - 28 * SCALE
    py0 = 104 * SCALE
    py1 = py0 + 34 * SCALE
    d.rounded_rectangle([px0, py0, px1, py1], radius=6 * SCALE, fill=CHART)
    d.text((px0 + 14 * SCALE, py0 + 9 * SCALE), pt, font=pill, fill=CHARCOAL)

    # right: label/value meta rows
    meta = [("FOCUS", "Agentic AI")]
    mlab, mval = font(IN, 12, 600), font(IN, 15, 500)
    my = py1 + 26 * SCALE
    for lab, val in meta:
        vw = d.textlength(val, font=mval)
        d.text((px1 - vw, my), val, font=mval, fill=SAGE)
        lw = d.textlength(lab, font=mlab)
        d.text((px1 - vw - 18 * SCALE - lw, my + 1 * SCALE), lab, font=mlab, fill=OUTLINE)
        my += 28 * SCALE

    img.resize((W, H), Image.LANCZOS).save("assets/nameplate.png")
    print("wrote assets/nameplate.png")


def footer():
    W, H = 1200, 200
    img = Image.new("RGB", (W * SCALE, H * SCALE), CHARCOAL)
    d = ImageDraw.Draw(img)

    for y in range(40 * SCALE, (H - 40) * SCALE, 26 * SCALE):
        for x in range(52 * SCALE, (W - 52) * SCALE, 26 * SCALE):
            d.ellipse([x, y, x + 2 * SCALE, y + 2 * SCALE], fill=DOT)

    m = 26 * SCALE
    d.rectangle([m, m, W * SCALE - m, H * SCALE - m], outline=FAINT, width=1 * SCALE)

    ex, ey = 60 * SCALE, 50 * SCALE
    d.ellipse([ex, ey + 3 * SCALE, ex + 9 * SCALE, ey + 12 * SCALE], fill=CHART)
    d.text((ex + 20 * SCALE, ey), "LET'S WORK", font=font(IN, 14, 600), fill=MUTED_D)

    hl, hb = font(IT, 60, 300), font(IT, 60, 840)
    hx, hy = 57 * SCALE, 86 * SCALE
    w1 = d.textlength("Let's build ", font=hl)
    d.text((hx, hy), "Let's build ", font=hl, fill=SAGE)
    d.text((hx + w1, hy), "something.", font=hb, fill=SAGE)

    mv = font(IN, 16, 500)
    t = "abdulkabirjawed@gmail.com"
    tw = d.textlength(t, font=mv)
    d.text((W * SCALE - 60 * SCALE - tw, 96 * SCALE), t, font=mv, fill=SAGE)
    lab = font(IN, 12, 600)
    d.text((W * SCALE - 60 * SCALE - d.textlength("REACH", font=lab), 120 * SCALE),
           "REACH", font=lab, fill=OUTLINE)

    img.resize((W, H), Image.LANCZOS).save("assets/footer.png")
    print("wrote assets/footer.png")


def specsheet():
    """Ink-on-sage spec sheet for the About section — a designed replacement
    for the raw ```text``` block. Two columns of LABEL / value rows."""
    W, H = 1200, 300
    img = Image.new("RGB", (W * SCALE, H * SCALE), SAGE)
    d = ImageDraw.Draw(img)

    m = 1 * SCALE
    # outer hairline card (outline-variant), radius handled by rounded rect
    d.rounded_rectangle([m, m, W * SCALE - m, H * SCALE - m],
                        radius=16 * SCALE, outline=OUTLINE_V, width=2 * SCALE)

    # eyebrow: dot + label + index
    ex, ey = 56 * SCALE, 40 * SCALE
    d.ellipse([ex, ey + 3 * SCALE, ex + 9 * SCALE, ey + 12 * SCALE], fill=INK)
    d.text((ex + 20 * SCALE, ey), "AT A GLANCE", font=font(IN, 14, 600), fill=MUTED_L)
    idx = font(IN, 14, 500)
    d.text((W * SCALE - 56 * SCALE - d.textlength("/ SPEC", font=idx), ey),
           "/ SPEC", font=idx, fill=OUTLINE)

    # divider under eyebrow
    dy = 74 * SCALE
    d.line([56 * SCALE, dy, W * SCALE - 56 * SCALE, dy], fill=OUTLINE_V, width=1 * SCALE)

    # two-column rows: (LABEL, value)
    left = [
        ("FOCUS",  "Agentic AI — agents · MCP · RAG"),
        ("STACK",  "Next.js · React · Node · FastAPI"),
        ("DATA",   "PostgreSQL · MongoDB · Redis"),
    ]
    right = [
        ("MOTION",  "GSAP · Three.js"),
        ("OPEN TO", "Remote · Freelance"),
        ("ALSO",    "n8n · Hermes · Claude Design"),
    ]

    lab = font(IN, 13, 700)
    val = font(IT, 21, 520)
    col_x = [56 * SCALE, 620 * SCALE]
    row_y = 104 * SCALE
    row_h = 62 * SCALE

    for ci, col in enumerate([left, right]):
        x = col_x[ci]
        y = row_y
        for l, v in col:
            d.text((x, y), l, font=lab, fill=OUTLINE)
            d.text((x, y + 20 * SCALE), v, font=val, fill=INK)
            y += row_h

    # thin vertical divider between columns
    vx = 590 * SCALE
    d.line([vx, 96 * SCALE, vx, (H - 40) * SCALE], fill=OUTLINE_V, width=1 * SCALE)

    # single chartreuse accent tick, bottom-left (sparing)
    d.rectangle([56 * SCALE, (H - 34) * SCALE, 92 * SCALE, (H - 30) * SCALE], fill=CHART)

    img.resize((W, H), Image.LANCZOS).save("assets/specsheet.png")
    print("wrote assets/specsheet.png")


if __name__ == "__main__":
    nameplate()
    footer()
    specsheet()
