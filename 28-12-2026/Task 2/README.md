# Scanned PDF and OCR

## Description

This project extracts text from scanned PDF documents using Python and EasyOCR.

It first tries normal PDF text extraction. If a page has fewer than 20 characters, it uses OCR to recognize the text from the page image.

## Features

- Converts PDF pages into images using PyMuPDF.
- Extracts text using EasyOCR.
- Checks whether normal PDF extraction returns enough text.
- Uses OCR as a fallback.
- Compares original text with OCR output.
- Calculates word match accuracy.
- Saves extracted text and comparison results as JSON files.

## Technologies Used

- Python
- PyMuPDF
- EasyOCR
- Pillow
- JSON

## OCR Failure Reasons

1. Low resolution: Improve by using images with at least 300 DPI.
2. Skewed pages: Improve by straightening the document before OCR.
3. Wrong language: Improve by selecting the correct OCR language.

## How to Run

Install the required packages:

`pip install -r requirements.txt`

Run the PDF creation file:

`python create_scanned_pdf.py`

Run the extraction program:

`python main.py`

## Result

The sample scanned PDF contains two pages. Normal extraction returned no text, while EasyOCR successfully extracted the text.

The first page achieved 100% word match accuracy in the sample comparison.