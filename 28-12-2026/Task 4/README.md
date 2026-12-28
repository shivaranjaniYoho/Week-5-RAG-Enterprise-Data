# Task 4 - HTML Parsing and Unified Loader

## Objective

The aim of this task is to create a unified document loader that can read different file formats and extract their text.

## Supported File Types

- PDF
- DOCX
- XLSX
- HTML
- PPTX (Bonus)

## Features

- Extracts text from PDF pages.
- Extracts paragraphs and tables from Word documents.
- Extracts rows from Excel sheets.
- Downloads and parses a webpage using BeautifulSoup.
- Removes navigation, scripts, styles, headers and footers from HTML.
- Extracts text from PowerPoint slides.
- Detects unsupported file types and displays an error message.
- Saves extracted data as JSON and extraction details as CSV.

## Libraries Used

- PyMuPDF
- python-docx
- pandas
- openpyxl
- BeautifulSoup
- requests
- python-pptx

## How to Run

1. Install the required libraries:

   `pip install -r requirements.txt`

2. Download the HTML webpage:

   `python fetch_html.py`

3. Run the PowerPoint sample creator:

   `python create_pptx.py`

4. Run the unified loader:

   `python main.py`

## Extraction Results

| File Type | Items Extracted | Time (seconds) |
|---|---:|---:|
| PDF | 12 | 0.0121 |
| DOCX | 13 | 0.0390 |
| XLSX | 6 | 0.4459 |
| HTML | 1 | 0.1859 |
| PPTX | 2 | 0.0322 |

The extraction times may vary between runs.

## Output

The extracted document data is saved in `output/loader_results.json`.

The extraction summary is saved in `output/extraction_summary.csv`.

## Conclusion

The unified loader successfully extracts information from PDF, Word, Excel, HTML and PowerPoint files. It also handles unsupported file types with a clear error message.