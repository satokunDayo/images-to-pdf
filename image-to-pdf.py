import os
from PIL import Image 
from pathlib import Path

def create_pdf():
    # 1. request folder path
    folder_path = input("Please enter the path of the folder containing images: ").strip().strip('"')
    folder = Path(folder_path)

    # 2. check if folder exists
    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{folder}' is not a valid folder.")
        return

    # 3. choose sort order
    print("Sort images by:")
    print("1: File name (alphabet/number order)")
    print("2: Last modified time (oldest first)")
    sort_choice = input("Enter 1 or 2: ").strip()
    if sort_choice not in {"1", "2"}:
        print("Invalid choice.")
        return

    # 4. get image files
    extensions = {".jpg", ".jpeg", ".png", ".gif", ".JPG", ".JPEG", ".PNG", ".GIF"}
    image_files = [
        f for f in folder.iterdir()
        if f.is_file() and f.suffix in extensions
    ]
    if not image_files:
        print("Error: No images found in the folder.")
        return

    # 5. sort images
    if sort_choice == "1":
        image_files.sort()
    else:
        image_files.sort(key=lambda f: f.stat().st_mtime)

    print(f"Processing {len(image_files)} images...")

    # 6. open images and convert to PDF
    images = []
    for img_path in image_files:
        img = Image.open(img_path)
        if img.mode != "RGB":
            img = img.convert("RGB")
        images.append(img)

    output_path = folder / "output.pdf"
    images[0].save(
        output_path,
        save_all=True,
        append_images=images[1:]
    )

    print(f"\nDone!\nSaved to: {output_path}")

if __name__ == "__main__":
    create_pdf()