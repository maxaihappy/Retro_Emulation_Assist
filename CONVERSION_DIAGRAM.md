# Pegasus to Daijisho Conversion Diagram

## Visual Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    PEGASUS STRUCTURE (Source)                    │
└─────────────────────────────────────────────────────────────────┘

    fbneo_ftg/
    │
    ├── 3countb/
    │   ├── boxFront.jpg  ─────┐
    │   ├── logo.png      ─────┤
    │   └── video.mp4     ─────┤
    │                           │
    ├── aliencha/              │
    │   ├── boxFront.jpg  ─────┤
    │   ├── logo.png      ─────┤
    │   └── video.mp4     ─────┤
    │                           │
    ├── kof98/                 │
    │   ├── boxFront.jpg  ─────┤
    │   ├── logo.png      ─────┤
    │   └── video.mp4     ─────┤
    │                           │
    └── ...                     │
                                │
                                ▼
        ┌───────────────────────────────────┐
        │  CONVERTER SCRIPT PROCESSING      │
        │                                   │
        │  • Scans game folders             │
        │  • Identifies media files         │
        │  • Renames by game name           │
        │  • Organizes by media type        │
        └───────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                   DAIJISHO STRUCTURE (Output)                    │
└─────────────────────────────────────────────────────────────────┘

    daijisho_media/
    │
    ├── boxart/
    │   ├── 3countb.jpg      ◄─── From 3countb/boxFront.jpg
    │   ├── aliencha.jpg     ◄─── From aliencha/boxFront.jpg
    │   ├── kof98.jpg        ◄─── From kof98/boxFront.jpg
    │   └── ...
    │
    ├── logo/
    │   ├── 3countb.png      ◄─── From 3countb/logo.png
    │   ├── aliencha.png     ◄─── From aliencha/logo.png
    │   ├── kof98.png        ◄─── From kof98/logo.png
    │   └── ...
    │
    ├── video/
    │   ├── 3countb.mp4      ◄─── From 3countb/video.mp4
    │   ├── aliencha.mp4     ◄─── From aliencha/video.mp4
    │   ├── kof98.mp4        ◄─── From kof98/video.mp4
    │   └── ...
    │
    └── screenshot/
        └── (empty - for future use)
```

## File Naming Transformation

```
┌──────────────────────────────────────────────────────────────┐
│                    NAMING CONVENTION                          │
└──────────────────────────────────────────────────────────────┘

Pegasus Format:          Daijisho Format:
─────────────────        ────────────────
{game_folder}/           {media_type}/
  boxFront.jpg      →      {game_name}.jpg
  logo.png          →      {game_name}.png
  video.mp4         →      {game_name}.mp4

Example:
─────────
kof98/               boxart/
  boxFront.jpg  →      kof98.jpg

kof98/               logo/
  logo.png      →      kof98.png

kof98/               video/
  video.mp4     →      kof98.mp4
```

## Import Process in Daijisho

```
┌─────────────────────────────────────────────────────────────────┐
│                  DAIJISHO IMPORT WORKFLOW                        │
└─────────────────────────────────────────────────────────────────┘

Step 1: Transfer to Android
    Computer                         Android Device
    ┌──────────────┐                ┌──────────────┐
    │ daijisho_    │    USB/WiFi    │ /sdcard/     │
    │   media/     │ ─────────────► │   Daijisho/  │
    │   ├─boxart/  │                │     Media/   │
    │   ├─logo/    │                │              │
    │   └─video/   │                │              │
    └──────────────┘                └──────────────┘

Step 2: Import Each Media Type
    ┌─────────────────────────────────────────┐
    │  Daijisho App                           │
    │                                         │
    │  1. Select Platform (e.g., FBNeo)      │
    │  2. Tap Pencil Icon (Edit)             │
    │  3. Tap "Import Preview Media"         │
    │  4. Select Type:                        │
    │     ┌─────────────────────┐            │
    │     │ ○ Box Art           │            │
    │     │ ○ Screenshot        │            │
    │     │ ○ Title/Logo        │            │
    │     │ ○ Video             │            │
    │     └─────────────────────┘            │
    │  5. Browse to folder                    │
    │  6. Tap "Import"                        │
    │                                         │
    │  Repeat for each media type!           │
    └─────────────────────────────────────────┘

