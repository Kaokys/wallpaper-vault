"""Generate stable wallpaper color tags for the Arklogs gallery."""
import colorsys
import json
from collections import Counter
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
WALLPAPERS = ROOT / "wallpapers"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif"}


def color_of(r, g, b):
    hue, saturation, value = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    angle = hue * 360
    if value < 0.17:
        return "black"
    if saturation < 0.20:
        if value > 0.85:
            return "white"
        return "grey"
    if 9 <= angle < 50 and value < 0.62:
        return "brown"
    if angle < 14 or angle >= 350:
        return "red"
    if angle < 41:
        return "orange"
    if angle < 70:
        return "yellow"
    if angle < 157:
        return "green"
    if angle < 202:
        return "cyan"
    if angle < 252:
        return "blue"
    if angle < 300:
        return "purple"
    return "pink"


def sample_colors(path):
    with Image.open(path) as image:
        image.draft("RGB", (640, 640))
        thumbnail = ImageOps.exif_transpose(image)
        thumbnail.thumbnail((96, 96), Image.Resampling.LANCZOS)
        rgba = thumbnail.convert("RGBA")
        if hasattr(rgba, "get_flattened_data"):
            pixels = rgba.get_flattened_data()
        else:
            pixels = rgba.getdata()
        counts = Counter(color_of(r, g, b) for r, g, b, alpha in pixels if alpha >= 128)
    if not counts:
        return []
    total = sum(counts.values())
    ranked = counts.most_common(4)
    return [name for name, count in ranked if count / total >= 0.12] or [ranked[0][0]]


def main():
    manifest = {}
    for wallpaper in sorted(WALLPAPERS.rglob("*")):
        if not wallpaper.is_file() or wallpaper.suffix.lower() not in EXTENSIONS:
            continue
        relative = wallpaper.relative_to(WALLPAPERS)
        try:
            colors = sample_colors(wallpaper)
        except (OSError, ValueError):
            preview = ROOT / "thumbnails" / relative.parent / (relative.name + ".webp")
            try:
                colors = sample_colors(preview)
            except (OSError, ValueError):
                print(f"Could not read colors from {relative.as_posix()}")
                continue
        manifest[wallpaper.relative_to(ROOT).as_posix()] = colors
    destination = ROOT / "colors.json"
    destination.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Tagged {len(manifest)} wallpapers")


if __name__ == "__main__":
    main()
