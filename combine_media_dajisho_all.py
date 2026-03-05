#!/usr/bin/env python3
"""
Combine all media_Dajisho folders under a Roms root into a single media_Dajisho_All folder.

Finds every subfolder named "media_Dajisho" under the given root (e.g. under each
simulator), and merges their contents (boxart/, title/, snapshot/) into one folder:

  <roms_root>/media_Dajisho_All/
    boxart/
    title/
    snapshot/

When the same filename exists from different platforms, the file is copied with
a platform prefix to avoid overwriting (e.g. "FBNEO FTG_sf2.jpg").
"""

import argparse
import shutil
from pathlib import Path
from typing import List, Set, Tuple


# Subfolders we expect inside each media_Dajisho (same as converter output)
MEDIA_SUBFOLDERS = ('boxart', 'title', 'snapshot')


def find_media_dajisho_folders(roms_root: Path) -> List[Tuple[Path, str]]:
    """
    Find all media_Dajisho directories under roms_root (one per simulator).
    Returns list of (path, platform_name) where platform_name is the parent folder name.
    """
    roms_root = Path(roms_root).resolve()
    if not roms_root.is_dir():
        return []
    found = []
    for child in sorted(roms_root.iterdir()):
        if not child.is_dir() or child.name.startswith('.'):
            continue
        md = child / 'media_Dajisho'
        if md.is_dir():
            found.append((md, child.name))
    return found


def sanitize_platform_prefix(name: str) -> str:
    """Make a string safe for use in filenames (e.g. replace / and other chars)."""
    return name.replace('/', '_').replace('\\', '_')


def combine_media_dajisho(
    roms_root: Path,
    output_dir: Path,
    dry_run: bool = False,
) -> Tuple[int, int, List[str]]:
    """
    Copy all files from every media_Dajisho under roms_root into output_dir.
    Preserves boxart/title/snapshot structure. On filename collision, prefix with platform name.

    Returns:
        (files_copied, folders_processed, list of error messages)
    """
    folders = find_media_dajisho_folders(roms_root)
    if not folders:
        return 0, 0, [f"No media_Dajisho folders found under {roms_root}"]

    # Track which basenames we've already used per subfolder (so we can add platform prefix on collision)
    used: dict[str, Set[str]] = {sub: set() for sub in MEDIA_SUBFOLDERS}
    files_copied = 0
    errors = []

    if not dry_run:
        for sub in MEDIA_SUBFOLDERS:
            (output_dir / sub).mkdir(parents=True, exist_ok=True)

    for media_dajisho_path, platform_name in folders:
        platform_prefix = sanitize_platform_prefix(platform_name)
        for sub in MEDIA_SUBFOLDERS:
            src_sub = media_dajisho_path / sub
            if not src_sub.is_dir():
                continue
            dst_sub = output_dir / sub
            for src_file in src_sub.iterdir():
                if not src_file.is_file():
                    continue
                if src_file.name.startswith('._'):
                    continue  # skip macOS resource fork / AppleDouble
                name = src_file.name
                if name in used[sub]:
                    # Collision: use platform prefix
                    stem, suffix = src_file.stem, src_file.suffix
                    dest_name = f"{platform_prefix}_{name}"
                else:
                    used[sub].add(name)
                    dest_name = name
                dest_path = dst_sub / dest_name
                try:
                    if dry_run:
                        print(f"  [dry-run] {src_file} → {dest_path}")
                    else:
                        shutil.copy2(src_file, dest_path)
                    files_copied += 1
                except Exception as e:
                    errors.append(f"{src_file} → {dest_path}: {e}")

    return files_copied, len(folders), errors


def main():
    parser = argparse.ArgumentParser(
        description="Combine all media_Dajisho folders under a Roms root into media_Dajisho_All",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Example:
  python3 combine_media_dajisho_all.py /Volumes/SSD_Games/Retro/Roms
  python3 combine_media_dajisho_all.py /Volumes/SSD_Games/Retro/Roms --dry-run
        """,
    )
    parser.add_argument(
        'roms_root',
        nargs='?',
        default='/Volumes/SSD_Games/Retro/Roms',
        help='Path to Roms root (default: /Volumes/SSD_Games/Retro/Roms)',
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Print what would be copied without writing files',
    )
    parser.add_argument(
        '--output',
        metavar='DIR',
        help='Output directory (default: <roms_root>/media_Dajisho_All)',
    )
    args = parser.parse_args()

    roms_root = Path(args.roms_root).resolve()
    output_dir = Path(args.output).resolve() if args.output else roms_root / 'media_Dajisho_All'

    folders = find_media_dajisho_folders(roms_root)
    if not folders:
        print(f"\n✗ No media_Dajisho folders found under: {roms_root}")
        return 1

    print("\n" + "=" * 70)
    print("COMBINE MEDIA_DAJISHO → MEDIA_DAJISHO_ALL")
    print("=" * 70)
    print(f"\nRoms root:    {roms_root}")
    print(f"Output:       {output_dir}")
    print(f"Source count: {len(folders)} media_Dajisho folder(s)")
    if args.dry_run:
        print("\n[DRY RUN] No files will be written.")
    print("\nSources:")
    for path, name in folders:
        print(f"  • {name}: {path}")
    print()

    files_copied, folders_processed, errors = combine_media_dajisho(
        roms_root, output_dir, dry_run=args.dry_run
    )

    if errors:
        print(f"\n⚠ {len(errors)} error(s):")
        for e in errors[:20]:
            print(f"  - {e}")
        if len(errors) > 20:
            print(f"  ... and {len(errors) - 20} more")
        return 1

    print("\n" + "=" * 70)
    print("COMBINE COMPLETE")
    print("=" * 70)
    print(f"✓ Processed {folders_processed} media_Dajisho folder(s)")
    print(f"✓ Copied {files_copied} file(s) into {output_dir}")
    print("=" * 70 + "\n")
    return 0


if __name__ == '__main__':
    exit(main())
