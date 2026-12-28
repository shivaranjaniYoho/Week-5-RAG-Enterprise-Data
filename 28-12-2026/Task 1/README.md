# Digital PDF Extraction

## Description

This project extracts text and headings from a digital PDF document using Python and PyMuPDF.

## Features

- Extracts text from each PDF page.
- Extracts layout blocks using `get_text("blocks")`.
- Detects headings based on font size.
- Saves each page's information in JSON format.
- Calculates extraction time for each page.

## Technologies Used

- Python
- PyMuPDF
- JSON

## How to Run

1. Install the required packages:

   `pip install -r requirements.txt`

2. Run the program:

   `python main.py`

## Output

The program processes a 12-page company policy PDF and saves individual JSON files in the output folder.

It also displays the detected headings and page numbers in the terminal.