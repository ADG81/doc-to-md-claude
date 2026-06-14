#!/usr/bin/env python3
"""driver.py — Convert PDF and DOCX to Markdown.

Usage:
    python driver.py <input_file> [output_file]

- PDF  → marker-pdf (quality on tables, formulas, complex layouts)
- DOCX → docling     (lightweight, fast, native Word support)
"""

import sys
import os
import subprocess
from pathlib import Path


def detect_input(path: str) -> str:
    """Returns 'pdf', 'docx' or raises ValueError."""
    ext = Path(path).suffix.lower()
    if ext == ".pdf":
        return "pdf"
    if ext in (".docx", ".doc"):
        return "docx"
    raise ValueError(f"Unsupported format: {ext}. Use PDF or DOCX.")


def default_output(input_path: str) -> str:
    """Same folder, same name, .md extension."""
    p = Path(input_path)
    return str(p.with_suffix(".md"))


def convert_pdf_to_md(input_path: str, output_path: str) -> None:
    """Convert PDF to Markdown using marker-pdf (Python API)."""
    import os
    os.environ["GRPC_VERBOSITY"] = "ERROR"
    os.environ["GLOG_minloglevel"] = "2"
    os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

    from marker.config.parser import ConfigParser
    from marker.models import create_model_dict
    from marker.output import save_output

    output_dir = str(Path(output_path).parent)
    output_stem = Path(output_path).stem

    models = create_model_dict()
    config_parser = ConfigParser({"output_format": "markdown"})
    converter_cls = config_parser.get_converter_cls()
    converter = converter_cls(
        config=config_parser.generate_config_dict(),
        artifact_dict=models,
        processor_list=config_parser.get_processors(),
        renderer=config_parser.get_renderer(),
        llm_service=config_parser.get_llm_service(),
    )
    rendered = converter(input_path)
    save_output(rendered, output_dir, output_stem)


def convert_docx_to_md(input_path: str, output_path: str) -> None:
    """Convert DOCX to Markdown using docling."""
    from docling.document_converter import DocumentConverter

    converter = DocumentConverter()
    result = converter.convert(input_path)

    markdown_text = result.document.export_to_markdown()

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(markdown_text, encoding="utf-8")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python driver.py <input_file> [output_file]")
        print("")
        print("Examples:")
        print("  python driver.py document.pdf")
        print("  python driver.py report.docx output/report.md")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else default_output(input_path)

    if not Path(input_path).exists():
        print(f"Error: file not found: {input_path}")
        sys.exit(1)

    kind = detect_input(input_path)
    print(f"[doc-to-md] Detected: {kind.upper()}")
    print(f"[doc-to-md] Input:  {input_path}")
    print(f"[doc-to-md] Output: {output_path}")

    try:
        if kind == "pdf":
            convert_pdf_to_md(input_path, output_path)
        else:
            convert_docx_to_md(input_path, output_path)
    except Exception as e:
        print(f"[doc-to-md] Conversion error: {e}")
        sys.exit(1)

    if Path(output_path).exists():
        size = Path(output_path).stat().st_size
        print(f"[doc-to-md] Done! ({size:,} bytes)")
    else:
        print("[doc-to-md] Warning: output file does not appear to have been created.")


if __name__ == "__main__":
    main()
