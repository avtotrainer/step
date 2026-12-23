"""დინჯი ნაბიჯის ლოგო (ვარიანტი D — „ამომავალი წერტილები“).

ერთი გეომეტრია, აქედან იწერება ყველა ფაილი:
  favicon.svg (ღია/მუქი თემით), favicon.ico, favicon-16/32, apple-touch-icon,
  android-chrome-192/512, assets/images/og.jpg (გაზიარების სურათი 1200×630).
გაშვება რეპოს ფესვიდან:  python _illustrations/logo.py
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
# viewBox 0 0 64 64: (cx, cy, r, ფერი, გამჭვირვალობა)
DOTS = [(17, 47, 4, "paper", .5), (29, 37, 5.2, "paper", .8), (43.5, 25, 7, "warm", 1)]
RX = 15
LIGHT = {"accent": "#0E6E66", "paper": "#FFFDF8", "warm": "#B4530F"}
DARK = {"accent": "#7FD1C3", "paper": "#1C2428", "warm": "#F0A35E"}


def svg():
    dots = "".join(
        f'<circle class="{c}" cx="{x}" cy="{y}" r="{r}"' + (f' opacity="{o}"' if o < 1 else "") + "/>"
        for x, y, r, c, o in DOTS)
    css = lambda p: "".join(f".{k}{{fill:{v}}}" for k, v in p.items())
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            f"<style>{css(LIGHT)}@media (prefers-color-scheme:dark){{{css(DARK)}}}</style>"
            f'<rect class="accent" width="64" height="64" rx="{RX}"/>{dots}</svg>\n')


def hex2rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def png(size, square=False):
    s = 8  # სუპერსემპლინგი გლუვი კიდეებისთვის
    W = size * s
    k = W / 64
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    acc = hex2rgb(LIGHT["accent"])
    if square:  # apple/android თვითონ ამრგვალებენ კუთხეებს
        d.rectangle([0, 0, W, W], fill=acc)
    else:
        d.rounded_rectangle([0, 0, W - 1, W - 1], radius=RX * k, fill=acc)
    for x, y, r, c, o in DOTS:
        col = hex2rgb(LIGHT[c])
        col = tuple(round(a * o + b * (1 - o)) for a, b in zip(col, acc))
        d.ellipse([(x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k], fill=col)
    return img.resize((size, size), Image.LANCZOS)


def bez(p0, p1, p2, p3, n=24):
    return [tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))
            for t in (i / n for i in range(n + 1))]


def og():
    """გაზიარების სურათი: უჯრიანი ფურცელი ზამბარით, ლოგო, სახელი, დომენი."""
    from PIL import ImageFont
    S, W, H = 2, 1200, 630
    img = Image.new("RGB", (W * S, H * S), hex2rgb("#F6F3EA"))
    d = ImageDraw.Draw(img)
    grid = hex2rgb("#E9E3D3")
    for x in range(0, W * S, 28 * S):
        d.line([(x, 0), (x, H * S)], fill=grid, width=S)
    for y in range(0, H * S, 28 * S):
        d.line([(0, y), (W * S, y)], fill=grid, width=S)
    # ზამბარა (იგივე, რაც assets/images/spiral.svg)
    k = 2 * S  # ზამბარა ორმაგ ზომაში, როგორც საიტზე (80×56)
    for y0 in range(0, H, 56):
        Y = lambda v: (y0 + v * 2) * S
        X = lambda v: v * k
        d.ellipse([X(28 - 4.2), Y(15 - 3.8), X(28 + 4.2), Y(15 + 3.8)], fill=(150, 150, 146))
        pts = bez((29, 14.5), (26, 6.5), (14, 3.5), (4, 7.5)) + bez((4, 7.5), (0, 9), (-1, 12), (0, 14))
        d.line([(X(a), Y(b)) for a, b in pts], fill=hex2rgb("#6B4226"), width=round(3.4 * k), joint="curve")
        pts = bez((27.5, 12.5), (24, 6.8), (14, 5), (5.5, 8))
        d.line([(X(a), Y(b)) for a, b in pts], fill=hex2rgb("#B07A4E"), width=round(1.2 * k))
    # ლოგო
    L = 200
    mark = png(L * S)
    img.paste(mark, (160 * S, (H - L) // 2 * S), mark)
    F = "C:/Windows/Fonts/"
    serif = ImageFont.truetype(F + "NotoSerifGeorgian-VF.ttf", 88 * S)
    serif.set_variation_by_name("Bold")
    sans = ImageFont.truetype(F + "NotoSansGeorgian-VF.ttf", 30 * S)
    mono = ImageFont.truetype(F + "consola.ttf", 30 * S)
    x = 410 * S
    d.text((x, 170 * S), "ᲓᲘᲜᲯᲘ ᲜᲐᲑᲘᲯᲘ", font=serif, fill=hex2rgb("#1B2428"))
    d.text((x, 315 * S), "ნაბიჯ-ნაბიჯ გაკვეთილები დამწყებებისა", font=sans, fill=hex2rgb("#5A6468"))
    d.text((x, 357 * S), "და სკოლის მოსწავლეებისთვის", font=sans, fill=hex2rgb("#5A6468"))
    d.text((x, 430 * S), "step.din.ge", font=mono, fill=hex2rgb(LIGHT["accent"]))
    img.resize((W, H), Image.LANCZOS).save(ROOT / "assets/images/og.jpg", quality=90)


if __name__ == "__main__":
    og()
    (ROOT / "favicon.svg").write_text(svg(), encoding="utf-8")
    png(16).save(ROOT / "favicon-16x16.png")
    png(32).save(ROOT / "favicon-32x32.png")
    png(180, True).save(ROOT / "apple-touch-icon.png")
    png(192, True).save(ROOT / "android-chrome-192x192.png")
    png(512, True).save(ROOT / "android-chrome-512x512.png")
    png(48).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    print("ok")
