# Merge Guide

Copy every folder from this package into the root of the existing `ORBITAL-SIGNAL` repository.

Keep the existing:

- `source/icons/`
- `source/components/`
- `source/templates/`
- `scripts/export_icons.py`

When prompted, merge folders rather than replacing the whole repository.

After copying, run:

```bash
python -m pip install -r requirements.txt
python generator/build.py
```
