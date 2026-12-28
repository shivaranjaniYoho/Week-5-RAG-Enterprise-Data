# DOCX and Excel Parsing

## Description

This project reads Word documents and Excel files using Python.

It extracts paragraph text and heading styles from Word documents, reads table cells, and converts tables into dictionaries.

It also reads all sheets from an Excel file and converts each row into a text sentence suitable for RAG.

## Features

- Reads Word documents using python-docx.
- Prints paragraph text with heading styles.
- Extracts Word table data into dictionaries.
- Reads all Excel sheets using pandas.
- Prints sheet names and shapes.
- Converts employee and leave records into RAG sentences.
- Handles empty Excel cells.

## Technologies Used

- Python
- python-docx
- pandas
- openpyxl
- JSON

## How to Run

Install the required packages:

`pip install -r requirements.txt`

Run the sample Word document creator:

`python create_docx.py`

Run the sample Excel document creator:

`python create_excel.py`

Run the parser:

`python main.py`

## Output

The sample Word document contains 3 headings and 2 tables.

The Excel file contains 2 sheets:
- Employees: 3 rows and 5 columns.
- Leaves: 3 rows and 4 columns.

The program generates 6 RAG-ready text sentences and saves the extracted results as JSON files.
