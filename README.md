# Custom Profile Image Generator

This Python script generates stylish, high-resolution profile pictures suitable for social media platforms like Instagram, Facebook, and X (Twitter). It creates a vibrant gradient circle background with a centered, bold letter.

## Example Result

Here is an example of what the generated image looks like:

<img src="./example.jpg" alt="Example Result" width="400">

*(The actual output is a high-quality 1080x1080 px JPEG image)*

## Installation

1. Ensure you have Python installed on your system.
2. Install the required **Pillow** library using pip:

```bash
pip install Pillow
```

## Font Setup (Recommended)

To achieve the best visual result, we highly recommend using a custom bold font.

1. Create a folder named `fonts` in the same directory as this script.
2. Find and download a free font (TTF or OTF format).
   * **Where to find fonts:** We recommend visiting **[1001 Free Fonts](https://www.1001freefonts.com/)**.
3. Place your downloaded font file inside the `fonts/` folder.
4. The script will automatically detect and use the first font file (alphabetically) found in that directory.

> **Note:** If the `fonts` directory is empty or missing, the script will attempt to use your system's default bold fonts (e.g., Impact, Arial Black).

## Usage

1. Run the script in your terminal:

```bash
python create_profile.py
```
*(Replace `create_profile.py` with your actual python filename)*

2. When prompted, enter a single English letter (e.g., `A`, `B`, `Z`).
3. The script will generate a file named `styled_[Letter].jpg` in the current directory.