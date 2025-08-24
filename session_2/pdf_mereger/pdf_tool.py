#!/usr/bin/env python3
"""
pdf_tool.py
Merge or Split PDF files from the command line.

Examples:
  python pdf_tool.py merge -o merged.pdf file1.pdf file2.pdf file3.pdf
  python pdf_tool.py split input.pdf --start 2 --end 5 -o output.pdf
"""

import argparse
from pathlib import Path
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
import pikepdf


def repair_pdf(input_file: Path) -> Path:
    """Try to repair a PDF using pikepdf. Returns a repaired file path if successful."""
    repaired_file = input_file.with_name(f"{input_file.stem}_repaired.pdf")
    try:
        with pikepdf.open(input_file) as pdf:
            pdf.save(repaired_file)
        print(f"🔧 Repaired {input_file} → {repaired_file}")
        return repaired_file
    except Exception as e:
        print(f"⚠️ Could not repair {input_file}: {e}")
        return input_file  # fallback to original


def merge_pdfs(output: Path, inputs: list[Path]):
    merger = PdfMerger(strict=False)
    for pdf in inputs:
        pdf_to_use = repair_pdf(pdf)  # attempt repair
        try:
            merger.append(str(pdf_to_use))
            print(f"Added: {pdf_to_use}")
        except Exception as e:
            print(f"❌ Skipped {pdf}: {e}")
    merger.write(str(output))
    merger.close()
    print(f"✅ Merged into {output}")


def split_pdf(input_file: Path, output: Path, start: int, end: int):
    input_file = repair_pdf(input_file)  # attempt repair
    try:
        reader = PdfReader(str(input_file), strict=False)
        writer = PdfWriter()

        start_idx = max(start - 1, 0)
        end_idx = min(end, len(reader.pages))

        for i in range(start_idx, end_idx):
            writer.add_page(reader.pages[i])

        with open(output, "wb") as f:
            writer.write(f)

        print(f"✅ Extracted pages {start}-{end} into {output}")
    except Exception as e:
        print(f"❌ Could not split {input_file}: {e}")


def main():
    parser = argparse.ArgumentParser(description="PDF Merger & Splitter Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Merge
    merge_parser = subparsers.add_parser("merge", help="Merge multiple PDFs")
    merge_parser.add_argument("files", nargs="+", help="Input PDF files")
    merge_parser.add_argument("-o", "--output", required=True, help="Output merged PDF")

    # Split
    split_parser = subparsers.add_parser("split", help="Split a PDF into a new file")
    split_parser.add_argument("file", help="Input PDF")
    split_parser.add_argument("--start", type=int, required=True, help="Start page (1-based)")
    split_parser.add_argument("--end", type=int, required=True, help="End page (inclusive)")
    split_parser.add_argument("-o", "--output", required=True, help="Output PDF")

    args = parser.parse_args()

    if args.command == "merge":
        merge_pdfs(Path(args.output), [Path(f) for f in args.files])
    elif args.command == "split":
        split_pdf(Path(args.file), Path(args.output), args.start, args.end)


if __name__ == "__main__":
    main()
