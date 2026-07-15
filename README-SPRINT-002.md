# ORBITAL SIGNAL — Sprint 002

Core build engine for the ORBITAL SIGNAL visual system.

## Identity

> A recovered maintenance interface from an abandoned orbital network.

The visual language is 95% industrial and 5% signal color. It should feel operational, constrained, incomplete, and slightly corrupted—not glossy or decorative.

## Included

- Centralized design tokens
- SVG validation
- Automated PNG export
- Preview grid generation
- Build manifest with checksums
- Release ZIP builder
- GitHub Actions build workflow
- GitHub Actions tagged-release workflow
- Initial lore and transmission files

## Install

```bash
python -m pip install -r requirements.txt
```

## Local build

```bash
python generator/build.py
```

The build performs:

1. SVG validation
2. PNG export
3. Preview generation
4. Manifest generation

## Create a release archive

```bash
python generator/release_builder.py
```

## GitHub Actions

Every push to `main` or `master` validates and builds the project.

To publish a GitHub Release:

```bash
git tag v0.2.0
git push origin v0.2.0
```

GitHub will create a release containing the project ZIP, preview, and manifest.

## Suggested commit

```text
SPRINT-002: Add ORBITAL core engine and automated build pipeline
```
