import os
import sys
import random

# ─── CONFIGURATION ────────────────────────────────────────────────────────────
ROOT_FOLDER  = r"E:\Apps Projects\2. Mehandi Magic\1 New Download Designs mix\new added"   # <-- change this path
PREFIX       = "learn_mehandi_127_n"                           # <-- change this prefix
START_NUMBER = 1                                       # starting counter
RANDOM_SEED  = None   # Set a number e.g. 42 to get the same shuffle every run
               #        # None = different random order each run
DRY_RUN      = False   # True  = only preview, no files are renamed
               #        # False = actually rename files
# ──────────────────────────────────────────────────────────────────────────────

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif", ".tiff", ".tif"}


def collect_images(root):
    """Walk all subdirectories and collect image file paths."""
    images = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for filename in sorted(filenames):
            ext = os.path.splitext(filename)[1].lower()
            if ext in SUPPORTED_EXTENSIONS:
                images.append(os.path.join(dirpath, filename))
    return images


def rename_images(root, prefix, start, seed, dry_run):
    images = collect_images(root)

    if not images:
        print("No images found. Check ROOT_FOLDER and SUPPORTED_EXTENSIONS.")
        return

    # Shuffle randomly
    if seed is not None:
        random.seed(seed)
    random.shuffle(images)

    total = len(images)
    print(f"Found {total} image(s) in '{root}'")
    print(f"{'DRY RUN — no files will be changed' if dry_run else 'RENAMING files...'}\n")

    # ── Phase 1: rename everything to a safe temp name to avoid collisions ──
    # e.g.  mehndi_1123_001.jpg  might already exist and clash mid-rename
    temp_map = {}   # old_path -> temp_path
    if not dry_run:
        for old_path in images:
            directory = os.path.dirname(old_path)
            ext       = os.path.splitext(old_path)[1].lower()
            temp_name = f"__tmp_{id(old_path)}{ext}"
            temp_path = os.path.join(directory, temp_name)
            os.rename(old_path, temp_path)
            temp_map[old_path] = temp_path

    # ── Phase 2: rename temp files to final sequential names ──
    counter = start
    renamed = 0
    skipped = 0

    for old_path in images:
        directory = os.path.dirname(old_path)
        ext       = os.path.splitext(old_path)[1].lower()
        new_name  = f"{prefix}_{counter:03d}{ext}"
        new_path  = os.path.join(directory, new_name)

        rel_old = os.path.relpath(old_path, root)
        print(f"  {'PREVIEW' if dry_run else 'RENAME'}  {rel_old!r:50s}  →  {new_name!r}")

        if not dry_run:
            src = temp_map[old_path]
            os.rename(src, new_path)
            renamed += 1
        else:
            renamed += 1

        counter += 1

    print(f"\n{'Preview' if dry_run else 'Done'}:  {renamed} file(s) {'would be' if dry_run else ''} renamed,  {skipped} skipped.")

    if dry_run and renamed > 0:
        print("\nSet DRY_RUN = False at the top of the script and run again to apply changes.")


if __name__ == "__main__":
    if not os.path.isdir(ROOT_FOLDER):
        print(f"ERROR: ROOT_FOLDER not found:\n  {ROOT_FOLDER}")
        sys.exit(1)

    rename_images(ROOT_FOLDER, PREFIX, START_NUMBER, RANDOM_SEED, DRY_RUN)
