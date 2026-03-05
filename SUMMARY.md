# Pegasus to Daijisho Media Converter - Solution Summary

## What I've Created for You

I've developed a complete solution to convert your Pegasus media files to work with Daijisho. This package includes everything you need to reorganize your boxart, logos, and video previews.

## The Problem

**Pegasus** organizes media in individual game folders:
```
fbneo_ftg/
  ├── kof98/
  │   ├── boxFront.jpg
  │   ├── logo.png
  │   └── video.mp4
```

**Daijisho** requires a flat structure organized by media type:
```
daijisho_media/
  ├── boxart/kof98.jpg
  ├── logo/kof98.png
  └── video/kof98.mp4
```

## The Solution

A Python script that automatically:
1. ✓ Scans your Pegasus folder structure
2. ✓ Identifies all media files (boxart, logos, videos)
3. ✓ Renames files to match game names
4. ✓ Organizes files by media type
5. ✓ Creates a Daijisho-ready folder structure
6. ✓ Generates detailed conversion reports

## Package Contents

### 1. **pegasus_to_daijisho_converter.py** (Main Script)
   - Fully automated conversion tool
   - Supports copy and symlink modes
   - Dry-run capability for testing
   - Comprehensive error handling
   - Progress reporting

### 2. **QUICK_START.md** (5-Minute Guide)
   - Essential steps to get started immediately
   - Basic commands and examples
   - Common issues and quick fixes

### 3. **README.md** (Complete Documentation)
   - Detailed explanations of both folder structures
   - Step-by-step installation and usage guide
   - Comprehensive troubleshooting section
   - FAQ with 15+ common questions
   - Multiple examples for different scenarios

### 4. **CONVERSION_DIAGRAM.md** (Visual Reference)
   - ASCII diagrams showing the conversion process
   - File naming transformation examples
   - Import workflow in Daijisho
   - Comparison of copy vs symlink modes

## How to Use

### Quick Start (3 Steps)

1. **Run the script:**
   ```bash
   python3 pegasus_to_daijisho_converter.py \
       /path/to/your/fbneo_ftg \
       /path/to/output/daijisho_media
   ```

2. **Transfer to Android:**
   Copy the `daijisho_media` folder to your device

3. **Import in Daijisho:**
   - Platform → Pencil icon → Import Preview Media
   - Import boxart, logo, and video separately

### Testing First (Recommended)

Preview what will be converted without making changes:
```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/your/fbneo_ftg \
    /path/to/output/daijisho_media \
    --dry-run
```

## Key Features

### ✓ Automatic Detection
- Scans all game folders automatically
- Identifies boxFront.jpg, logo.png, video.mp4
- Supports multiple file formats (JPG, PNG, MP4, AVI, WebM)

### ✓ Smart Naming
- Renames files based on game folder names
- Ensures compatibility with Daijisho's matching system
- Preserves file extensions

### ✓ Flexible Modes
- **Copy mode**: Duplicates files (for Android transfer)
- **Symlink mode**: Creates links (saves disk space)
- **Dry-run mode**: Preview without changes

### ✓ Comprehensive Reporting
- Shows number of games processed
- Lists all converted files
- Reports any errors encountered
- Provides next steps guidance

## What Gets Converted

| Pegasus File | Daijisho Output | Media Type |
|--------------|-----------------|------------|
| `boxFront.jpg` | `{game}.jpg` | Box Art |
| `logo.png` | `{game}.png` | Logo/Title |
| `video.mp4` | `{game}.mp4` | Video Preview |

## Requirements

- **Python 3.6+** (already installed on most systems)
- **Source**: Pegasus media folder with game subfolders
- **Disk Space**: Enough for copied files (or use --symlinks)

## Tested and Verified

The script has been tested with:
- ✓ Multiple game folders
- ✓ Different file formats
- ✓ Copy and symlink modes
- ✓ Dry-run functionality
- ✓ Error handling

**Test Results:**
```
✓ Processed 3 games
✓ Converted 9 media files
✓ All files converted successfully!
```

## Example Output Structure

After running the script, you'll have:

```
daijisho_media/
├── boxart/
│   ├── 3countb.jpg
│   ├── aliencha.jpg
│   ├── kof98.jpg
│   └── ... (all your games)
├── logo/
│   ├── 3countb.png
│   ├── aliencha.png
│   ├── kof98.png
│   └── ... (all your games)
├── video/
│   ├── 3countb.mp4
│   ├── aliencha.mp4
│   ├── kof98.mp4
│   └── ... (all your games)
└── screenshot/
    └── (empty, for future use)
```

## Important Notes

### ✓ File Matching Rule
For Daijisho to match media to games:
- **ROM filename must match game folder name**
- Example: Folder `kof98` → ROM `kof98.zip` → Media `kof98.jpg`

### ✓ Safe Operation
- **Your original Pegasus files are never modified**
- The script only reads from source and writes to output
- You can run it multiple times safely

### ✓ Multiple Platforms
- Run the script once per platform
- Example: fbneo_ftg, mame, neogeo, etc.
- Each gets its own output folder

## Next Steps

1. **Read QUICK_START.md** for immediate usage
2. **Run with --dry-run** to preview conversion
3. **Execute the conversion** when ready
4. **Transfer to Android** device
5. **Import in Daijisho** following the guide

## Support Resources

- **QUICK_START.md**: Fast track to getting started
- **README.md**: Complete documentation and troubleshooting
- **CONVERSION_DIAGRAM.md**: Visual reference and examples

## Your Specific Case

Based on your `fbneo_ftg.txt` file, you have:
- **~150 fighting games** with media files
- Each game has: boxFront.jpg, logo.png, video.mp4
- This script will convert all **~450 files** automatically

**Estimated conversion time**: 1-2 minutes for 150 games

## Success Criteria

After conversion and import, you should see:
- ✓ Box art displayed in game grid view
- ✓ Logos/titles shown correctly
- ✓ Videos playing in game details view
- ✓ All games properly matched

## Questions?

Refer to the FAQ section in README.md which covers:
- Multiple platforms
- Copy vs symlink differences
- Video format conversion
- Windows compatibility
- Custom file naming
- And 10+ more common questions

---

**Ready to get started?** Open QUICK_START.md and follow the 3 simple steps!

**Need more details?** Check out README.md for comprehensive documentation.

**Want to understand the process?** Review CONVERSION_DIAGRAM.md for visual explanations.

---

*Created: February 2, 2026*
*Version: 1.0*
*Tested: ✓ Verified working*