Step 3: Verify Import
    ┌─────────────────────────────────────────┐
    │  Game Library View                      │
    │                                         │
    │  ┌──────┐  ┌──────┐  ┌──────┐         │
    │  │ BOX  │  │ BOX  │  │ BOX  │         │
    │  │ ART  │  │ ART  │  │ ART  │         │
    │  │ [✓]  │  │ [✓]  │  │ [✓]  │         │
    │  └──────┘  └──────┘  └──────┘         │
    │   Game 1    Game 2    Game 3          │
    │                                         │
    │  Tap game → Details → Video plays ✓   │
    └─────────────────────────────────────────┘
```

## Key Matching Rule

```
┌─────────────────────────────────────────────────────────────────┐
│              CRITICAL: FILENAME MATCHING                         │
└─────────────────────────────────────────────────────────────────┘

For Daijisho to match media to games:

    ROM Filename = Media Filename (without extension)

Examples:
─────────
✓ CORRECT:
    ROM:   kof98.zip
    Media: kof98.jpg, kof98.png, kof98.mp4

✗ INCORRECT:
    ROM:   kof98.zip
    Media: kof98-image.jpg  ← Won't match (has suffix)
    Media: KOF98.jpg        ← Won't match (case sensitive)
    Media: kof_98.jpg       ← Won't match (different name)

Solution:
─────────
    Ensure game folder names match ROM filenames!
    
    Folder: kof98/  →  ROM: kof98.zip  →  Media: kof98.jpg ✓
```

## Supported File Formats

```
┌─────────────────────────────────────────────────────────────────┐
│                    MEDIA TYPE SUPPORT                            │
└─────────────────────────────────────────────────────────────────┘

Media Type    │ Pegasus Files        │ Daijisho Output  │ Formats
──────────────┼──────────────────────┼──────────────────┼─────────
Box Art       │ boxFront.jpg         │ {game}.jpg       │ JPG, PNG
              │ boxFront.png         │ {game}.png       │
──────────────┼──────────────────────┼──────────────────┼─────────
Logo/Title    │ logo.png             │ {game}.png       │ PNG, JPG
              │ logo.jpg             │ {game}.jpg       │
──────────────┼──────────────────────┼──────────────────┼─────────
Video Preview │ video.mp4            │ {game}.mp4       │ MP4, AVI
              │ video.avi            │ {game}.avi       │ WebM
              │ video.webm           │ {game}.webm      │
──────────────┼──────────────────────┼──────────────────┼─────────
Screenshot    │ (not in Pegasus)     │ {game}.jpg       │ JPG, PNG
              │                      │ {game}.png       │
```

## Conversion Modes

```
┌─────────────────────────────────────────────────────────────────┐
│                     COPY vs SYMLINK                              │
└─────────────────────────────────────────────────────────────────┘

COPY MODE (Default):
────────────────────
    Source                      Output
    ┌──────┐                   ┌──────┐
    │ File │ ═══ Copy ═══►     │ File │  (Independent copy)
    └──────┘                   └──────┘
    
    • Files are duplicated
    • Uses more disk space
    • Safe for moving to other devices
    • Recommended for Android transfer

SYMLINK MODE (--symlinks):
──────────────────────────
    Source                      Output
    ┌──────┐                   ┌──────┐
    │ File │ ◄─── Link ────    │ Link │  (Points to source)
    └──────┘                   └──────┘
    
    • No file duplication
    • Saves disk space
    • Both folders must stay on same system
    • Good for local testing
```

## Complete Workflow Example

```
┌─────────────────────────────────────────────────────────────────┐
│                    END-TO-END EXAMPLE                            │
└─────────────────────────────────────────────────────────────────┘

1. You have:
   /home/user/pegasus/fbneo_ftg/
       ├── kof98/
       │   ├── boxFront.jpg
       │   ├── logo.png
       │   └── video.mp4
       └── ...

2. Run converter:
   $ python3 pegasus_to_daijisho_converter.py \
       /home/user/pegasus/fbneo_ftg \
       /home/user/daijisho_output

3. Output created:
   /home/user/daijisho_output/
       ├── boxart/
       │   └── kof98.jpg
       ├── logo/
       │   └── kof98.png
       └── video/
           └── kof98.mp4

4. Transfer to Android:
   /sdcard/Daijisho/Media/
       ├── boxart/
       ├── logo/
       └── video/

5. Import in Daijisho:
   Platform → Edit → Import Preview Media
   • Select "Box Art" → Browse to boxart/ → Import
   • Select "Title/Logo" → Browse to logo/ → Import
   • Select "Video" → Browse to video/ → Import

6. Done! Games now show:
   • Box art in grid view
   • Logos/titles
   • Videos in details view
```

---

**Note:** This diagram is a visual reference. See README.md for complete instructions.
