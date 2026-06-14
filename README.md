# doc-to-md-claude

Convert PDF and DOCX documents to high-quality Markdown.

**Skill for Claude Code** — trigger with `/doc-to-md` or ask "convert this PDF to Markdown".

## Install

```bash
git clone git@github.com:ADG81/doc-to-md-claude.git resources/tools/doc-to-md-claude
```

## Prerequisites

- Python 3.9+ — [python.org](https://python.org)
- `pip install marker-pdf docling`

## Usage

```bash
python resources/tools/doc-to-md-claude/driver.py document.pdf
python resources/tools/doc-to-md-claude/driver.py report.docx output/report.md
```

## Files

```
doc-to-md-claude/
├── SKILL.md        # Skill instructions for Claude
├── driver.py       # Conversion script
├── README.md       # This file
├── LICENSE         # MIT
└── .gitignore
```

## License

MIT
