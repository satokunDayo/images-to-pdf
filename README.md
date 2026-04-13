# images-to-pdf

images-to-pdf is a Python script that converts multiple image files in a folder into a single PDF file. It supports JPG, PNG, and GIF formats (including animated GIFs, which will be converted as a single page with the first frame).

## Features
- Combine multiple images into one PDF
- Supports JPG, PNG, and GIF files
- Sort images by filename or last modified time

## Requirements
- Python 3.x
- Pillow library

## Installation
Install the required library with pip:

```bash
pip install Pillow
```

## Usage
Run the script from the command line:

```bash
python image-to-pdf.py
```

1. Enter the path to the folder containing your images when prompted.
2. Choose the sort order: by filename or by last modified time.
3. The script will process all supported images in the folder and create `output.pdf` in the same folder.

## Notes
- Only the first frame of GIF images will be included in the PDF.
- The output file will be named `output.pdf` and saved in the input folder.

## License
MIT

