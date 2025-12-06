from PIL import Image, ImageDraw, ImageFont, ImageColor
import os
import sys


def create_gradient_circle(diameter, color_top_hex, color_bottom_hex):
    """
    Creates a vertical gradient circle image with the given diameter and colors.
    Returns an RGBA image.
    """
    size = (diameter, diameter)
    # Create canvas for drawing the gradient (RGBA mode)
    gradient_img = Image.new('RGBA', size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(gradient_img)

    c1 = ImageColor.getrgb(color_top_hex)
    c2 = ImageColor.getrgb(color_bottom_hex)

    # Draw vertical linear gradient (top to bottom)
    for y in range(diameter):
        r = int(c1[0] + (c2[0] - c1[0]) * y / diameter)
        g = int(c1[1] + (c2[1] - c1[1]) * y / diameter)
        b = int(c1[2] + (c2[2] - c1[2]) * y / diameter)
        draw.line([(0, y), (diameter, y)], fill=(r, g, b, 255))

    # Create circular mask
    mask = Image.new('L', size, 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.ellipse((0, 0, diameter, diameter), fill=255)

    # Apply mask to the gradient image
    circular_gradient = Image.new('RGBA', size, (0, 0, 0, 0))
    circular_gradient.paste(gradient_img, (0, 0), mask=mask)

    return circular_gradient


def get_best_font_path():
    """
    1. Scans the 'fonts/' directory and returns the first valid font file found (alphabetical order).
    2. If no custom fonts are found, falls back to system bold fonts (Impact, Arial Black).
    """
    font_dir = "fonts"

    # --- Priority 1: Check 'fonts/' directory ---
    if os.path.exists(font_dir):
        # List all files in the directory
        files = os.listdir(font_dir)
        # Filter for font files and sort them alphabetically
        font_files = sorted([f for f in files if f.lower().endswith(('.ttf', '.otf'))])

        if font_files:
            # Pick the first one based on alphabetical order
            selected_font = os.path.join(font_dir, font_files[0])
            print(f"Custom font selected from directory: {selected_font}")
            return selected_font
        else:
            print(f"'{font_dir}' directory exists but contains no .ttf or .otf files.")
    else:
        print(f"'{font_dir}' directory not found.")

    # --- Priority 2: Fallback to System Fonts ---
    print("Searching for system fonts...")

    font_paths = []
    if sys.platform == 'darwin':  # macOS
        font_paths = [
            "/Library/Fonts/Impact.ttf",
            "/System/Library/Fonts/Supplemental/Arial Black.ttf",
            "/Library/Fonts/Arial Black.ttf",
            "/System/Library/Fonts/HelveticaNeue.ttc"
        ]
    elif sys.platform == 'win32':  # Windows
        font_paths = [
            "C:\\Windows\\Fonts\\Impact.ttf",
            "C:\\Windows\\Fonts\\ariblk.ttf"
        ]
    else:  # Linux etc.
        font_paths = [
            "/usr/share/fonts/truetype/msttcorefonts/Impact.ttf",
            "/usr/share/fonts/truetype/msttcorefonts/Arial_Black.ttf"
        ]

    # Check current directory for fallback
    font_paths.append("Impact.ttf")
    font_paths.append("Arial Black.ttf")

    for path in font_paths:
        if os.path.exists(path):
            print(f"System font selected: {path}")
            return path

    print("Warning: No suitable font found. Default PIL font will be used.")
    return None


def fit_text_to_box(text, font_path, target_width, target_height):
    """
    Returns a font object and size that fits the given text as tightly as possible within the target area.
    """
    font_size = 10  # Starting font size
    step = 2  # Size increment step

    while True:
        try:
            if font_path:
                font = ImageFont.truetype(font_path, font_size)
            else:
                return ImageFont.load_default(), 10

            # Calculate bounding box of text
            bbox = font.getbbox(text)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]

            # If text exceeds target area, revert to previous size
            if text_width > target_width or text_height > target_height:
                final_size = max(10, font_size - step)
                return ImageFont.truetype(font_path, final_size), final_size

            font_size += step

        except OSError:
            print("Error occurred while loading font file.")
            return ImageFont.load_default(), 10


def create_styled_image(letter):
    # --- Configuration ---
    # 1080x1080 is optimal for Instagram, Facebook, and Twitter profiles
    img_size = (1080, 1080)

    bg_color = "#333F48"  # Background color (Dark Grey)
    grad_top = "#D7F71E"  # Gradient top (Neon Lime/Yellow)
    grad_bottom = "#FFFFFF"  # Gradient bottom (White)
    text_color = "#000000"  # Text color (Black)

    # 1. Create background (RGBA initially for compositing)
    img = Image.new('RGBA', img_size, color=bg_color)

    # 2. Create and place gradient circle
    circle_diameter = int(img_size[0] * 0.85)  # 85% of image size
    circle_img = create_gradient_circle(circle_diameter, grad_top, grad_bottom)

    circle_x = (img_size[0] - circle_diameter) // 2
    circle_y = (img_size[1] - circle_diameter) // 2
    img.paste(circle_img, (circle_x, circle_y), mask=circle_img)

    # 3. Draw text
    draw = ImageDraw.Draw(img)
    font_path = get_best_font_path()

    # Target area for text (approx. 65% of circle diameter)
    target_text_size = int(circle_diameter * 0.65)

    font, final_font_size = fit_text_to_box(letter, font_path, target_text_size, target_text_size)
    print(f"Determined font size: {final_font_size}")

    # Center text
    bbox = font.getbbox(letter)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    text_x = (img_size[0] - text_width) / 2 - bbox[0]
    text_y = (img_size[1] - text_height) / 2 - bbox[1] - (text_height * 0.02)

    draw.text((text_x, text_y), letter, font=font, fill=text_color)

    # 4. Convert to RGB and Save as JPEG
    # JPEG does not support transparency (RGBA), so we convert to RGB.
    # The background color defined above will serve as the matte.
    rgb_img = img.convert('RGB')

    output_filename = f"styled_{letter}.jpg"

    # Save with high quality (95 is standard for high-quality JPEGs)
    rgb_img.save(output_filename, "JPEG", quality=95)
    print(f"Image successfully generated: {output_filename}")


if __name__ == "__main__":
    while True:
        user_input = input("Enter a single uppercase letter (type 'exit' to quit): ").strip()

        if user_input.lower() == 'exit':
            print("Exiting program.")
            break

        if len(user_input) == 1 and user_input.isalpha():
            create_styled_image(user_input.upper())
        else:
            print("Error: Please enter only one English letter.")