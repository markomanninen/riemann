"""Render the YouTube thumbnails (1280x720 JPEG) into build/thumbnails/.

  python3 video/thumbnails.py
"""
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from paths import ART, FONTS, SOURCES, build_dir, need

W, H = 1280, 720
INK = (237, 232, 218); MUTED = (170, 175, 183); GOLD = (255, 216, 102); BLUE = (88, 196, 221); BG = (16, 20, 24)
SERIF = lambda s: ImageFont.truetype(str(FONTS / "EBGaramond-SemiBold.ttf"), s)
SANS = lambda s, w="SemiBold": ImageFont.truetype(str(FONTS / f"Inter-{w}.ttf"), s)


def base(name, shade, dy=0):
    """Artwork scaled to 1280x720, moved down by dy pixels, with a dark gradient over the side that carries the text."""
    art = Image.open(ART / f"{name}.jpg").convert("RGB").resize((W, H), Image.LANCZOS)
    im = Image.new("RGB", (W, H), BG); im.paste(art, (0, dy))
    g = Image.new("L", (W, H))
    px = g.load()
    for y in range(H):
        for x in range(W):
            px[x, y] = shade(x / W, y / H)
    return Image.composite(Image.new("RGB", (W, H), BG), im, g)


def spaced(d, xy, s, font, fill, gap=3):
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=font, fill=fill); x += d.textlength(ch, font=font) + gap
    return x


def chip(d, x, y, s, font, fg, bg):
    w = d.textlength(s, font=font)
    d.rounded_rectangle((x, y, x + w + 36, y + 52), 26, fill=bg)
    d.text((x + 18, y + 26), s, font=font, fill=fg, anchor="lm")


def main():
    # Upper band darkened, the primes and the density curve stay visible below
    im = base("title", lambda u, v: int(255 * max(0.0, min(1.0, 1.4 - v * 2.2))), dy=130)
    d = ImageDraw.Draw(im)
    x = spaced(d, (72, 58), "THE RIEMANN HYPOTHESIS", SANS(30), GOLD, 4)
    chip(d, int(x) + 28, 48, "PART 1", SANS(28), BG, GOLD)
    d.text((66, 100), "Predicting Primes", font=SERIF(150), fill=INK)
    d.text((72, 290), "The error in counting primes", font=SANS(52, "Medium"), fill=BLUE)
    return im


def podcast():
    # Left side darkened, the narrowing strip of zeros stays on the right
    im = base("part4", lambda u, v: int(255 * max(0.0, min(1.0, 1.5 - u * 2.1))))
    d = ImageDraw.Draw(im)
    chip(d, 72, 92, "PODCAST EDITION", SANS(28), BG, GOLD)
    d.text((66, 180), "Predicting\nPrimes", font=SERIF(140), fill=INK, spacing=-10)
    d.text((72, 500), "The Riemann Hypothesis", font=SANS(44, "Medium"), fill=MUTED)
    d.text((72, 560), "and the AI result", font=SANS(44, "Medium"), fill=BLUE)
    return im


def tour_frame(clip, second, dy=0, zoom=1.0, episode="episode2"):
    """One frame of a tour clip, laid over the background colour of the thumbnails.

    Only what the clip draws on its own background is kept, as in the scenes of the video. The
    frame is scaled to the width of the thumbnail times zoom and moved down by dy pixels.
    """
    w, h = int(W * zoom), int(H * zoom)
    raw = subprocess.run(["ffmpeg", "-loglevel", "quiet", "-ss", str(second), "-i", need(SOURCES / episode / "tours" / f"{clip}.mp4"), "-frames:v", "1",
                          "-vf", f"scale={w}:{h}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(np.float32)
    own = np.median(np.concatenate([f[:4].reshape(-1, 3), f[-4:].reshape(-1, 3)]), axis=0)
    d = f - own; d = np.sign(d) * np.maximum(np.abs(d) - 1.5, 0)
    out = np.zeros((H, W, 3), np.float32); x0 = (w - W) // 2
    rows = slice(max(0, dy), min(H, dy + h)); out[rows] = d[rows.start - dy:rows.stop - dy, x0:x0 + W]
    return out


def part2():
    # The landscape of the published code fills the lower part, and it fades out under the title
    land = tour_frame("close", 12.0, dy=150, zoom=1.12)
    v = (np.arange(H, dtype=np.float32) / H)[:, None, None]
    keep = np.clip((v - 0.30) / 0.32, 0, 1) ** 1.3  # none of the landscape above 30 % of the height, all of it below 62 %
    im = Image.fromarray(np.clip(np.array(BG, np.float32) + land * keep * 1.25, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    x = spaced(d, (72, 58), "THE RIEMANN HYPOTHESIS", SANS(30), GOLD, 4)
    chip(d, int(x) + 28, 48, "PART 2", SANS(28), BG, GOLD)
    d.text((66, 100), "Predicting Primes", font=SERIF(150), fill=INK)
    d.text((72, 290), "A claimed proof, written in Lean", font=SANS(52, "Medium"), fill=BLUE)
    return im


def part3(clip="p3_b1", second=1.3, dy=150, zoom=1.12, fade=(0.5, 0.16)):
    # The landscape of the formal text with the names of its folders, the map that Part 3 reads, fills the lower part and fades out under the title
    land = tour_frame(clip, second, dy=dy, zoom=zoom, episode="episode3")
    v = (np.arange(H, dtype=np.float32) / H)[:, None, None]
    keep = np.clip((v - fade[0]) / fade[1], 0, 1) ** 1.3  # none of the landscape above the first share of the height, all of it below the sum of the two
    im = Image.fromarray(np.clip(np.array(BG, np.float32) + land * keep * 1.25, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    x = spaced(d, (72, 58), "THE RIEMANN HYPOTHESIS", SANS(30), GOLD, 4)
    chip(d, int(x) + 28, 48, "PART 3", SANS(28), BG, GOLD)
    d.text((66, 100), "Predicting Primes", font=SERIF(150), fill=INK)
    d.text((72, 290), "The route in six stations", font=SANS(52, "Medium"), fill=BLUE)
    return im


if __name__ == "__main__":
    out = build_dir("thumbnails")
    for name, fn in (("main", main), ("podcast", podcast), ("part2", part2), ("part3", part3)):
        p = out / f"thumb_{name}.jpg"
        fn().save(p, quality=90, optimize=True)
        print(p, round(p.stat().st_size / 1e3), "kB")
