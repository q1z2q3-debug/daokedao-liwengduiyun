# -*- coding: utf-8 -*-
"""《润泽说 道可道之笠翁对韵》APK 图标：纸底＋朱双圈＋墨本字「韻」＋朱印「潤澤」。

按系列口径绘制 5 档 ic_launcher（48/72/96/144/192）与透明前景层 432。
色：纸 #F7F4EE，朱 (163,72,54)，墨 (34,30,26)。
用法：python3 scripts/mkicon.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist", "apk-liwengduiyun", "app", "src", "main", "res")
PAPER = (247, 244, 238)
ZHU = (163, 72, 54)
INK = (34, 30, 26)
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FONT_REG = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
FG = 432  # 基准前景尺寸


def rounded_paper(size):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = int(size * 0.18)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=PAPER + (255,))
    return im


def draw_rings(d, size, scale=1.0):
    c = size / 2
    for rr, w in ((size * 0.40, size * 0.025), (size * 0.365, size * 0.012)):
        box = [c - rr, c - rr, c + rr, c + rr]
        d.ellipse(box, outline=ZHU + (255,), width=max(1, int(w * scale)))


def draw_glyph(im, size, ch, ratio=0.50, dy=0.0):
    d = ImageDraw.Draw(im)
    fpath, idx = FONT_BOLD, 2
    fs = int(size * ratio)
    font = ImageFont.truetype(fpath, fs, index=idx)
    bb = d.textbbox((0, 0), ch, font=font)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    x = (size - w) / 2 - bb[0]
    y = (size - h) / 2 - bb[1] + int(size * dy)
    d.text((x, y), ch, font=font, fill=INK + (255,))


def draw_seal(im, size):
    """朱印「潤澤」：右下角小方印，两字竖排。"""
    d = ImageDraw.Draw(im)
    s = int(size * 0.20)
    x0 = int(size * 0.66)
    y0 = int(size * 0.655)
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=int(s * 0.06), fill=ZHU + (255,))
    font = ImageFont.truetype(FONT_REG, int(s * 0.40), index=2)
    for i, ch in enumerate("潤澤"):
        bb = d.textbbox((0, 0), ch, font=font)
        w = bb[2] - bb[0]
        tx = x0 + (s - w) / 2 - bb[0]
        ty = y0 + int(s * (0.05 + i * 0.46)) - bb[1]
        d.text((tx, ty), ch, font=font, fill=PAPER + (255,))


def make_icon(size):
    im = rounded_paper(size)
    d = ImageDraw.Draw(im)
    draw_rings(d, size)
    draw_glyph(im, size, "韻", ratio=0.52, dy=-0.02)
    draw_seal(im, size)
    return im


def make_foreground(size):
    """透明前景：只画字与印，圆环留给背景层之外的观感（此处一并留白）。"""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw_glyph(im, size, "韻", ratio=0.44, dy=0.0)
    draw_seal(im, size)
    return im


def main():
    for dpi, px in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
        p = os.path.join(OUT, "mipmap-" + dpi)
        os.makedirs(p, exist_ok=True)
        ic = make_icon(px * 4).resize((px, px), Image.LANCZOS)
        ic.save(os.path.join(p, "ic_launcher.png"))
        fg = make_foreground(FG)
        fg.save(os.path.join(p, "ic_launcher_foreground.png"))
        print("icon", dpi, px)


if __name__ == "__main__":
    main()
