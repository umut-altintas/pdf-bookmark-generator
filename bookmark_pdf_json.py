"""
- Keep at most one PDF file in the input folder.
- Edit bookmarks.json to define the bookmarks.
- Run with:
    Windows: .venv\\Scripts\\python.exe main.py
    Linux:   .venv/bin/python main.py
"""

import json
from pathlib import Path

import pymupdf

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")
BOOKMARKS_FILE = Path("bookmark_template.json")


def get_input_pdf() -> Path:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)

    pdf_files = [
        file for file in INPUT_DIR.iterdir()
        if file.is_file() and file.suffix.lower() == ".pdf"
    ]

    if not pdf_files:
        raise FileNotFoundError("No PDF file found in the input folder.")

    if len(pdf_files) > 1:
        raise ValueError(
            "More than one PDF file found in the input folder. "
            "Please keep only one PDF file."
        )

    return pdf_files[0]


def load_bookmarks(json_file: Path) -> dict:
    """Load and validate the nested bookmark structure from JSON."""
    with json_file.open("r", encoding="utf-8") as file:
        bookmarks = json.load(file)

    if not isinstance(bookmarks, dict):
        raise ValueError("The bookmarks JSON must contain a JSON object.")

    return bookmarks


def get_first_page(items: dict) -> int:
    """Return the first page number found in a nested bookmark object."""
    for value in items.values():
        if isinstance(value, dict):
            return get_first_page(value)
        return value

    raise ValueError("A bookmark section has no page number.")


def build_toc(bookmarks: dict, level: int = 1) -> list:
    """Convert nested JSON bookmarks into PyMuPDF's table-of-contents format."""
    toc = []

    for title, value in bookmarks.items():
        if isinstance(value, dict):
            toc.append([level, title, get_first_page(value)])
            toc.extend(build_toc(value, level + 1))
        else:
            if not isinstance(value, int) or isinstance(value, bool):
                raise ValueError(
                    f"Page number for bookmark {title!r} must be an integer."
                )
            toc.append([level, title, value])

    return toc


def add_bookmarks(input_pdf: Path, bookmarks: dict) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_pdf = OUTPUT_DIR / f"{input_pdf.stem}_bookmarked.pdf"

    with pymupdf.open(input_pdf) as doc:
        # Remove existing bookmarks before adding the new ones.
        doc.set_toc([])
        doc.set_toc(build_toc(bookmarks))
        doc.save(output_pdf)

    return output_pdf


def main():
    input_pdf = get_input_pdf()
    bookmarks = load_bookmarks(BOOKMARKS_FILE)
    output_pdf = add_bookmarks(input_pdf, bookmarks)
    print(f"Bookmarks added successfully: {output_pdf}")


if __name__ == "__main__":
    main()
