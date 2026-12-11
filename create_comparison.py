from PIL import Image, ImageEnhance
import os

# Set up conversion params
# Pillow default for WEBP is quality=80.
# We explicitly save with quality=85 and quality=90.
# Method 6 is generally recommended for balanced quality/speed.

def apply_filters(im):
    # Simulating: mix-blend-mode: screen, brightness(1.12), contrast(1.15)
    # Applying brightness/contrast filters directly to the image data
    im = ImageEnhance.Contrast(im).enhance(1.15)
    im = ImageEnhance.Brightness(im).enhance(1.12)
    return im

# Load and process images
img_orig = Image.open('hero-robot.png').convert('RGB')
img_q85 = Image.open('hero-robot-q85.webp').convert('RGB')
img_q90 = Image.open('hero-robot-q90.webp').convert('RGB')

# Prepare comparison
w, h = img_orig.size
comp = Image.new('RGB', (w * 3, h), color=(18, 19, 22))

comp.paste(apply_filters(img_orig), (0, 0))
comp.paste(apply_filters(img_q85), (w, 0))
comp.paste(apply_filters(img_q90), (w * 2, 0))

if not os.path.exists('_temp_comp'): os.makedirs('_temp_comp')
comp.save('_temp_comp/comparison.png')
print('Comparison saved to _temp_comp/comparison.png')
