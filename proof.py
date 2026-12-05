"""Compare two photo-print layouts on the same sheet of paper."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

FORMATS = {"15x10": (600, 400), "10x15": (400, 600), "10x10": (400, 400)}


def sample():
    image = Image.new("RGB", (900, 900), "#23465a")
    draw = ImageDraw.Draw(image)
    draw.ellipse((385, 25, 515, 125), fill="gold")
    draw.polygon([(0, 700), (405, 300), (900, 700)], fill="#71af91")
    draw.rectangle((0, 790, 899, 899), fill="#409ac0")
    return image


def layouts(image, size):
    source_ratio = image.width / image.height
    paper_ratio = size[0] / size[1]
    retained = min(source_ratio / paper_ratio, paper_ratio / source_ratio)
    return (ImageOps.fit(image, size), ImageOps.pad(image, size, color="white"),
            100 * (1 - retained))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo", nargs="?", type=Path, help="JPEG or PNG (default: fictional landscape)")
    parser.add_argument("--format", choices=FORMATS, default="15x10", help="paper width x height, cm")
    parser.add_argument("--out", type=Path, default=Path("preview"), help="new output directory")
    args = parser.parse_args()
    try:
        if args.photo:
            with Image.open(args.photo) as original:
                rgba = ImageOps.exif_transpose(original).convert("RGBA")
                image = Image.new("RGB", rgba.size, "white")
                image.paste(rgba, mask=rgba.getchannel("A"))
        else:
            image = sample()
        crop, margins, loss = layouts(image, FORMATS[args.format])
        args.out.mkdir(parents=True, exist_ok=False)
        crop.save(args.out / "crop.png")
        margins.save(args.out / "margins.png")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Preview failed: {error}\n")
    print(f"Crop removes {loss:.1f}% of the original area. Open {args.out / 'crop.png'} and {args.out / 'margins.png'}.")


if __name__ == "__main__":
    main()
