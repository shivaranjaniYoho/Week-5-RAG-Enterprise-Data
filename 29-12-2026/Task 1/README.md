# Task 1 - Hashing and Metadata

## Objective

The objective of this project is to avoid unnecessary file processing by checking whether a document has changed using SHA-256 hashing.

## Technologies Used

- Python
- hashlib
- JSON
- PyPDF
- python-docx
- openpyxl

## Features

1. Generates SHA-256 hash for every file.
2. Checks whether a file is new, changed or unchanged.
3. Skips unchanged files.
4. Re-indexes only changed files.
5. Stores file details in index_registry.json.
6. Adds metadata to every chunk:
   - Source
   - Page
   - Section heading
   - Creation date
7. Supports PDF, DOCX and XLSX files.

## How to Run

1. Install the required packages:

   `pip install -r requirements.txt`

2. Add documents to the documents folder.

3. Run the program:

   `python main.py`

## Testing

- First ingestion: All three sample files were indexed.
- Second ingestion: All unchanged files were skipped.
- Modified leave.docx: Only leave.docx was re-indexed.
- Other files remained unchanged and were skipped.

## Result

The project successfully demonstrates SHA-256 hashing, metadata storage and selective file re-indexing.