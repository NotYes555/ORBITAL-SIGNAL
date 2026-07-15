# ORBITAL SIGNAL — Sprint 001

Foundation package for the ORBITAL SIGNAL Nothing Phone theme.

## Included

- 8 reusable SVG components
- 10 launcher icon concepts
- 1 master icon template
- PNG export script
- 24–256 px export targets

## Folder structure

```text
source/
├── components/
├── icons/
└── templates/

scripts/
└── export_icons.py
```

## Export icons

Install Python 3.11+ and dependencies:

```bash
python -m pip install -r requirements.txt
```

Run from the project root:

```bash
python scripts/export_icons.py
```

The PNG files will be generated inside:

```text
dist/png/
├── 24/
├── 32/
├── 48/
├── 72/
├── 96/
├── 144/
├── 192/
└── 256/
```

## Visual rules

- Master canvas: 256 × 256
- Safe area: 224 × 224
- Standard stroke: 8 px
- Angles: 45° and 90°
- Mostly outline-based
- Every icon includes a colored Signal Node
- Main palette:
  - Signal Green: `#00FF9C`
  - Orbital Blue: `#00D8FF`
  - Warning Yellow: `#FFC400`
  - Critical Red: `#FF3B5C`
  - Primary Line: `#E6F1F0`

## Sprint 001 icon set

- Phone
- Messages
- Camera
- Gallery
- Browser
- Files
- Settings
- Clock
- Contacts
- Calculator

## Suggested commit

```text
SPRINT-001: Add SVG component kit and first launcher icons
```
