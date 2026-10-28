# -*- coding: utf-8 -*-
"""
High-Fidelity WebP Converter for THEY MAKES Design Picker.
Converts all PNG images in 'design styles/' and 'thumbnails/' to WebP
with quality=95 and method=6 (maximum quality & compression efficiency).
"""
import os
import sys
from PIL import Image

def convert_to_webp(src_dir, dest_dir=None, max_height=None, quality=95):
    if dest_dir is None:
        dest_dir = src_dir
    os.makedirs(dest_dir, exist_ok=True)

    files = [f for f in os.listdir(src_dir) if f.lower().endswith('.png')]
    print(f"Converting {len(files)} PNGs in '{src_dir}' to WebP (quality={quality})...")

    converted = 0
    total_orig_bytes = 0
    total_webp_bytes = 0

    for i, f in enumerate(files):
        src_path = os.path.join(src_dir, f)
        base_name = os.path.splitext(f)[0]
        webp_name = base_name + '.webp'
        dest_path = os.path.join(dest_dir, webp_name)

        orig_size = os.path.getsize(src_path)
        total_orig_bytes += orig_size

        try:
            with Image.open(src_path) as img:
                # Convert palette mode or CMYK cleanly to RGBA / RGB
                if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                    img = img.convert('RGBA')
                else:
                    img = img.convert('RGB')

                if max_height and img.height > max_height:
                    new_width = int(img.width * (max_height / img.height))
                    img = img.resize((new_width, max_height), Image.Resampling.LANCZOS)

                # Save as WebP with high quality
                img.save(dest_path, 'WEBP', quality=quality, method=6)

            webp_size = os.path.getsize(dest_path)
            total_webp_bytes += webp_size
            converted += 1

            if (i + 1) % 40 == 0 or (i + 1) == len(files):
                print(f"  Processed {i+1}/{len(files)}...")
        except Exception as e:
            print(f"  ERROR on {f}: {e}")

    orig_mb = total_orig_bytes / (1024 * 1024)
    webp_mb = total_webp_bytes / (1024 * 1024)
    saved_pct = (1.0 - (total_webp_bytes / total_orig_bytes)) * 100 if total_orig_bytes > 0 else 0
    print(f"Finished {src_dir}: {converted}/{len(files)} converted.")
    print(f"Original size: {orig_mb:.2f} MB -> WebP size: {webp_mb:.2f} MB (Saved {saved_pct:.1f}%)")
    return converted

if __name__ == '__main__':
    # 1. Convert all full-size design styles images to WebP (quality=95)
    convert_to_webp('design styles', 'design styles', quality=95)

    # 2. Convert / generate all thumbnails to WebP (max_height=360, quality=92)
    # We generate thumbnails directly from 'design styles' to ensure all 244 styles have high-res thumbnails!
    convert_to_webp('design styles', 'thumbnails', max_height=360, quality=92)
