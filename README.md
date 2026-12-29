# Enterprise Design Thinking skill for IBM Bob

An independently maintained skill for applying IBM Enterprise Design Thinking to planning, implementation, and independent review. The entry point is [SKILL.md](SKILL.md). The [activity guide](references/toolkit.md) covers all 29 published toolkit entries and works offline.

## Install and update

With Node.js 18+, npm, Python 3, and MuPDF’s `mutool` installed, run:

```sh
npx --yes github:iserje/enterprise-design-thinking#main
```

This installs the skill under `~/.bob/skills/enterprise-design-thinking`. It downloads the 29 IBM toolkit decks on first install and converts them into local Markdown. The installer prints each missing deck as it downloads and converts it. Subsequent installs reuse matching extracts and resume incomplete builds. Append `--skip-library` for the core skill alone. Start a fresh Bob session. Rerun the command to install an updated version. For a reproducible installation, replace `main` with a commit SHA. A private repository requires Git access. No npm registry publication is required.

To run directly from a local checkout, use `npx --yes --package=. install-edt` in the repository root. Updates replace the bundled skill files and preserve the optional offline library. For a linked development installation, update the source checkout directly.

## Refresh decks or add local briefs

With Python 3 and MuPDF's `mutool` on PATH, run from the repository root:

```sh
python3 scripts/import_sources.py --download
python3 scripts/import_sources.py --briefs /path/to/your/edt
```

The first command downloads the decks listed in the activity guide. The second imports local PDF briefs. Both write page-numbered Markdown with source attribution and a PDF checksum under `references/local/`. Text extraction may lose diagrams, spatial relationships, and reading order. An interrupted update can be rerun.

## Maintain the activity guide

Compare the guide with the [IBM toolkit index](https://www.ibm.com/training/enterprise-design-thinking/toolkit) when updating. Add or correct titles, links, and activity notes there, refresh local extracts, and inspect any changed decks before revising skill guidance. Preserve the Knowledge/Understanding discrepancy note until IBM publishes distinct content. Keep full-text extracts local when publishing this repository.
