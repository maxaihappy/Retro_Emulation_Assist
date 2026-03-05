# Pegasus to Daijisho Media Converter

A Python script that converts Pegasus Frontend media folder structure to Daijisho-compatible format, enabling you to reuse your existing boxart, logos, and video previews in Daijisho.

## Table of Contents

- [Overview](#overview)
- [Understanding the Folder Structures](#understanding-the-folder-structures)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Step-by-Step Guide](#step-by-step-guide)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

---

## Overview

**Pegasus Frontend** organizes media files in individual game folders, while **Daijisho** requires a flat folder structure where each file is named after the game. This script automates the conversion process, saving you hours of manual work.

### What This Script Does

1. Scans your Pegasus media folder structure
2. Identifies all games and their media files (boxart, logos, videos)
3. Creates a Daijisho-compatible folder structure
4. Copies or symlinks files with proper naming conventions
5. Generates a detailed conversion report

---

## Understanding the Folder Structures

### Pegasus Structure (Source)

Pegasus stores media files in individual folders for each game:

```
fbneo_ftg/
├── 3countb/
│   ├── boxFront.jpg      # Box art/cover image
│   ├── logo.png          # Game logo/title screen
│   └── video.mp4         # Preview video
├── aliencha/
│   ├── boxFront.jpg
│   ├── logo.png
│   └── video.mp4
├── kof98/
│   ├── boxFront.jpg
│   ├── logo.png
│   └── video.mp4
└── ...
```

### Daijisho Structure (Output)

Daijisho requires files to be organized by media type, with each file named after the game:

```
daijisho_media/
├── boxart/
│   ├── 3countb.jpg       # Named after game folder
│   ├── aliencha.jpg
│   ├── kof98.jpg
│   └── ...
├── logo/
│   ├── 3countb.png
│   ├── aliencha.png
│   ├── kof98.png
│   └── ...
├── video/
│   ├── 3countb.mp4
│   ├── aliencha.mp4
│   ├── kof98.mp4
│   └── ...
└── screenshot/           # Empty folder for future use
```

### Key Differences

| Aspect | Pegasus | Daijisho |
|--------|---------|----------|
| **Organization** | By game (one folder per game) | By media type (one folder per type) |
| **File Naming** | Fixed names (`boxFront.jpg`, `logo.png`) | Game-specific names (`gamename.jpg`, `gamename.png`) |
| **Structure** | Nested (game folders) | Flat (all files in type folder) |
| **Import Method** | Automatic detection | Manual import by media type |

---

## Requirements

### System Requirements

- **Python 3.6 or higher**
- **Operating System**: Linux, macOS, or Windows
- **Disk Space**: Enough space for copied files (or use `--symlinks` option)

### File Requirements

- Source folder must contain game subfolders
- Each game folder should have at least one of these files:
  - `boxFront.jpg` or `boxFront.png` (box art)
  - `logo.png` or `logo.jpg` (game logo)
  - `video.mp4`, `video.avi`, or `video.webm` (preview video)

---

## Installation

### Option 1: Direct Download

1. Download the `pegasus_to_daijisho_converter.py` script
2. Save it to a convenient location on your computer
3. Open a terminal/command prompt in that location

### Option 2: Using Git

```bash
# Clone or download the script
wget https://your-repo-url/pegasus_to_daijisho_converter.py

# Make it executable (Linux/macOS only)
chmod +x pegasus_to_daijisho_converter.py
```

### Verify Installation

```bash
python3 pegasus_to_daijisho_converter.py --help
```

You should see the help message with usage instructions.

---

## Usage

### Basic Syntax

```bash
python3 pegasus_to_daijisho_converter.py <source_dir> <output_dir> [options]
```

### Arguments

| Argument | Description | Required |
|----------|-------------|----------|
| `source_dir` | Path to your Pegasus media folder (e.g., `fbneo_ftg`) | ✓ Yes |
| `output_dir` | Path where Daijisho media will be created | ✓ Yes |
| `--symlinks` | Create symlinks instead of copying files (saves space) | ✗ No |
| `--dry-run` | Preview what will be converted without making changes | ✗ No |

### Examples

#### Example 1: Basic Conversion (Copy Files)

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media
```

**Use this when**: You want to copy files to transfer to your Android device.

#### Example 2: Using Symlinks (Save Disk Space)

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media \
    --symlinks
```

**Use this when**: Both Pegasus and Daijisho folders are on the same computer/storage.

#### Example 3: Dry Run (Preview Only)

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media \
    --dry-run
```

**Use this when**: You want to see what will be converted before actually doing it.

---

## Step-by-Step Guide

### Step 1: Prepare Your Source Folder

1. Locate your Pegasus media folder (e.g., `fbneo_ftg`)
2. Verify it contains game subfolders with media files
3. Note the full path to this folder

**Example structure to look for:**
```
fbneo_ftg/
├── kof98/
│   ├── boxFront.jpg
│   ├── logo.png
│   └── video.mp4
└── ...
```

### Step 2: Choose an Output Location

1. Decide where to create the Daijisho media folder
2. The script will create this folder automatically
3. Make sure you have write permissions

**Recommended locations:**
- Same drive as source (if using symlinks)
- External drive or SD card (if copying for Android device)

### Step 3: Run the Conversion

#### For Testing (Dry Run First)

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media \
    --dry-run
```

Review the output to ensure everything looks correct.

#### For Actual Conversion

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media
```

### Step 4: Review the Conversion Report

The script will display:
- Number of games found
- Number of files converted
- Distribution of media types
- List of all processed games
- Any errors encountered

**Example output:**
```
======================================================================
CONVERSION COMPLETE
======================================================================
✓ Processed 150 games
✓ Converted 450 media files

✓ All files converted successfully!
```

### Step 5: Transfer to Android Device

1. Connect your Android device to your computer
2. Copy the entire `daijisho_media` folder to your device
3. Recommended location: `/sdcard/Daijisho/Media/` or similar

**Methods:**
- USB cable with file transfer
- Cloud storage (Google Drive, Dropbox)
- Network transfer (FTP, SMB)
- SD card reader

### Step 6: Import Media in Daijisho

For **each platform** in Daijisho:

#### Import Box Art

1. Open Daijisho on your Android device
2. Navigate to the platform (e.g., FBNeo Fighting Games)
3. Tap the **Pencil icon** (Edit Platform)
4. Scroll down and tap **"Import Preview Media"**
5. Select **"Box Art"** as the media type
6. Navigate to `daijisho_media/boxart/` folder
7. Tap **"Select"** or **"Import"**
8. Wait for import to complete

#### Import Logos

1. Tap the **Pencil icon** again
2. Tap **"Import Preview Media"**
3. Select **"Title/Logo"** as the media type
4. Navigate to `daijisho_media/logo/` folder
5. Tap **"Select"** or **"Import"**

#### Import Videos

1. Tap the **Pencil icon** again
2. Tap **"Import Preview Media"**
3. Select **"Video"** as the media type
4. Navigate to `daijisho_media/video/` folder
5. Tap **"Select"** or **"Import"**

### Step 7: Verify the Import

1. Go back to the platform view
2. Tap **"Library"** to see your games
3. Check that box art is displayed
4. Tap on a game and select **"Details"** to see if video plays
5. Verify logos appear correctly

---

## Troubleshooting

### Problem: "Source directory does not exist"

**Solution:** Check that you've entered the correct path to your Pegasus folder.

```bash
# Verify the path exists
ls /path/to/pegasus/fbneo_ftg
```

### Problem: "No games with media files found"

**Possible causes:**
1. Wrong source directory (should contain game subfolders, not be a game folder itself)
2. Media files have different names than expected
3. Files are in subdirectories within game folders

**Solution:** Check your folder structure matches the Pegasus format described above.

### Problem: Files not matching in Daijisho

**Possible causes:**
1. ROM filenames don't match game folder names
2. File extensions are different

**Solution:** 
- Ensure your ROM files are named the same as the game folders
- Example: If folder is `kof98`, ROM should be `kof98.zip`

### Problem: Videos not playing in Daijisho

**Possible causes:**
1. Video codec not supported
2. Video file too large
3. Video not imported correctly

**Solution:**
- Convert videos to MP4 format with H.264 codec
- Keep videos under 50MB for better performance
- Re-import videos following Step 6 above

### Problem: Permission denied when creating output folder

**Solution:** Ensure you have write permissions to the output location.

```bash
# On Linux/macOS, you might need to use sudo
sudo python3 pegasus_to_daijisho_converter.py ...

# Or change the output location to your home directory
python3 pegasus_to_daijisho_converter.py \
    /path/to/source \
    ~/daijisho_media
```

---

## FAQ

### Q: Can I use this script for multiple platforms?

**A:** Yes! Run the script once for each platform folder. For example:

```bash
# Convert FBNeo Fighting Games
python3 pegasus_to_daijisho_converter.py \
    /pegasus/fbneo_ftg \
    /output/fbneo_ftg_daijisho

# Convert MAME
python3 pegasus_to_daijisho_converter.py \
    /pegasus/mame \
    /output/mame_daijisho

# Convert Neo Geo
python3 pegasus_to_daijisho_converter.py \
    /pegasus/neogeo \
    /output/neogeo_daijisho
```

### Q: What's the difference between copying and symlinking?

**A:** 

| Method | Pros | Cons | Use When |
|--------|------|------|----------|
| **Copy** | Files are independent, can be moved | Uses more disk space | Transferring to another device |
| **Symlink** | Saves disk space, instant updates | Requires both folders on same system | Both frontends on same PC |

### Q: Will this script modify my original Pegasus files?

**A:** No! The script only reads from your Pegasus folder and creates new files in the output folder. Your original files remain untouched.

### Q: Can I add more games later?

**A:** Yes! Just run the script again with the same source and output folders. It will process all games, including new ones.

### Q: What if my Pegasus files have different names?

**A:** You can modify the `MEDIA_MAPPING` dictionary in the script to support additional filenames. For example:

```python
MEDIA_MAPPING = {
    'boxFront.jpg': ('boxart', '.jpg'),
    'cover.jpg': ('boxart', '.jpg'),      # Add custom name
    'logo.png': ('logo', '.png'),
    'wheel.png': ('logo', '.png'),        # Add custom name
    'video.mp4': ('video', '.mp4'),
}
```

### Q: Does Daijisho support screenshots?

**A:** Yes! Daijisho supports screenshots as a separate media type. The script creates a `screenshot` folder in the output. You can add screenshots following the same naming convention (`gamename.jpg` or `gamename.png`).

### Q: Can I customize the output folder structure?

**A:** Yes! The script creates folders named `boxart`, `logo`, `video`, and `screenshot`. You can modify the `create_output_structure()` method in the script to add or rename folders.

### Q: What video formats does Daijisho support?

**A:** Daijisho supports MP4, AVI, and WebM formats. MP4 with H.264 codec is recommended for best compatibility and performance.

### Q: How do I convert videos to MP4?

**A:** You can use FFmpeg to convert videos:

```bash
# Install FFmpeg (if not already installed)
# Ubuntu/Debian: sudo apt install ffmpeg
# macOS: brew install ffmpeg
# Windows: Download from ffmpeg.org

# Convert video to MP4
ffmpeg -i input_video.avi -c:v libx264 -c:a aac output_video.mp4
```

### Q: Can I use this script on Windows?

**A:** Yes! Python 3 works on Windows. Use Command Prompt or PowerShell:

```cmd
python pegasus_to_daijisho_converter.py C:\pegasus\fbneo_ftg C:\output\daijisho_media
```

**Note:** Symlinks require administrator privileges on Windows.

### Q: What if I have both boxFront.jpg and boxFront.png?

**A:** The script will process both files. However, Daijisho will only use one (typically the last one imported). It's recommended to keep only one format per game.

### Q: How do I verify the conversion worked?

**A:** Check the output folder structure:

```bash
# List files in each folder
ls daijisho_media/boxart/
ls daijisho_media/logo/
ls daijisho_media/video/

# Count files
ls daijisho_media/boxart/ | wc -l
```

The number of files in each folder should match the number of games that have that media type.

---

## Additional Resources

### Daijisho Documentation

- [Official Daijisho GitHub](https://github.com/TapiocaFox/Daijishou)
- [Daijisho Wiki - How to Use](https://github.com/TapiocaFox/Daijishou/wiki/How-to-Use-Daijish%C5%8D)
- [Daijisho Setup Guide](https://retrohandheldguides.com/daijisho-setup-guide/)

### Pegasus Frontend

- [Official Pegasus Frontend](https://pegasus-frontend.org/)

### Media Scraping Tools

- [SkraperUI](https://www.screenscraper.fr/) - For downloading game media
- [EmuMovies](https://emumovies.com/) - Video previews and media packs

---

## Support

If you encounter issues not covered in this guide:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review the [FAQ](#faq)
3. Verify your folder structure matches the examples
4. Run the script with `--dry-run` to preview the conversion

---

## License

This script is provided as-is for personal use. Feel free to modify and share!

---

## Changelog

### Version 1.0 (2026-02-02)
- Initial release
- Support for boxart, logos, and videos
- Copy and symlink modes
- Dry run functionality
- Comprehensive error handling and reporting
