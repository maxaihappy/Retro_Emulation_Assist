#!/usr/bin/env python3
"""
Pegasus to Daijisho Media Converter

This script converts Pegasus media folder structure to Daijisho-compatible format.

Pegasus Structure:
  platform_folder/
    game1/
      boxFront.jpg
      logo.png
      video.mp4
    game2/
      boxFront.jpg
      logo.png
      video.mp4

Daijisho Structure:
  daijisho_media/
    boxart/
      game1.jpg
      game2.jpg
    title/
      game1.png
      game2.png
    snapshot/
      game1.jpg
      game2.jpg
  (Snapshot = one frame extracted from each video file.)
"""

import os
import sys
import shutil
import subprocess
import argparse
from pathlib import Path
from typing import Dict, List, Tuple, Optional


class PegasusToDaijishoConverter:
    """Converts Pegasus media structure to Daijisho format."""
    
    # Mapping of Pegasus filenames to Daijisho media types
    # Logo -> title folder; video -> extract one frame to snapshot folder
    MEDIA_MAPPING = {
        'boxFront.jpg': ('boxart', '.jpg'),
        'boxFront.png': ('boxart', '.png'),
        'logo.png': ('title', '.png'),
        'logo.jpg': ('title', '.jpg'),
        'video.mp4': ('snapshot', '.jpg'),   # frame extracted, not copied
        'video.avi': ('snapshot', '.jpg'),
        'video.webm': ('snapshot', '.jpg'),
    }
    
    def __init__(self, source_dir: str, output_dir: str, use_symlinks: bool = False):
        """
        Initialize converter.
        
        Args:
            source_dir: Path to Pegasus media folder (contains game subfolders)
            output_dir: Path to output Daijisho media folder
            use_symlinks: If True, create symlinks instead of copying files
        """
        self.source_dir = Path(source_dir).resolve()
        self.output_dir = Path(output_dir).resolve()
        self.use_symlinks = use_symlinks
        
        if not self.source_dir.exists():
            raise ValueError(f"Source directory does not exist: {self.source_dir}")
    
    def scan_pegasus_folder(self) -> Dict[str, Dict[str, Path]]:
        """
        Scan Pegasus folder structure and identify media files.
        
        Returns:
            Dictionary mapping game names to their media files
            Example: {'game1': {'boxFront.jpg': Path(...), 'logo.png': Path(...)}}
        """
        games_media = {}
        
        # Iterate through subdirectories (each represents a game)
        for game_dir in self.source_dir.iterdir():
            if not game_dir.is_dir():
                continue
            
            game_name = game_dir.name
            media_files = {}
            
            # Look for known media files in the game directory
            for media_file in game_dir.iterdir():
                if media_file.is_file() and media_file.name in self.MEDIA_MAPPING:
                    media_files[media_file.name] = media_file
            
            if media_files:
                games_media[game_name] = media_files
        
        return games_media
    
    def create_output_structure(self):
        """Create Daijisho output folder structure."""
        folders = ['boxart', 'title', 'snapshot']
        for folder in folders:
            (self.output_dir / folder).mkdir(parents=True, exist_ok=True)

    def _extract_video_snapshot(self, video_path: Path, output_path: Path) -> Optional[str]:
        """
        Extract one frame from a video file and save as JPEG.
        Uses ffmpeg if available; otherwise returns an error message.

        Returns:
            None on success, or an error message string on failure.
        """
        try:
            # Extract frame at 1 second to avoid black intro; fallback to first frame
            result = subprocess.run(
                [
                    'ffmpeg', '-y',
                    '-i', str(video_path),
                    '-ss', '00:00:01',
                    '-vframes', '1',
                    '-q:v', '2',
                    str(output_path),
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )
            if result.returncode != 0:
                # Try first frame if seek failed (very short video)
                result = subprocess.run(
                    [
                        'ffmpeg', '-y',
                        '-i', str(video_path),
                        '-vframes', '1',
                        '-q:v', '2',
                        str(output_path),
                    ],
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
            if result.returncode != 0:
                return result.stderr or result.stdout or f"ffmpeg exited with code {result.returncode}"
            return None
        except FileNotFoundError:
            return "ffmpeg not found. Install ffmpeg to generate snapshots from videos."
        except subprocess.TimeoutExpired:
            return "ffmpeg timed out"
        except Exception as e:
            return str(e)
    
    def convert_media(self, games_media: Dict[str, Dict[str, Path]]) -> Tuple[int, int, List[str]]:
        """
        Convert media files from Pegasus to Daijisho format.
        
        Args:
            games_media: Dictionary of games and their media files
        
        Returns:
            Tuple of (total_files_processed, total_games_processed, errors)
        """
        total_files = 0
        total_games = len(games_media)
        errors = []
        
        for game_name, media_files in games_media.items():
            for pegasus_filename, source_path in media_files.items():
                if pegasus_filename not in self.MEDIA_MAPPING:
                    continue
                
                media_type, extension = self.MEDIA_MAPPING[pegasus_filename]
                dest_filename = f"{game_name}{extension}"
                dest_path = self.output_dir / media_type / dest_filename
                
                try:
                    if media_type == 'snapshot':
                        # Extract one frame from video instead of copying
                        err = self._extract_video_snapshot(source_path, dest_path)
                        if err:
                            errors.append(f"{game_name}/{pegasus_filename}: {err}")
                            print(f"  ✗ {game_name}/{pegasus_filename} → snapshot: {err}")
                        else:
                            total_files += 1
                            print(f"  ✓ {game_name}/{pegasus_filename} → snapshot/{dest_filename}")
                    elif self.use_symlinks:
                        # Create symlink
                        if dest_path.exists() or dest_path.is_symlink():
                            dest_path.unlink()
                        dest_path.symlink_to(source_path)
                        total_files += 1
                        print(f"  ✓ {game_name}/{pegasus_filename} → {media_type}/{dest_filename}")
                    else:
                        # Copy file
                        shutil.copy2(source_path, dest_path)
                        total_files += 1
                        print(f"  ✓ {game_name}/{pegasus_filename} → {media_type}/{dest_filename}")
                
                except Exception as e:
                    error_msg = f"Error processing {game_name}/{pegasus_filename}: {str(e)}"
                    errors.append(error_msg)
                    print(f"  ✗ {error_msg}")
        
        return total_files, total_games, errors
    
    def generate_report(self, games_media: Dict[str, Dict[str, Path]]) -> str:
        """
        Generate a summary report of the conversion.
        
        Args:
            games_media: Dictionary of games and their media files
        
        Returns:
            Report text
        """
        report_lines = [
            "=" * 70,
            "CONVERSION SUMMARY REPORT",
            "=" * 70,
            "",
            f"Source Directory: {self.source_dir}",
            f"Output Directory: {self.output_dir}",
            f"Mode: {'Symlinks' if self.use_symlinks else 'Copy'}",
            "",
            f"Total Games Found: {len(games_media)}",
            "",
            "Media Type Distribution:",
        ]
        
        # Count media types (title = logo source; snapshot = extracted from video)
        media_counts = {'boxart': 0, 'title': 0, 'snapshot': 0}
        for game_media in games_media.values():
            for pegasus_filename in game_media.keys():
                if pegasus_filename in self.MEDIA_MAPPING:
                    media_type, _ = self.MEDIA_MAPPING[pegasus_filename]
                    media_counts[media_type] += 1
        
        for media_type, count in media_counts.items():
            report_lines.append(f"  - {media_type.capitalize()}: {count} files")
        
        report_lines.extend([
            "",
            "=" * 70,
            "",
            "Games Processed:",
        ])
        
        for game_name, media_files in sorted(games_media.items()):
            media_list = ", ".join(media_files.keys())
            report_lines.append(f"  • {game_name}: {media_list}")
        
        report_lines.append("")
        
        return "\n".join(report_lines)
    
    def run(self) -> bool:
        """
        Execute the conversion process.
        
        Returns:
            True if successful, False otherwise
        """
        print("\n" + "=" * 70)
        print("PEGASUS TO DAIJISHO MEDIA CONVERTER")
        print("=" * 70)
        print(f"\nSource: {self.source_dir}")
        print(f"Output: {self.output_dir}")
        print(f"Mode: {'Symlinks' if self.use_symlinks else 'Copy files'}")
        print("\nScanning Pegasus folder structure...")
        
        # Scan source folder
        games_media = self.scan_pegasus_folder()
        
        if not games_media:
            print("\n✗ No games with media files found in source directory!")
            return False
        
        print(f"\n✓ Found {len(games_media)} games with media files")
        
        # Generate and display report
        report = self.generate_report(games_media)
        print("\n" + report)
        
        # Create output structure
        print("Creating output folder structure...")
        self.create_output_structure()
        print("✓ Output folders created")
        
        # Convert media files
        print("\nConverting media files...")
        total_files, total_games, errors = self.convert_media(games_media)
        
        # Final summary
        print("\n" + "=" * 70)
        print("CONVERSION COMPLETE")
        print("=" * 70)
        print(f"✓ Processed {total_games} games")
        print(f"✓ Converted {total_files} media files")
        
        if errors:
            print(f"\n⚠ {len(errors)} errors occurred:")
            for error in errors:
                print(f"  - {error}")
            return False
        
        print("\n✓ All files converted successfully!")
        print("\n" + "=" * 70)
        print("NEXT STEPS:")
        print("=" * 70)
        print("1. Copy the output folder to your Android device")
        print("2. In Daijisho, select your platform and tap the Pencil icon")
        print("3. Tap 'Import Preview Media'")
        print("4. Select the media type (Box Art, Title, or Snapshot)")
        print("5. Navigate to the corresponding folder and import")
        print("6. Repeat for each media type")
        print("=" * 70 + "\n")
        
        return True


def discover_media_folders(roms_root: Path) -> List[Tuple[Path, Path]]:
    """
    Find all (media_dir, output_dir) pairs under a Roms root.
    Each direct child folder is a simulator; if it has a 'media' subfolder,
    we will convert media -> media_Dajisho (sibling of media).

    Returns:
        List of (source_media_path, output_media_dajisho_path) tuples.
    """
    roms_root = Path(roms_root).resolve()
    if not roms_root.is_dir():
        return []
    pairs = []
    for child in sorted(roms_root.iterdir()):
        if not child.is_dir() or child.name.startswith('.'):
            continue
        media_dir = child / 'media'
        if media_dir.is_dir():
            output_dir = child / 'media_Dajisho'
            pairs.append((media_dir, output_dir))
    return pairs


def run_batch(roms_root: str, use_symlinks: bool = False, dry_run: bool = False) -> bool:
    """
    Run converter for each simulator's media folder under roms_root.
    Output is written to media_Dajisho next to each media folder.

    Returns:
        True if all conversions succeeded, False otherwise.
    """
    pairs = discover_media_folders(Path(roms_root))
    if not pairs:
        print(f"\n✗ No simulator folders with a 'media' subfolder found under: {roms_root}")
        return False

    print("\n" + "=" * 70)
    print("BATCH: PEGASUS TO DAIJISHO MEDIA CONVERTER")
    print("=" * 70)
    print(f"\nRoms root: {roms_root}")
    print(f"Found {len(pairs)} simulator(s) with media folders:")
    for src, out in pairs:
        print(f"  • {src.parent.name}: media → media_Dajisho")
    if dry_run:
        print("\n[DRY RUN] No files will be modified.")
        return True

    all_ok = True
    for i, (source_dir, output_dir) in enumerate(pairs, 1):
        sim_name = source_dir.parent.name
        print("\n" + "=" * 70)
        print(f"[{i}/{len(pairs)}] {sim_name}")
        print("=" * 70)
        try:
            converter = PegasusToDaijishoConverter(
                str(source_dir),
                str(output_dir),
                use_symlinks=use_symlinks,
            )
            if not converter.run():
                all_ok = False
        except Exception as e:
            print(f"\n✗ Error processing {sim_name}: {e}")
            all_ok = False

    print("\n" + "=" * 70)
    print("BATCH COMPLETE")
    print("=" * 70)
    print("✓ All converters finished." if all_ok else "⚠ Some conversions had errors.")
    print("=" * 70 + "\n")
    return all_ok


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Convert Pegasus media folder structure to Daijisho format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Copy files (recommended for Android devices)
  python3 pegasus_to_daijisho_converter.py /path/to/pegasus/fbneo_ftg /path/to/output/daijisho_media

  # Create symlinks (useful for local testing, saves disk space)
  python3 pegasus_to_daijisho_converter.py /path/to/pegasus/fbneo_ftg /path/to/output/daijisho_media --symlinks

  # Dry run to see what would be converted
  python3 pegasus_to_daijisho_converter.py /path/to/pegasus/fbneo_ftg /path/to/output/daijisho_media --dry-run

  # Batch: run for every simulator under a Roms root (each .../media -> .../media_Dajisho)
  python3 pegasus_to_daijisho_converter.py --batch /Volumes/SSD_Games/Retro/Roms
        """
    )
    
    parser.add_argument(
        'source_dir',
        nargs='?',
        help='Path to Pegasus media folder (contains game subfolders). Omit when using --batch.'
    )
    
    parser.add_argument(
        'output_dir',
        nargs='?',
        help='Path to output Daijisho media folder. Omit when using --batch.'
    )
    
    parser.add_argument(
        '--batch',
        metavar='ROMS_ROOT',
        help='Roms root path: run converter for each child folder that has a "media" subfolder; output to media_Dajisho'
    )
    
    parser.add_argument(
        '--symlinks',
        action='store_true',
        help='Create symlinks instead of copying files (saves disk space)'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be converted without actually doing it'
    )
    
    args = parser.parse_args()
    
    try:
        if args.batch:
            if args.dry_run:
                pairs = discover_media_folders(Path(args.batch))
                print("\n" + "=" * 70)
                print("BATCH DRY RUN - No files will be modified")
                print("=" * 70)
                print(f"\nRoms root: {args.batch}")
                print(f"Would process {len(pairs)} simulator(s):")
                for src, out in pairs:
                    print(f"  • {src.parent.name}: {src} → {out}")
                print("\nRun without --dry-run to perform conversion.")
                success = True
            else:
                success = run_batch(args.batch, use_symlinks=args.symlinks, dry_run=False)
            sys.exit(0 if success else 1)
        else:
            if not args.source_dir or not args.output_dir:
                parser.error("source_dir and output_dir are required unless using --batch")
            converter = PegasusToDaijishoConverter(
                args.source_dir,
                args.output_dir,
                use_symlinks=args.symlinks
            )
            if args.dry_run:
                print("\n" + "=" * 70)
                print("DRY RUN MODE - No files will be modified")
                print("=" * 70)
                games_media = converter.scan_pegasus_folder()
                if games_media:
                    report = converter.generate_report(games_media)
                    print("\n" + report)
                    print("\nDry run complete. Use without --dry-run to perform conversion.")
                else:
                    print("\n✗ No games with media files found in source directory!")
                return
            success = converter.run()
            sys.exit(0 if success else 1)
    
    except Exception as e:
        print(f"\n✗ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
