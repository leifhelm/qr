#!/usr/bin/env python3

import sys

from PIL import Image


def main():
    if len(sys.argv) != 3:
        print("Usage: ./png2svg.py INPUT OUTPUT")
        exit(64)

    img = Image.open(sys.argv[1]).convert("RGBA")
    w, h = img.size
    pixels = img.load()

    # Group scanline runs of the same color: (x, y, run_length)
    runs_by_color = {}
    for y in range(h):
        x = 0
        while x < w:
            c = pixels[x, y]
            if c[3] == 0:
                x += 1
                continue
            x2 = x
            while x2 + 1 < w and pixels[x2 + 1, y] == c:
                x2 += 1
            color = ("#%02x%02x%02x" % c[:3]) + ("%02x" % c[3] if c[3] < 255 else "")
            runs_by_color.setdefault(color, []).append((x, y, x2 - x + 1))
            x = x2 + 1

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    ]

    # Pick a Background color if all colors are solid
    bg = None
    if all(len(c) <= 7 for c in runs_by_color):
        bg_runs = 0
        for color, runs in runs_by_color.items():
            if bg_runs < len(runs):
                bg = color
                bg_runs = len(runs)

    if bg != None:
        out.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>')

    for color, runs in runs_by_color.items():
        if color != bg:
            d = "".join(f"M{x} {y}h{length}" for x, y, length in runs)
            out.append(f'<path d="{d}" stroke="{color}" transform="translate(0,0.5)"/>')
    out.append("</svg>")

    open(sys.argv[2], "w").write("\n".join(out))


if __name__ == "__main__":
    main()
