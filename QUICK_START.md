# Quick Start Guide

Get your Pegasus media working with Daijisho in 5 minutes!

## What You Need

- Your Pegasus media folder (e.g., `fbneo_ftg` with game subfolders)
- Python 3 installed on your computer
- The `pegasus_to_daijisho_converter.py` script

## Quick Steps

### 1. Run the Script

Open a terminal/command prompt and run:

```bash
python3 pegasus_to_daijisho_converter.py /path/to/pegasus/fbneo_ftg /path/to/output/daijisho_media
```

**Replace:**
- `/path/to/pegasus/fbneo_ftg` with your actual Pegasus folder path
- `/path/to/output/daijisho_media` with where you want the output

**Example (Linux/Mac):**
```bash
python3 pegasus_to_daijisho_converter.py \
    ~/RetroPie/roms/fbneo_ftg \
    ~/daijisho_media
```

**Example (Windows):**
```cmd
python pegasus_to_daijisho_converter.py ^
    C:\RetroPie\roms\fbneo_ftg ^
    C:\daijisho_media
```

### 2. Transfer to Android

Copy the entire `daijisho_media` folder to your Android device:
- Recommended location: `/sdcard/Daijisho/Media/`
- Use USB cable, cloud storage, or SD card

### 3. Import in Daijisho

For each media type (boxart, logo, video):

1. Open Daijisho
2. Go to your platform
3. Tap **Pencil icon** (Edit)
4. Tap **"Import Preview Media"**
5. Select media type (Box Art / Logo / Video)
6. Navigate to the corresponding folder
7. Tap **"Import"**

**Repeat for each media type!**

## Folder Structure Reference

### Before (Pegasus)
```
fbneo_ftg/
├── kof98/
│   ├── boxFront.jpg
│   ├── logo.png
│   └── video.mp4
└── ...
```

### After (Daijisho)
```
daijisho_media/
├── boxart/
│   └── kof98.jpg
├── logo/
│   └── kof98.png
└── video/
    └── kof98.mp4
```

## Common Issues

### "Source directory does not exist"
- Check your path is correct
- Use absolute paths (full path from root)

### "No games found"
- Make sure you're pointing to the folder that CONTAINS game folders
- Not the game folder itself

### Files not matching in Daijisho
- ROM files must be named the same as game folders
- Example: Folder `kof98` → ROM `kof98.zip`

## Need More Help?

See the full `README.md` for:
- Detailed explanations
- Troubleshooting guide
- FAQ section
- Advanced options

## Test First!

Want to preview without making changes?

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media \
    --dry-run
```

This shows what will be converted without actually doing it.

## Save Disk Space

If both Pegasus and Daijisho are on the same computer:

```bash
python3 pegasus_to_daijisho_converter.py \
    /path/to/pegasus/fbneo_ftg \
    /path/to/output/daijisho_media \
    --symlinks
```

This creates links instead of copying files.

---

**That's it!** Your Pegasus media is now ready for Daijisho! 🎮
