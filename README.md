# PDF Bookmark Generator

A Python program that adds custom bookmarks to a PDF file using a JSON bookmark template.

The program uses PyMuPDF to create bookmarks. It supports chapters, subsections, and nested subsections.

## Requirements

- Python
- The provided `.venv` virtual environment, which contains PyMuPDF

## Project Structure

```text
pdf_bookmark_python/
├── .venv/
├── input/
├── output/
├── bookmark_pdf_json.py
├── bookmark_template.json
└── README.md
```

## How to Use

### 1. Prepare the PDF

Place the PDF file you want to modify inside the `input` folder.

The program accepts only one PDF file at a time. Remove any previous PDF files from the input folder before running the program.

Non-PDF files are ignored.

### 2. Configure the Bookmarks

Open `bookmark_template.json` and define the bookmark titles and page numbers.

Example:

```json
{
    "Introduction": 1,
    "Chapter 1": {
        "Section 1.1": 5,
        "Section 1.2": 10
    },
    "Chapter 2": {
        "Section 2.1": 20,
        "Section 2.2": 25
    }
}
```

The JSON structure determines the bookmark hierarchy:

- A number represents the PDF page number.
- An object represents a chapter or section containing subsections.
- Objects can be nested to create additional levels of bookmarks.

Page numbers must correspond to the PDF page numbers, starting from 1. Use JSON numbers for page values, not quoted strings.

### 3. Run the Program

Run the script using the provided virtual environment.

**Windows:**

```powershell
.\.venv\Scripts\python.exe bookmark_pdf_json.py
```

**Linux:**

```bash
./.venv/bin/python bookmark_pdf_json.py
```

No additional user input is required.

### 4. Get the Output

The bookmarked PDF is saved in the `output` folder. The output filename is generated from the original PDF filename.

For example:

```text
input/book.pdf
```

Produces:

```text
output/book_bookmarked.pdf
```

## How the Code Works

### `get_input_pdf()`

Finds the PDF file in the input folder.

- Ignores non-PDF files.
- Raises an error if no PDF is found.
- Raises an error if more than one PDF is found.

### `load_bookmarks()`

Reads the bookmark structure from `bookmark_template.json` and loads it as a Python dictionary.

### `build_toc()`

Converts the nested bookmark data into the table-of-contents format required by PyMuPDF. It processes nested sections recursively and determines the first page of each parent bookmark from its contents.

### `add_bookmarks()`

Opens the input PDF, removes existing bookmarks, adds the bookmarks generated from the JSON file, and saves the result in the output folder.

### `main()`

Runs the complete process:

1. Finds the input PDF.
2. Loads the bookmark data from the JSON file.
3. Builds and adds the bookmarks.
4. Saves the output PDF.

## Important Notes

- Existing bookmarks are removed before the new bookmarks are added.
- The original PDF in the input folder is not modified.
- The output folder is created automatically if it does not exist.
- Keep only one PDF file in the input folder.
- Update `bookmark_template.json` for each book.
- The program does not automatically detect chapter titles or page numbers.
