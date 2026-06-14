---
name: doc-to-md
description: Convert PDF and DOCX documents to high-quality Markdown using marker-pdf and docling
license: MIT
compatibility: claude
---

## When to use

Use this skill when the user wants to convert a document (PDF or DOCX) into Markdown.
Common triggers: "/doc-to-md", "convert this PDF/DOCX", "extract text from", "make this a markdown file".

## How it works

The skill runs `driver.py` which auto-detects the file type and chooses the right engine:
- **PDF** → marker-pdf (good quality on tables, formulas, complex layouts)
- **DOCX** → docling (lightweight, fast, native Word support)

## Usage

```
python resources/tools/doc-to-md-claude/driver.py <input_file> [output_file]
```

- `input_file` — path to the PDF or DOCX file
- `output_file` — optional, defaults to same name and location with `.md` extension

## Examples

```bash
# Convert PDF (output: document.md next to the PDF)
python resources/tools/doc-to-md-claude/driver.py document.pdf

# Convert DOCX to custom path
python resources/tools/doc-to-md-claude/driver.py report.docx output/report.md
```

## Prerequisites

- Python 3.9+
- `pip install marker-pdf docling`
