"""Combine images into an animated GIF.

Example: python gif_creator.py image1.png image2.png image3.png -o output.gif
"""
import argparse

from PIL import Image, ImageOps


def create_gif(image_paths, output_path, duration=500):
    frames = []
    for path in image_paths:
        with Image.open(path) as image:
            frame = image.convert("RGB")
        if frames:
            frame = ImageOps.pad(frame, frames[0].size)
        frames.append(frame)
    frames[0].save(output_path, save_all=True, append_images=frames[1:], duration=duration, loop=0)


def main():
    parser = argparse.ArgumentParser(description="Combine images into an animated GIF.")
    parser.add_argument("images", nargs="+")
    parser.add_argument("-o", "--output", default="output.gif")
    parser.add_argument("-d", "--duration", type=int, default=500, help="milliseconds per frame")
    args = parser.parse_args()

    create_gif(args.images, args.output, args.duration)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
