# Image Renamer Python Script

A powerful Python script to automatically rename large collections of image files in random order with clean sequential naming.

This tool is especially useful for managing image datasets, app assets, gallery collections, wallpaper folders, mehndi design images, and bulk media organization.

---

## Features

* Scans all subfolders recursively
* Detects multiple image formats automatically
* Supports:

  * JPG / JPEG
  * PNG
  * WEBP
  * BMP
  * GIF
  * TIFF / TIF
* Randomly shuffles all images before renaming
* Sequential numbering system
* Custom filename prefix support
* Safe 2-step renaming process to avoid filename conflicts
* Dry Run mode for preview before actual renaming
* Optional random seed for repeatable shuffle order

---

## Example

### Before

```text
design1.jpg
flower_image.png
img_1023.webp
bridal_image.jpeg
hello_world.jpg
```

### After

```text
your_prefix_001.jpg
your_prefix_002.png
your_prefix_003.webp
your_prefix_004.jpeg
your_prefix_005.jpg

```

---

## Configuration

Edit these values at the top of the script:

```python
ROOT_FOLDER  = "Your Folder Path"
PREFIX       = "your_custom_prefix"
START_NUMBER = 1
RANDOM_SEED  = None
DRY_RUN      = False
```

### Description

| Variable     | Purpose                       |
| ------------ | ----------------------------- |
| ROOT_FOLDER  | Main folder containing images |
| PREFIX       | New filename prefix           |
| START_NUMBER | Starting number for renaming  |
| RANDOM_SEED  | Set fixed shuffle order       |
| DRY_RUN      | Preview mode without renaming |

---

## Safe Rename System

The script uses a 2-phase rename process:

### Phase 1

All files are first renamed to temporary safe names like:

```text
__tmp_123456.jpg
```

### Phase 2

They are renamed to final sequential names:

```text
your_prefix_001.jpg
```

This prevents overwrite issues and filename conflicts.

---

## Dry Run Mode

Set:

```python
DRY_RUN = True
```

This will only preview the rename process without changing actual files.

Highly recommended before final execution.

---

## Best Use Cases

Perfect for:

* Mehndi design collections
* Wallpaper apps
* Gallery apps
* Dataset preparation
* Android app assets
* Machine learning datasets
* Bulk photo organization
* Design libraries

---

## How to Run

```bash
python rename_images.py
```

---

## Requirements

* Python 3.x

No external libraries required.

Uses only:

* os
* sys
* random

---

## Author

Built for fast, safe, and professional bulk image management.
