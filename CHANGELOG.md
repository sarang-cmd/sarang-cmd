# Changelog

All notable changes to this repository are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

Nothing yet.

## [2026-12-31]

### Added

- Real screenshots of LM Subs, Postbox, Sarang.md and Study With Sarang in `docs/screenshots/`.
- Repository docs: `CONTRIBUTING.md`, `RULES.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `ROADMAP.md`, `CITATION.cff`, `AUTHORS.md` and `LICENSE`.
- Issue templates, a pull request template, a code owner file and the `Checks` workflow.
- A manual `Refresh screenshots` workflow and `scripts/refresh_screenshots.mjs` to recapture the project screenshots.
- `scripts/check_repo.py` to check relative links and block em dashes and en dashes.

### Changed

- Rewrote `README.md` as a clean profile page with real screenshots, short project notes and a grouped tools list.
- Replaced the wide tech stack table, the third party stat cards and the broken links with current text and working links.
- Removed the old Flow repo link. Flow is in development and not public.

### Removed

- The experimental SVG card system: `README-experimental.md`, `SETUP.md`, `cards/`, `data/`, `fonts/`, `icons/`, `tools/`, the card scripts and the `Refresh README cards` workflow. It stays in git history if it is needed again.
