"""დინჯი ნაბიჯის ლოგო (ვარიანტი D — „ამომავალი წერტილები“).

ერთი გეომეტრია, აქედან იწერება ყველა ფაილი:
  favicon.svg (ღია/მუქი თემით), favicon.ico, favicon-16/32, apple-touch-icon,
  android-chrome-192/512.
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


if __name__ == "__main__":
    (ROOT / "favicon.svg").write_text(svg(), encoding="utf-8")
    png(16).save(ROOT / "favicon-16x16.png")
    png(32).save(ROOT / "favicon-32x32.png")
    png(180, True).save(ROOT / "apple-touch-icon.png")
    png(192, True).save(ROOT / "android-chrome-192x192.png")
    png(512, True).save(ROOT / "android-chrome-512x512.png")
    png(48).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    print("ok")
