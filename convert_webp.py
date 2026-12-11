#!/usr/bin/env python3
from PIL import Image
import os

# Open the original PNG
img = Image.open('hero-robot.png')
print(f'Original: {img.size}, mode={img.mode}, format={img.format}')

# Check if it has transparency
has_alpha = img.mode in ('RGBA', 'LA', 'P') or 'transparency' in img.info
print(f'Has alpha/transparency: {has_alpha}')

# Save as WebP (default quality 75-80 for PIL)
webp_path = 'hero-robot-exp.webp'
img.save(webp_path, 'WEBP')
webp_img = Image.open(webp_path)
print(f'WebP: {webp_img.size}, mode={webp_img.mode}, format={webp_img.format}')

# Get file sizes
orig_size = os.path.getsize('hero-robot.png')
webp_size = os.path.getsize(webp_path)
reduction = ((orig_size - webp_size) / orig_size) * 100

print(f'\nOriginal PNG size: {orig_size} bytes ({orig_size/1024:.1f} KB)')
print(f'WebP size: {webp_size} bytes ({webp_size/1024:.1f} KB)')
print(f'Reduction: {reduction:.1f}%')

# Check WebP properties
print(f'\nWebP mode: {webp_img.mode}')
print(f'WebP size: {webp_img.size}')

# Verify dimensions preserved
assert webp_img.size == img.size, f'Dimension mismatch: {webp_img.size} vs {img.size}'
print('\nDimensions preserved: YES')

# Check if transparency was preserved
if has_alpha:
    if webp_img.mode == 'RGBA':
        print('WebP preserves alpha: YES')
    else:
        print('WebP mode (no alpha):', webp_img.mode)
else:
    print('Original does NOT have alpha channel')

# Also try with explicit quality settings
for quality in [50, 75, 85, 90, 95]:
    webp_path2 = f'hero-robot-q{quality}.webp'
    img.save(webp_path2, 'WEBP', quality=quality)
    webp_img2 = Image.open(webp_path2)
    webp_size2 = os.path.getsize(webp_path2)
    reduction2 = ((orig_size - webp_size2) / orig_size) * 100
    print(f'Quality {quality}: {webp_size2} bytes, reduction {reduction2:.1f}%, mode={webp_img2.mode}')
    os.remove(webp_path2)

# Clean up experimental files
os.remove(webp_path)
for q in ['50', '75', '85', '90', '95']:
    try:
        os.remove(f'hero-robot-q{q}.webp')
    except:
        pass

print('\nDone with analysis')