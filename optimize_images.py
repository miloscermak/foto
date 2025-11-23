#!/usr/bin/env python3
"""
Simple Image Optimizer
Optimizes large JPG/PNG images to web-friendly size (~300 KB)
"""

import os
import sys
from pathlib import Path
from PIL import Image
import argparse


TARGET_SIZE_KB = 300
TARGET_SIZE_BYTES = TARGET_SIZE_KB * 1024
MAX_DIMENSION = 2048


def get_file_size_kb(filepath):
    """Get file size in KB"""
    return os.path.getsize(filepath) / 1024


def optimize_image(input_path, output_path=None, target_size_kb=TARGET_SIZE_KB, max_quality=95):
    """
    Optimize image to target size

    Args:
        input_path: Path to input image
        output_path: Path to output image (if None, overwrites input)
        target_size_kb: Target file size in KB
        max_quality: Maximum quality to start with
    """
    input_path = Path(input_path)

    if not input_path.exists():
        raise FileNotFoundError(f"File not found: {input_path}")

    if output_path is None:
        output_path = input_path.parent / f"{input_path.stem}_optimized{input_path.suffix}"
    else:
        output_path = Path(output_path)

    print(f"Optimizing: {input_path.name}")
    original_size = get_file_size_kb(input_path)
    print(f"  Original size: {original_size:.1f} KB")

    # Open image
    img = Image.open(input_path)

    # Convert RGBA to RGB if saving as JPEG
    if img.mode == 'RGBA' and output_path.suffix.lower() in ['.jpg', '.jpeg']:
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])
        img = background

    # Resize if image is too large
    if max(img.size) > MAX_DIMENSION:
        ratio = MAX_DIMENSION / max(img.size)
        new_size = tuple(int(dim * ratio) for dim in img.size)
        img = img.resize(new_size, Image.Resampling.LANCZOS)
        print(f"  Resized to: {img.size[0]}x{img.size[1]}")

    # Determine format
    save_format = 'JPEG' if output_path.suffix.lower() in ['.jpg', '.jpeg'] else 'PNG'

    # Try different quality levels to reach target size
    quality = max_quality
    min_quality = 20

    target_bytes = target_size_kb * 1024

    while quality >= min_quality:
        # Save with current quality
        if save_format == 'JPEG':
            img.save(output_path, format=save_format, quality=quality, optimize=True)
        else:
            img.save(output_path, format=save_format, optimize=True)

        current_size = os.path.getsize(output_path)

        # Check if we're within acceptable range (target ± 10%)
        if current_size <= target_bytes * 1.1:
            break

        # If still too large, reduce quality
        if save_format == 'JPEG':
            quality -= 5
        else:
            # For PNG, try converting to JPEG
            if quality == max_quality:
                output_path = output_path.with_suffix('.jpg')
                save_format = 'JPEG'
                if img.mode == 'RGBA':
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[3])
                    img = background
            else:
                quality -= 5

    final_size = get_file_size_kb(output_path)
    print(f"  Optimized size: {final_size:.1f} KB")
    print(f"  Reduction: {((original_size - final_size) / original_size * 100):.1f}%")
    print(f"  Saved to: {output_path.name}")

    return output_path


def optimize_directory(input_dir, output_dir=None, target_size_kb=TARGET_SIZE_KB):
    """
    Optimize all images in a directory

    Args:
        input_dir: Directory containing images
        output_dir: Output directory (if None, creates 'optimized' subfolder)
        target_size_kb: Target file size in KB
    """
    input_dir = Path(input_dir)

    if not input_dir.exists():
        raise FileNotFoundError(f"Directory not found: {input_dir}")

    if output_dir is None:
        output_dir = input_dir / "optimized"
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Supported formats
    image_extensions = {'.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'}

    # Find all images
    images = [f for f in input_dir.iterdir()
              if f.is_file() and f.suffix in image_extensions]

    if not images:
        print(f"No images found in {input_dir}")
        return

    print(f"\nFound {len(images)} images to optimize\n")

    for i, img_path in enumerate(images, 1):
        print(f"[{i}/{len(images)}]")
        output_path = output_dir / img_path.name
        try:
            optimize_image(img_path, output_path, target_size_kb)
        except Exception as e:
            print(f"  Error: {e}")
        print()


def main():
    parser = argparse.ArgumentParser(
        description='Optimize images to web-friendly size (~300 KB)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Optimize single image
  python optimize_images.py image.jpg

  # Optimize with custom target size
  python optimize_images.py image.jpg -s 500

  # Optimize with custom output path
  python optimize_images.py image.jpg -o output.jpg

  # Optimize all images in a directory
  python optimize_images.py -d /path/to/images

  # Optimize directory with custom output location
  python optimize_images.py -d /path/to/images -o /path/to/output
        """
    )

    parser.add_argument('input', nargs='?', help='Input image file')
    parser.add_argument('-o', '--output', help='Output file or directory')
    parser.add_argument('-d', '--directory', help='Process all images in directory')
    parser.add_argument('-s', '--size', type=int, default=TARGET_SIZE_KB,
                        help=f'Target size in KB (default: {TARGET_SIZE_KB})')

    args = parser.parse_args()

    if args.directory:
        optimize_directory(args.directory, args.output, args.size)
    elif args.input:
        optimize_image(args.input, args.output, args.size)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
