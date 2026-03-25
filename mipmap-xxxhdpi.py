import os
from PIL import Image

# Input logo file
INPUT_FILE = "logo.png"

# Target sizes (width x height in pixels)
TARGET_SIZES = {
    "ic_launcher.png": (192, 192),
    "ic_launcher_round.png": (192, 192),
    "ic_launcher_adaptive_back.png": (432, 432),
    "ic_launcher_adaptive_fore.png": (432, 432),
    "ic_launcher_background.png": (432, 432),
    "ic_launcher_foreground.png": (432, 432),
    "ic_launcher_monochrome.png": (432, 432),
}

# Output directory
OUTPUT_DIR = "./mipmap-xxxhdpi"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def resize_and_save(input_file, output_file, size):
    with Image.open(input_file) as img:
        resized = img.resize(size, Image.LANCZOS)
        output_path = os.path.join(OUTPUT_DIR, output_file)
        resized.save(output_path, "PNG")
        return output_file, size, os.path.getsize(output_path)

def main():
    results = []
    for filename, size in TARGET_SIZES.items():
        results.append(resize_and_save(INPUT_FILE, filename, size))

    # Print results in list format
    print("Resized image outputs:")
    for name, (w, h), file_size in results:
        print(f"{name} — {w}x{h} pixels, {file_size} bytes")

if __name__ == "__main__":
    main()